# Documentation for `src/transformers/models/eomt/convert_eomt_to_hf.py`

## File Metadata

- **Full Path**: `src/transformers/models/eomt/convert_eomt_to_hf.py`
- **File Size**: 12,483 bytes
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

import argparse
import gc
import json
import os
import re
from typing import Optional

import torch
from accelerate import init_empty_weights
from huggingface_hub import snapshot_download

from transformers import EomtConfig, EomtForUniversalSegmentation, EomtImageProcessorFast


# fmt: off
MAPPINGS = {
    # Embeddings
    r"network.encoder.backbone.cls_token"                : r"embeddings.cls_token",
    r"network.encoder.backbone.reg_token"                : r"embeddings.register_tokens",
    r"network.encoder.backbone.pos_embed"                : r"embeddings.position_embeddings.weight",
    r"network.encoder.backbone.patch_embed.proj"         : r"embeddings.patch_embeddings.projection",

    # Encoder Block
    r"network.encoder.backbone.blocks.(\d+).norm1"       : r"layers.\1.norm1",
    r"network.encoder.backbone.blocks.(\d+).attn.proj"   : r"layers.\1.attention.out_proj",
    r"network.encoder.backbone.blocks.(\d+).ls1.gamma"   : r"layers.\1.layer_scale1.lambda1",
    r"network.encoder.backbone.blocks.(\d+).norm2"       : r"layers.\1.norm2",
    r"network.encoder.backbone.blocks.(\d+).ls2.gamma"   : r"layers.\1.layer_scale2.lambda1",
    r"network.encoder.backbone.blocks.(\d+).attn"        : r"layers.\1.attention",

    # Others
    r"network.q.weight"                                  : r"query.weight",
    r"network.class_head"                                : r"class_predictor",
    r"network.upscale.(\d+).conv1"                       : r"upscale_block.block.\1.conv1",
    r"network.upscale.(\d+).conv2"                       : r"upscale_block.block.\1.conv2",
    r"network.upscale.(\d+).norm"                        : r"upscale_block.block.\1.layernorm2d",
    r"network.mask_head.0"                               : r"mask_head.fc1",
    r"network.mask_head.2"                               : r"mask_head.fc2",
    r"network.mask_head.4"                               : r"mask_head.fc3",
    r"network.encoder.backbone.norm"                     : r"layernorm",
    r"network.attn_mask_probs"                           : r"attn_mask_probs",
}
# fmt: on

# Mappings for MLP layers, depending on the type of MLP used in ckpts.
MLP_MAPPINGS = {
    "swiglu_ffn": {
        r"network.encoder.backbone.blocks.(\d+).mlp.fc1": r"layers.\1.mlp.weights_in",
        r"network.encoder.backbone.blocks.(\d+).mlp.fc2": r"layers.\1.mlp.weights_out",
    },
    "vanilla_mlp": {
        r"network.encoder.backbone.blocks.(\d+).mlp": r"layers.\1.mlp",
    },
}


def convert_old_keys_to_new_keys(state_dict):
    keys_as_text = "\n".join(state_dict.keys())
    new_keys_as_text = keys_as_text
    for old, repl in MAPPINGS.items():
        if repl is None:
            new_keys_as_text = re.sub(old, "", new_keys_as_text)
        else:
            new_keys_as_text = re.sub(old, repl, new_keys_as_text)
    output_dict = dict(zip(keys_as_text.split("\n"), new_keys_as_text.split("\n")))
    return output_dict


def split_qkv_tensor(key, tensor):
    """Splits a qkv tensor into separate q, k, v tensors and updates the key accordingly."""

    new_keys = ["q_proj", "k_proj", "v_proj"]
    split_size = tensor.shape[0] // 3
    split_tensors = torch.split(tensor, split_size, dim=0)

    return {key.replace("qkv", new_key): split_tensors[i] for i, new_key in enumerate(new_keys)}


def convert_state_dict_to_hf(state_dict):
    """Convert state dict keys to HF format."""
    conversion_dict = convert_old_keys_to_new_keys(state_dict)
    converted_state_dict = {}

    for old_key, new_key in conversion_dict.items():
        if new_key:
            if "qkv" in new_key:  # Detect merged attention keys and split them.
                qkv_split_dict = split_qkv_tensor(new_key, state_dict[old_key])
                converted_state_dict.update(qkv_split_dict)
            else:
                converted_state_dict[new_key] = state_dict[old_key]

    for i in [
        "network.encoder.pixel_mean",
        "network.encoder.pixel_std",
    ]:
        converted_state_dict.pop(i)

    # Embeddings will not have initial dimension
    pos_embed_key = "embeddings.position_embeddings.weight"
    converted_state_dict[pos_embed_key] = converted_state_dict[pos_embed_key].squeeze(0)

    return converted_state_dict


