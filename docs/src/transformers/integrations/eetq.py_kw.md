# Keywords: eetq.py

**File**: `src/transformers/integrations/eetq.py`
**Keywords extracted**: 27

---

## Keyword Index

### `EetqLinear`

Occurrences: 3

Context: ...s                     model._modules[name] = eetq.EetqLinear(                         in_features, out_feature...

[View in documentation](eetq.py_docs.md)

### `FasterTransformer`

Occurrences: 1

Context: ...performance int8 weight-only gemm kerner from     FasterTransformer and TensorRT-LLM. Make sure `eetq` compiled with ...

[View in documentation](eetq.py_docs.md)

### `FuXi`

Occurrences: 1

Context: ...ed via the source     'https://github.com/NetEase-FuXi/EETQ'      The function will be run recursively a...

[View in documentation](eetq.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ding=utf-8 # Copyright 2024 NetEase, Inc. and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](eetq.py_docs.md)

### `NetEase`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2024 NetEase, Inc. and the HuggingFace Inc. team. All rights r...

[View in documentation](eetq.py_docs.md)

### `_replace_with_eetq_linear`

Occurrences: 3

Context: ...ghts  logger = logging.get_logger(__name__)   def _replace_with_eetq_linear(     model,     modules_to_not_convert=None,     ...

[View in documentation](eetq.py_docs.md)

### `accelerate`

Occurrences: 1

Context: ....nn as nn  if is_accelerate_available():     from accelerate import init_empty_weights  logger = logging.get_l...

[View in documentation](eetq.py_docs.md)

### `current_key_name`

Occurrences: 10

Context: ...(     model,     modules_to_not_convert=None,     current_key_name=None,     quantization_config=None,     has_been_...

[View in documentation](eetq.py_docs.md)

### `current_key_name_str`

Occurrences: 3

Context: ...s not in the `modules_to_not_convert`             current_key_name_str = ".".join(current_key_name)             if not a...

[View in documentation](eetq.py_docs.md)

### `eetq`

Occurrences: 6

Context: ...ble, logging   if is_eetq_available():     import eetq     import torch.nn as nn  if is_accelerate_avail...

[View in documentation](eetq.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...erate import init_empty_weights  logger = logging.get_logger(__name__)   def _replace_with_eetq_linear(     mo...

[View in documentation](eetq.py_docs.md)

### `has_been_replaced`

Occurrences: 8

Context: ..._key_name=None,     quantization_config=None,     has_been_replaced=False,     pre_quantized=False, ):     """     Pr...

[View in documentation](eetq.py_docs.md)

### `in_features`

Occurrences: 3

Context: ...   with init_empty_weights():                     in_features = module.in_features                     out_feat...

[View in documentation](eetq.py_docs.md)

### `init_empty_weights`

Occurrences: 3

Context: ...ccelerate_available():     from accelerate import init_empty_weights  logger = logging.get_logger(__name__)   def _rep...

[View in documentation](eetq.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ...imitations under the License. from ..utils import is_accelerate_available, is_eetq_available, logging   if is_eetq_availabl...

[View in documentation](eetq.py_docs.md)

### `is_eetq_available`

Occurrences: 2

Context: ...nse. from ..utils import is_accelerate_available, is_eetq_available, logging   if is_eetq_available():     import eet...

[View in documentation](eetq.py_docs.md)

### `lm_head`

Occurrences: 4

Context: ...ace all `torch.nn.Linear` modules except for the `lm_head` that should     be kept as a `torch.nn.Linear` m...

[View in documentation](eetq.py_docs.md)

### `modules_to_not_convert`

Occurrences: 16

Context: ...)   def _replace_with_eetq_linear(     model,     modules_to_not_convert=None,     current_key_name=None,     quantization...

[View in documentation](eetq.py_docs.md)

### `named_children`

Occurrences: 1

Context: ...rent_key_name = []      for name, module in model.named_children():         current_key_name.append(name)         ...

[View in documentation](eetq.py_docs.md)

### `out_features`

Occurrences: 3

Context: ...features = module.in_features                     out_features = module.out_features                     model._...

[View in documentation](eetq.py_docs.md)

### `pre_quantized`

Occurrences: 7

Context: ...ion_config=None,     has_been_replaced=False,     pre_quantized=False, ):     """     Private method that wraps t...

[View in documentation](eetq.py_docs.md)

### `quantization_config`

Occurrences: 6

Context: ..._not_convert=None,     current_key_name=None,     quantization_config=None,     has_been_replaced=False,     pre_quanti...

[View in documentation](eetq.py_docs.md)

### `register_scale`

Occurrences: 1

Context: ...zed:                         model._modules[name].register_scale(module.weight.device)                     has_bee...

[View in documentation](eetq.py_docs.md)

### `replace_with_eetq_linear`

Occurrences: 1

Context: ...pop(-1)     return model, has_been_replaced   def replace_with_eetq_linear(     model, modules_to_not_convert=None, current_...

[View in documentation](eetq.py_docs.md)

### `requires_grad_`

Occurrences: 1

Context: ...d errors                     model._modules[name].requires_grad_(False)         if len(list(module.children())) > ...

[View in documentation](eetq.py_docs.md)

### `torch.nn`

Occurrences: 6

Context: ...f is_eetq_available():     import eetq     import torch.nn as nn  if is_accelerate_available():     from acc...

[View in documentation](eetq.py_docs.md)

