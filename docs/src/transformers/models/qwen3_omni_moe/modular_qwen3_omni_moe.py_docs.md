# Documentation for `src/transformers/models/qwen3_omni_moe/modular_qwen3_omni_moe.py`

## File Metadata

- **Full Path**: `src/transformers/models/qwen3_omni_moe/modular_qwen3_omni_moe.py`
- **File Size**: 122,126 bytes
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
"""PyTorch Qwen3Omni model (Audio, Image, Video)."""

import math
import re
from dataclasses import dataclass
from typing import Optional, Union

import numpy as np
import torch
from torch import nn
from torch.nn import functional as F

from ... import initialization as init
from ...activations import ACT2FN
from ...audio_utils import AudioInput
from ...cache_utils import Cache, DynamicCache
from ...configuration_utils import PreTrainedConfig
from ...feature_extraction_utils import BatchFeature
from ...generation import GenerationMixin
from ...image_utils import ImageInput
from ...masking_utils import create_causal_mask
from ...modeling_layers import GradientCheckpointingLayer
from ...modeling_outputs import (
    BaseModelOutput,
    BaseModelOutputWithPast,
    CausalLMOutputWithPast,
    MoeCausalLMOutputWithPast,
    MoeModelOutputWithPast,
)
from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params
from ...modeling_utils import PreTrainedModel
from ...processing_utils import ProcessorMixin, Unpack
from ...tokenization_utils_base import TextInput
from ...utils import auto_docstring, can_return_tuple, logging
from ...utils.generic import OutputRecorder, TransformersKwargs, check_model_inputs
from ...video_utils import VideoInput, make_batched_videos
from ..mimi.modeling_mimi import MimiLayerScale
from ..qwen2_5_omni.configuration_qwen2_5_omni import (
    Qwen2_5OmniAudioEncoderConfig,
    Qwen2_5OmniThinkerConfig,
)
from ..qwen2_5_omni.modeling_qwen2_5_omni import (
    Qwen2_5OmniAudioAttention,
    Qwen2_5OmniAudioEncoder,
    Qwen2_5OmniPreTrainedModel,
    Qwen2_5OmniPreTrainedModelForConditionalGeneration,
    Qwen2_5OmniThinkerForConditionalGeneration,
    SnakeBeta,
)
from ..qwen2_5_omni.processing_qwen2_5_omni import Qwen2_5OmniProcessor, Qwen2_5OmniProcessorKwargs
from ..qwen2_moe.modeling_qwen2_moe import Qwen2MoeSparseMoeBlock
from ..qwen3.configuration_qwen3 import Qwen3Config
from ..qwen3.modeling_qwen3 import (
    Qwen3Attention,
    Qwen3DecoderLayer,
    Qwen3ForCausalLM,
    Qwen3MLP,
    Qwen3Model,
    Qwen3RMSNorm,
    Qwen3RotaryEmbedding,
)
from ..qwen3_moe.configuration_qwen3_moe import Qwen3MoeConfig
from ..qwen3_moe.modeling_qwen3_moe import (
    Qwen3MoeAttention,
    Qwen3MoeDecoderLayer,
    Qwen3MoeExperts,
    Qwen3MoeForCausalLM,
    Qwen3MoeMLP,
    Qwen3MoePreTrainedModel,
    Qwen3MoeSparseMoeBlock,
    load_balancing_loss_func,
)
from ..qwen3_vl_moe.configuration_qwen3_vl_moe import Qwen3VLMoeVisionConfig
from ..qwen3_vl_moe.modeling_qwen3_vl_moe import (
    Qwen3VLMoeTextModel,
    Qwen3VLMoeTextRotaryEmbedding,
    Qwen3VLMoeVisionAttention,
    Qwen3VLMoeVisionModel,
)


logger = logging.get_logger(__name__)


