# Documentation for `src/transformers/models/mlcd/convert_mlcd_weights_to_hf.py`

## File Metadata

- **Full Path**: `src/transformers/models/mlcd/convert_mlcd_weights_to_hf.py`
- **File Size**: 13,375 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
# coding=utf-8
# Copyright 2025 The HuggingFace Inc. team.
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
"""Convert MLCD checkpoints from the original repository.

URL: https://github.com/deepglint/unicom/tree/main
"""

import argparse
import collections
import os
import re

import numpy as np
import requests
import torch
from PIL import Image

from transformers import CLIPImageProcessor

from ...utils import logging
from .configuration_mlcd import MLCDVisionConfig
from .modeling_mlcd import MLCDVisionModel


logging.set_verbosity_info()
logger = logging.get_logger(__name__)


COMMON_CONFIG_PARAMS = {
    "mlcd-vit-bigG-patch14-336": {
        "hidden_size": 1664,
        "image_size": 336,
        "intermediate_size": 8192,
        "num_attention_heads": 16,
        "num_hidden_layers": 48,
        "patch_size": 14,
        "projection_dim": 1024,
    },
    "mlcd-vit-bigG-patch14-448": {
        "hidden_size": 1664,
        "image_size": 448,
        "intermediate_size": 8192,
        "num_attention_heads": 16,
        "num_hidden_layers": 48,
        "patch_size": 14,
        "projection_dim": 1024,
    },
}

MODEL_NAME_TO_CHECKPOINT_PATH = {
    # base checkpoints
    "mlcd-vit-bigG-patch14-336": "MLCD_ViT_bigG_14_336px_pytorch.pt",
    "mlcd-vit-bigG-patch14-448": "MLCD_ViT_bigG_14_448px_pytorch.pt",
}

# fmt: off
EXPECTED_OUTPUTS = {
    "mlcd-vit-bigG-patch14-336": torch.tensor([
        [-0.8921, -0.1069,  0.2989,  0.6018, -0.5892],
        [ 0.4093, -1.4592,  0.6048, -0.5147, -0.5929],
        [ 0.7796, -0.7133, -0.5649, -0.7843, -0.5548],
        [ 0.0041,  0.0286,  0.4310, -0.1403, -0.2399],
        [ 0.0839,  0.2152, -0.3822, -0.1668, -0.7886]
    ]),
    "mlcd-vit-bigG-patch14-448": torch.tensor([
        [-0.8978, -0.1181,  0.4769,  0.4761, -0.5779],
        [ 0.2640, -2.6150,  0.4853,  0.5743, -1.1003],
        [ 0.3314, -0.3328, -0.4305, -0.1874, -0.7701],
        [-1.5174, -1.0238, -1.1854,  0.1749, -0.8786],
        [ 0.2323, -0.8346, -0.9680, -0.2951,  0.0867],
    ]),
}
# fmt: on

# fmt: off
ORIGINAL_TO_CONVERTED_KEY_MAPPING = {
    # Vision embeddings
    r"conv1.weight":                                                r"vision_model.embeddings.patch_embedding.weight",
    r"class_embedding":                                             r"vision_model.embeddings.class_embedding",
    r"vision_rotary_embedding":                                     r"vision_model.vision_rotary_embedding",
    r"class_pos_emb":                                               r"vision_model.class_pos_emb",
    # Vision encoder
    r"transformer.resblocks_(\d+).ln_1.weight":                     r"vision_model.encoder.layers.\1.layer_norm1.weight",
    r"transformer.resblocks_(\d+).ln_1.bias":                       r"vision_model.encoder.layers.\1.layer_norm1.bias",
    r"transformer.resblocks_(\d+).ln_2.weight":                     r"vision_model.encoder.layers.\1.layer_norm2.weight",
    r"transformer.resblocks_(\d+).ln_2.bias":                       r"vision_model.encoder.layers.\1.layer_norm2.bias",
    r"transformer.resblocks_(\d+).mlp.c_fc.weight":                 r"vision_model.encoder.layers.\1.mlp.fc1.weight",
    r"transformer.resblocks_(\d+).mlp.c_fc.bias":                   r"vision_model.encoder.layers.\1.mlp.fc1.bias",
    r"transformer.resblocks_(\d+).mlp.c_proj.weight":               r"vision_model.encoder.layers.\1.mlp.fc2.weight",
    r"transformer.resblocks_(\d+).mlp.c_proj.bias":                 r"vision_model.encoder.layers.\1.mlp.fc2.bias",
    r"transformer.resblocks_(\d+).attn.(q|k|v|out)_proj.weight":    r"vision_model.encoder.layers.\1.self_attn.\2_proj.weight",
    r"transformer.resblocks_(\d+).attn.(q|k|v|out)_proj.bias":      r"vision_model.encoder.layers.\1.self_attn.\2_proj.bias",
    # Vision norm
    r"ln_post.weight":                                              r"vision_model.post_layernorm.weight",
    r"ln_post.bias":                                                r"vision_model.post_layernorm.bias",
    r"ln_pre.weight":                                               r"vision_model.pre_layernorm.weight",
    r"ln_pre.bias":                                                 r"vision_model.pre_layernorm.bias",
}
# fmt: on


