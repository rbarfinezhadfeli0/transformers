# Documentation for `src/transformers/models/dinov3_vit/convert_dinov3_vit_to_hf.py`

## File Metadata

- **Full Path**: `src/transformers/models/dinov3_vit/convert_dinov3_vit_to_hf.py`
- **File Size**: 12,683 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
# coding=utf-8
# Copyright 2025 The HuggingFace Team. All rights reserved.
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
"""Convert DINOv3 checkpoints from the original repository.

URL: https://github.com/facebookresearch/dinov3/tree/main
"""

import argparse
import os
import re
from typing import Optional

import requests
import torch
from huggingface_hub import HfApi, hf_hub_download
from PIL import Image
from torchvision import transforms

from transformers import DINOv3ViTConfig, DINOv3ViTImageProcessorFast, DINOv3ViTModel


HUB_MODELS = {
    "vits16_lvd1689m": "facebook/dinov3-vits16-pretrain-lvd1689m",
    "vits16plus_lvd1689m": "facebook/dinov3-vits16plus-pretrain-lvd1689m",
    "vitb16_lvd1689m": "facebook/dinov3-vitb16-pretrain-lvd1689m",
    "vitl16_lvd1689m": "facebook/dinov3-vitl16-pretrain-lvd1689m",
    "vitl16_sat493m": "facebook/dinov3-vitl16-pretrain-sat493m",
    "vith16plus_lvd1689m": "facebook/dinov3-vith16plus-pretrain-lvd1689m",
    "vit7b16_lvd1689m": "facebook/dinov3-vit7b16-pretrain-lvd1689m",
    "vit7b16_sat493m": "facebook/dinov3-vit7b16-pretrain-sat493m",
}

HUB_CHECKPOINTS = {
    "vits16_lvd1689m": "dinov3_vits16_pretrain_lvd1689m-08c60483.pth",
    "vits16plus_lvd1689m": "dinov3_vits16plus_pretrain_lvd1689m-4057cbaa.pth",
    "vitb16_lvd1689m": "dinov3_vitb16_pretrain_lvd1689m-73cec8be.pth",
    "vitl16_lvd1689m": "dinov3_vitl16_pretrain_lvd1689m-8aa4cbdd.pth",
    "vitl16_sat493m": "dinov3_vitl16_pretrain_sat493m-eadcf0ff.pth",
    "vith16plus_lvd1689m": "dinov3_vith16plus_pretrain_lvd1689m-7c1da9a5.pth",
    "vit7b16_lvd1689m": "dinov3_vit7b16_pretrain_lvd1689m-a955f4ea.pth",
    "vit7b16_sat493m": "dinov3_vit7b16_pretrain_sat493m-a6675841.pth",
}

# fmt: off
ORIGINAL_TO_CONVERTED_KEY_MAPPING = {
    r"cls_token":                   r"embeddings.cls_token",
    r"mask_token":                  r"embeddings.mask_token",
    r"storage_tokens":              r"embeddings.register_tokens",
    r"patch_embed.proj":            r"embeddings.patch_embeddings",
    r"periods":                     r"inv_freq",
    r"rope_embed":                  r"rope_embeddings",
    r"blocks.(\d+).attn.proj":      r"layer.\1.attention.o_proj",
    r"blocks.(\d+).attn.":          r"layer.\1.attention.",
    r"blocks.(\d+).ls(\d+).gamma":  r"layer.\1.layer_scale\2.lambda1",
    r"blocks.(\d+).mlp.fc1":        r"layer.\1.mlp.up_proj",
    r"blocks.(\d+).mlp.fc2":        r"layer.\1.mlp.down_proj",
    r"blocks.(\d+).mlp":            r"layer.\1.mlp",
    r"blocks.(\d+).norm":           r"layer.\1.norm",
    r"w1":                          r"gate_proj",
    r"w2":                          r"up_proj",
    r"w3":                          r"down_proj",
}
# fmt: on


def convert_old_keys_to_new_keys(state_dict_keys: Optional[dict] = None):
    """
    This function should be applied only once, on the concatenated keys to efficiently rename using
    the key mappings.
    """
    output_dict = {}
    if state_dict_keys is not None:
        old_text = "\n".join(state_dict_keys)
        new_text = old_text
        for pattern, replacement in ORIGINAL_TO_CONVERTED_KEY_MAPPING.items():
            if replacement is None:
                new_text = re.sub(pattern, "", new_text)  # an empty line
                continue
            new_text = re.sub(pattern, replacement, new_text)
        output_dict = dict(zip(old_text.split("\n"), new_text.split("\n")))
    return output_dict


def split_qkv(state_dict: dict):
    keys = [x for x in state_dict.keys() if "qkv" in x]
    for key in keys:
        qkv = state_dict.pop(key)
        q, k, v = torch.chunk(qkv, 3, dim=0)
        state_dict[key.replace("qkv", "q_proj")] = q
        state_dict[key.replace("qkv", "k_proj")] = k
        state_dict[key.replace("qkv", "v_proj")] = v
    return state_dict