def _get_feat_extract_output_lengths(input_lengths):
    """
    Computes the output length of the convolutional layers and the output length of the audio encoder
    """

    input_lengths_leave = input_lengths % 100
    feat_lengths = (input_lengths_leave - 1) // 2 + 1
    output_lengths = ((feat_lengths - 1) // 2 + 1 - 1) // 2 + 1 + (input_lengths // 100) * 13
    return output_lengths


class Qwen3OmniMoeAudioEncoderConfig(Qwen2_5OmniAudioEncoderConfig):
    def __init__(
        self,
        num_mel_bins: Optional[int] = 128,
        encoder_layers: Optional[int] = 32,
        encoder_attention_heads: Optional[int] = 20,
        encoder_ffn_dim: Optional[int] = 5120,
        d_model: Optional[int] = 1280,
        dropout: Optional[int] = 0,
        attention_dropout: Optional[int] = 0,
        activation_function: Optional[int] = "gelu",
        activation_dropout: Optional[int] = 0,
        scale_embedding: Optional[int] = False,
        initializer_range: Optional[int] = 0.02,
        max_source_positions: Optional[int] = 1500,
        n_window: Optional[int] = 100,
        output_dim: Optional[int] = 3584,
        n_window_infer: Optional[int] = 400,
        conv_chunksize: Optional[int] = 500,
        downsample_hidden_size: Optional[int] = 480,
        **kwargs,
    ):
        super().__init__(
            num_mel_bins,
            encoder_layers,
            encoder_attention_heads,
            encoder_ffn_dim,
            d_model,
            dropout,
            attention_dropout,
            activation_function,
            activation_dropout,
            scale_embedding,
            initializer_range,
            max_source_positions,
            n_window,
            output_dim,
            **kwargs,
        )
        self.n_window_infer = n_window_infer
        self.conv_chunksize = conv_chunksize
        self.downsample_hidden_size = downsample_hidden_size


class Qwen3OmniMoeVisionEncoderConfig(Qwen3VLMoeVisionConfig):
    pass


class Qwen3OmniMoeTextConfig(Qwen3MoeConfig):
    def __init__(
        self,
        vocab_size: Optional[int] = 3584,
        hidden_size: Optional[int] = 2048,
        intermediate_size: Optional[int] = 18944,
        num_hidden_layers: Optional[int] = 28,
        num_attention_heads: Optional[int] = 28,
        num_key_value_heads: Optional[int] = 4,
        hidden_act: Optional[str] = "silu",
        max_position_embeddings: Optional[int] = 32768,
        initializer_range: Optional[float] = 0.02,
        rms_norm_eps: Optional[float] = 1e-6,
        use_cache: Optional[bool] = True,
        tie_word_embeddings: Optional[bool] = False,
        rope_parameters: Optional[RopeParameters | dict[str, RopeParameters]] = None,
        attention_bias: Optional[bool] = False,
        sliding_window: Optional[int] = None,
        attention_dropout: Optional[int] = 0,
        decoder_sparse_step: Optional[int] = 1,
        moe_intermediate_size: Optional[int] = 768,
        num_experts_per_tok: Optional[int] = 8,
        num_experts: Optional[int] = 128,
        norm_topk_prob: Optional[bool] = True,
        output_router_logits: Optional[bool] = False,
        router_aux_loss_coef: Optional[float] = 0.001,
        mlp_only_layers: Optional[list[int]] = None,
        **kwargs,
    ):
        super().__init__(
            vocab_size,
            hidden_size,
            intermediate_size,
            num_hidden_layers,
            num_attention_heads,
            num_key_value_heads,
            hidden_act,
            max_position_embeddings,
            initializer_range,
            rms_norm_eps,
            use_cache,
            tie_word_embeddings,
```

*Note: Showing first 200 lines of 2820 total lines. See original file for complete content.*

## High-Level Overview

This file `modular_qwen3_omni_moe.py` is located at `src/transformers/models/qwen3_omni_moe` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import math`
- `import re`
- `from dataclasses import dataclass`
- `from typing import Optional, Union`
- `import numpy`
- `import torch`
- `from torch import nn`
- `from torch.nn import functional as F`
- `from ... import initialization as init`
- `from ...activations import ACT2FN`
- `from ...audio_utils import AudioInput`
- `from ...cache_utils import Cache, DynamicCache`
- `from ...configuration_utils import PreTrainedConfig`
- `from ...feature_extraction_utils import BatchFeature`
- `from ...generation import GenerationMixin`
- `from ...image_utils import ImageInput`
- `from ...masking_utils import create_causal_mask`
- `from ...modeling_layers import GradientCheckpointingLayer`
- `from ...modeling_outputs import (`
- `from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params`

*...and 17 more imports*

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`Qwen3OmniMoeAudioEncoderConfig`**: A class implementing specific functionality
- **`Qwen3OmniMoeVisionEncoderConfig`**: A class implementing specific functionality
- **`Qwen3OmniMoeTextConfig`**: A class implementing specific functionality
- **`Qwen3OmniMoeThinkerConfig`**: A class implementing specific functionality
- **`Qwen3OmniMoeTalkerCodePredictorConfig`**: A class implementing specific functionality
- **`Qwen3OmniMoeTalkerTextConfig`**: A class implementing specific functionality
- **`Qwen3OmniMoeTalkerConfig`**: A class implementing specific functionality
- **`Qwen3OmniMoeCode2WavConfig`**: A class implementing specific functionality
- **`Qwen3OmniMoeConfig`**: A class implementing specific functionality
- **`Qwen3OmniMoePreTrainedModel`**: A class implementing specific functionality
- **`Qwen3OmniMoePreTrainedModelForConditionalGeneration`**: A class implementing specific functionality
- **`Qwen3OmniMoeAudioAttention`**: A class implementing specific functionality
- **`Qwen3OmniMoeAudioEncoder`**: A class implementing specific functionality
- **`Qwen3OmniMoeVisionAttention`**: A class implementing specific functionality
- **`Qwen3OmniMoeVisionPatchMerger`**: A class implementing specific functionality
- **`Qwen3OmniMoeVisionEncoder`**: A class implementing specific functionality
- **`Qwen3OmniMoeThinkerTextRotaryEmbedding`**: A class implementing specific functionality
- **`Qwen3OmniMoeThinkerTextExperts`**: A class implementing specific functionality
- **`Qwen3OmniMoeThinkerTextSparseMoeBlock`**: A class implementing specific functionality
- **`Qwen3OmniMoeThinkerTextAttention`**: A class implementing specific functionality
- **`Qwen3OmniMoeThinkerTextDecoderLayer`**: A class implementing specific functionality
- **`Qwen3OmniMoeThinkerTextPreTrainedModel`**: A class implementing specific functionality
- **`Qwen3OmniMoeThinkerTextModel`**: A class implementing specific functionality
- **`Qwen3OmniMoeThinkerCausalLMOutputWithPast`**: A class implementing specific functionality
- **`Qwen3OmniMoeThinkerForConditionalGeneration`**: A class implementing specific functionality
- **`Qwen3OmniMoeTalkerResizeMLP`**: A class implementing specific functionality
- **`Qwen3OmniMoeTalkerCodePredictorOutputWithPast`**: A class implementing specific functionality
- **`Qwen3OmniMoeTalkerCodePredictorAttention`**: A class implementing specific functionality
- **`Qwen3OmniMoeTalkerCodePredictorDecoderLayer`**: A class implementing specific functionality
- **`Qwen3OmniMoeRotaryEmbedding`**: A class implementing specific functionality
- **`Qwen3OmniMoeTalkerCodePredictorModel`**: A class implementing specific functionality
- **`Qwen3OmniMoeTalkerCodePredictorModelForConditionalGeneration`**: A class implementing specific functionality
- **`Qwen3OmniMoeTalkerOutputWithPast`**: A class implementing specific functionality
- **`Qwen3OmniMoeTalkerRotaryEmbedding`**: A class implementing specific functionality
- **`Qwen3OmniMoeTalkerTextMLP`**: A class implementing specific functionality
- **`Qwen3OmniMoeTalkerTextSparseMoeBlock`**: A class implementing specific functionality
- **`Qwen3OmniMoeTalkerDecoderLayer`**: A class implementing specific functionality
- **`Qwen3OmniMoeTalkerModel`**: A class implementing specific functionality
- **`Qwen3OmniMoeTalkerForConditionalGeneration`**: A class implementing specific functionality
- **`Qwen3OmniMoeCausalConvNet`**: A class implementing specific functionality
- **`Qwen3OmniMoeCausalTransConvNet`**: A class implementing specific functionality
- **`Qwen3OmniMoeConvNeXtBlock`**: A class implementing specific functionality
- **`Qwen3OmniMoeCode2WavAttention`**: A class implementing specific functionality
- **`Qwen3OmniMoeCode2WavMlp`**: A class implementing specific functionality
- **`Qwen3OmniMoeCode2WavRMSNorm`**: A class implementing specific functionality
- **`Qwen3OmniMoeCode2WavLayerScale`**: A class implementing specific functionality
- **`Qwen3OmniMoeCode2WavTransformerLayer`**: A class implementing specific functionality
- **`Qwen3OmniMoeCode2WavTransformerModel`**: A class implementing specific functionality
- **`SnakeBeta`**: A class implementing specific functionality
- **`Qwen3OmniMoeCode2WavDecoderResidualUnit`**: A class implementing specific functionality
- **`Qwen3OmniMoeCode2WavDecoderBlock`**: A class implementing specific functionality
- **`Qwen3OmniMoeCode2Wav`**: A class implementing specific functionality
- **`Qwen3OmniMoeForConditionalGeneration`**: A class implementing specific functionality
- **`Qwen3OmniMoeProcessorKwargs`**: A class implementing specific functionality
- **`Qwen3OmniMoeProcessor`**: A class implementing specific functionality

### Functions Defined

This file defines the following functions:

- **`_get_feat_extract_output_lengths()`**: Function providing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from src.transformers.models.qwen3_omni_moe.modular_qwen3_omni_moe import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `src/transformers/models/qwen3_omni_moe/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 2,820
- **File Size**: 122,126 bytes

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
4. Verify code coverage with: `pytest --cov=modular_qwen3_omni_moe`

## Related Files

- See `src/transformers/models/qwen3_omni_moe/index.md` for an index of related files in this folder
- See `src/transformers/models/qwen3_omni_moe/doc.md` for folder-level documentation
- See `src/transformers/models/qwen3_omni_moe/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`modular_qwen3_omni_moe.py_kw.md`](./modular_qwen3_omni_moe.py_kw.md)
- **Original source**: `../../src/transformers/models/qwen3_omni_moe/modular_qwen3_omni_moe.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
