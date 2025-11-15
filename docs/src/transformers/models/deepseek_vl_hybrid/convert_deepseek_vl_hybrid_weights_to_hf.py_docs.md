# Documentation for `src/transformers/models/deepseek_vl_hybrid/convert_deepseek_vl_hybrid_weights_to_hf.py`

## File Metadata

- **Full Path**: `src/transformers/models/deepseek_vl_hybrid/convert_deepseek_vl_hybrid_weights_to_hf.py`
- **File Size**: 16,957 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
# coding=utf-8
# Copyright 2025 Deepseek AI and The HuggingFace Team. All rights reserved.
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
import gc
import json
import os
from typing import Optional

import regex as re
import torch
from accelerate import init_empty_weights
from huggingface_hub import snapshot_download
from huggingface_hub.errors import HFValidationError
from safetensors.torch import load_file

from transformers import (
    AutoTokenizer,
    DeepseekVLHybridConfig,
    DeepseekVLHybridForConditionalGeneration,
    DeepseekVLHybridImageProcessor,
    DeepseekVLHybridProcessor,
)
from transformers.image_utils import (
    IMAGENET_STANDARD_MEAN,
    IMAGENET_STANDARD_STD,
    OPENAI_CLIP_MEAN,
    OPENAI_CLIP_STD,
    PILImageResampling,
)


# fmt: off
ORIGINAL_TO_CONVERTED_KEY_MAPPING = {
    # # Sam (High Resolution)
    r"vision_model.vision_tower_high.vision_tower.pos_embed":                                 r"model.high_res_vision_model.vision_encoder.pos_embed",
    r"vision_model.vision_tower_high.vision_tower.patch_embed.proj.(weight|bias)":            r"model.high_res_vision_model.vision_encoder.patch_embed.projection.\1",
    r"vision_model.vision_tower_high.vision_tower.blocks.(\d+).norm(\d+).(weight|bias)":      r"model.high_res_vision_model.vision_encoder.layers.\1.layer_norm\2.\3",
    r"vision_model.vision_tower_high.vision_tower.blocks.(\d+).attn.rel_pos_(h|w)":           r"model.high_res_vision_model.vision_encoder.layers.\1.attn.rel_pos_\2",
    r"vision_model.vision_tower_high.vision_tower.blocks.(\d+).attn.qkv.(weight|bias)":       r"model.high_res_vision_model.vision_encoder.layers.\1.attn.qkv.\2",
    r"vision_model.vision_tower_high.vision_tower.blocks.(\d+).attn.proj.(weight|bias)":      r"model.high_res_vision_model.vision_encoder.layers.\1.attn.proj.\2",
    r"vision_model.vision_tower_high.vision_tower.blocks.(\d+).mlp.lin(\d+).(weight|bias)":   r"model.high_res_vision_model.vision_encoder.layers.\1.mlp.lin\2.\3",
    r"vision_model.vision_tower_high.vision_tower.neck.0.weight":                             r"model.high_res_vision_model.vision_encoder.neck.conv1.weight",
    r"vision_model.vision_tower_high.vision_tower.neck.1.(weight|bias)":                      r"model.high_res_vision_model.vision_encoder.neck.layer_norm1.\1",
    r"vision_model.vision_tower_high.vision_tower.neck.2.weight":                             r"model.high_res_vision_model.vision_encoder.neck.conv2.weight",
    r"vision_model.vision_tower_high.vision_tower.neck.3.(weight|bias)":                      r"model.high_res_vision_model.vision_encoder.neck.layer_norm2.\1",
    r"vision_model.vision_tower_high.vision_tower.neck_hd.0.weight":                          r"model.high_res_vision_neck.conv1.weight",
    r"vision_model.vision_tower_high.vision_tower.neck_hd.1.(weight|bias)":                   r"model.high_res_vision_neck.layer_norm1.\1",
    r"vision_model.vision_tower_high.vision_tower.neck_hd.2.weight":                          r"model.high_res_vision_neck.conv2.weight",
    r"vision_model.vision_tower_high.vision_tower.neck_hd.3.(weight|bias)":                   r"model.high_res_vision_neck.layer_norm2.\1",
    r"vision_model.vision_tower_high.vision_tower.downsamples.0.weight":                      r"model.high_res_vision_proj.conv1.weight",
    r"vision_model.vision_tower_high.vision_tower.downsamples.1.weight":                      r"model.high_res_vision_proj.conv2.weight",
    r"vision_model.vision_tower_high.vision_tower.hd_alpha_downsamples":                      r"model.high_res_vision_alpha",

    # Siglip (Low Resolution)
    r"vision_model.vision_tower_low.vision_tower.pos_embed":                                  r"model.vision_model.vision_model.embeddings.position_embedding.weight",
    r"vision_model.vision_tower_low.vision_tower.patch_embed.proj.(weight|bias)":             r"model.vision_model.vision_model.embeddings.patch_embedding.\1",
    r"vision_model.vision_tower_low.vision_tower.blocks.(\d+).attn.qkv.(weight|bias)":        r"model.vision_model.vision_model.encoder.layers.\1.self_attn.(q|k|v)_proj.\2",
    r"vision_model.vision_tower_low.vision_tower.blocks.(\d+).attn.proj.(weight|bias)":       r"model.vision_model.vision_model.encoder.layers.\1.self_attn.out_proj.\2",
    r"vision_model.vision_tower_low.vision_tower.blocks.(\d+).norm(\d+).(weight|bias)":       r"model.vision_model.vision_model.encoder.layers.\1.layer_norm\2.\3",
    r"vision_model.vision_tower_low.vision_tower.blocks.(\d+).mlp.fc(\d+).(weight|bias)":     r"model.vision_model.vision_model.encoder.layers.\1.mlp.fc\2.\3",
    r"vision_model.vision_tower_low.vision_tower.norm.(weight|bias)":                         r"model.vision_model.vision_model.post_layernorm.\1",
    r"vision_model.vision_tower_low.vision_tower.attn_pool.latent":                           r"model.vision_model.vision_model.head.probe",
    r"vision_model.vision_tower_low.vision_tower.attn_pool.proj.(weight|bias)":               r"model.vision_model.vision_model.head.attention.out_proj.\1",
    r"vision_model.vision_tower_low.vision_tower.attn_pool.norm.(weight|bias)":               r"model.vision_model.vision_model.head.layernorm.\1",
    r"vision_model.vision_tower_low.vision_tower.attn_pool.mlp.fc(\d+).(weight|bias)":        r"model.vision_model.vision_model.head.mlp.fc\1.\2",

    # Vision Projection
    r"aligner.layers.1.(weight|bias)":        r"model.aligner.proj.\1",
    r"aligner.low_up_proj.(weight|bias)":     r"model.aligner.vision_proj.\1",
    r"aligner.high_up_proj.(weight|bias)":    r"model.aligner.high_res_vision_proj.\1",

    # Llama (Text Model)
    r"language_model.model.(\w+)":            r"model.language_model.\1",
    r"language_model.lm_head.(weight|bias)":  r"lm_head.\1",
}
# fmt: on