def ensure_model_downloaded(
    repo_id: Optional[str] = None, revision: Optional[str] = None, local_dir: Optional[str] = None
) -> str:
    """
    Ensures model files are downloaded locally, downloads them if not.
    Returns path to local files.

    Args:
        repo_id: The Hugging Face model repo ID (required if local_dir not provided)
        revision: Optional git revision to use
        local_dir: Optional local directory path where model files should be stored/found
    """
    if local_dir is not None:
        if os.path.exists(local_dir):
            print(f"Using provided local directory: {local_dir}")
        else:
            # Create the local directory if it doesn't exist
            os.makedirs(local_dir, exist_ok=True)
            print(f"Created local directory: {local_dir}")

    if repo_id is None:
        raise ValueError("Either repo_id or local_dir must be provided")

    print(f"Ensuring {repo_id} (revision: {revision or 'latest'}) is downloaded...")

    try:
        # First try to find files locally
        download_dir = snapshot_download(repo_id, revision=revision, local_files_only=True, local_dir=local_dir)
        print(f"Found model files locally at {download_dir}")
        return download_dir
    except Exception:
        # If files not found locally, download them
        print(f"Downloading model files for {repo_id}...")
        download_dir = snapshot_download(repo_id, revision=revision, local_files_only=False, local_dir=local_dir)
        print(f"Downloaded model files to {download_dir}")
        return download_dir


def load_model_state_dict(input_path: str) -> dict:
    """
    Load model state dict, handling both single and sharded files.
    """
    index_path = os.path.join(input_path, "pytorch_model.bin.index.json")
    single_file_path = os.path.join(input_path, "pytorch_model.bin")

    # Check if we have a sharded model
    if os.path.exists(index_path):
        print("Loading sharded model...")
        state_dict = {}
        with open(index_path, "r") as f:
            index = json.load(f)

        # Get unique shard files and load each one only once
        unique_shard_files = sorted(set(index["weight_map"].values()))
        for shard_file in unique_shard_files:
            print(f"Loading shard {shard_file}...")
            shard_path = os.path.join(input_path, shard_file)
            shard_dict = torch.load(shard_path, map_location="cpu")
            state_dict.update(shard_dict)

        return state_dict

    # Single file model
    elif os.path.exists(single_file_path):
        print("Loading single file model...")
        return torch.load(single_file_path, map_location="cpu")

    else:
        raise ValueError(f"No model files found in {input_path}")


def convert_model(
    repo_id=None,
    local_dir=None,
    output_dir=None,
    output_hub_path=None,
    safe_serialization=True,
    revision=None,
):
    """Convert and save the model weights, processor, and configuration."""
    if output_dir is None and output_hub_path is None:
```

*Note: Showing first 200 lines of 341 total lines. See original file for complete content.*

## High-Level Overview

This file `convert_eomt_to_hf.py` is located at `src/transformers/models/eomt` in the Hugging Face Transformers repository.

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
- `import re`
- `from typing import Optional`
- `import torch`
- `from accelerate import init_empty_weights`
- `from huggingface_hub import snapshot_download`
- `from transformers import EomtConfig, EomtForUniversalSegmentation, EomtImageProcessorFast`

These imports indicate dependencies on other modules and libraries.

### Functions Defined

This file defines the following functions:

- **`convert_old_keys_to_new_keys()`**: Function providing specific functionality
- **`split_qkv_tensor()`**: Function providing specific functionality
- **`convert_state_dict_to_hf()`**: Function providing specific functionality
- **`ensure_model_downloaded()`**: Function providing specific functionality
- **`load_model_state_dict()`**: Function providing specific functionality
- **`convert_model()`**: Function providing specific functionality
- **`main()`**: Function providing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from src.transformers.models.eomt.convert_eomt_to_hf import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `src/transformers/models/eomt/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 341
- **File Size**: 12,483 bytes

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
4. Verify code coverage with: `pytest --cov=convert_eomt_to_hf`

## Related Files

- See `src/transformers/models/eomt/index.md` for an index of related files in this folder
- See `src/transformers/models/eomt/doc.md` for folder-level documentation
- See `src/transformers/models/eomt/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`convert_eomt_to_hf.py_kw.md`](./convert_eomt_to_hf.py_kw.md)
- **Original source**: `../../src/transformers/models/eomt/convert_eomt_to_hf.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
