# Documentation for `src/transformers/models/glm4v/convert_glm4v_mgt_weights_to_hf.py`

## File Metadata

- **Full Path**: `src/transformers/models/glm4v/convert_glm4v_mgt_weights_to_hf.py`
- **File Size**: 32,376 bytes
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


def _build_neox_to_llama_perm(rotary_dim: int) -> torch.Tensor:
    half = rotary_dim // 2
    perm = torch.empty(rotary_dim, dtype=torch.long)
    perm[0::2] = torch.arange(0, half)
    perm[1::2] = torch.arange(half, rotary_dim)
    return perm


def _apply_rope_permute(q_or_k: torch.Tensor, blocks: int, head_dim: int, rotary_dim: int, neox_to_llama: bool = True):
    if rotary_dim == 0:
        return q_or_k

    if neox_to_llama:
        perm = _build_neox_to_llama_perm(rotary_dim).to(q_or_k.device)
    else:
        perm = torch.empty(rotary_dim, dtype=torch.long, device=q_or_k.device)
        half = rotary_dim // 2
        perm[0::2] = torch.arange(0, half, device=q_or_k.device)
        perm[1::2] = torch.arange(half, rotary_dim, device=q_or_k.device)
        inv = torch.empty_like(perm)
        inv[perm] = torch.arange(rotary_dim, device=q_or_k.device)
        perm = inv

    if q_or_k.dim() == 2:
        h = q_or_k.view(blocks, head_dim, -1)
        h[:, :rotary_dim, ...] = h[:, perm, ...]
        return h.reshape(q_or_k.shape)
    else:
        h = q_or_k.view(blocks, head_dim)
        h[:, :rotary_dim] = h[:, perm]
        return h.reshape(q_or_k.shape)


def merge_qkv(
    sd_list,
    original_tp,
    num_attention_heads,
    multi_query_group_num,
    attention_dim,
    interleaved_qkv,
    convert_neox_to_llama: bool = True,
):
    rotary_dim = attention_dim // 2
    group_size = (num_attention_heads // multi_query_group_num + 2) * attention_dim
    q_chunks, k_chunks, v_chunks = [], [], []

    for sd in sd_list:
        if interleaved_qkv:
            shape = sd.shape
            x = sd.view((multi_query_group_num // original_tp, group_size) + shape[1:])
            q_, k_, v_ = x.split(
                [
                    (num_attention_heads // multi_query_group_num) * attention_dim,
                    attention_dim,
                    attention_dim,
                ],
                dim=1,
            )
            q_chunks.append(q_.reshape((-1,) + shape[1:]).clone())
            k_chunks.append(k_.reshape((-1,) + shape[1:]).clone())
            v_chunks.append(v_.reshape((-1,) + shape[1:]).clone())
        else:
            q_, k_, v_ = sd.split(
                [
                    num_attention_heads * attention_dim // original_tp,
                    multi_query_group_num * attention_dim // original_tp,
                    multi_query_group_num * attention_dim // original_tp,
                ],
                dim=0,
            )
            q_chunks.append(q_.clone())
            k_chunks.append(k_.clone())
            v_chunks.append(v_.clone())

    q = torch.cat(q_chunks, dim=0)
    k = torch.cat(k_chunks, dim=0)
    v = torch.cat(v_chunks, dim=0)

    if convert_neox_to_llama and rotary_dim > 0:
        q = _apply_rope_permute(q, num_attention_heads, attention_dim, rotary_dim, neox_to_llama=True)
        k = _apply_rope_permute(k, multi_query_group_num, attention_dim, rotary_dim, neox_to_llama=True)

    return q, k, v


def merge_qkv_vit(sd_list, original_tp, num_attention_heads, multi_query_group_num, attention_dim):
    group_size = (num_attention_heads // multi_query_group_num + 2) * attention_dim
    q, k, v = [], [], []
    for sd in sd_list:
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
```

*Note: Showing first 200 lines of 755 total lines. See original file for complete content.*

## High-Level Overview

This file `convert_glm4v_mgt_weights_to_hf.py` is located at `src/transformers/models/glm4v` in the Hugging Face Transformers repository.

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
- **`_build_neox_to_llama_perm()`**: Function providing specific functionality
- **`_apply_rope_permute()`**: Function providing specific functionality
- **`merge_qkv()`**: Function providing specific functionality
- **`merge_qkv_vit()`**: Function providing specific functionality
- **`merge_glu()`**: Function providing specific functionality
- **`merge_glu_vit()`**: Function providing specific functionality
- **`split_glu()`**: Function providing specific functionality
- **`merge_tensors()`**: Function providing specific functionality
- **`save_sharded_model()`**: Function providing specific functionality
- **`merge_tp_weights()`**: Function providing specific functionality
- **`parse_args()`**: Function providing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from src.transformers.models.glm4v.convert_glm4v_mgt_weights_to_hf import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `src/transformers/models/glm4v/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 755
- **File Size**: 32,376 bytes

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
4. Verify code coverage with: `pytest --cov=convert_glm4v_mgt_weights_to_hf`

## Related Files

- See `src/transformers/models/glm4v/index.md` for an index of related files in this folder
- See `src/transformers/models/glm4v/doc.md` for folder-level documentation
- See `src/transformers/models/glm4v/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`convert_glm4v_mgt_weights_to_hf.py_kw.md`](./convert_glm4v_mgt_weights_to_hf.py_kw.md)
- **Original source**: `../../src/transformers/models/glm4v/convert_glm4v_mgt_weights_to_hf.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
