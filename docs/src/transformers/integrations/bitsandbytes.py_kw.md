# Keywords: bitsandbytes.py

**File**: `src/transformers/integrations/bitsandbytes.py`
**Keywords extracted**: 64

---

## Keyword Index

### `BitsAndBytesConfig`

Occurrences: 2

Context: ...n_config ('transformers.utils.quantization_config.BitsAndBytesConfig'):             To configure and manage settings r...

[View in documentation](bitsandbytes.py_docs.md)

### `Conv1D`

Occurrences: 3

Context: ...t torch.nn as nn      from ..pytorch_utils import Conv1D  if is_accelerate_available():     import acceler...

[View in documentation](bitsandbytes.py_docs.md)

### `PEFT`

Occurrences: 1

Context: ... bug."         )     return model   # Copied from PEFT: https://github.com/huggingface/peft/blob/47b3712...

[View in documentation](bitsandbytes.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: .../en/installation"             )             raise RuntimeError(err_msg)          logger.warning("No supported de...

[View in documentation](bitsandbytes.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...stance(weight, torch.nn.Parameter):         raise TypeError(f"Input weight should be of type nn.Parameter, go...

[View in documentation](bitsandbytes.py_docs.md)

### `_create_accelerate_new_hook`

Occurrences: 2

Context: ...698502e-3      return dequantized.to(dtype)   def _create_accelerate_new_hook(old_hook):     r"""     Creates a new hook based ...

[View in documentation](bitsandbytes.py_docs.md)

### `_dequantize_and_replace`

Occurrences: 3

Context: ...filtered_old_hook_attr)     return new_hook   def _dequantize_and_replace(     model,     dtype,     modules_to_not_convert...

[View in documentation](bitsandbytes.py_docs.md)

### `_replace_with_bnb_linear`

Occurrences: 3

Context: ...dule  logger = logging.get_logger(__name__)   def _replace_with_bnb_linear(     model,     modules_to_not_convert=None,     ...

[View in documentation](bitsandbytes.py_docs.md)

### `accelerate`

Occurrences: 5

Context: ... Conv1D  if is_accelerate_available():     import accelerate     from accelerate import init_empty_weights    ...

[View in documentation](bitsandbytes.py_docs.md)

### `accelerate.hooks`

Occurrences: 2

Context: ...rom accelerate import init_empty_weights     from accelerate.hooks import add_hook_to_module, remove_hook_from_modul...

[View in documentation](bitsandbytes.py_docs.md)

### `add_hook_to_module`

Occurrences: 2

Context: ...it_empty_weights     from accelerate.hooks import add_hook_to_module, remove_hook_from_module  logger = logging.get_lo...

[View in documentation](bitsandbytes.py_docs.md)

### `available_devices`

Occurrences: 4

Context: ...etattr(bnb, "supported_torch_devices", set())     available_devices = set(get_available_devices())      if not availa...

[View in documentation](bitsandbytes.py_docs.md)

### `bitsandbytes`

Occurrences: 10

Context: ...g, )   if is_bitsandbytes_available():     import bitsandbytes as bnb  if is_torch_available():     import torch...

[View in documentation](bitsandbytes.py_docs.md)

### `bnb_supported_devices`

Occurrences: 4

Context: ... not.     """     import bitsandbytes as bnb      bnb_supported_devices = getattr(bnb, "supported_torch_devices", set()) ...

[View in documentation](bitsandbytes.py_docs.md)

### `cls_name`

Occurrences: 3

Context: ...e nn.Parameter, got {type(weight)} instead")      cls_name = weight.__class__.__name__     if cls_name not i...

[View in documentation](bitsandbytes.py_docs.md)

### `compress_statistics`

Occurrences: 1

Context: ...it_compute_dtype,                                 compress_statistics=quantization_config.bnb_4bit_use_double_quant,   ...

[View in documentation](bitsandbytes.py_docs.md)

### `current_key_name`

Occurrences: 17

Context: ...(     model,     modules_to_not_convert=None,     current_key_name=None,     quantization_config=None,     has_been_...

[View in documentation](bitsandbytes.py_docs.md)

### `current_key_name_str`

Occurrences: 6

Context: ...s not in the `modules_to_not_convert`             current_key_name_str = ".".join(current_key_name)             if not a...

[View in documentation](bitsandbytes.py_docs.md)

### `dequantize_and_replace`

Occurrences: 1

Context: ...pop(-1)     return model, has_been_replaced   def dequantize_and_replace(     model,     modules_to_not_convert=None,     ...

[View in documentation](bitsandbytes.py_docs.md)

### `dequantize_bnb_weight`

Occurrences: 2

Context: ...36811331a1/src/peft/utils/integrations.py#L41 def dequantize_bnb_weight(weight: "torch.nn.Parameter", dtype: "torch.dtype...

[View in documentation](bitsandbytes.py_docs.md)

### `err_msg`

Occurrences: 2

Context: ...devices):         if raise_exception:             err_msg = (                 f"None of the available devic...

[View in documentation](bitsandbytes.py_docs.md)

### `extra_kwargs`

Occurrences: 2

Context: ...                else:                             extra_kwargs = (                                 {"quant_stora...

[View in documentation](bitsandbytes.py_docs.md)

### `filtered_old_hook_attr`

Occurrences: 3

Context: ...name__)     old_hook_attr = old_hook.__dict__     filtered_old_hook_attr = {}     old_hook_init_signature = inspect.signat...

[View in documentation](bitsandbytes.py_docs.md)

### `get_available_devices`

Occurrences: 2

Context: ...spect import signature  from ..utils import (     get_available_devices,     is_accelerate_available,     is_bitsandbytes...

[View in documentation](bitsandbytes.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...module, remove_hook_from_module  logger = logging.get_logger(__name__)   def _replace_with_bnb_linear(     mod...

[View in documentation](bitsandbytes.py_docs.md)

### `has_been_replaced`

Occurrences: 17

Context: ..._key_name=None,     quantization_config=None,     has_been_replaced=False, ):     """     Private method that wraps t...

[View in documentation](bitsandbytes.py_docs.md)

### `in_features`

Occurrences: 6

Context: ...instance(module, Conv1D):                         in_features, out_features = module.weight.shape              ...

[View in documentation](bitsandbytes.py_docs.md)

### `init_empty_weights`

Occurrences: 4

Context: ...     import accelerate     from accelerate import init_empty_weights     from accelerate.hooks import add_hook_to_modu...

[View in documentation](bitsandbytes.py_docs.md)

### `inspect`

Occurrences: 3

Context: ...import inspect from inspect import signature  from ..utils impor...

[View in documentation](bitsandbytes.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ...m ..utils import (     get_available_devices,     is_accelerate_available,     is_bitsandbytes_available,     is_torch_avai...

[View in documentation](bitsandbytes.py_docs.md)

### `is_bitsandbytes_available`

Occurrences: 2

Context: ...ailable_devices,     is_accelerate_available,     is_bitsandbytes_available,     is_torch_available,     logging, )   if is_b...

[View in documentation](bitsandbytes.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ate_available,     is_bitsandbytes_available,     is_torch_available,     logging, )   if is_bitsandbytes_available():...

[View in documentation](bitsandbytes.py_docs.md)

### `lm_head`

Occurrences: 4

Context: ...ace all `torch.nn.Linear` modules except for the `lm_head` that should     be kept as a `torch.nn.Linear` m...

[View in documentation](bitsandbytes.py_docs.md)

### `modules_to_not_convert`

Occurrences: 19

Context: ..._)   def _replace_with_bnb_linear(     model,     modules_to_not_convert=None,     current_key_name=None,     quantization...

[View in documentation](bitsandbytes.py_docs.md)

### `named_children`

Occurrences: 2

Context: ...ful or not.     """     for name, module in model.named_children():         if current_key_name is None:          ...

[View in documentation](bitsandbytes.py_docs.md)

### `new_hook`

Occurrences: 4

Context: ... filtered_old_hook_attr[k] = old_hook_attr[k]     new_hook = old_hook_cls(**filtered_old_hook_attr)     retu...

[View in documentation](bitsandbytes.py_docs.md)

### `new_module`

Occurrences: 6

Context: ...   with init_empty_weights():                     new_module = torch.nn.Linear(module.in_features, module.out_...

[View in documentation](bitsandbytes.py_docs.md)

### `old_hook`

Occurrences: 5

Context: ...tized.to(dtype)   def _create_accelerate_new_hook(old_hook):     r"""     Creates a new hook based on the ol...

[View in documentation](bitsandbytes.py_docs.md)

### `old_hook_attr`

Occurrences: 3

Context: ...ccelerate.hooks, old_hook.__class__.__name__)     old_hook_attr = old_hook.__dict__     filtered_old_hook_attr = ...

[View in documentation](bitsandbytes.py_docs.md)

### `old_hook_cls`

Occurrences: 3

Context: ...s/other.py#L245     with some changes     """     old_hook_cls = getattr(accelerate.hooks, old_hook.__class__.__...

[View in documentation](bitsandbytes.py_docs.md)

### `old_hook_init_signature`

Occurrences: 2

Context: ...hook.__dict__     filtered_old_hook_attr = {}     old_hook_init_signature = inspect.signature(old_hook_cls.__init__)     fo...

[View in documentation](bitsandbytes.py_docs.md)

### `out_features`

Occurrences: 6

Context: ...le, Conv1D):                         in_features, out_features = module.weight.shape                     else:  ...

[View in documentation](bitsandbytes.py_docs.md)

### `output_tensor`

Occurrences: 3

Context: ... weight      if cls_name == "Params4bit":         output_tensor = bnb.functional.dequantize_4bit(weight.data, wei...

[View in documentation](bitsandbytes.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ...mport torch     import torch.nn as nn      from ..pytorch_utils import Conv1D  if is_accelerate_available():     ...

[View in documentation](bitsandbytes.py_docs.md)

### `quant_method`

Occurrences: 3

Context: ...onversion has been successful or not.     """     quant_method = quantization_config.quantization_method()      ...

[View in documentation](bitsandbytes.py_docs.md)

### `quant_state`

Occurrences: 1

Context: ...nb.functional.dequantize_4bit(weight.data, weight.quant_state)         logger.warning_once(             f"The m...

[View in documentation](bitsandbytes.py_docs.md)

### `quant_storage`

Occurrences: 2

Context: ...xtra_kwargs = (                                 {"quant_storage": quantization_config.bnb_4bit_quant_storage}    ...

[View in documentation](bitsandbytes.py_docs.md)

### `quant_type`

Occurrences: 1

Context: ...use_double_quant,                                 quant_type=quantization_config.bnb_4bit_quant_type,         ...

[View in documentation](bitsandbytes.py_docs.md)

### `quantization_config`

Occurrences: 21

Context: ..._not_convert=None,     current_key_name=None,     quantization_config=None,     has_been_replaced=False, ):     """    ...

[View in documentation](bitsandbytes.py_docs.md)

### `quantization_method`

Occurrences: 2

Context: ...tures                      if quantization_config.quantization_method() == "llm_int8":                         model._m...

[View in documentation](bitsandbytes.py_docs.md)

### `raise_exception`

Occurrences: 2

Context: ...urn model   def validate_bnb_backend_availability(raise_exception=False):     """     Validates if the available de...

[View in documentation](bitsandbytes.py_docs.md)

### `remove_hook_from_module`

Occurrences: 2

Context: ... from accelerate.hooks import add_hook_to_module, remove_hook_from_module  logger = logging.get_logger(__name__)   def _rep...

[View in documentation](bitsandbytes.py_docs.md)

### `replace_with_bnb_linear`

Occurrences: 1

Context: ...pop(-1)     return model, has_been_replaced   def replace_with_bnb_linear(model, modules_to_not_convert=None, current_key_n...

[View in documentation](bitsandbytes.py_docs.md)

### `requires_grad_`

Occurrences: 1

Context: ...d errors                     model._modules[name].requires_grad_(False)         if len(list(module.children())) > ...

[View in documentation](bitsandbytes.py_docs.md)

### `signature`

Occurrences: 3

Context: ...import inspect from inspect import signature  from ..utils import (     get_available_devices,...

[View in documentation](bitsandbytes.py_docs.md)

### `source_cls`

Occurrences: 1

Context: ...ht later                     model._modules[name].source_cls = type(module)                     # Force requir...

[View in documentation](bitsandbytes.py_docs.md)

### `supported_torch_devices`

Occurrences: 1

Context: ...as bnb      bnb_supported_devices = getattr(bnb, "supported_torch_devices", set())     available_devices = set(get_availabl...

[View in documentation](bitsandbytes.py_docs.md)

### `target_cls`

Occurrences: 2

Context: ... = quantization_config.quantization_method()      target_cls = bnb.nn.Linear8bitLt if quant_method == "llm_int...

[View in documentation](bitsandbytes.py_docs.md)

### `torch`

Occurrences: 12

Context: ...bytes as bnb  if is_torch_available():     import torch     import torch.nn as nn      from ..pytorch_uti...

[View in documentation](bitsandbytes.py_docs.md)

### `torch.nn`

Occurrences: 10

Context: ...is_torch_available():     import torch     import torch.nn as nn      from ..pytorch_utils import Conv1D  if...

[View in documentation](bitsandbytes.py_docs.md)

### `validate_bnb_backend_availability`

Occurrences: 1

Context: ...cted behavior."         )      return model   def validate_bnb_backend_availability(raise_exception=False):     """     Validates if ...

[View in documentation](bitsandbytes.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...t(weight.data, weight.quant_state)         logger.warning_once(             f"The model is going to be dequantiz...

[View in documentation](bitsandbytes.py_docs.md)