# Adopted from https://github.com/deepseek-ai/DeepSeek-VL/blob/main/deepseek_vl/utils/conversation.py#L80-L91
CHAT_TEMPLATE = (
    # Define separators and initialize counter
    "{% set seps = ['\n\n', '<\uff5cend\u2581of\u2581sentence\uff5c>'] %}"
    "{% set i = 0 %}"
    # Start with default system prompt
    "You are a helpful language and vision assistant. "
    "You are able to understand the visual content that the user provides, "
    "and assist the user with a variety of tasks using natural language.\n\n"
    # Iterate through messages
    "{% for message in messages %}"
    # Identify user or assistant role
    "{% if message['role']|lower == 'user' %}"
    "User: "
    "{% elif message['role']|lower == 'assistant' %}"
    "Assistant:{% if not (loop.last and not add_generation_prompt and message['content'][0]['type']=='text' and message['content'][0]['text']=='') %} {% endif %}"
    "{% else %}"
    "{{ message['role'].capitalize() }}: "
    "{% endif %}"
    # Iterate through message content (text/images)
    "{% for content in message['content'] %}"
    # If content is an image, replace with placeholder
    "{% if content['type'] == 'image' %}"
    "<image_placeholder>"
    # If content is text, handle formatting
    "{% elif content['type'] == 'text' %}"
    "{% set text = content['text'] %}"
    # Strip whitespace for first and last text blocks
    "{% if loop.first %}{% set text = text.lstrip() %}{% endif %}"
    "{% if loop.last %}{% set text = text.rstrip() %}{% endif %}"
    # If previous content was text, add space
    "{% if not loop.first and message['content'][loop.index0-1]['type'] == 'text' %}"
    "{{ ' ' + text }}"
    "{% else %}"
    "{{ text }}"
    "{% endif %}"
    "{% endif %}"
    "{% endfor %}"  # End message content loop
    # Add separators between messages
    "{% if not loop.last or add_generation_prompt %}"
    "{% if message['role']|lower == 'user' %}"
    "{{ seps[0] }}"
    "{% else %}"
    "{{ seps[1] }}"
    "{% endif %}"
    "{% endif %}"
    "{% endfor %}"  # End messages loop
    # Add final Assistant prompt if required
    "{% if add_generation_prompt %}Assistant:{% endif %}"
)


