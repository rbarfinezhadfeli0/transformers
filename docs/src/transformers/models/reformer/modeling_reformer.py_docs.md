# Documentation for `src/transformers/models/reformer/modeling_reformer.py`

## File Metadata

- **Full Path**: `src/transformers/models/reformer/modeling_reformer.py`
- **File Size**: 112,935 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
# coding=utf-8
# Copyright 2020 The Trax Authors and The HuggingFace Inc. team.
# Copyright (c) 2018, NVIDIA CORPORATION.  All rights reserved.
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
"""PyTorch REFORMER model."""

import sys
from collections import namedtuple
from collections.abc import Iterable
from dataclasses import dataclass
from functools import reduce
from operator import mul
from typing import Any, Optional, Union

import numpy as np
import torch
from torch import nn
from torch.autograd.function import Function
from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss

from ... import initialization as init
from ...activations import ACT2FN
from ...generation import GenerationMixin
from ...modeling_outputs import CausalLMOutput, MaskedLMOutput, QuestionAnsweringModelOutput, SequenceClassifierOutput
from ...modeling_utils import PreTrainedModel
from ...pytorch_utils import apply_chunking_to_forward
from ...utils import (
    DUMMY_INPUTS,
    DUMMY_MASK,
    ModelOutput,
    auto_docstring,
    logging,
)
from .configuration_reformer import ReformerConfig


logger = logging.get_logger(__name__)


# Define named tuples for nn.Modules here
LSHSelfAttentionOutput = namedtuple("LSHSelfAttentionOutput", ["hidden_states", "attention_probs", "buckets"])
LocalSelfAttentionOutput = namedtuple("LocalSelfAttentionOutput", ["hidden_states", "attention_probs"])
AttentionOutput = namedtuple("AttentionOutput", ["hidden_states", "attention_probs", "buckets"])
ReformerOutput = namedtuple("ReformerOutput", ["hidden_states", "attn_output", "attention_probs", "buckets"])
ReformerBackwardOutput = namedtuple(
    "ReformerBackwardOutput", ["attn_output", "hidden_states", "grad_attn_output", "grad_hidden_states"]
)
ReformerEncoderOutput = namedtuple(
    "ReformerEncoderOutput",
    ["hidden_states", "all_hidden_states", "all_attentions", "past_buckets_states"],
)


class ReformerDynamicCache:
    """
    A dynamic cache that stores past buckets instead of key/values.
    """

    def __init__(self, _distributed_cache_data: Optional[Iterable] = None) -> None:
        self._seen_tokens = 0  # Used in `generate` to keep tally of how many tokens the cache has seen
        self.buckets_cache: list[torch.Tensor] = []
        self.states_cache: list[torch.Tensor] = []

        if _distributed_cache_data is not None:
            for buckets, states in _distributed_cache_data:
                self.buckets_cache.append(buckets)
                self.states_cache.append(states)

    def __len__(self):
        """
        Support for backwards-compatible `past_key_values` length, e.g. `len(past_key_values)`. This value corresponds
        to the number of layers in the model.
        """
        return len(self.states_cache)

    def update(
        self,
        buckets: torch.Tensor,
        states: torch.Tensor,
        layer_idx: int,
        cache_kwargs: Optional[dict[str, Any]] = None,
    ) -> tuple[torch.Tensor, torch.Tensor]:
        """
        Updates the cache with the new `key_states` and `value_states` for the layer `layer_idx`.

        Parameters:
            key_states (`torch.Tensor`):
                The new key states to cache.
            value_states (`torch.Tensor`):
                The new value states to cache.
            layer_idx (`int`):
                The index of the layer to cache the states for.
            cache_kwargs (`Dict[str, Any]`, `optional`):
                Additional arguments for the cache subclass. No additional arguments are used in `ReformerDynamicCache`.

        Return:
            A tuple containing the updated key and value states.
        """
        # Update the number of seen tokens
        if layer_idx == 0:
            self._seen_tokens += states.shape[-2]

        # Update the cache
        if states is not None:
            if len(self.states_cache) <= layer_idx:
                self.states_cache.append(states)
            else:
                self.states_cache[layer_idx] = torch.cat([self.states_cache[layer_idx], states], dim=1)

        if buckets is not None:
            if len(self.buckets_cache) <= layer_idx:
                self.buckets_cache.append(buckets)
            else:
                self.buckets_cache[layer_idx] = torch.cat([self.buckets_cache[layer_idx], buckets], dim=-1)
        else:
            # `ReformerLocalAttn` passes `None` to buckets as the module uses no buckets
            self.buckets_cache.append(torch.tensor([], device=self.states_cache[layer_idx].device))

        return self.buckets_cache[layer_idx], self.states_cache[layer_idx]

    def get_seq_length(self, layer_idx: Optional[int] = 0) -> int:
        return None

    def get_start_idx(self) -> int:
        if len(self) == 0:
            return 0
        return self.states_cache[0].shape[1]

    def reorder_cache(self, beam_idx):
        for layer_idx in range(len(self)):
            if self.buckets_cache[layer_idx] is not None and self.buckets_cache[layer_idx].numel() > 0:
                device = self.buckets_cache[layer_idx].device
                self.buckets_cache[layer_idx] = self.buckets_cache[layer_idx].index_select(0, beam_idx.to(device))

            if self.states_cache[layer_idx] is not None and self.states_cache[layer_idx].numel() > 0:
                device = self.states_cache[layer_idx].device
                self.states_cache[layer_idx] = self.states_cache[layer_idx].index_select(0, beam_idx.to(device))


