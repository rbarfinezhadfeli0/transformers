# Documentation for `src/transformers/models/flaubert/modeling_flaubert.py`

## File Metadata

- **Full Path**: `src/transformers/models/flaubert/modeling_flaubert.py`
- **File Size**: 77,975 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
# coding=utf-8
# Copyright 2019-present CNRS, Facebook Inc. and the HuggingFace Inc. team.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
"""PyTorch Flaubert model, based on XLM."""

import math
from collections.abc import Callable
from dataclasses import dataclass
from typing import Optional, Union

import numpy as np
import torch
from torch import nn
from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss

from ... import initialization as init
from ...activations import gelu, get_activation
from ...cache_utils import DynamicCache, EncoderDecoderCache
from ...generation import GenerationMixin
from ...modeling_outputs import (
    BaseModelOutput,
    MaskedLMOutput,
    MultipleChoiceModelOutput,
    QuestionAnsweringModelOutput,
    SequenceClassifierOutput,
    TokenClassifierOutput,
)
from ...modeling_utils import PreTrainedModel
from ...pytorch_utils import apply_chunking_to_forward
from ...utils import ModelOutput, auto_docstring, logging
from .configuration_flaubert import FlaubertConfig


logger = logging.get_logger(__name__)


# Copied from transformers.models.xlm.modeling_xlm.create_sinusoidal_embeddings
def create_sinusoidal_embeddings(n_pos, dim, out):
    position_enc = np.array([[pos / np.power(10000, 2 * (j // 2) / dim) for j in range(dim)] for pos in range(n_pos)])
    out.requires_grad = False
    out[:, 0::2] = torch.FloatTensor(np.sin(position_enc[:, 0::2]))
    out[:, 1::2] = torch.FloatTensor(np.cos(position_enc[:, 1::2]))
    out.detach_()
    return out


# Copied from transformers.models.xlm.modeling_xlm.get_masks
def get_masks(slen, lengths, causal, padding_mask=None):
    """
    Generate hidden states mask, and optionally an attention mask.
    """
    alen = torch.arange(slen, dtype=torch.long, device=lengths.device)
    if padding_mask is not None:
        mask = padding_mask
    else:
        assert lengths.max().item() <= slen
        mask = alen < lengths[:, None]

    # attention mask is the same as mask, or triangular inferior attention (causal)
    bs = lengths.size(0)
    if causal:
        attn_mask = alen[None, None, :].repeat(bs, slen, 1) <= alen[None, :, None]
    else:
        attn_mask = mask

    # sanity check
    assert mask.size() == (bs, slen)
    assert causal is False or attn_mask.size() == (bs, slen, slen)

    return mask, attn_mask


# Copied from transformers.models.xlm.modeling_xlm.MultiHeadAttention
class MultiHeadAttention(nn.Module):
    def __init__(self, n_heads, dim, config, layer_idx: int = 0):
        super().__init__()
        self.layer_id = layer_idx
        self.dim = dim
        self.n_heads = n_heads
        self.head_dim = dim // n_heads
        self.dropout = config.attention_dropout
        assert self.dim % self.n_heads == 0

        self.q_lin = nn.Linear(dim, dim)
        self.k_lin = nn.Linear(dim, dim)
        self.v_lin = nn.Linear(dim, dim)
        self.out_lin = nn.Linear(dim, dim)

    def forward(
        self,
        input,
        mask,
        kv=None,
        cache=None,
        output_attentions=False,
        cache_position=None,
    ):
        """
        Self-attention (if kv is None) or attention over source sentence (provided by kv).
        """
        # Input is (bs, qlen, dim)
        # Mask is (bs, klen) (non-causal) or (bs, klen, klen)
        bs, qlen, dim = input.size()
        is_cross_attention = kv is not None
        mask_reshape = (bs, 1, qlen, -1) if mask.dim() == 3 else (bs, 1, 1, -1)

        q = self.q_lin(input).view(bs, -1, self.n_heads, self.head_dim).transpose(1, 2)
        if cache is not None:
            if isinstance(cache, EncoderDecoderCache):
                is_updated = cache.is_updated.get(self.layer_id)
                if is_cross_attention:
                    # after the first generated id, we can subsequently re-use all key/value_states from cache
                    curr_past_key_values = cache.cross_attention_cache
                else:
                    curr_past_key_values = cache.self_attention_cache
            else:
                curr_past_key_values = cache

        current_states = kv if is_cross_attention else input
        if is_cross_attention and cache is not None and is_updated:
            # reuse k,v, cross_attentions
            k = curr_past_key_values.key_cache[self.layer_id]
            v = curr_past_key_values.value_cache[self.layer_id]
        else:
            k = self.k_lin(current_states)
            v = self.v_lin(current_states)
            k = k.view(bs, -1, self.n_heads, self.head_dim).transpose(1, 2)
            v = v.view(bs, -1, self.n_heads, self.head_dim).transpose(1, 2)

            if cache is not None:
                # save all key/value_states to cache to be re-used for fast auto-regressive generation
                cache_position = cache_position if not is_cross_attention else None
                k, v = curr_past_key_values.update(k, v, self.layer_id, {"cache_position": cache_position})
                # set flag that curr layer for cross-attn is already updated so we can re-use in subsequent calls
                if is_cross_attention:
                    cache.is_updated[self.layer_id] = True

        q = q / math.sqrt(self.head_dim)  # (bs, n_heads, qlen, head_dim)
        scores = torch.matmul(q, k.transpose(2, 3))  # (bs, n_heads, qlen, klen)
        mask = (mask == 0).view(mask_reshape).expand_as(scores)  # (bs, n_heads, qlen, klen)
        scores.masked_fill_(mask, torch.finfo(scores.dtype).min)  # (bs, n_heads, qlen, klen)

        weights = nn.functional.softmax(scores.float(), dim=-1).type_as(scores)  # (bs, n_heads, qlen, klen)
        weights = nn.functional.dropout(weights, p=self.dropout, training=self.training)  # (bs, n_heads, qlen, klen)

        context = torch.matmul(weights, v)  # (bs, n_heads, qlen, head_dim)
        context = context.transpose(1, 2).contiguous().view(bs, -1, self.n_heads * self.head_dim)

        outputs = (self.out_lin(context),)
        if output_attentions:
            outputs = outputs + (weights,)
        return outputs


# Copied from transformers.models.xlm.modeling_xlm.TransformerFFN
class TransformerFFN(nn.Module):
    def __init__(self, in_dim, dim_hidden, out_dim, config):
        super().__init__()
        self.dropout = config.dropout
        self.lin1 = nn.Linear(in_dim, dim_hidden)
        self.lin2 = nn.Linear(dim_hidden, out_dim)
        self.act = gelu if config.gelu_activation else nn.functional.relu
        self.chunk_size_feed_forward = config.chunk_size_feed_forward
        self.seq_len_dim = 1

    def forward(self, input):
        return apply_chunking_to_forward(self.ff_chunk, self.chunk_size_feed_forward, self.seq_len_dim, input)

    def ff_chunk(self, input):
        x = self.lin1(input)
        x = self.act(x)
        x = self.lin2(x)
        x = nn.functional.dropout(x, p=self.dropout, training=self.training)
        return x


@auto_docstring(
    custom_intro="""
    The bare Flaubert Model transformer outputting raw hidden-states without any specific head on top.
    """
)
# Copied from transformers.models.xlm.modeling_xlm.XLMPredLayer with XLM->Flaubert
class FlaubertPredLayer(nn.Module):
    """
    Prediction layer (cross_entropy or adaptive_softmax).
    """

    def __init__(self, config):
        super().__init__()
```

*Note: Showing first 200 lines of 1653 total lines. See original file for complete content.*

## High-Level Overview

This file `modeling_flaubert.py` is located at `src/transformers/models/flaubert` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import math`
- `from collections.abc import Callable`
- `from dataclasses import dataclass`
- `from typing import Optional, Union`
- `import numpy`
- `import torch`
- `from torch import nn`
- `from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss`
- `from ... import initialization as init`
- `from ...activations import gelu, get_activation`
- `from ...cache_utils import DynamicCache, EncoderDecoderCache`
- `from ...generation import GenerationMixin`
- `from ...modeling_outputs import (`
- `from ...modeling_utils import PreTrainedModel`
- `from ...pytorch_utils import apply_chunking_to_forward`
- `from ...utils import ModelOutput, auto_docstring, logging`
- `from .configuration_flaubert import FlaubertConfig`

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`MultiHeadAttention`**: A class implementing specific functionality
- **`TransformerFFN`**: A class implementing specific functionality
- **`FlaubertPredLayer`**: A class implementing specific functionality
- **`FlaubertSquadHeadOutput`**: A class implementing specific functionality
- **`FlaubertPoolerStartLogits`**: A class implementing specific functionality
- **`FlaubertPoolerEndLogits`**: A class implementing specific functionality
- **`FlaubertPoolerAnswerClass`**: A class implementing specific functionality
- **`FlaubertSQuADHead`**: A class implementing specific functionality
- **`FlaubertSequenceSummary`**: A class implementing specific functionality
- **`FlaubertPreTrainedModel`**: A class implementing specific functionality
- **`FlaubertModel`**: A class implementing specific functionality
- **`FlaubertWithLMHeadModel`**: A class implementing specific functionality
- **`FlaubertForSequenceClassification`**: A class implementing specific functionality
- **`FlaubertForTokenClassification`**: A class implementing specific functionality
- **`FlaubertForQuestionAnsweringSimple`**: A class implementing specific functionality
- **`FlaubertForQuestionAnsweringOutput`**: A class implementing specific functionality
- **`FlaubertForQuestionAnswering`**: A class implementing specific functionality
- **`FlaubertForMultipleChoice`**: A class implementing specific functionality

### Functions Defined

This file defines the following functions:

- **`create_sinusoidal_embeddings()`**: Function providing specific functionality
- **`get_masks()`**: Function providing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from src.transformers.models.flaubert.modeling_flaubert import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `src/transformers/models/flaubert/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 1,653
- **File Size**: 77,975 bytes

For Python files, performance characteristics depend on:
- Algorithm complexity in functions
- Data structure choices
- External library dependencies
- I/O operations

Review specific functions for detailed complexity analysis.

## Security & Safety Considerations

**Potential security considerations found:**

- Potential sensitive data handling

*Note: These are potential concerns that should be reviewed in context.*

## Alternatives & Variants

This Python implementation could potentially be rewritten using:
- Different algorithmic approaches for better performance
- Alternative libraries or frameworks
- Different design patterns (OOP, functional, etc.)
- Type hints and modern Python features for better maintainability

## Testing & Usage Notes

To test this module:

1. Write unit tests covering all functions and classes
2. Use pytest or unittest framework
3. Run tests with: `pytest tests/` (if test files exist)
4. Verify code coverage with: `pytest --cov=modeling_flaubert`

## Related Files

- See `src/transformers/models/flaubert/index.md` for an index of related files in this folder
- See `src/transformers/models/flaubert/doc.md` for folder-level documentation
- See `src/transformers/models/flaubert/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`modeling_flaubert.py_kw.md`](./modeling_flaubert.py_kw.md)
- **Original source**: `../../src/transformers/models/flaubert/modeling_flaubert.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
