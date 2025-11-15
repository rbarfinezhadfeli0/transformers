# Documentation for `src/transformers/models/qwen2_5_omni/modular_qwen2_5_omni.py`

## File Metadata

- **Full Path**: `src/transformers/models/qwen2_5_omni/modular_qwen2_5_omni.py`
- **File Size**: 186,758 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
# coding=utf-8
# Copyright 2025 The Qwen team, Alibaba Group and the HuggingFace Inc. team. All rights reserved.
#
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
"""PyTorch Qwen2.5Omni model (Audio, Image, Video)."""

import math
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any, Optional, Union

import numpy as np
import torch
import torch.nn.functional as F
from torch import nn
from torch.nn import Parameter

from transformers.models.llama.modeling_llama import LlamaRotaryEmbedding, rotate_half
from transformers.models.qwen2_5_vl.configuration_qwen2_5_vl import Qwen2_5_VLVisionConfig
from transformers.models.qwen2_5_vl.modeling_qwen2_5_vl import (
    Qwen2_5_VisionTransformerPretrainedModel,
    Qwen2_5_VLAttention,
    Qwen2_5_VLMLP,
    Qwen2_5_VLPreTrainedModel,
    Qwen2_5_VLTextModel,
    Qwen2_5_VLVisionBlock,
    eager_attention_forward,
)
from transformers.models.qwen2_audio.configuration_qwen2_audio import Qwen2AudioEncoderConfig
from transformers.models.qwen2_audio.modeling_qwen2_audio import Qwen2AudioEncoderLayer
from transformers.models.qwen2_vl.modeling_qwen2_vl import Qwen2VLRotaryEmbedding

from ...cache_utils import Cache
from ...configuration_utils import PreTrainedConfig, layer_type_validation
from ...generation import GenerationMixin
from ...modeling_outputs import BaseModelOutput, ModelOutput
from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params
from ...modeling_utils import ALL_ATTENTION_FUNCTIONS
from ...processing_utils import Unpack
from ...utils import (
    TransformersKwargs,
    auto_docstring,
    check_torch_load_is_safe,
    logging,
)
from ...utils.hub import cached_file


logger = logging.get_logger(__name__)


class Qwen2_5OmniVisionEncoderConfig(Qwen2_5_VLVisionConfig):
    r"""
    This is the configuration class to store the configuration of a [`Qwen2_5OmniThinkerVision`]. It is used to instantiate a
    Qwen2.5-VL vision encoder according to the specified arguments, defining the model architecture. Instantiating a
    configuration with the defaults will yield a similar configuration to that of the audio encoder of the Qwen2.5-VL
    architecture.

    e.g. [Qwen/Qwen2.5-Omni-7B](https://huggingface.co/Qwen/Qwen2.5-Omni-7B)

    Configuration objects inherit from [`PreTrainedConfig`] and can be used to control the model outputs. Read the
    documentation from [`PreTrainedConfig`] for more information.

    Args:
        depth (`int`, *optional*, defaults to 32):
            Number of layers (depth) in the model.
        hidden_size (`int`, *optional*, defaults to 3584):
            The size of the hidden layers.
        hidden_act (`str`, *optional*, defaults to `"quick_gelu"`):
            The non-linear activation function used in the model. Supported options include `"quick_gelu"` and others as applicable.
        mlp_ratio (`float`, *optional*, defaults to 4):
            The ratio used to determine the size of the MLP (Multi-Layer Perceptron) hidden layer.
        num_heads (`int`, *optional*, defaults to 16):
            Number of attention heads for each attention layer.
        in_channels (`int`, *optional*, defaults to 3):
            Number of input channels.
        patch_size (`int`, *optional*, defaults to 14):
            The size of the patches extracted from the input.
        spatial_merge_size (`int`, *optional*, defaults to 2):
            The size used for merging spatial dimensions.
        temporal_patch_size (`int`, *optional*, defaults to 2):
            The size used for patches along the temporal dimension.

    Example:

    ```python
    >>> from transformers import Qwen2_5OmniVisionEncoderConfig, Qwen2_5OmniVisionEncoder

    >>> # Initializing a Qwen2_5OmniVisionEncoderConfig
    >>> configuration = Qwen2_5OmniVisionEncoderConfig()

    >>> # Initializing a Qwen2_5OmniVisionEncoder (with random weights)
    >>> model = Qwen2_5OmniVisionEncoder(configuration)

    >>> # Accessing the model configuration
    >>> configuration = model.config
    ```"""

    model_type = "qwen2_5_omni_vision_encoder"

    def __init__(
        self,
        depth=32,
        hidden_size=3584,
        hidden_act="silu",
        intermediate_size=3420,
        num_heads=16,
        in_channels=3,
        patch_size=14,
        spatial_merge_size=2,
        temporal_patch_size=2,
        window_size=112,
        out_hidden_size=3584,
        fullatt_block_indexes=[7, 15, 23, 31],
        initializer_range=0.02,
        **kwargs,
    ):
        super().__init__(
            depth,
            hidden_size,
            hidden_act,
            intermediate_size,
            num_heads,
            in_channels,
            patch_size,
            spatial_merge_size,
            temporal_patch_size,
            window_size,
            out_hidden_size,
            fullatt_block_indexes,
            initializer_range=initializer_range,
            **kwargs,
        )
        del self.tokens_per_second


