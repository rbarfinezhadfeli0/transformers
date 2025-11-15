# Documentation for `src/transformers/models/patchtsmixer/modeling_patchtsmixer.py`

## File Metadata

- **Full Path**: `src/transformers/models/patchtsmixer/modeling_patchtsmixer.py`
- **File Size**: 85,198 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
# coding=utf-8
# Copyright 2023 IBM and HuggingFace Inc. team. All Rights Reserved.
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
"""PyTorch PatchTSMixer model."""

import math
from collections.abc import Callable
from dataclasses import dataclass
from typing import Optional, Union

import torch
import torch.nn as nn

from transformers.modeling_utils import PreTrainedModel
from transformers.utils import ModelOutput

from ... import initialization as init
from ...modeling_flash_attention_utils import FlashAttentionKwargs
from ...modeling_utils import ALL_ATTENTION_FUNCTIONS
from ...processing_utils import Unpack
from ...time_series_utils import NegativeBinomialOutput, NormalOutput, StudentTOutput
from ...utils import TransformersKwargs, auto_docstring, logging
from .configuration_patchtsmixer import PatchTSMixerConfig


logger = logging.get_logger(__name__)


class PatchTSMixerGatedAttention(nn.Module):
    """
    Module that applies gated attention to input data.

    Args:
        in_size (`int`): The input size.
        out_size (`int`): The output size.
    """

    def __init__(self, in_size: int, out_size: int):
        super().__init__()
        self.attn_layer = nn.Linear(in_size, out_size)
        self.attn_softmax = nn.Softmax(dim=-1)

    def forward(self, inputs):
        attn_weight = self.attn_softmax(self.attn_layer(inputs))
        inputs = inputs * attn_weight
        return inputs


# Copied from transformers.models.patchtst.modeling_patchtst.PatchTSTBatchNorm with PatchTST->PatchTSMixer
class PatchTSMixerBatchNorm(nn.Module):
    """
    Compute batch normalization over the sequence length (time) dimension.
    """

    def __init__(self, config: PatchTSMixerConfig):
        super().__init__()
        self.batchnorm = nn.BatchNorm1d(config.d_model, eps=config.norm_eps)

    def forward(self, inputs: torch.Tensor):
        """
        Parameters:
            inputs (`torch.Tensor` of shape `(batch_size, sequence_length, d_model)`):
                input for Batch norm calculation
        Returns:
            `torch.Tensor` of shape `(batch_size, sequence_length, d_model)`
        """
        output = inputs.transpose(1, 2)  # output: (batch_size, d_model, sequence_length)
        output = self.batchnorm(output)
        return output.transpose(1, 2)


class PatchTSMixerPositionalEncoding(nn.Module):
    """
    Class for positional encoding
    """

    def __init__(self, config: PatchTSMixerConfig):
        super().__init__()
        # positional encoding: [num_patches x d_model]
        if config.use_positional_encoding:
            self.position_enc = self._init_pe(config)
        else:
            self.position_enc = nn.Parameter(torch.zeros(config.num_patches, config.d_model))

    @staticmethod
    def _init_pe(config: PatchTSMixerConfig) -> nn.Parameter:
        # Positional encoding
        if config.positional_encoding_type == "random":
            position_enc = nn.Parameter(torch.randn(config.num_patches, config.d_model), requires_grad=True)
        elif config.positional_encoding_type == "sincos":
            position_enc = torch.zeros(config.num_patches, config.d_model)
            position = torch.arange(0, config.num_patches).unsqueeze(1)
            div_term = torch.exp(torch.arange(0, config.d_model, 2) * -(math.log(10000.0) / config.d_model))
            position_enc[:, 0::2] = torch.sin(position * div_term)
            position_enc[:, 1::2] = torch.cos(position * div_term)
            position_enc = position_enc - position_enc.mean()
            position_enc = position_enc / (position_enc.std() * 10)
            position_enc = nn.Parameter(position_enc, requires_grad=False)
        else:
            raise ValueError(
                f"{config.positional_encoding_type} is not a valid positional encoder. Available types are 'random' and 'sincos'."
            )
        return position_enc

    def forward(self, patch_input: torch.Tensor):
        # hidden_state: [bs x num_channels x num_patches x d_model]
        hidden_state = patch_input + self.position_enc
        return hidden_state


class PatchTSMixerNormLayer(nn.Module):
    """Normalization block

    Args:
        config (`PatchTSMixerConfig`):
            Configuration.
    """

    def __init__(self, config: PatchTSMixerConfig):
        super().__init__()

        self.norm_mlp = config.norm_mlp

        if "batch" in config.norm_mlp.lower():
            self.norm = PatchTSMixerBatchNorm(config)
        else:
            self.norm = nn.LayerNorm(config.d_model, eps=config.norm_eps)

    def forward(self, inputs: torch.Tensor):
        """
        Args:
            inputs (`torch.Tensor` of shape `((batch_size, num_channels, num_patches, d_model))`):
                Input to the normalization layer.
        Returns:
            `torch.Tensor` of shape `((batch_size, num_channels, num_patches, d_model))`
        """
        if "batch" in self.norm_mlp.lower():
            # reshape the data
            inputs_reshaped = torch.reshape(
                inputs,
                (
                    inputs.shape[0] * inputs.shape[1],
                    inputs.shape[2],
                    inputs.shape[3],
                ),
            )  # inputs_reshaped: [batch_size*num_channels, num_patches, d_model]

            # inputs_reshaped: [batch_size*num_channels, num_patches, d_model]
            inputs_reshaped = self.norm(inputs_reshaped)

            # put back data to the original shape
            inputs = torch.reshape(inputs_reshaped, inputs.shape)

        else:
            inputs = self.norm(inputs)

        return inputs


