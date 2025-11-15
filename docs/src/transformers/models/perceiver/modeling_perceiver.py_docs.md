# Documentation for `src/transformers/models/perceiver/modeling_perceiver.py`

## File Metadata

- **Full Path**: `src/transformers/models/perceiver/modeling_perceiver.py`
- **File Size**: 134,591 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
# coding=utf-8
# Copyright 2021 Deepmind and The HuggingFace Inc. team. All rights reserved.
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
"""PyTorch Perceiver model."""

import abc
import math
from collections.abc import Callable, Mapping
from dataclasses import dataclass
from functools import reduce
from operator import __add__
from typing import Any, Optional, Union

import numpy as np
import torch
from torch import nn
from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss

from ... import initialization as init
from ...activations import ACT2FN
from ...modeling_outputs import BaseModelOutputWithCrossAttentions
from ...modeling_utils import PreTrainedModel
from ...pytorch_utils import apply_chunking_to_forward, meshgrid
from ...utils import ModelOutput, auto_docstring, logging, torch_int
from .configuration_perceiver import PerceiverConfig


ModalitySizeType = Mapping[str, int]
PreprocessorOutputType = tuple[torch.Tensor, Optional[torch.Tensor], torch.Tensor]
PreprocessorType = Callable[..., PreprocessorOutputType]
PostprocessorType = Callable[..., Any]

logger = logging.get_logger(__name__)


@dataclass
@auto_docstring(
    custom_intro="""
    Base class for Perceiver base model's outputs, with potential hidden states, attentions and cross-attentions.
    """
)
class PerceiverModelOutput(ModelOutput):
    r"""
    logits (`torch.FloatTensor` of shape `(batch_size, num_labels)`):
        Classification (or regression if config.num_labels==1) scores (before SoftMax).
    """

    logits: Optional[torch.FloatTensor] = None
    last_hidden_state: Optional[torch.FloatTensor] = None
    hidden_states: Optional[tuple[torch.FloatTensor]] = None
    attentions: Optional[tuple[torch.FloatTensor]] = None
    cross_attentions: Optional[tuple[torch.FloatTensor]] = None


@dataclass
@auto_docstring(
    custom_intro="""
    Base class for Perceiver decoder outputs, with potential cross-attentions.
    """
)
class PerceiverDecoderOutput(ModelOutput):
    r"""
    logits (`torch.FloatTensor` of shape `(batch_size, num_labels)`):
        Output of the basic decoder.
    """

    logits: Optional[torch.FloatTensor] = None
    cross_attentions: Optional[tuple[torch.FloatTensor]] = None


@dataclass
@auto_docstring(
    custom_intro="""
    Base class for Perceiver's masked language model outputs.
    """
)
class PerceiverMaskedLMOutput(ModelOutput):
    r"""
    loss (`torch.FloatTensor` of shape `(1,)`, *optional*, returned when `labels` is provided):
        Masked language modeling (MLM) loss.
    logits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.vocab_size)`):
        Prediction scores of the language modeling head (scores for each vocabulary token before SoftMax).
    """

    loss: Optional[torch.FloatTensor] = None
    logits: Optional[torch.FloatTensor] = None
    hidden_states: Optional[tuple[torch.FloatTensor]] = None
    attentions: Optional[tuple[torch.FloatTensor]] = None
    cross_attentions: Optional[tuple[torch.FloatTensor]] = None


@dataclass
@auto_docstring(
    custom_intro="""
    Base class for Perceiver's outputs of sequence/image classification models, optical flow and multimodal
    autoencoding.
    """
)
class PerceiverClassifierOutput(ModelOutput):
    r"""
    loss (`torch.FloatTensor` of shape `(1,)`, *optional*, returned when `labels` is provided):
        Classification (or regression if config.num_labels==1) loss.
    logits (`torch.FloatTensor` of shape `(batch_size, config.num_labels)`):
        Classification (or regression if config.num_labels==1) scores (before SoftMax).
    """

    loss: Optional[torch.FloatTensor] = None
    logits: Optional[torch.FloatTensor] = None
    hidden_states: Optional[tuple[torch.FloatTensor]] = None
    attentions: Optional[tuple[torch.FloatTensor]] = None
    cross_attentions: Optional[tuple[torch.FloatTensor]] = None