def _stable_argsort(vector, dim):
    # this function scales the vector so that torch.argsort is stable.
    # torch.argsort is not stable on its own
    scale_offset = torch.arange(vector.shape[dim], device=vector.device).view(1, 1, -1)
    scale_offset = scale_offset.expand(vector.shape)
    scaled_vector = vector.shape[dim] * vector + (scale_offset % vector.shape[dim])
    return torch.argsort(scaled_vector, dim=dim)


def _get_least_common_mult_chunk_len(config):
    attn_types = config.attn_layers
    attn_types_set = set(attn_types)
    if len(attn_types_set) == 1 and attn_types[0] == "lsh":
        return config.lsh_attn_chunk_length
    elif len(attn_types_set) == 1 and attn_types[0] == "local":
        return config.local_attn_chunk_length
    elif len(attn_types_set) == 2 and attn_types_set == {"lsh", "local"}:
        return np.lcm(config.lsh_attn_chunk_length, config.local_attn_chunk_length)
    else:
        raise NotImplementedError(
            f"Only attn layer types 'lsh' and 'local' exist, but `config.attn_layers`: {config.attn_layers}. Select "
            "attn layer types from ['lsh', 'local'] only."
        )


def _get_min_chunk_len(config):
    attn_types = config.attn_layers
    attn_types_set = set(attn_types)
    if len(attn_types_set) == 1 and attn_types[0] == "lsh":
        return config.lsh_attn_chunk_length
    elif len(attn_types_set) == 1 and attn_types[0] == "local":
        return config.local_attn_chunk_length
    elif len(attn_types_set) == 2 and attn_types_set == {"lsh", "local"}:
        return min(config.lsh_attn_chunk_length, config.local_attn_chunk_length)
    else:
        raise NotImplementedError(
            f"Only attn layer types 'lsh' and 'local' exist, but `config.attn_layers`: {config.attn_layers}. Select "
            "attn layer types from ['lsh', 'local'] only."
        )


class AxialPositionEmbeddings(nn.Module):
    """
    Constructs axial position embeddings. Useful for very long input sequences to save memory and time.
    """

    def __init__(self, config):
        super().__init__()
        self.axial_pos_shape = config.axial_pos_shape
        self.axial_pos_embds_dim = config.axial_pos_embds_dim
```

*Note: Showing first 200 lines of 2658 total lines. See original file for complete content.*

## High-Level Overview

This file `modeling_reformer.py` is located at `src/transformers/models/reformer` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import sys`
- `from collections import namedtuple`
- `from collections.abc import Iterable`
- `from dataclasses import dataclass`
- `from functools import reduce`
- `from operator import mul`
- `from typing import Any, Optional, Union`
- `import numpy`
- `import torch`
- `from torch import nn`
- `from torch.autograd.function import Function`
- `from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss`
- `from ... import initialization as init`
- `from ...activations import ACT2FN`
- `from ...generation import GenerationMixin`
- `from ...modeling_outputs import CausalLMOutput, MaskedLMOutput, QuestionAnsweringModelOutput, SequenceClassifierOutput`
- `from ...modeling_utils import PreTrainedModel`
- `from ...pytorch_utils import apply_chunking_to_forward`
- `from ...utils import (`
- `from .configuration_reformer import ReformerConfig`

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`ReformerDynamicCache`**: A class implementing specific functionality
- **`AxialPositionEmbeddings`**: A class implementing specific functionality
- **`PositionEmbeddings`**: A class implementing specific functionality
- **`ReformerEmbeddings`**: A class implementing specific functionality
- **`EfficientAttentionMixin`**: A class implementing specific functionality
- **`LSHSelfAttention`**: A class implementing specific functionality
- **`ReverseSort`**: A class implementing specific functionality
- **`LocalSelfAttention`**: A class implementing specific functionality
- **`ReformerSelfOutput`**: A class implementing specific functionality
- **`ReformerAttention`**: A class implementing specific functionality
- **`ReformerFeedForwardDense`**: A class implementing specific functionality
- **`ReformerFeedForwardOutput`**: A class implementing specific functionality
- **`ChunkReformerFeedForward`**: A class implementing specific functionality
- **`ReformerLayer`**: A class implementing specific functionality
- **`_ReversibleFunction`**: A class implementing specific functionality
- **`ReformerEncoder`**: A class implementing specific functionality
- **`ReformerOnlyLMHead`**: A class implementing specific functionality
- **`ReformerPreTrainedModel`**: A class implementing specific functionality
- **`ReformerModelOutput`**: A class implementing specific functionality
- **`ReformerModelWithLMHeadOutput`**: A class implementing specific functionality
- **`ReformerModel`**: A class implementing specific functionality
- **`ReformerModelWithLMHead`**: A class implementing specific functionality
- **`ReformerForMaskedLM`**: A class implementing specific functionality
- **`ReformerForSequenceClassification`**: A class implementing specific functionality
- **`ReformerClassificationHead`**: A class implementing specific functionality
- **`ReformerForQuestionAnswering`**: A class implementing specific functionality

### Functions Defined

This file defines the following functions:

- **`_stable_argsort()`**: Function providing specific functionality
- **`_get_least_common_mult_chunk_len()`**: Function providing specific functionality
- **`_get_min_chunk_len()`**: Function providing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from src.transformers.models.reformer.modeling_reformer import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `src/transformers/models/reformer/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 2,658
- **File Size**: 112,935 bytes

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
4. Verify code coverage with: `pytest --cov=modeling_reformer`

## Related Files

- See `src/transformers/models/reformer/index.md` for an index of related files in this folder
- See `src/transformers/models/reformer/doc.md` for folder-level documentation
- See `src/transformers/models/reformer/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`modeling_reformer.py_kw.md`](./modeling_reformer.py_kw.md)
- **Original source**: `../../src/transformers/models/reformer/modeling_reformer.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
