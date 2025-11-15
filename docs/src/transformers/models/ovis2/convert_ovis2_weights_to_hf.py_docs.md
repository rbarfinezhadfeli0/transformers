# Documentation for `src/transformers/models/ovis2/convert_ovis2_weights_to_hf.py`

## File Metadata

- **Full Path**: `src/transformers/models/ovis2/convert_ovis2_weights_to_hf.py`
- **File Size**: 13,730 bytes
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

import argparse
import os
import re

import requests
import torch
from PIL import Image

from transformers import (
    AutoModelForCausalLM,
    AutoModelForImageTextToText,
    AutoProcessor,
    AutoTokenizer,
)
from transformers.models.auto.configuration_auto import CONFIG_MAPPING_NAMES
from transformers.models.ovis2.configuration_ovis2 import Ovis2Config, Ovis2VisionConfig
from transformers.models.ovis2.image_processing_ovis2 import Ovis2ImageProcessor
from transformers.models.ovis2.modeling_ovis2 import Ovis2ForConditionalGeneration
from transformers.models.ovis2.processing_ovis2 import Ovis2Processor
from transformers.models.qwen2.configuration_qwen2 import Qwen2Config


# Constants
CONTEXT_LENGTH = 32768  # multimodal_max_length


# fmt: off

# Mapping from original model key patterns to HF key patterns
ORIGINAL_TO_HF_MAPPING = {
    r"trunk.blocks\.(\d+)\.norm_1":                 r"encoder.layers.\1.rms_norm1",
    r"trunk.blocks\.(\d+)\.norm_2":                 r"encoder.layers.\1.rms_norm2",
    r"trunk.blocks\.(\d+)\.attn.proj":              r"encoder.layers.\1.attention.out_proj",
    r"visual_tokenizer":                            r"model.vision_tower",
    r"backbone":                                    r"transformer",
    r"preprocessor":                                r"embeddings",
    r"patchifier.proj":                             r"patch_embedding",
    r"patchifier.norm":                             r"rms_norm",
    r"trunk.post_trunk_norm":                       r"rms_norm",
    r"trunk.blocks":                                r"encoder.layers",
    r"mlp.fc1":                                     r"ffn.gate_proj",
    r"mlp.fc2":                                     r"ffn.down_proj",
    r"mlp.fc3":                                     r"ffn.up_proj",
    r"head.0":                                      r"head_linear",
    r"head.1":                                      r"head_norm",
    r"vte.weight":                                  r"model.visual_embeddings_table.weight",
    r"llm.model":                                   r"model.language_model",
    r"llm.lm_head":                                 r"lm_head",
}
# fmt: on

# Special tokens for the tokenizer
SPECIAL_TOKENS = [
    "<IMG_ATOM>",
    "<IMG_START>",
    "<IMG_GRID>",
    "<IMG_COL>",
    "<IMG_ROW>",
    "<IMG_END>",
]

# Configuration keys to ignore when converting
UNNECESSARY_CONFIG_KEYS = [
    "_name_or_path",
    "_attn_implementation_autoset",
    "auto_map",
    "use_bfloat16",
    "use_flash_attn",
    "qk_normalization",
    "bias",
    "norm_type",
]

# Chat template for the tokenizer
CHAT_TEMPLATE = (
    "<|im_start|>system\nYou are a helpful assistant.<|im_end|>\n"
    "{% for message in messages %}"
    "{{'<|im_start|>' + message['role'] + '\n'}}"
    "{% if message['content'] is string %}"
    "{{ message['content'] }}"
    "{% else %}"
    "{% for content in message['content'] %}"
    "{% if content['type'] == 'image' %}"
    "{{ '<image>\n' }}"
    "{% elif content['type'] == 'text' %}"
    "{{ content['text'] }}"
    "{% endif %}"
    "{% endfor %}"
    "{% endif %}"
    "{{'<|im_end|>\n'}}"
    "{% endfor %}"
    "{% if add_generation_prompt %}"
    "{{'<|im_start|>assistant\n' }}"
    "{% endif %}"
)


def create_tokenizer(model_name_or_path, save_dir):
    """
    Create and configure a tokenizer for the Ovis2 model.

    Args:
        model_name_or_path: Path to the source model or tokenizer
        save_dir: Directory to save the tokenizer to

    Returns:
        The configured tokenizer
    """
    tokenizer = AutoTokenizer.from_pretrained(model_name_or_path, return_token_type_ids=False)
    tokenizer.model_max_length = CONTEXT_LENGTH
    tokenizer.add_special_tokens({"additional_special_tokens": SPECIAL_TOKENS})
    tokenizer.chat_template = CHAT_TEMPLATE
    setattr(tokenizer, "image_token", "<IMG_ATOM>")  # 151665
    setattr(tokenizer, "image_token_id", tokenizer.convert_tokens_to_ids(tokenizer.image_token))

    return tokenizer