def get_dinov3_config(model_name: str) -> DINOv3ViTConfig:
    # size of the architecture
    if model_name == "vits16_lvd1689m":
        return DINOv3ViTConfig(
            patch_size=16,
            hidden_size=384,
            intermediate_size=1536,
            num_hidden_layers=12,
            num_attention_heads=6,
            proj_bias=True,
            num_register_tokens=4,
            use_gated_mlp=False,
            hidden_act="gelu",
        )
    elif model_name == "vits16plus_lvd1689m":
        return DINOv3ViTConfig(
            patch_size=16,
            hidden_size=384,
            intermediate_size=1536,
            num_hidden_layers=12,
            num_attention_heads=6,
            num_register_tokens=4,
            use_gated_mlp=True,
            hidden_act="silu",
        )
    elif model_name == "vitb16_lvd1689m":
        return DINOv3ViTConfig(
            patch_size=16,
            hidden_size=768,
            intermediate_size=3072,
            num_hidden_layers=12,
            num_attention_heads=12,
            proj_bias=True,
            num_register_tokens=4,
            use_gated_mlp=False,
            hidden_act="gelu",
        )
    elif model_name in ("vitl16_lvd1689m", "vitl16_sat493m"):
        return DINOv3ViTConfig(
            patch_size=16,
            hidden_size=1024,
            intermediate_size=4096,
            num_hidden_layers=24,
            num_attention_heads=16,
            num_register_tokens=4,
            use_gated_mlp=False,
            hidden_act="gelu",
        )
    elif model_name == "vith16plus_lvd1689m":
        return DINOv3ViTConfig(
            patch_size=16,
            hidden_size=1280,
            intermediate_size=5120,
            num_hidden_layers=32,
            num_attention_heads=20,
            num_register_tokens=4,
            use_gated_mlp=True,
            hidden_act="silu",
        )
    elif model_name in ("vit7b16_lvd1689m", "vit7b16_sat493m"):
        return DINOv3ViTConfig(
            patch_size=16,
            hidden_size=4096,
            intermediate_size=8192,
            num_hidden_layers=40,
            num_attention_heads=32,
            query_bias=False,
            value_bias=False,
            num_register_tokens=4,
            use_gated_mlp=True,
            hidden_act="silu",
        )
    else:
        raise ValueError("Model not supported")


def prepare_img():
    url = "http://images.cocodataset.org/val2017/000000039769.jpg"
    image = Image.open(requests.get(url, stream=True).raw).convert("RGB")
    return image


def get_transform(resize_size: int = 224):
    to_tensor = transforms.ToTensor()
    resize = transforms.Resize((resize_size, resize_size), antialias=True)
    normalize = transforms.Normalize(
        mean=(0.485, 0.456, 0.406),
        std=(0.229, 0.224, 0.225),
    )
    return transforms.Compose([to_tensor, resize, normalize])


def get_image_processor(resize_size: int = 224):
    return DINOv3ViTImageProcessorFast(
```

*Note: Showing first 200 lines of 338 total lines. See original file for complete content.*

## High-Level Overview

This file `convert_dinov3_vit_to_hf.py` is located at `src/transformers/models/dinov3_vit` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import argparse`
- `import os`
- `import re`
- `from typing import Optional`
- `import requests`
- `import torch`
- `from huggingface_hub import HfApi, hf_hub_download`
- `from PIL import Image`
- `from torchvision import transforms`
- `from transformers import DINOv3ViTConfig, DINOv3ViTImageProcessorFast, DINOv3ViTModel`

These imports indicate dependencies on other modules and libraries.

### Functions Defined

This file defines the following functions:

- **`convert_old_keys_to_new_keys()`**: Function providing specific functionality
- **`split_qkv()`**: Function providing specific functionality
- **`get_dinov3_config()`**: Function providing specific functionality
- **`prepare_img()`**: Function providing specific functionality
- **`get_transform()`**: Function providing specific functionality
- **`get_image_processor()`**: Function providing specific functionality
- **`convert_and_test_dinov3_checkpoint()`**: Function providing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from src.transformers.models.dinov3_vit.convert_dinov3_vit_to_hf import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `src/transformers/models/dinov3_vit/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 338
- **File Size**: 12,683 bytes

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
4. Verify code coverage with: `pytest --cov=convert_dinov3_vit_to_hf`

## Related Files

- See `src/transformers/models/dinov3_vit/index.md` for an index of related files in this folder
- See `src/transformers/models/dinov3_vit/doc.md` for folder-level documentation
- See `src/transformers/models/dinov3_vit/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`convert_dinov3_vit_to_hf.py_kw.md`](./convert_dinov3_vit_to_hf.py_kw.md)
- **Original source**: `../../src/transformers/models/dinov3_vit/convert_dinov3_vit_to_hf.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