class Qwen2_5OmniAudioEncoderConfig(Qwen2AudioEncoderConfig):
    r"""
    This is the configuration class to store the configuration of a [`Qwen2_5OmniAudioEncoder`]. It is used to instantiate a
    Qwen2.5-Omni-Thinker audio encoder according to the specified arguments, defining the model architecture. Instantiating a
    configuration with the defaults will yield a similar configuration to that of the audio encoder of the Qwen2-Audio
    architecture.

    e.g. [Qwen/Qwen2.5-Omni-7B](https://huggingface.co/Qwen/Qwen2.5-Omni-7B)

    Configuration objects inherit from [`PreTrainedConfig`] and can be used to control the model outputs. Read the
    documentation from [`PreTrainedConfig`] for more information.

    Args:
        num_mel_bins (`int`, *optional*, defaults to 128):
            Number of mel features used per input features. Should correspond to the value used in the
            `Qwen2_5OmniProcessor` class.
        encoder_layers (`int`, *optional*, defaults to 32):
            Number of encoder layers.
        encoder_attention_heads (`int`, *optional*, defaults to 20):
            Number of attention heads for each attention layer in the Transformer encoder.
        encoder_ffn_dim (`int`, *optional*, defaults to 5120):
            Dimensionality of the "intermediate" (often named feed-forward) layer in encoder.
        d_model (`int`, *optional*, defaults to 1280):
            Dimensionality of the layers.
        dropout (`float`, *optional*, defaults to 0.0):
            The dropout probability for all fully connected layers in the embeddings, encoder, and pooler.
        attention_dropout (`float`, *optional*, defaults to 0.0):
            The dropout ratio for the attention probabilities.
        activation_function (`str`, *optional*, defaults to `"gelu"`):
            The non-linear activation function (function or string) in the encoder and pooler. If string, `"gelu"`,
            `"relu"`, `"silu"` and `"gelu_new"` are supported.
        activation_dropout (`float`, *optional*, defaults to 0.0):
            The dropout ratio for activations inside the fully connected layer.
        scale_embedding (`bool`, *optional*, defaults to `False`):
            Scale embeddings by diving by sqrt(d_model).
        initializer_range (`float`, *optional*, defaults to 0.02):
            The standard deviation of the truncated_normal_initializer for initializing all weight matrices.
        max_source_positions (`int`, *optional*, defaults to 1500):
            The maximum sequence length of log-mel filter-bank features that this model might ever be used with.
        n_window (`int`, *optional*, defaults to 100):
            The chunk for conv and flash attn in AudioEncoder.
        output_dim (`int`, *optional*, defaults to 3584):
            The output dimension of AudioEncoder.

    Example:

    ```python
    >>> from transformers import Qwen2_5OmniAudioEncoderConfig, Qwen2_5OmniAudioEncoder

    >>> # Initializing a Qwen2_5OmniAudioEncoderConfig
    >>> configuration = Qwen2_5OmniAudioEncoderConfig()

    >>> # Initializing a Qwen2_5OmniAudioEncoder (with random weights)
```

*Note: Showing first 200 lines of 4266 total lines. See original file for complete content.*

## High-Level Overview

This file `modular_qwen2_5_omni.py` is located at `src/transformers/models/qwen2_5_omni` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import math`
- `from collections.abc import Callable`
- `from dataclasses import dataclass`
- `from typing import Any, Optional, Union`
- `import numpy`
- `import torch`
- `import torch.nn.functional`
- `from torch import nn`
- `from torch.nn import Parameter`
- `from transformers.models.llama.modeling_llama import LlamaRotaryEmbedding, rotate_half`
- `from transformers.models.qwen2_5_vl.configuration_qwen2_5_vl import Qwen2_5_VLVisionConfig`
- `from transformers.models.qwen2_5_vl.modeling_qwen2_5_vl import (`
- `from transformers.models.qwen2_audio.configuration_qwen2_audio import Qwen2AudioEncoderConfig`
- `from transformers.models.qwen2_audio.modeling_qwen2_audio import Qwen2AudioEncoderLayer`
- `from transformers.models.qwen2_vl.modeling_qwen2_vl import Qwen2VLRotaryEmbedding`
- `from ...cache_utils import Cache`
- `from ...configuration_utils import PreTrainedConfig, layer_type_validation`
- `from ...generation import GenerationMixin`
- `from ...modeling_outputs import BaseModelOutput, ModelOutput`
- `from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params`

*...and 4 more imports*

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`Qwen2_5OmniVisionEncoderConfig`**: A class implementing specific functionality
- **`Qwen2_5OmniAudioEncoderConfig`**: A class implementing specific functionality
- **`Qwen2_5OmniTextConfig`**: A class implementing specific functionality
- **`Qwen2_5OmniThinkerConfig`**: A class implementing specific functionality
- **`Qwen2_5OmniTalkerConfig`**: A class implementing specific functionality
- **`Qwen2_5OmniDiTConfig`**: A class implementing specific functionality
- **`Qwen2_5OmniBigVGANConfig`**: A class implementing specific functionality
- **`Qwen2_5OmniToken2WavConfig`**: A class implementing specific functionality
- **`Qwen2_5OmniConfig`**: A class implementing specific functionality
- **`Qwen2_5OmniPreTrainedModel`**: A class implementing specific functionality
- **`Qwen2_5OmniPreTrainedModelForConditionalGeneration`**: A class implementing specific functionality
- **`Qwen2_5OmniThinkerCausalLMOutputWithPast`**: A class implementing specific functionality
- **`Qwen2_5OmniAudioAttention`**: A class implementing specific functionality
- **`Qwen2_5OmniAudioEncoderLayer`**: A class implementing specific functionality
- **`SinusoidsPositionEmbedding`**: A class implementing specific functionality
- **`Qwen2_5OmniAudioEncoder`**: A class implementing specific functionality
- **`Qwen2_5OmniVisionAttention`**: A class implementing specific functionality
- **`Qwen2_5OmniVisionBlock`**: A class implementing specific functionality
- **`Qwen2_5OmniVisionEncoder`**: A class implementing specific functionality
- **`Qwen2_5OmniRotaryEmbedding`**: A class implementing specific functionality
- **`Qwen2_5OmniAttention`**: A class implementing specific functionality
- **`Qwen2MLP`**: A class implementing specific functionality
- **`Qwen2_5OmniThinkerTextModel`**: A class implementing specific functionality
- **`Qwen2_5OmniThinkerForConditionalGeneration`**: A class implementing specific functionality
- **`Qwen2_5OmniTalkerCausalLMOutputWithPast`**: A class implementing specific functionality
- **`Qwen2_5OmniTalkerModel`**: A class implementing specific functionality
- **`Qwen2_5OmniTalkerForConditionalGeneration`**: A class implementing specific functionality
- **`Qwen2_5OmniDiTRotaryEmbedding`**: A class implementing specific functionality
- **`TimeDelayNetBlock`**: A class implementing specific functionality
- **`Res2NetBlock`**: A class implementing specific functionality
- **`SqueezeExcitationBlock`**: A class implementing specific functionality
- **`AttentiveStatisticsPooling`**: A class implementing specific functionality
- **`SqueezeExcitationRes2NetBlock`**: A class implementing specific functionality
- **`ECAPA_TimeDelayNet`**: A class implementing specific functionality
- **`DiTInputEmbedding`**: A class implementing specific functionality
- **`DiTCodecEmbedding`**: A class implementing specific functionality
- **`Qwen2_5_OmniAdaLayerNormZero`**: A class implementing specific functionality
- **`Qwen2_5_OmniAdaLayerNormZero_Final`**: A class implementing specific functionality
- **`DiTMLP`**: A class implementing specific functionality
- **`DiTAttention`**: A class implementing specific functionality
- **`SinusPositionEmbedding`**: A class implementing specific functionality
- **`DiTTimestepEmbedding`**: A class implementing specific functionality
- **`DiTDecoderLayer`**: A class implementing specific functionality
- **`SnakeBeta`**: A class implementing specific functionality
- **`UpSample1d`**: A class implementing specific functionality
- **`DownSample1d`**: A class implementing specific functionality
- **`TorchActivation1d`**: A class implementing specific functionality
- **`AMPBlock`**: A class implementing specific functionality
- **`Qwen2_5OmniToken2WavBigVGANModel`**: A class implementing specific functionality
- **`RungeKutta4ODESolver`**: A class implementing specific functionality
- **`Qwen2_5OmniToken2WavDiTModel`**: A class implementing specific functionality
- **`Qwen2_5OmniToken2WavModel`**: A class implementing specific functionality
- **`Qwen2_5OmniForConditionalGeneration`**: A class implementing specific functionality

### Functions Defined

This file defines the following functions:

- **`apply_rotary_pos_emb_vision()`**: Function providing specific functionality
- **`apply_rotary_pos_emb()`**: Function providing specific functionality
- **`kaiser_sinc_filter1d()`**: Function providing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from src.transformers.models.qwen2_5_omni.modular_qwen2_5_omni import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `src/transformers/models/qwen2_5_omni/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 4,266
- **File Size**: 186,758 bytes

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
4. Verify code coverage with: `pytest --cov=modular_qwen2_5_omni`

## Related Files

- See `src/transformers/models/qwen2_5_omni/index.md` for an index of related files in this folder
- See `src/transformers/models/qwen2_5_omni/doc.md` for folder-level documentation
- See `src/transformers/models/qwen2_5_omni/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`modular_qwen2_5_omni.py_kw.md`](./modular_qwen2_5_omni.py_kw.md)
- **Original source**: `../../src/transformers/models/qwen2_5_omni/modular_qwen2_5_omni.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