# --------------------------------------------------------------------------------------------
# Model objects: configuration, image processor
# --------------------------------------------------------------------------------------------


def get_mlcd_config(model_name: str) -> MLCDVisionConfig:
    """
    Create a configuration for the MLCD model based on the model name.
    """
    assert model_name in COMMON_CONFIG_PARAMS, f"Model {model_name} not found in the list of COMMON_CONFIG_PARAMS."
    config_params = COMMON_CONFIG_PARAMS[model_name]
    config = MLCDVisionConfig(
        hidden_size=config_params["hidden_size"],
        image_size=config_params["image_size"],
        intermediate_size=config_params["intermediate_size"],
        num_attention_heads=config_params["num_attention_heads"],
        num_hidden_layers=config_params["num_hidden_layers"],
        patch_size=config_params["patch_size"],
        projection_dim=config_params["projection_dim"],
    )
    return config


def get_mlcd_image_processor(model_name: str) -> CLIPImageProcessor:
    """
    Create an image processor for the MLCD model based on the model name.
    """
    assert model_name in COMMON_CONFIG_PARAMS, f"Model {model_name} not found in the list of COMMON_CONFIG_PARAMS."
    config_params = COMMON_CONFIG_PARAMS[model_name]
    image_processor = CLIPImageProcessor(
        do_center_crop=True,
        do_normalize=True,
        do_resize=True,
        feature_extractor_type="CLIPFeatureExtractor",
        image_mean=[0.48145466, 0.4578275, 0.40821073],
        image_std=[0.26862954, 0.26130258, 0.27577711],
        resample=3,
        size=config_params["image_size"],
        crop_size=config_params["image_size"],
    )
    return image_processor


# --------------------------------------------------------------------------------------------
# Helper functions for state dict conversion
# --------------------------------------------------------------------------------------------


def flatten_nested_dict(params: dict, parent_key: str = "", sep: str = ".") -> dict:
    """
    Flatten a nested original checkpoint dictionary into a flat dictionary.
    """
    items = []
    for k, v in params.items():
        new_key = parent_key + sep + k if parent_key else k
        if isinstance(v, collections.abc.MutableMapping):
            items.extend(flatten_nested_dict(v, new_key, sep=sep).items())
        else:
            items.append((new_key, v))
    return dict(items)


def split_resblocks_layers(state_dict: dict) -> dict:
    """
    Split the resblocks weight into layers. In some cases they are concatenated in
    the original checkpoints.
    """
    # Make shallow copy
    state_dict = state_dict.copy()
    # Split resblocks weight into layers
    keys = list(state_dict.keys())
    for key in keys:
        if ".resblocks." in key:
            weight = state_dict.pop(key)
            for i, weight_i in enumerate(weight):
                new_name = key.replace("resblocks", f"resblocks_{i}")
                state_dict[new_name] = weight_i
    return state_dict


def chunk_qkv_for_attn(state_dict: dict) -> dict:
    """
    Chunk the q/k/v weights and biases for the attention layers.
    """
    # Make shallow copy
    state_dict = state_dict.copy()
    # Read and process q/k/v weights and biases
```

*Note: Showing first 200 lines of 339 total lines. See original file for complete content.*

## High-Level Overview

This file `convert_mlcd_weights_to_hf.py` is located at `src/transformers/models/mlcd` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import argparse`
- `import collections`
- `import os`
- `import re`
- `import numpy`
- `import requests`
- `import torch`
- `from PIL import Image`
- `from transformers import CLIPImageProcessor`
- `from ...utils import logging`
- `from .configuration_mlcd import MLCDVisionConfig`
- `from .modeling_mlcd import MLCDVisionModel`

These imports indicate dependencies on other modules and libraries.

### Functions Defined

This file defines the following functions:

- **`get_mlcd_config()`**: Function providing specific functionality
- **`get_mlcd_image_processor()`**: Function providing specific functionality
- **`flatten_nested_dict()`**: Function providing specific functionality
- **`split_resblocks_layers()`**: Function providing specific functionality
- **`chunk_qkv_for_attn()`**: Function providing specific functionality
- **`convert_old_keys_to_new_keys()`**: Function providing specific functionality
- **`convert_mlcd_checkpoint()`**: Function providing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from src.transformers.models.mlcd.convert_mlcd_weights_to_hf import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `src/transformers/models/mlcd/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 339
- **File Size**: 13,375 bytes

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
4. Verify code coverage with: `pytest --cov=convert_mlcd_weights_to_hf`

## Related Files

- See `src/transformers/models/mlcd/index.md` for an index of related files in this folder
- See `src/transformers/models/mlcd/doc.md` for folder-level documentation
- See `src/transformers/models/mlcd/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`convert_mlcd_weights_to_hf.py_kw.md`](./convert_mlcd_weights_to_hf.py_kw.md)
- **Original source**: `../../src/transformers/models/mlcd/convert_mlcd_weights_to_hf.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
