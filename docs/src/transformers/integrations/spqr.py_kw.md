# Keywords: spqr.py

**File**: `src/transformers/integrations/spqr.py`
**Keywords extracted**: 34

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](spqr.py_docs.md)

### `QuantizedLinear`

Occurrences: 2

Context: ..._spqr_available():         from spqr_quant import QuantizedLinear      for name, module in model.named_children(): ...

[View in documentation](spqr.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...f not shapes_valid:                         raise ValueError(                             f"The SpQR quantizat...

[View in documentation](spqr.py_docs.md)

### `accelerate`

Occurrences: 2

Context: ... the given model with SpQR quantized layers.     `accelerate` is needed to use this method. Returns the conver...

[View in documentation](spqr.py_docs.md)

### `col_vals`

Occurrences: 2

Context: ..._keys                         and f"{tensor_name}.col_vals.shape" in shapes_keys                         and...

[View in documentation](spqr.py_docs.md)

### `col_vals_shape`

Occurrences: 3

Context: ...sor_name}.row_offsets.shape"]                     col_vals_shape = shapes[f"{tensor_name}.col_vals.shape"]        ...

[View in documentation](spqr.py_docs.md)

### `create_placehodler`

Occurrences: 1

Context: ...           model._modules[name] = QuantizedLinear.create_placehodler(                         rows=out_features,      ...

[View in documentation](spqr.py_docs.md)

### `current_key_name`

Occurrences: 10

Context: ...config=None,     modules_to_not_convert=None,     current_key_name=None,     has_been_replaced=False, ):     """    ...

[View in documentation](spqr.py_docs.md)

### `dense_weights`

Occurrences: 2

Context: ...valid = (                         f"{tensor_name}.dense_weights.shape" in shapes_keys                         and...

[View in documentation](spqr.py_docs.md)

### `dense_weights_shape`

Occurrences: 3

Context: ...."                         )                      dense_weights_shape = shapes[f"{tensor_name}.dense_weights.shape"]   ...

[View in documentation](spqr.py_docs.md)

### `has_been_replaced`

Occurrences: 7

Context: ..._not_convert=None,     current_key_name=None,     has_been_replaced=False, ):     """     Public method that recursiv...

[View in documentation](spqr.py_docs.md)

### `in_features`

Occurrences: 3

Context: ...tensor_name}.in_perm.shape"]                      in_features = module.in_features                     out_feat...

[View in documentation](spqr.py_docs.md)

### `in_perm`

Occurrences: 2

Context: ..._keys                         and f"{tensor_name}.in_perm.shape" in shapes_keys                     )      ...

[View in documentation](spqr.py_docs.md)

### `in_perm_shape`

Occurrences: 3

Context: ...tensor_name}.col_vals.shape"]                     in_perm_shape = shapes[f"{tensor_name}.in_perm.shape"]         ...

[View in documentation](spqr.py_docs.md)

### `init_empty_weights`

Occurrences: 2

Context: ...erate_available():         from accelerate import init_empty_weights     if is_spqr_available():         from spqr_qua...

[View in documentation](spqr.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ...sentation) integration file"  from ..utils import is_accelerate_available, is_spqr_available, is_torch_available   if is_to...

[View in documentation](spqr.py_docs.md)

### `is_spqr_available`

Occurrences: 2

Context: ...le"  from ..utils import is_accelerate_available, is_spqr_available, is_torch_available   if is_torch_available():   ...

[View in documentation](spqr.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...mport is_accelerate_available, is_spqr_available, is_torch_available   if is_torch_available():     import torch.nn as...

[View in documentation](spqr.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...onvert. If a parameter path is in the list (e.g. `lm_head.weight`), the corresponding module will not be   ...

[View in documentation](spqr.py_docs.md)

### `modules_to_not_convert`

Occurrences: 8

Context: ...ear(     model,     quantization_config=None,     modules_to_not_convert=None,     current_key_name=None,     has_been_rep...

[View in documentation](spqr.py_docs.md)

### `named_children`

Occurrences: 1

Context: ...rt QuantizedLinear      for name, module in model.named_children():         if current_key_name is None:          ...

[View in documentation](spqr.py_docs.md)

### `out_features`

Occurrences: 3

Context: ...features = module.in_features                     out_features = module.out_features                      model....

[View in documentation](spqr.py_docs.md)

### `quantization_config`

Occurrences: 8

Context: ...nn   def replace_with_spqr_linear(     model,     quantization_config=None,     modules_to_not_convert=None,     curren...

[View in documentation](spqr.py_docs.md)

### `replace_with_spqr_linear`

Occurrences: 2

Context: ...orch_available():     import torch.nn as nn   def replace_with_spqr_linear(     model,     quantization_config=None,     mod...

[View in documentation](spqr.py_docs.md)

### `requires_grad_`

Occurrences: 1

Context: ...d errors                     model._modules[name].requires_grad_(False)             else:                 pass    ...

[View in documentation](spqr.py_docs.md)

### `row_offsets`

Occurrences: 2

Context: ..._keys                         and f"{tensor_name}.row_offsets.shape" in shapes_keys                         and...

[View in documentation](spqr.py_docs.md)

### `row_offsets_shape`

Occurrences: 3

Context: ...r_name}.dense_weights.shape"]                     row_offsets_shape = shapes[f"{tensor_name}.row_offsets.shape"]     ...

[View in documentation](spqr.py_docs.md)

### `shapes_keys`

Occurrences: 5

Context: ... = quantization_config.shapes                     shapes_keys = shapes.keys()                      shapes_valid...

[View in documentation](spqr.py_docs.md)

### `shapes_valid`

Occurrences: 2

Context: ... shapes_keys = shapes.keys()                      shapes_valid = (                         f"{tensor_name}.dense...

[View in documentation](spqr.py_docs.md)

### `source_cls`

Occurrences: 1

Context: ...ht later                     model._modules[name].source_cls = type(module)                     # Force requir...

[View in documentation](spqr.py_docs.md)

### `spqr_quant`

Occurrences: 1

Context: ..._weights     if is_spqr_available():         from spqr_quant import QuantizedLinear      for name, module in m...

[View in documentation](spqr.py_docs.md)

### `tensor_name`

Occurrences: 10

Context: ...   with init_empty_weights():                     tensor_name = ".".join(current_key_name)                     ...

[View in documentation](spqr.py_docs.md)

### `torch.nn`

Occurrences: 3

Context: ...h_available   if is_torch_available():     import torch.nn as nn   def replace_with_spqr_linear(     model, ...

[View in documentation](spqr.py_docs.md)