class PatchTSMixerMLP(nn.Module):
    def __init__(self, in_features, out_features, config):
        super().__init__()
        num_hidden = in_features * config.expansion_factor
        self.fc1 = nn.Linear(in_features, num_hidden)
        self.dropout1 = nn.Dropout(config.dropout)
        self.fc2 = nn.Linear(num_hidden, out_features)
        self.dropout2 = nn.Dropout(config.dropout)

    def forward(self, inputs: torch.Tensor):
        """
        Args:
            inputs (`torch.Tensor` of shape `((batch_size, num_channels, num_patches, d_model))`):
                Input to the MLP layer.
        Returns:
            `torch.Tensor` of the same shape as `inputs`
        """
        inputs = self.dropout1(nn.functional.gelu(self.fc1(inputs)))
        inputs = self.fc2(inputs)
        inputs = self.dropout2(inputs)
        return inputs


class PatchTSMixerChannelFeatureMixerBlock(nn.Module):
    """This module mixes the features in the channel dimension.

    Args:
        config (`PatchTSMixerConfig`):
            Configuration.
    """
```

*Note: Showing first 200 lines of 2122 total lines. See original file for complete content.*

## High-Level Overview

This file `modeling_patchtsmixer.py` is located at `src/transformers/models/patchtsmixer` in the Hugging Face Transformers repository.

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
- `import torch`
- `import torch.nn`
- `from transformers.modeling_utils import PreTrainedModel`
- `from transformers.utils import ModelOutput`
- `from ... import initialization as init`
- `from ...modeling_flash_attention_utils import FlashAttentionKwargs`
- `from ...modeling_utils import ALL_ATTENTION_FUNCTIONS`
- `from ...processing_utils import Unpack`
- `from ...time_series_utils import NegativeBinomialOutput, NormalOutput, StudentTOutput`
- `from ...utils import TransformersKwargs, auto_docstring, logging`
- `from .configuration_patchtsmixer import PatchTSMixerConfig`

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`PatchTSMixerGatedAttention`**: A class implementing specific functionality
- **`PatchTSMixerBatchNorm`**: A class implementing specific functionality
- **`PatchTSMixerPositionalEncoding`**: A class implementing specific functionality
- **`PatchTSMixerNormLayer`**: A class implementing specific functionality
- **`PatchTSMixerMLP`**: A class implementing specific functionality
- **`PatchTSMixerChannelFeatureMixerBlock`**: A class implementing specific functionality
- **`PatchTSMixerAttention`**: A class implementing specific functionality
- **`PatchMixerBlock`**: A class implementing specific functionality
- **`FeatureMixerBlock`**: A class implementing specific functionality
- **`PatchTSMixerLayer`**: A class implementing specific functionality
- **`PatchTSMixerBlock`**: A class implementing specific functionality
- **`PatchTSMixerForPredictionHead`**: A class implementing specific functionality
- **`PatchTSMixerLinearHead`**: A class implementing specific functionality
- **`PatchTSMixerPreTrainedModel`**: A class implementing specific functionality
- **`PatchTSMixerPretrainHead`**: A class implementing specific functionality
- **`PatchTSMixerPatchify`**: A class implementing specific functionality
- **`PatchTSMixerMasking`**: A class implementing specific functionality
- **`PatchTSMixerStdScaler`**: A class implementing specific functionality
- **`PatchTSMixerMeanScaler`**: A class implementing specific functionality
- **`PatchTSMixerNOPScaler`**: A class implementing specific functionality
- **`PatchTSMixerEncoderOutput`**: A class implementing specific functionality
- **`PatchTSMixerEncoder`**: A class implementing specific functionality
- **`PatchTSMixerModelOutput`**: A class implementing specific functionality
- **`PatchTSMixerModel`**: A class implementing specific functionality
- **`PatchTSMixerForPreTrainingOutput`**: A class implementing specific functionality
- **`PatchTSMixerForPretraining`**: A class implementing specific functionality
- **`PatchTSMixerForPredictionOutput`**: A class implementing specific functionality
- **`SamplePatchTSMixerPredictionOutput`**: A class implementing specific functionality
- **`SamplePatchTSMixerRegressionOutput`**: A class implementing specific functionality
- **`PatchTSMixerForPrediction`**: A class implementing specific functionality
- **`PatchTSMixerForTimeSeriesClassificationOutput`**: A class implementing specific functionality
- **`PatchTSMixerForTimeSeriesClassification`**: A class implementing specific functionality
- **`PatchTSMixerForRegressionOutput`**: A class implementing specific functionality
- **`InjectScalerStatistics4D`**: A class implementing specific functionality
- **`PatchTSMixerForRegression`**: A class implementing specific functionality

### Functions Defined

This file defines the following functions:

- **`eager_attention_forward()`**: Function providing specific functionality
- **`random_masking()`**: Function providing specific functionality
- **`forecast_masking()`**: Function providing specific functionality
- **`nll()`**: Function providing specific functionality
- **`weighted_average()`**: Function providing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from src.transformers.models.patchtsmixer.modeling_patchtsmixer import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `src/transformers/models/patchtsmixer/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 2,122
- **File Size**: 85,198 bytes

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
4. Verify code coverage with: `pytest --cov=modeling_patchtsmixer`

## Related Files

- See `src/transformers/models/patchtsmixer/index.md` for an index of related files in this folder
- See `src/transformers/models/patchtsmixer/doc.md` for folder-level documentation
- See `src/transformers/models/patchtsmixer/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`modeling_patchtsmixer.py_kw.md`](./modeling_patchtsmixer.py_kw.md)
- **Original source**: `../../src/transformers/models/patchtsmixer/modeling_patchtsmixer.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
