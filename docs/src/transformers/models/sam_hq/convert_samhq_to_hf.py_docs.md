# Documentation for `src/transformers/models/sam_hq/convert_samhq_to_hf.py`

## File Metadata

- **Full Path**: `src/transformers/models/sam_hq/convert_samhq_to_hf.py`
- **File Size**: 10,314 bytes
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

"""
Convert SAM-HQ checkpoints from the original repository.

URL: https://github.com/SysCV/sam-hq

"""

import argparse

import numpy as np
import requests
import torch
from huggingface_hub import hf_hub_download
from PIL import Image

from transformers import SamHQConfig, SamHQModel, SamHQProcessor, SamHQVisionConfig, SamImageProcessor


def get_config(model_name):
    if "sam_hq_vit_b" in model_name:
        vision_config = SamHQVisionConfig()
        vit_dim = 768  # Base model dimension
    elif "sam_hq_vit_l" in model_name:
        vision_config = SamHQVisionConfig(
            hidden_size=1024,
            num_hidden_layers=24,
            num_attention_heads=16,
            global_attn_indexes=[5, 11, 17, 23],
        )
        vit_dim = 1024  # Large model dimension
    elif "sam_hq_vit_h" in model_name:
        vision_config = SamHQVisionConfig(
            hidden_size=1280,
            num_hidden_layers=32,
            num_attention_heads=16,
            global_attn_indexes=[7, 15, 23, 31],
        )
        vit_dim = 1280  # Huge model dimension

    # Create mask decoder config with appropriate vit_dim
    mask_decoder_config = {"vit_dim": vit_dim}

    config = SamHQConfig(
        vision_config=vision_config,
        mask_decoder_config=mask_decoder_config,
    )

    return config


KEYS_TO_MODIFY_MAPPING = {
    "iou_prediction_head.layers.0": "iou_prediction_head.proj_in",
    "iou_prediction_head.layers.1": "iou_prediction_head.layers.0",
    "iou_prediction_head.layers.2": "iou_prediction_head.proj_out",
    "mask_decoder.output_upscaling.0": "mask_decoder.upscale_conv1",
    "mask_decoder.output_upscaling.1": "mask_decoder.upscale_layer_norm",
    "mask_decoder.output_upscaling.3": "mask_decoder.upscale_conv2",
    "mask_downscaling.0": "mask_embed.conv1",
    "mask_downscaling.1": "mask_embed.layer_norm1",
    "mask_downscaling.3": "mask_embed.conv2",
    "mask_downscaling.4": "mask_embed.layer_norm2",
    "mask_downscaling.6": "mask_embed.conv3",
    "point_embeddings": "point_embed",
    "pe_layer.positional_encoding_gaussian_matrix": "shared_embedding.positional_embedding",
    "image_encoder": "vision_encoder",
    "neck.0": "neck.conv1",
    "neck.1": "neck.layer_norm1",
    "neck.2": "neck.conv2",
    "neck.3": "neck.layer_norm2",
    "patch_embed.proj": "patch_embed.projection",
    ".norm": ".layer_norm",
    "blocks": "layers",
    # HQ-specific mappings
    "mask_decoder.hf_token": "mask_decoder.hq_token",
    "mask_decoder.compress_vit_feat.0": "mask_decoder.compress_vit_conv1",
    "mask_decoder.compress_vit_feat.1": "mask_decoder.compress_vit_norm",
    "mask_decoder.compress_vit_feat.3": "mask_decoder.compress_vit_conv2",
    "mask_decoder.embedding_encoder.0": "mask_decoder.encoder_conv1",
    "mask_decoder.embedding_encoder.1": "mask_decoder.encoder_norm",
    "mask_decoder.embedding_encoder.3": "mask_decoder.encoder_conv2",
    "mask_decoder.embedding_maskfeature.0": "mask_decoder.mask_conv1",
    "mask_decoder.embedding_maskfeature.1": "mask_decoder.mask_norm",
    "mask_decoder.embedding_maskfeature.3": "mask_decoder.mask_conv2",
    "mask_decoder.hf_mlp": "mask_decoder.hq_mask_mlp",
    # Add patterns for the output_hypernetworks_mlps and hq_mask_mlp
    "output_hypernetworks_mlps.0.layers.0": "output_hypernetworks_mlps.0.proj_in",
    "output_hypernetworks_mlps.0.layers.1": "output_hypernetworks_mlps.0.layers.0",
    "output_hypernetworks_mlps.0.layers.2": "output_hypernetworks_mlps.0.proj_out",
    "output_hypernetworks_mlps.1.layers.0": "output_hypernetworks_mlps.1.proj_in",
    "output_hypernetworks_mlps.1.layers.1": "output_hypernetworks_mlps.1.layers.0",
    "output_hypernetworks_mlps.1.layers.2": "output_hypernetworks_mlps.1.proj_out",
    "output_hypernetworks_mlps.2.layers.0": "output_hypernetworks_mlps.2.proj_in",
    "output_hypernetworks_mlps.2.layers.1": "output_hypernetworks_mlps.2.layers.0",
    "output_hypernetworks_mlps.2.layers.2": "output_hypernetworks_mlps.2.proj_out",
    "output_hypernetworks_mlps.3.layers.0": "output_hypernetworks_mlps.3.proj_in",
    "output_hypernetworks_mlps.3.layers.1": "output_hypernetworks_mlps.3.layers.0",
    "output_hypernetworks_mlps.3.layers.2": "output_hypernetworks_mlps.3.proj_out",
    "hq_mask_mlp.layers.0": "hq_mask_mlp.proj_in",
    "hq_mask_mlp.layers.1": "hq_mask_mlp.layers.0",
    "hq_mask_mlp.layers.2": "hq_mask_mlp.proj_out",
}


