# Keywords: hqq.py

**File**: `src/transformers/integrations/hqq.py`
**Keywords extracted**: 33

---

## Keyword Index

### `HQQLinear`

Occurrences: 3

Context: ...vailable():         from hqq.core.quantize import HQQLinear      linear_tags = set()     for name, module in ...

[View in documentation](hqq.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](hqq.py_docs.md)

### `_prepare_for_hqq_linear`

Occurrences: 3

Context: ...ear_tag(name))     return list(linear_tags)   def _prepare_for_hqq_linear(model, patch_params, has_been_replaced, current_k...

[View in documentation](hqq.py_docs.md)

### `autoname_modules`

Occurrences: 3

Context: ...name__)   # Name all modules inside the model def autoname_modules(model):     for name, module in model.named_modul...

[View in documentation](hqq.py_docs.md)

### `create_quantized_param`

Occurrences: 1

Context: ... layer so we can access it later in quantizer_hqq.create_quantized_param()             if linear_tag in patch_params:     ...

[View in documentation](hqq.py_docs.md)

### `current_key_name`

Occurrences: 5

Context: ...qq_linear(model, patch_params, has_been_replaced, current_key_name=None):     for name, module in model.named_childr...

[View in documentation](hqq.py_docs.md)

### `get_linear_tags`

Occurrences: 3

Context: ...meric()))])   # Get all linear tags available def get_linear_tags(model):     if is_hqq_available():         from h...

[View in documentation](hqq.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...h_available():     import torch  logger = logging.get_logger(__name__)   # Name all modules inside the model d...

[View in documentation](hqq.py_docs.md)

### `has_been_replaced`

Occurrences: 11

Context: ... def _prepare_for_hqq_linear(model, patch_params, has_been_replaced, current_key_name=None):     for name, module in ...

[View in documentation](hqq.py_docs.md)

### `hqq.core.quantize`

Occurrences: 1

Context: ...s(model):     if is_hqq_available():         from hqq.core.quantize import HQQLinear      linear_tags = set()     for...

[View in documentation](hqq.py_docs.md)

### `is_hqq_available`

Occurrences: 2

Context: ...ntization) integration file"  from ..utils import is_hqq_available, is_torch_available, logging   if is_torch_availa...

[View in documentation](hqq.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...tion file"  from ..utils import is_hqq_available, is_torch_available, logging   if is_torch_available():     import to...

[View in documentation](hqq.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...dule name. For example: model.layers.31.self_attn.k_proj -> self_attn.k_proj def name_to_linear_tag(name):...

[View in documentation](hqq.py_docs.md)

### `linear_tag`

Occurrences: 7

Context: ...modules():         module.name = name   # Get the linear_tag from a module name. For example: model.layers.31....

[View in documentation](hqq.py_docs.md)

### `linear_tags`

Occurrences: 10

Context: ...     from hqq.core.quantize import HQQLinear      linear_tags = set()     for name, module in model.named_modul...

[View in documentation](hqq.py_docs.md)

### `modules_to_not_convert`

Occurrences: 5

Context: ...e_for_hqq_linear(model, quantization_config=None, modules_to_not_convert=None, has_been_replaced=False):     """     Prepa...

[View in documentation](hqq.py_docs.md)

### `name_to_linear_tag`

Occurrences: 3

Context: ...ayers.31.self_attn.k_proj -> self_attn.k_proj def name_to_linear_tag(name):     return ".".join([n for n in name.split...

[View in documentation](hqq.py_docs.md)

### `named_children`

Occurrences: 1

Context: ...ent_key_name=None):     for name, module in model.named_children():         if current_key_name is None:          ...

[View in documentation](hqq.py_docs.md)

### `named_modules`

Occurrences: 2

Context: ...ame_modules(model):     for name, module in model.named_modules():         module.name = name   # Get the linear_...

[View in documentation](hqq.py_docs.md)

### `patch_params`

Occurrences: 12

Context: ...linear_tags)   def _prepare_for_hqq_linear(model, patch_params, has_been_replaced, current_key_name=None):     f...

[View in documentation](hqq.py_docs.md)

### `prepare_for_hqq_linear`

Occurrences: 1

Context: ...op(-1)      return model, has_been_replaced   def prepare_for_hqq_linear(model, quantization_config=None, modules_to_not_c...

[View in documentation](hqq.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...es()     2- Extract linear_tags (e.g. ['self_attn.q_proj', ...])     3- Map quantization parameters as a d...

[View in documentation](hqq.py_docs.md)

### `quant_config`

Occurrences: 10

Context: ...tag(module.name)              # We put the module quant_config into the nn.Linear layer so we can access it late...

[View in documentation](hqq.py_docs.md)

### `quant_method`

Occurrences: 2

Context: ... {         "quant_config": quant_config,         "quant_method": quantization_config.quant_method,         "skip...

[View in documentation](hqq.py_docs.md)

### `quant_params`

Occurrences: 1

Context: ...tization parameters as a dictionary linear_tag -> quant_params as HQQLinear expects it, this is referred to as p...

[View in documentation](hqq.py_docs.md)

### `quantization_config`

Occurrences: 6

Context: ...been_replaced   def prepare_for_hqq_linear(model, quantization_config=None, modules_to_not_convert=None, has_been_repla...

[View in documentation](hqq.py_docs.md)

### `quantizer_hqq`

Occurrences: 1

Context: ... the nn.Linear layer so we can access it later in quantizer_hqq.create_quantized_param()             if linear_ta...

[View in documentation](hqq.py_docs.md)

### `requires_grad_`

Occurrences: 1

Context: ...d errors                     model._modules[name].requires_grad_(False)              has_been_replaced = True     ...

[View in documentation](hqq.py_docs.md)

### `self_attn`

Occurrences: 3

Context: ... from a module name. For example: model.layers.31.self_attn.k_proj -> self_attn.k_proj def name_to_linear_tag...

[View in documentation](hqq.py_docs.md)

### `skip_modules`

Occurrences: 5

Context: ...vert quantization_config to layer-wise config     skip_modules = quantization_config.skip_modules     quant_conf...

[View in documentation](hqq.py_docs.md)

### `source_cls`

Occurrences: 1

Context: ...ht later                     model._modules[name].source_cls = type(module)                     # Force requir...

[View in documentation](hqq.py_docs.md)

### `torch`

Occurrences: 3

Context: ...le, logging   if is_torch_available():     import torch  logger = logging.get_logger(__name__)   # Name a...

[View in documentation](hqq.py_docs.md)

