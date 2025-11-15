# Documentation for `src/transformers/models/blt/configuration_blt.py`

## File Metadata

- **Full Path**: `src/transformers/models/blt/configuration_blt.py`
- **File Size**: 21,538 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
# coding=utf-8
# Copyright 2025 The HuggingFace Inc. team. All rights reserved.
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
"""Blt model configuration"""

from typing import Optional

from ...configuration_utils import PreTrainedConfig
from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params
from ...utils import logging


logger = logging.get_logger(__name__)


class BltLocalEncoderConfig(PreTrainedConfig):
    """
    Configuration class for the Blt Local Encoder component.
    """

    model_type = "blt_local_encoder"

    def __init__(
        self,
        vocab_size: Optional[int] = 260,
        cross_attn_all_layers: Optional[bool] = False,
        cross_attn_k: Optional[int] = 2,
        hidden_size_global: Optional[int] = 2048,
        hidden_size: Optional[int] = 1024,
        num_attention_heads: Optional[int] = 16,
        num_key_value_heads: Optional[int] = None,
        num_hidden_layers: Optional[int] = 1,
        rms_norm_eps: Optional[float] = 1e-5,
        dropout: Optional[float] = 0.0,
        max_position_embeddings: Optional[int] = 24576,
        rope_parameters: Optional[RopeParameters | dict[str, RopeParameters]] = None,
        hidden_act: Optional[str] = "silu",
        intermediate_size: Optional[int] = 2816,
        initializer_range: Optional[float] = 0.02,
        **kwargs,
    ):
        self.vocab_size = vocab_size
        self.cross_attn_all_layers = cross_attn_all_layers
        self.cross_attn_k = cross_attn_k
        self.hidden_size_global = hidden_size_global
        self.hidden_size = hidden_size
        self.num_attention_heads = num_attention_heads
        self.num_key_value_heads = num_key_value_heads or num_attention_heads
        self.head_dim = hidden_size // num_attention_heads
        self.intermediate_size = intermediate_size or int(8 * hidden_size / 3)
        self.num_hidden_layers = num_hidden_layers
        self.rms_norm_eps = rms_norm_eps
        self.dropout = dropout
        self.max_position_embeddings = max_position_embeddings
        self.hidden_act = hidden_act
        self.initializer_range = initializer_range
        # Try to set `rope_scaling` if available, otherwise use `rope_parameters`
        rope_scaling = kwargs.pop("rope_scaling", None)
        self.rope_parameters = rope_scaling or rope_parameters

        # Validate the correctness of rotary position embeddings parameters
        rope_theta = kwargs.get("rope_theta", 500000.0)
        standardize_rope_params(self, rope_theta=rope_theta)
        rope_config_validation(self)

        # Remove tie_word_embeddings from kwargs to avoid duplicate parameter error
        kwargs.pop("tie_word_embeddings", None)
        super().__init__(**kwargs, tie_word_embeddings=False)


class BltLocalDecoderConfig(PreTrainedConfig):
    """
    Configuration class for the Blt Local Decoder component.
    """

    model_type = "blt_local_decoder"

    def __init__(
        self,
        vocab_size: Optional[int] = 260,
        cross_attn_all_layers: Optional[bool] = True,
        cross_attn_k: Optional[int] = 2,
        hidden_size_global: Optional[int] = 2048,
        hidden_size: Optional[int] = 1024,
        num_attention_heads: Optional[int] = 16,
        num_key_value_heads: Optional[int] = None,
        num_hidden_layers: Optional[int] = 9,
        rms_norm_eps: Optional[float] = 1e-5,
        dropout: Optional[float] = 0.0,
        max_position_embeddings: Optional[int] = 24576,
        rope_parameters: Optional[RopeParameters | dict[str, RopeParameters]] = None,
        hidden_act: Optional[str] = "silu",
        intermediate_size: Optional[int] = 2816,
        initializer_range: Optional[float] = 0.02,
        **kwargs,
    ):
        self.vocab_size = vocab_size
        self.cross_attn_all_layers = cross_attn_all_layers
        self.cross_attn_k = cross_attn_k
        self.hidden_size_global = hidden_size_global
        self.hidden_size = hidden_size
        self.num_attention_heads = num_attention_heads
        self.num_key_value_heads = num_key_value_heads or num_attention_heads
        self.head_dim = hidden_size // num_attention_heads
        self.intermediate_size = intermediate_size or int(8 * hidden_size / 3)
        self.num_hidden_layers = num_hidden_layers
        self.rms_norm_eps = rms_norm_eps
        self.dropout = dropout
        self.max_position_embeddings = max_position_embeddings
        self.hidden_act = hidden_act
        self.initializer_range = initializer_range
        # Try to set `rope_scaling` if available, otherwise use `rope_parameters`
        rope_scaling = kwargs.pop("rope_scaling", None)
        self.rope_parameters = rope_scaling or rope_parameters

        # Validate the correctness of rotary position embeddings parameters
        rope_theta = kwargs.get("rope_theta", 500000.0)
        standardize_rope_params(self, rope_theta=rope_theta)
        rope_config_validation(self)

        # Remove tie_word_embeddings from kwargs to avoid duplicate parameter error
        kwargs.pop("tie_word_embeddings", None)
        super().__init__(**kwargs, tie_word_embeddings=False)