def replace_keys(state_dict):
    model_state_dict = {}
    state_dict.pop("pixel_mean", None)
    state_dict.pop("pixel_std", None)

    # Process each key in the state dict
    for key, value in state_dict.items():
        new_key = key

        # Apply static mappings from KEYS_TO_MODIFY_MAPPING
        for key_to_modify, replacement in KEYS_TO_MODIFY_MAPPING.items():
            if key_to_modify in new_key:
                new_key = new_key.replace(key_to_modify, replacement)

        model_state_dict[new_key] = value

    # Add mapping for shared embedding for positional embedding
    if "prompt_encoder.shared_embedding.positional_embedding" in model_state_dict:
        model_state_dict["shared_image_embedding.positional_embedding"] = model_state_dict[
            "prompt_encoder.shared_embedding.positional_embedding"
        ]

    # Special handling for IOU prediction head keys
    # Check if we're missing the expected keys and have the converted ones instead
    if (
        "mask_decoder.iou_prediction_head.layers.0.weight" not in model_state_dict
        and "mask_decoder.iou_prediction_head.proj_in.weight" in model_state_dict
    ):
        # Copy the converted key back to the expected format
        model_state_dict["mask_decoder.iou_prediction_head.layers.0.weight"] = model_state_dict[
            "mask_decoder.iou_prediction_head.proj_in.weight"
        ]
        model_state_dict["mask_decoder.iou_prediction_head.layers.0.bias"] = model_state_dict[
            "mask_decoder.iou_prediction_head.proj_in.bias"
        ]

    return model_state_dict


def convert_sam_hq_checkpoint(model_name, checkpoint_path, pytorch_dump_folder, push_to_hub, hub_path):
    config = get_config(model_name)

    state_dict = torch.load(checkpoint_path, map_location="cpu", weights_only=True)
    state_dict = replace_keys(state_dict)

    image_processor = SamImageProcessor()
    processor = SamHQProcessor(image_processor=image_processor)
    hf_model = SamHQModel(config)
    hf_model.eval()

    device = "cuda" if torch.cuda.is_available() else "cpu"

    hf_model.load_state_dict(state_dict)

    hf_model = hf_model.to(device)

    # Test the model with a sample image
    img_url = "https://huggingface.co/ybelkada/segment-anything/resolve/main/assets/car.png"
    raw_image = Image.open(requests.get(img_url, stream=True).raw).convert("RGB")

    input_points = [[[500, 375]]]
    input_labels = [[1]]

    # Basic test without prompts
    inputs = processor(images=np.array(raw_image), return_tensors="pt").to(device)

    with torch.no_grad():
        hf_model(**inputs)

    if model_name == "sam_hq_vit_b":
        inputs = processor(
            images=np.array(raw_image), input_points=input_points, input_labels=input_labels, return_tensors="pt"
        ).to(device)

        with torch.no_grad():
            hf_model(**inputs)

    elif model_name == "sam_hq_vit_h":
        inputs = processor(
            images=np.array(raw_image), input_points=input_points, input_labels=input_labels, return_tensors="pt"
        ).to(device)

```

*Note: Showing first 200 lines of 278 total lines. See original file for complete content.*

## High-Level Overview

This file `convert_samhq_to_hf.py` is located at `src/transformers/models/sam_hq` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import argparse`
- `import numpy`
- `import requests`
- `import torch`
- `from huggingface_hub import hf_hub_download`
- `from PIL import Image`
- `from transformers import SamHQConfig, SamHQModel, SamHQProcessor, SamHQVisionConfig, SamImageProcessor`

These imports indicate dependencies on other modules and libraries.

### Functions Defined

This file defines the following functions:

- **`get_config()`**: Function providing specific functionality
- **`replace_keys()`**: Function providing specific functionality
- **`convert_sam_hq_checkpoint()`**: Function providing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from src.transformers.models.sam_hq.convert_samhq_to_hf import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `src/transformers/models/sam_hq/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 278
- **File Size**: 10,314 bytes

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
4. Verify code coverage with: `pytest --cov=convert_samhq_to_hf`

## Related Files

- See `src/transformers/models/sam_hq/index.md` for an index of related files in this folder
- See `src/transformers/models/sam_hq/doc.md` for folder-level documentation
- See `src/transformers/models/sam_hq/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`convert_samhq_to_hf.py_kw.md`](./convert_samhq_to_hf.py_kw.md)
- **Original source**: `../../src/transformers/models/sam_hq/convert_samhq_to_hf.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