class PerceiverEmbeddings(nn.Module):
    """Construct the latent embeddings."""

    def __init__(self, config):
        super().__init__()
        self.latents = nn.Parameter(torch.randn(config.num_latents, config.d_latents))

    def forward(self, batch_size: int):
        return self.latents.expand(batch_size, -1, -1)  # Thanks, Phil Wang


class PerceiverSelfAttention(nn.Module):
    """Multi-headed {cross, self}-attention. Can be used both in the encoder as well as in the decoder."""

    def __init__(
        self,
        config,
        is_cross_attention=False,
        qk_channels=None,
        v_channels=None,
        num_heads=1,
        q_dim=None,
        kv_dim=None,
    ):
        super().__init__()
        self.num_heads = num_heads
        # Q and K must have the same number of channels.
        # Default to preserving Q's input's shape.
        if qk_channels is None:
            qk_channels = q_dim
        # V's num_channels determines the shape of the output of QKV-attention.
        # Default to the same number of channels used in the key-query operation.
        if v_channels is None:
            v_channels = qk_channels
        if qk_channels % num_heads != 0:
            raise ValueError(f"qk_channels ({qk_channels}) must be divisible by num_heads ({num_heads}).")
        if v_channels % num_heads != 0:
            raise ValueError(f"v_channels ({v_channels}) must be divisible by num_heads ({num_heads}).")

        self.qk_channels = qk_channels
        self.v_channels = v_channels
        self.qk_channels_per_head = self.qk_channels // num_heads
        self.v_channels_per_head = self.v_channels // num_heads

        # Layer normalization
        self.layernorm1 = nn.LayerNorm(q_dim)
        self.layernorm2 = nn.LayerNorm(kv_dim) if is_cross_attention else nn.Identity()

        # Projection matrices
        self.query = nn.Linear(q_dim, qk_channels)
        self.key = nn.Linear(kv_dim, qk_channels)
        self.value = nn.Linear(kv_dim, v_channels)

        self.dropout = nn.Dropout(config.attention_probs_dropout_prob)

    def transpose_for_scores(self, x, channels_per_head):
        new_x_shape = x.size()[:-1] + (self.num_heads, channels_per_head)
        x = x.view(*new_x_shape)
        return x.permute(0, 2, 1, 3)

    def forward(
        self,
        hidden_states: torch.Tensor,
        attention_mask: Optional[torch.FloatTensor] = None,
        inputs: Optional[torch.FloatTensor] = None,
        inputs_mask: Optional[torch.FloatTensor] = None,
        output_attentions: Optional[bool] = False,
    ) -> tuple[torch.Tensor]:
        hidden_states = self.layernorm1(hidden_states)
        inputs = self.layernorm2(inputs)

        # Project queries, keys and values to a common feature dimension. If this is instantiated as a cross-attention module,
        # the keys and values come from the inputs; the attention mask needs to be such that the inputs's non-relevant tokens are not attended to.
        is_cross_attention = inputs is not None
        queries = self.query(hidden_states)

