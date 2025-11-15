# Keywords: conversion_mapping.py

**File**: `src/transformers/conversion_mapping.py`
**Keywords extracted**: 32

---

## Keyword Index

### `.utils`

Occurrences: 1

Context: ...       ),         ],     }     if hasattr(torch.nn.utils.parametrizations, "weight_norm"):         mapping...

[View in documentation](conversion_mapping.py_docs.md)

### `Concatenate`

Occurrences: 4

Context: ... import deepcopy  from .core_model_loading import Concatenate, MergeModulelist, WeightConverter from .utils imp...

[View in documentation](conversion_mapping.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright (C) 2025 the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](conversion_mapping.py_docs.md)

### `LayerNorm`

Occurrences: 4

Context: ...    WeightConverter(                 source_keys="LayerNorm.gamma",                 target_keys="LayerNorm.we...

[View in documentation](conversion_mapping.py_docs.md)

### `MergeModulelist`

Occurrences: 5

Context: ...opy  from .core_model_loading import Concatenate, MergeModulelist, WeightConverter from .utils import is_torch_avai...

[View in documentation](conversion_mapping.py_docs.md)

### `WeightConverter`

Occurrences: 13

Context: ...odel_loading import Concatenate, MergeModulelist, WeightConverter from .utils import is_torch_available   if is_tor...

[View in documentation](conversion_mapping.py_docs.md)

### `_build_checkpoint_conversion_mapping`

Occurrences: 2

Context: ...  if is_torch_available():     import torch   def _build_checkpoint_conversion_mapping():     mapping = {         "mixtral": [          ...

[View in documentation](conversion_mapping.py_docs.md)

### `block_sparse_moe`

Occurrences: 4

Context: ...               source_keys=[                     "block_sparse_moe.experts.*.w1.weight",                     "block_...

[View in documentation](conversion_mapping.py_docs.md)

### `copy`

Occurrences: 18

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](conversion_mapping.py_docs.md)

### `core_model_loading`

Occurrences: 1

Context: ...er the License.  from copy import deepcopy  from .core_model_loading import Concatenate, MergeModulelist, WeightConver...

[View in documentation](conversion_mapping.py_docs.md)

### `deepcopy`

Occurrences: 2

Context: ... limitations under the License.  from copy import deepcopy  from .core_model_loading import Concatenate, Mer...

[View in documentation](conversion_mapping.py_docs.md)

### `down_proj`

Occurrences: 3

Context: ...      ],                 target_keys="mlp.experts.down_proj",  # target key gets the list of two tensors     ...

[View in documentation](conversion_mapping.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ... source_keys=[                     "mlp.experts.*.gate_proj.weight",                     "mlp.experts.*.up_pr...

[View in documentation](conversion_mapping.py_docs.md)

### `gate_up`

Occurrences: 1

Context: ...s has 2 tensors, gate and up, we concat them into gate_up                 ],  # we want the loading to add ...

[View in documentation](conversion_mapping.py_docs.md)

### `gate_up_proj`

Occurrences: 2

Context: ... tensors                 target_keys="mlp.experts.gate_up_proj",  # target key gets the list of two tensors     ...

[View in documentation](conversion_mapping.py_docs.md)

### `get_checkpoint_conversion_mapping`

Occurrences: 1

Context: ..._checkpoint_conversion_mapping_cache = None   def get_checkpoint_conversion_mapping(model_type):     global _checkpoint_conversion_ma...

[View in documentation](conversion_mapping.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...rgeModulelist, WeightConverter from .utils import is_torch_available   if is_torch_available():     import torch   def...

[View in documentation](conversion_mapping.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...            #     ["self_attn.q_proj", "self_attn.k_proj", "self_attn.v_proj"],             #     "self_at...

[View in documentation](conversion_mapping.py_docs.md)

### `long_cat_flash`

Occurrences: 1

Context: ...m2_moe"] = mapping["mixtral"].copy()     mapping["long_cat_flash"] = mapping["qwen2_moe"].copy()     mapping["qwen...

[View in documentation](conversion_mapping.py_docs.md)

### `model_type`

Occurrences: 2

Context: ...he = None   def get_checkpoint_conversion_mapping(model_type):     global _checkpoint_conversion_mapping_cache...

[View in documentation](conversion_mapping.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ... # WeightConverter(             #     ["self_attn.q_proj", "self_attn.k_proj", "self_attn.v_proj"],       ...

[View in documentation](conversion_mapping.py_docs.md)

### `qkv_proj`

Occurrences: 1

Context: ..."self_attn.v_proj"],             #     "self_attn.qkv_proj",             #     operations=[Concatenate(dim=0...

[View in documentation](conversion_mapping.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...           # WeightConverter(             #     ["self_attn.q_proj", "self_attn.k_proj", "self_attn.v_proj"],...

[View in documentation](conversion_mapping.py_docs.md)

### `source_keys`

Occurrences: 10

Context: ...": [             WeightConverter(                 source_keys=[                     "block_sparse_moe.experts.*...

[View in documentation](conversion_mapping.py_docs.md)

### `target_keys`

Occurrences: 10

Context: ...llect a list of a list of tensors                 target_keys="mlp.experts.gate_up_proj",  # target key gets th...

[View in documentation](conversion_mapping.py_docs.md)

### `torch`

Occurrences: 2

Context: ...h_available   if is_torch_available():     import torch   def _build_checkpoint_conversion_mapping():    ...

[View in documentation](conversion_mapping.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ..._proj.weight",                     "mlp.experts.*.up_proj.weight",                 ],                 targe...

[View in documentation](conversion_mapping.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...self_attn.q_proj", "self_attn.k_proj", "self_attn.v_proj"],             #     "self_attn.qkv_proj",       ...

[View in documentation](conversion_mapping.py_docs.md)

### `weight_g`

Occurrences: 2

Context: ...    WeightConverter(                 source_keys="weight_g",                 target_keys="parametrizations.w...

[View in documentation](conversion_mapping.py_docs.md)

### `weight_norm`

Occurrences: 1

Context: ...     if hasattr(torch.nn.utils.parametrizations, "weight_norm"):         mapping["legacy"] += [             Wei...

[View in documentation](conversion_mapping.py_docs.md)

### `weight_v`

Occurrences: 2

Context: ...    WeightConverter(                 source_keys="weight_v",                 target_keys="parametrizations.w...

[View in documentation](conversion_mapping.py_docs.md)

