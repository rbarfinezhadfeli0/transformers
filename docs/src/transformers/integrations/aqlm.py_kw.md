# Keywords: aqlm.py

**File**: `src/transformers/integrations/aqlm.py`
**Keywords extracted**: 28

---

## Keyword Index

### `ACCELERATE_MIN_VERSION`

Occurrences: 2

Context: ...age Model) integration file"  from ..utils import ACCELERATE_MIN_VERSION, is_accelerate_available, is_aqlm_available, is_t...

[View in documentation](aqlm.py_docs.md)

### `AqlmConfig`

Occurrences: 1

Context: ...n.Module` instance.         quantization_config (`AqlmConfig`):             The quantization config object tha...

[View in documentation](aqlm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](aqlm.py_docs.md)

### `QuantizedLinear`

Occurrences: 2

Context: ...te import init_empty_weights     from aqlm import QuantizedLinear      for name, module in model.named_children(): ...

[View in documentation](aqlm.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ..."""     if not is_aqlm_available():         raise ValueError("AQLM is not available. Please install it with `p...

[View in documentation](aqlm.py_docs.md)

### `accelerate`

Occurrences: 3

Context: ... the given model with AQLM quantized layers.     `accelerate` is needed to use this method. Returns the conver...

[View in documentation](aqlm.py_docs.md)

### `aqlm`

Occurrences: 2

Context: ...ot available. Please install it with `pip install aqlm[cpu,gpu]`")      if not is_accelerate_available()...

[View in documentation](aqlm.py_docs.md)

### `current_key_name`

Occurrences: 9

Context: ...one,     linear_weights_not_to_quantize=None,     current_key_name=None,     has_been_replaced=False, ):     """    ...

[View in documentation](aqlm.py_docs.md)

### `has_been_replaced`

Occurrences: 7

Context: ..._to_quantize=None,     current_key_name=None,     has_been_replaced=False, ):     """     Public method that recursiv...

[View in documentation](aqlm.py_docs.md)

### `in_features`

Occurrences: 3

Context: ...   with init_empty_weights():                     in_features = module.in_features                     out_feat...

[View in documentation](aqlm.py_docs.md)

### `in_group_size`

Occurrences: 2

Context: ...=module.bias is not None,                         in_group_size=quantization_config.in_group_size,               ...

[View in documentation](aqlm.py_docs.md)

### `init_empty_weights`

Occurrences: 2

Context: ..._not_to_quantize = []      from accelerate import init_empty_weights     from aqlm import QuantizedLinear      for nam...

[View in documentation](aqlm.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ...ile"  from ..utils import ACCELERATE_MIN_VERSION, is_accelerate_available, is_aqlm_available, is_torch_available   if is_to...

[View in documentation](aqlm.py_docs.md)

### `is_aqlm_available`

Occurrences: 2

Context: ... ACCELERATE_MIN_VERSION, is_accelerate_available, is_aqlm_available, is_torch_available   if is_torch_available():   ...

[View in documentation](aqlm.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...SION, is_accelerate_available, is_aqlm_available, is_torch_available   if is_torch_available():     import torch.nn as...

[View in documentation](aqlm.py_docs.md)

### `linear_weights_not_to_quantize`

Occurrences: 8

Context: ...ear(     model,     quantization_config=None,     linear_weights_not_to_quantize=None,     current_key_name=None,     has_been_rep...

[View in documentation](aqlm.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...onvert. If a parameter path is in the list (e.g. `lm_head.weight`), the corresponding module will not be   ...

[View in documentation](aqlm.py_docs.md)

### `named_children`

Occurrences: 1

Context: ...rt QuantizedLinear      for name, module in model.named_children():         if current_key_name is None:          ...

[View in documentation](aqlm.py_docs.md)

### `nbits_per_codebook`

Occurrences: 2

Context: ...ion_config.num_codebooks,                         nbits_per_codebook=quantization_config.nbits_per_codebook,          ...

[View in documentation](aqlm.py_docs.md)

### `num_codebooks`

Occurrences: 2

Context: ...on_config.out_group_size,                         num_codebooks=quantization_config.num_codebooks,               ...

[View in documentation](aqlm.py_docs.md)

### `out_features`

Occurrences: 3

Context: ...features = module.in_features                     out_features = module.out_features                      model....

[View in documentation](aqlm.py_docs.md)

### `out_group_size`

Occurrences: 2

Context: ...ion_config.in_group_size,                         out_group_size=quantization_config.out_group_size,              ...

[View in documentation](aqlm.py_docs.md)

### `quantization_config`

Occurrences: 8

Context: ...nn   def replace_with_aqlm_linear(     model,     quantization_config=None,     linear_weights_not_to_quantize=None,   ...

[View in documentation](aqlm.py_docs.md)

### `replace_with_aqlm_linear`

Occurrences: 2

Context: ...orch_available():     import torch.nn as nn   def replace_with_aqlm_linear(     model,     quantization_config=None,     lin...

[View in documentation](aqlm.py_docs.md)

### `requires_grad_`

Occurrences: 1

Context: ...d errors                     model._modules[name].requires_grad_(False)         if len(list(module.children())) > ...

[View in documentation](aqlm.py_docs.md)

### `source_cls`

Occurrences: 1

Context: ...ht later                     model._modules[name].source_cls = type(module)                     # Force requir...

[View in documentation](aqlm.py_docs.md)

### `torch.nn`

Occurrences: 3

Context: ...h_available   if is_torch_available():     import torch.nn as nn   def replace_with_aqlm_linear(     model, ...

[View in documentation](aqlm.py_docs.md)