```

*Note: Showing first 200 lines of 3284 total lines. See original file for complete content.*

## High-Level Overview

This file `modeling_perceiver.py` is located at `src/transformers/models/perceiver` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import abc`
- `import math`
- `from collections.abc import Callable, Mapping`
- `from dataclasses import dataclass`
- `from functools import reduce`
- `from operator import __add__`
- `from typing import Any, Optional, Union`
- `import numpy`
- `import torch`
- `from torch import nn`
- `from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss`
- `from ... import initialization as init`
- `from ...activations import ACT2FN`
- `from ...modeling_outputs import BaseModelOutputWithCrossAttentions`
- `from ...modeling_utils import PreTrainedModel`
- `from ...pytorch_utils import apply_chunking_to_forward, meshgrid`
- `from ...utils import ModelOutput, auto_docstring, logging, torch_int`
- `from .configuration_perceiver import PerceiverConfig`

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`PerceiverModelOutput`**: A class implementing specific functionality
- **`PerceiverDecoderOutput`**: A class implementing specific functionality
- **`PerceiverMaskedLMOutput`**: A class implementing specific functionality
- **`PerceiverClassifierOutput`**: A class implementing specific functionality
- **`PerceiverEmbeddings`**: A class implementing specific functionality
- **`PerceiverSelfAttention`**: A class implementing specific functionality
- **`PerceiverSelfOutput`**: A class implementing specific functionality
- **`PerceiverAttention`**: A class implementing specific functionality
- **`PerceiverMLP`**: A class implementing specific functionality
- **`PerceiverLayer`**: A class implementing specific functionality
- **`PerceiverEncoder`**: A class implementing specific functionality
- **`PerceiverPreTrainedModel`**: A class implementing specific functionality
- **`PerceiverModel`**: A class implementing specific functionality
- **`PerceiverForMaskedLM`**: A class implementing specific functionality
- **`PerceiverForSequenceClassification`**: A class implementing specific functionality
- **`PerceiverForImageClassificationLearned`**: A class implementing specific functionality
- **`PerceiverForImageClassificationFourier`**: A class implementing specific functionality
- **`PerceiverForImageClassificationConvProcessing`**: A class implementing specific functionality
- **`PerceiverForOpticalFlow`**: A class implementing specific functionality
- **`PerceiverForMultimodalAutoencoding`**: A class implementing specific functionality
- **`PerceiverAbstractDecoder`**: A class implementing specific functionality
- **`PerceiverProjectionDecoder`**: A class implementing specific functionality
- **`PerceiverBasicDecoder`**: A class implementing specific functionality
- **`PerceiverClassificationDecoder`**: A class implementing specific functionality
- **`PerceiverOpticalFlowDecoder`**: A class implementing specific functionality
- **`PerceiverBasicVideoAutoencodingDecoder`**: A class implementing specific functionality
- **`PerceiverMultimodalDecoder`**: A class implementing specific functionality
- **`Conv2dSamePadding`**: A class implementing specific functionality
- **`Conv2DDownsample`**: A class implementing specific functionality
- **`PerceiverAbstractPositionEncoding`**: A class implementing specific functionality
- **`PerceiverTrainablePositionEncoding`**: A class implementing specific functionality
- **`PerceiverFourierPositionEncoding`**: A class implementing specific functionality
- **`AbstractPreprocessor`**: A class implementing specific functionality
- **`PerceiverTextPreprocessor`**: A class implementing specific functionality
- **`PerceiverEmbeddingDecoder`**: A class implementing specific functionality
- **`PerceiverMultimodalPostprocessor`**: A class implementing specific functionality
- **`PerceiverClassificationPostprocessor`**: A class implementing specific functionality
- **`PerceiverAudioPostprocessor`**: A class implementing specific functionality
- **`PerceiverProjectionPostprocessor`**: A class implementing specific functionality
- **`PerceiverImagePreprocessor`**: A class implementing specific functionality
- **`PerceiverOneHotPreprocessor`**: A class implementing specific functionality
- **`PerceiverAudioPreprocessor`**: A class implementing specific functionality
- **`PerceiverMultimodalPreprocessor`**: A class implementing specific functionality

### Functions Defined

This file defines the following functions:

- **`build_position_encoding()`**: Function providing specific functionality
- **`restructure()`**: Function providing specific functionality
- **`space_to_depth()`**: Function providing specific functionality
- **`generate_fourier_features()`**: Function providing specific functionality
- **`build_linear_positions()`**: Function providing specific functionality
- **`_check_or_build_spatial_positions()`**: Function providing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from src.transformers.models.perceiver.modeling_perceiver import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `src/transformers/models/perceiver/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 3,284
- **File Size**: 134,591 bytes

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
4. Verify code coverage with: `pytest --cov=modeling_perceiver`

## Related Files

- See `src/transformers/models/perceiver/index.md` for an index of related files in this folder
- See `src/transformers/models/perceiver/doc.md` for folder-level documentation
- See `src/transformers/models/perceiver/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`modeling_perceiver.py_kw.md`](./modeling_perceiver.py_kw.md)
- **Original source**: `../../src/transformers/models/perceiver/modeling_perceiver.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