def create_image_processor(save_dir):
    """
    Create and save an image processor for the Ovis2 model.

    Args:
        save_dir: Directory to save the image processor to

    Returns:
        The configured image processor
    """
    image_processor = Ovis2ImageProcessor(
        crop_to_patches=True,
        size={"height": 448, "width": 448},
    )
    return image_processor


def extract_vision_config_from_original(orig_config):
    """
    Extract and format vision configuration from the original model config.

    Args:
        orig_config: Original model configuration

    Returns:
        dict: Cleaned vision configuration dictionary
    """
    visual_tokenizer_config = orig_config.visual_tokenizer_config.to_dict()
    # backbone_config = visual_tokenizer_config.pop("backbone_config")

    # Copy required fields from backbone config
    visual_tokenizer_config["hidden_size"] = orig_config.visual_tokenizer_config.backbone_config.hidden_size
    visual_tokenizer_config["intermediate_size"] = (
        orig_config.visual_tokenizer_config.backbone_config.intermediate_size
    )
    visual_tokenizer_config["num_attention_heads"] = (
        orig_config.visual_tokenizer_config.backbone_config.num_attention_heads
    )
    visual_tokenizer_config["num_hidden_layers"] = (
        orig_config.visual_tokenizer_config.backbone_config.num_hidden_layers
    )
    visual_tokenizer_config["rms_norm_eps"] = orig_config.visual_tokenizer_config.backbone_config.rms_norm_eps
    visual_tokenizer_config["image_size"] = orig_config.visual_tokenizer_config.backbone_config.image_size
    visual_tokenizer_config["num_channels"] = orig_config.visual_tokenizer_config.backbone_config.num_channels
    visual_tokenizer_config["patch_size"] = orig_config.visual_tokenizer_config.backbone_config.patch_size
    visual_tokenizer_config["qkv_bias"] = orig_config.visual_tokenizer_config.backbone_config.qkv_bias

    # Remove unnecessary keys
    return {k: v for k, v in visual_tokenizer_config.items() if k not in UNNECESSARY_CONFIG_KEYS}


def get_ovis2_config(model_name_or_path):
    """
    Create an Ovis2 configuration from the original model.

    Args:
        model_name_or_path: Path to the original model

    Returns:
        Ovis2Config: Configuration for the HF implementation
    """
    orig_config = AutoModelForCausalLM.from_pretrained(
        model_name_or_path,
        trust_remote_code=True,
    ).config

    # Extract and clean LLM config
```

*Note: Showing first 200 lines of 405 total lines. See original file for complete content.*

## High-Level Overview

This file `convert_ovis2_weights_to_hf.py` is located at `src/transformers/models/ovis2` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import argparse`
- `import os`
- `import re`
- `import requests`
- `import torch`
- `from PIL import Image`
- `from transformers import (`
- `from transformers.models.auto.configuration_auto import CONFIG_MAPPING_NAMES`
- `from transformers.models.ovis2.configuration_ovis2 import Ovis2Config, Ovis2VisionConfig`
- `from transformers.models.ovis2.image_processing_ovis2 import Ovis2ImageProcessor`
- `from transformers.models.ovis2.modeling_ovis2 import Ovis2ForConditionalGeneration`
- `from transformers.models.ovis2.processing_ovis2 import Ovis2Processor`
- `from transformers.models.qwen2.configuration_qwen2 import Qwen2Config`

These imports indicate dependencies on other modules and libraries.

### Functions Defined

This file defines the following functions:

- **`create_tokenizer()`**: Function providing specific functionality
- **`create_image_processor()`**: Function providing specific functionality
- **`extract_vision_config_from_original()`**: Function providing specific functionality
- **`get_ovis2_config()`**: Function providing specific functionality
- **`load_orig_state_dict()`**: Function providing specific functionality
- **`convert_orig2hf()`**: Function providing specific functionality
- **`convert_model()`**: Function providing specific functionality
- **`main()`**: Function providing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from src.transformers.models.ovis2.convert_ovis2_weights_to_hf import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `src/transformers/models/ovis2/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 405
- **File Size**: 13,730 bytes

For Python files, performance characteristics depend on:
- Algorithm complexity in functions
- Data structure choices
- External library dependencies
- I/O operations

Review specific functions for detailed complexity analysis.

## Security & Safety Considerations

**Potential security considerations found:**

- Use of eval() - potential code injection risk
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
4. Verify code coverage with: `pytest --cov=convert_ovis2_weights_to_hf`

## Related Files

- See `src/transformers/models/ovis2/index.md` for an index of related files in this folder
- See `src/transformers/models/ovis2/doc.md` for folder-level documentation
- See `src/transformers/models/ovis2/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`convert_ovis2_weights_to_hf.py_kw.md`](./convert_ovis2_weights_to_hf.py_kw.md)
- **Original source**: `../../src/transformers/models/ovis2/convert_ovis2_weights_to_hf.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