def convert_old_keys_to_new_keys(state_dict_keys: dict):
    output_dict = {}

    old_text = "\n".join(state_dict_keys)
    new_text = old_text
    for pattern, replacement in ORIGINAL_TO_CONVERTED_KEY_MAPPING.items():
        if replacement is None:
            new_text = re.sub(pattern, "", new_text)  # an empty line
            continue
        new_text = re.sub(pattern, replacement, new_text)
    output_dict = dict(zip(old_text.split("\n"), new_text.split("\n")))

    return output_dict


def get_qkv_state_dict(key, parameter):
    """
    new key which looks like this
    xxxx.(q|k|v).xxx    (m, n)

    is converted to
    xxxx.q.xxxx         (m//3, n)
    xxxx.k.xxxx         (m//3, n)
    xxxx.v.xxxx         (m//3, n)
    """
    qkv_state_dict = {}
    placeholder = re.search(r"(\(.*?\))", key).group(1)  # finds   "(query|key|value)"
    replacements_keys = placeholder[1:-1].split("|")  # creates ['query', 'key', 'value']
    replacements_vals = torch.split(
        parameter, split_size_or_sections=parameter.size(0) // len(replacements_keys), dim=0
    )
    for replacement_key, replacement_val in zip(replacements_keys, replacements_vals):
        qkv_state_dict[key.replace(placeholder, replacement_key)] = replacement_val
    return qkv_state_dict


def update_state_dict(old_state_dict):
    all_keys = list(old_state_dict.keys())
    new_keys = convert_old_keys_to_new_keys(all_keys)

    state_dict = {}
    for key in all_keys:
        new_key = new_keys[key]
        current_parameter = old_state_dict.pop(key)

        if "qkv" in key and "vision_tower_high" not in key:
            qkv_state_dict = get_qkv_state_dict(new_key, current_parameter)
            state_dict.update(qkv_state_dict)
        elif "pos_embed" in key:
            if "vision_tower_high" not in key:
                # timm implementation of siglip creates this param of size [1, 576, 1024]
                # transformers implementation of siglip creates this param of size [576, 1024]
                state_dict[new_key] = current_parameter.squeeze(0)
            else:
                state_dict[new_key] = current_parameter
        else:
            state_dict[new_key] = current_parameter

    return state_dict
```

*Note: Showing first 200 lines of 395 total lines. See original file for complete content.*

## High-Level Overview

This file `convert_deepseek_vl_hybrid_weights_to_hf.py` is located at `src/transformers/models/deepseek_vl_hybrid` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import argparse`
- `import gc`
- `import json`
- `import os`
- `from typing import Optional`
- `import regex`
- `import torch`
- `from accelerate import init_empty_weights`
- `from huggingface_hub import snapshot_download`
- `from huggingface_hub.errors import HFValidationError`
- `from safetensors.torch import load_file`
- `from transformers import (`
- `from transformers.image_utils import (`

These imports indicate dependencies on other modules and libraries.

### Functions Defined

This file defines the following functions:

- **`convert_old_keys_to_new_keys()`**: Function providing specific functionality
- **`get_qkv_state_dict()`**: Function providing specific functionality
- **`update_state_dict()`**: Function providing specific functionality
- **`load_model_state_dict()`**: Function providing specific functionality
- **`convert_model()`**: Function providing specific functionality
- **`main()`**: Function providing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from src.transformers.models.deepseek_vl_hybrid.convert_deepseek_vl_hybrid_weights_to_hf import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `src/transformers/models/deepseek_vl_hybrid/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 395
- **File Size**: 16,957 bytes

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
4. Verify code coverage with: `pytest --cov=convert_deepseek_vl_hybrid_weights_to_hf`

## Related Files

- See `src/transformers/models/deepseek_vl_hybrid/index.md` for an index of related files in this folder
- See `src/transformers/models/deepseek_vl_hybrid/doc.md` for folder-level documentation
- See `src/transformers/models/deepseek_vl_hybrid/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`convert_deepseek_vl_hybrid_weights_to_hf.py_kw.md`](./convert_deepseek_vl_hybrid_weights_to_hf.py_kw.md)
- **Original source**: `../../src/transformers/models/deepseek_vl_hybrid/convert_deepseek_vl_hybrid_weights_to_hf.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