class BltGlobalTransformerConfig(PreTrainedConfig):
    """
    Configuration class for the Blt Global Transformer component.
    """

    model_type = "blt_global_transformer"

    def __init__(
        self,
        hidden_size: Optional[int] = 2048,
        num_attention_heads: Optional[int] = 16,
        num_key_value_heads: Optional[int] = None,
        num_hidden_layers: Optional[int] = 25,
        rms_norm_eps: Optional[float] = 1e-5,
        dropout: Optional[float] = 0.0,
        max_position_embeddings: Optional[int] = 4096,
        rope_parameters: Optional[RopeParameters | dict[str, RopeParameters]] = None,
        hidden_act: Optional[str] = "silu",
        intermediate_size: Optional[int] = 5632,
        initializer_range: Optional[float] = 0.02,
        **kwargs,
    ):
        self.hidden_size = hidden_size
        self.num_attention_heads = num_attention_heads
        self.num_key_value_heads = num_key_value_heads or num_attention_heads
        self.head_dim = hidden_size // num_attention_heads
        self.intermediate_size = intermediate_size or int(8 * hidden_size / 3)
        self.num_hidden_layers = num_hidden_layers
        self.rms_norm_eps = rms_norm_eps
        self.dropout = dropout
        self.max_position_embeddings = max_position_embeddings
        self.hidden_act = hidden_act
        self.initializer_range = initializer_range
        # Try to set `rope_scaling` if available, otherwise use `rope_parameters`
        rope_scaling = kwargs.pop("rope_scaling", None)
        self.rope_parameters = rope_scaling or rope_parameters

        # Validate the correctness of rotary position embeddings parameters
        rope_theta = kwargs.get("rope_theta", 500000.0)
        standardize_rope_params(self, rope_theta=rope_theta)

        # Remove tie_word_embeddings from kwargs to avoid duplicate parameter error
        kwargs.pop("tie_word_embeddings", None)
        super().__init__(**kwargs, tie_word_embeddings=False)


class BltPatcherConfig(PreTrainedConfig):
    r"""
    Configuration class for the Blt Patcher/Entropy model component.

    Args:
        vocab_size (`int`, *optional*, defaults to 260):
            Vocabulary size of the Blt patcher model. Defines the number of different tokens that can be represented by the
            `inputs_ids` passed when calling the patcher model.
        hidden_size (`int`, *optional*, defaults to 768):
            Dimension of the hidden representations.
        num_hidden_layers (`int`, *optional*, defaults to 14):
            Number of hidden layers in the Transformer decoder.
        num_attention_heads (`int`, *optional*, defaults to 12):
            Number of attention heads for each attention layer in the Transformer decoder.
        num_key_value_heads (`int`, *optional*):
            This is the number of key_value heads that should be used to implement Grouped Query Attention. If
            `num_key_value_heads=num_attention_heads`, the model will use Multi Head Attention (MHA), if
            `num_key_value_heads=1` the model will use Multi Query Attention (MQA) otherwise GQA is used. When
```

*Note: Showing first 200 lines of 449 total lines. See original file for complete content.*

## High-Level Overview

This file `configuration_blt.py` is located at `src/transformers/models/blt` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `from typing import Optional`
- `from ...configuration_utils import PreTrainedConfig`
- `from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params`
- `from ...utils import logging`

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`BltLocalEncoderConfig`**: A class implementing specific functionality
- **`BltLocalDecoderConfig`**: A class implementing specific functionality
- **`BltGlobalTransformerConfig`**: A class implementing specific functionality
- **`BltPatcherConfig`**: A class implementing specific functionality
- **`BltConfig`**: A class implementing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from src.transformers.models.blt.configuration_blt import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `src/transformers/models/blt/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 449
- **File Size**: 21,538 bytes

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
4. Verify code coverage with: `pytest --cov=configuration_blt`

## Related Files

- See `src/transformers/models/blt/index.md` for an index of related files in this folder
- See `src/transformers/models/blt/doc.md` for folder-level documentation
- See `src/transformers/models/blt/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`configuration_blt.py_kw.md`](./configuration_blt.py_kw.md)
- **Original source**: `../../src/transformers/models/blt/configuration_blt.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
