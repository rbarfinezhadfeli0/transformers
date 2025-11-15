# Documentation for `src/transformers/models/glm4v_moe/convert_glm4v_moe_mgt_weights_to_hf.py`

## File Metadata

- **Full Path**: `src/transformers/models/glm4v_moe/convert_glm4v_moe_mgt_weights_to_hf.py`
- **File Size**: 33,202 bytes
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

import argparse
import json
import os
import pickle
import re
from pathlib import Path

import torch
from safetensors.torch import save_file


# Avoid Using Megatron Lib
class UnpicklerWrapper(pickle.Unpickler):
    def find_class(self, mod_name, name):
        class DummyClass:
            def __init__(self, *args, **kwargs):
                pass

        if mod_name.startswith("megatron") or mod_name.startswith("glm") or mod_name.startswith("__main__"):
            return DummyClass
        return super().find_class(mod_name, name)


pickle.Unpickler = UnpicklerWrapper


def dict_access_multi(a_dict, keys):
    if len(keys) == 0:
        return a_dict
    return dict_access_multi(a_dict[keys[0]], keys[1:])


def merge_qkv(
    sd_list,
    original_tp,
    num_attention_heads,
    multi_query_group_num,
    attention_dim,
    interleaved_qkv,
):
    group_size = (num_attention_heads // multi_query_group_num + 2) * attention_dim
    q, k, v = [], [], []
    for sd in sd_list:
        if interleaved_qkv:
            shape = sd.shape
            q_, k_, v_ = sd.view((multi_query_group_num // original_tp, group_size) + (shape[1:])).split(
                [
                    (num_attention_heads // multi_query_group_num * attention_dim),
                    attention_dim,
                    attention_dim,
                ],
                dim=1,
            )
            q_ = q_.reshape((-1,) + (shape[1:]))
            k_ = k_.reshape((-1,) + (shape[1:]))
            v_ = v_.reshape((-1,) + (shape[1:]))
        else:
            q_, k_, v_ = sd.split(
                [
                    num_attention_heads * attention_dim // original_tp,
                    multi_query_group_num * attention_dim // original_tp,
                    multi_query_group_num * attention_dim // original_tp,
                ],
                dim=0,
            )

        q.append(q_.clone())
        k.append(k_.clone())
        v.append(v_.clone())
    q = torch.cat(q, dim=0)
    k = torch.cat(k, dim=0)
    v = torch.cat(v, dim=0)

    return q, k, v


def merge_glu(sd_list):
    return torch.cat(
        [sd.chunk(dim=0, chunks=2)[0].clone() for sd in sd_list]
        + [sd.chunk(dim=0, chunks=2)[1].clone() for sd in sd_list],
        dim=0,
    )


def merge_glu_vit(sd_list, original_tp=None):
    if not isinstance(sd_list, list):
        sd_list = [sd_list]
    gate_proj = torch.cat([sd.chunk(dim=0, chunks=2)[0].clone() for sd in sd_list], dim=0)
    up_proj = torch.cat([sd.chunk(dim=0, chunks=2)[1].clone() for sd in sd_list], dim=0)
    return gate_proj, up_proj


def split_glu(sd, cnt, idx):
    return torch.cat(
        (
            sd.chunk(dim=0, chunks=2)[0].chunk(cnt, dim=0)[idx].clone(),
            sd.chunk(dim=0, chunks=2)[1].chunk(cnt, dim=0)[idx].clone(),
        ),
        dim=0,
    )


def find_expert_weight(input_dict, layer_num, fc1=True):
    if fc1:
        pattern = re.compile(rf"^decoder\.layers\.{layer_num}\.mlp\.experts\.linear_fc1\.weight(\d+)$")
    else:
        pattern = re.compile(rf"^decoder\.layers\.{layer_num}\.mlp\.experts\.linear_fc2\.weight(\d+)$")
    matched = []
    for key in input_dict:
        match = pattern.match(key)
        if match:
            weight_num = int(match.group(1))
            matched.append((weight_num, key))
    matched.sort(key=lambda x: x[0])

    weights = [None for _ in range(len(matched) * len(input_dict[matched[0][1]]))]
    for idx, key in matched:
        for i, weight in enumerate(input_dict[key]):
            weights[i * len(matched) + idx] = weight

    return weights


def merge_tensors(
    tp_sd,
    keys,
    original_tp,
    target_tp,
    current_tp,
    slice_dim=None,
    merge_fn=None,
):
    cnt = original_tp // target_tp
    offset = cnt * current_tp
    sd_list = [dict_access_multi(tp_sd[i + offset], keys) for i in range(cnt)]
    if slice_dim is not None:
        return torch.cat(sd_list, dim=slice_dim)
    assert merge_fn is not None
    return merge_fn(sd_list)


def save_sharded_model(state_dict, output_path, max_shard_size_gb=5, num_layers=46, vision_num_layers=24):
    os.makedirs(output_path, exist_ok=True)

    layered_dict = {}
    for layer_idx in range(num_layers):
        layer_key = f"layer_{layer_idx}"
        layered_dict[layer_key] = {}

        for key, value in state_dict.items():
            if f"model.language_model.layers.{layer_idx}." in key:
                if isinstance(value, list):
                    assert len(value) == 1, f"{key} {value}"
                    value = value[0]
                layered_dict[layer_key][key] = value

    for layer_idx in range(vision_num_layers):
        layer_key = f"visual_layer_{layer_idx}"
        layered_dict[layer_key] = {}

        for key, value in state_dict.items():
            if f"model.visual.blocks.{layer_idx}." in key:
                layered_dict[layer_key][key] = value

    layered_dict["others"] = {}
    for key, value in state_dict.items():
        if not any(f"model.language_model.layers.{i}." in key for i in range(num_layers)) and not any(
            f"model.visual.blocks.{i}." in key for i in range(vision_num_layers)
        ):
            layered_dict["others"][key] = value

    # Determine layer ordering
    layer_order = []
    for i in range(num_layers):
        layer_order.append(f"layer_{i}")
    for i in range(vision_num_layers):
        layer_order.append(f"visual_layer_{i}")
    layer_order.append("others")

    # Calculate sizes and create shards by layer
    param_sizes = {}
    shards = []
    current_shard = {}
    current_shard_size = 0
    max_shard_size_bytes = max_shard_size_gb * 1024 * 1024 * 1024
```

*Note: Showing first 200 lines of 759 total lines. See original file for complete content.*

## High-Level Overview

This file `convert_glm4v_moe_mgt_weights_to_hf.py` is located at `src/transformers/models/glm4v_moe` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import argparse`
- `import json`
- `import os`
- `import pickle`
- `import re`
- `from pathlib import Path`
- `import torch`
- `from safetensors.torch import save_file`

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`UnpicklerWrapper`**: A class implementing specific functionality

### Functions Defined

This file defines the following functions:

- **`dict_access_multi()`**: Function providing specific functionality
- **`merge_qkv()`**: Function providing specific functionality
- **`merge_glu()`**: Function providing specific functionality
- **`merge_glu_vit()`**: Function providing specific functionality
- **`split_glu()`**: Function providing specific functionality
- **`find_expert_weight()`**: Function providing specific functionality
- **`merge_tensors()`**: Function providing specific functionality
- **`save_sharded_model()`**: Function providing specific functionality
- **`merge_tp_weights()`**: Function providing specific functionality
- **`parse_args()`**: Function providing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from src.transformers.models.glm4v_moe.convert_glm4v_moe_mgt_weights_to_hf import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `src/transformers/models/glm4v_moe/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 759
- **File Size**: 33,202 bytes

For Python files, performance characteristics depend on:
- Algorithm complexity in functions
- Data structure choices
- External library dependencies
- I/O operations

Review specific functions for detailed complexity analysis.

## Security & Safety Considerations

**Potential security considerations found:**

- Use of pickle - potential arbitrary code execution risk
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
4. Verify code coverage with: `pytest --cov=convert_glm4v_moe_mgt_weights_to_hf`

## Related Files

- See `src/transformers/models/glm4v_moe/index.md` for an index of related files in this folder
- See `src/transformers/models/glm4v_moe/doc.md` for folder-level documentation
- See `src/transformers/models/glm4v_moe/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`convert_glm4v_moe_mgt_weights_to_hf.py_kw.md`](./convert_glm4v_moe_mgt_weights_to_hf.py_kw.md)
- **Original source**: `../../src/transformers/models/glm4v_moe/convert_glm4v_moe_mgt_weights_to_hf.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
