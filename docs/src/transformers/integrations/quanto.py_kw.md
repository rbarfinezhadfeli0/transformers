# Keywords: quanto.py

**File**: `src/transformers/integrations/quanto.py`
**Keywords extracted**: 26

---

## Keyword Index

### `AqlmConfig`

Occurrences: 1

Context: ...n.Module` instance.         quantization_config (`AqlmConfig`, defaults to `None`):             The quantizati...

[View in documentation](quanto.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](quanto.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...                 elif isinstance(module, torch.nn.LayerNorm):                     if quantization_config.acti...

[View in documentation](quanto.py_docs.md)

### `QLayerNorm`

Occurrences: 2

Context: ...o_available():         from optimum.quanto import QLayerNorm, QLinear, qfloat8, qint2, qint4, qint8      w_map...

[View in documentation](quanto.py_docs.md)

### `a_mapping`

Occurrences: 3

Context: ... "int8": qint8, "int4": qint4, "int2": qint2}     a_mapping = {None: None, "float8": qfloat8, "int8": qint8} ...

[View in documentation](quanto.py_docs.md)

### `accelerate`

Occurrences: 1

Context: ...hould not be passed by the user.     """     from accelerate import init_empty_weights      if is_optimum_quan...

[View in documentation](quanto.py_docs.md)

### `current_key_name`

Occurrences: 9

Context: ...config=None,     modules_to_not_convert=None,     current_key_name=None,     has_been_replaced=False, ):     """    ...

[View in documentation](quanto.py_docs.md)

### `elementwise_affine`

Occurrences: 1

Context: ...   module.eps,                             module.elementwise_affine,                             module.bias is not N...

[View in documentation](quanto.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...h_available():     import torch  logger = logging.get_logger(__name__)   def replace_with_quanto_layers(     m...

[View in documentation](quanto.py_docs.md)

### `has_been_replaced`

Occurrences: 8

Context: ..._not_convert=None,     current_key_name=None,     has_been_replaced=False, ):     """     Public method that recursiv...

[View in documentation](quanto.py_docs.md)

### `in_features`

Occurrences: 2

Context: ..._modules[name] = QLinear(                         in_features=module.in_features,                         out_f...

[View in documentation](quanto.py_docs.md)

### `init_empty_weights`

Occurrences: 2

Context: ...d by the user.     """     from accelerate import init_empty_weights      if is_optimum_quanto_available():         fr...

[View in documentation](quanto.py_docs.md)

### `is_optimum_quanto_available`

Occurrences: 2

Context: ...mitations under the License.  from ..utils import is_optimum_quanto_available, is_torch_available, logging   if is_torch_availa...

[View in documentation](quanto.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ... from ..utils import is_optimum_quanto_available, is_torch_available, logging   if is_torch_available():     import to...

[View in documentation](quanto.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...t convert. If a module name is in the list (e.g. `lm_head`), it will not be             converted.         ...

[View in documentation](quanto.py_docs.md)

### `modules_to_not_convert`

Occurrences: 7

Context: ...ers(     model,     quantization_config=None,     modules_to_not_convert=None,     current_key_name=None,     has_been_rep...

[View in documentation](quanto.py_docs.md)

### `named_children`

Occurrences: 1

Context: ...o_not_convert = []      for name, module in model.named_children():         if current_key_name is None:          ...

[View in documentation](quanto.py_docs.md)

### `normalized_shape`

Occurrences: 1

Context: ... = QLayerNorm(                             module.normalized_shape,                             module.eps,         ...

[View in documentation](quanto.py_docs.md)

### `optimum.quanto`

Occurrences: 1

Context: ...   if is_optimum_quanto_available():         from optimum.quanto import QLayerNorm, QLinear, qfloat8, qint2, qint4...

[View in documentation](quanto.py_docs.md)

### `out_features`

Occurrences: 2

Context: ...tures=module.in_features,                         out_features=module.out_features,                         bias...

[View in documentation](quanto.py_docs.md)

### `quantization_config`

Occurrences: 8

Context: ...   def replace_with_quanto_layers(     model,     quantization_config=None,     modules_to_not_convert=None,     curren...

[View in documentation](quanto.py_docs.md)

### `replace_with_quanto_layers`

Occurrences: 2

Context: ...orch  logger = logging.get_logger(__name__)   def replace_with_quanto_layers(     model,     quantization_config=None,     mod...

[View in documentation](quanto.py_docs.md)

### `requires_grad_`

Occurrences: 1

Context: ...       )                     model._modules[name].requires_grad_(False)                     has_been_replaced = Tr...

[View in documentation](quanto.py_docs.md)

### `torch`

Occurrences: 5

Context: ...le, logging   if is_torch_available():     import torch  logger = logging.get_logger(__name__)   def repl...

[View in documentation](quanto.py_docs.md)

### `w_mapping`

Occurrences: 2

Context: ...rNorm, QLinear, qfloat8, qint2, qint4, qint8      w_mapping = {"float8": qfloat8, "int8": qint8, "int4": qint...

[View in documentation](quanto.py_docs.md)

