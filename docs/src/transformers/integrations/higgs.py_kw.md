# Keywords: higgs.py

**File**: `src/transformers/integrations/higgs.py`
**Keywords extracted**: 51

---

## Keyword Index

### `HiggsConfig`

Occurrences: 1

Context: ...n.Module` instance.         quantization_config (`HiggsConfig`):             The quantization config object tha...

[View in documentation](higgs.py_docs.md)

### `HiggsLinear`

Occurrences: 6

Context: ...    "tune_metadata": tune_metadata,     }   class HiggsLinear(torch.nn.Module):     def __init__(         self,...

[View in documentation](higgs.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](higgs.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...], [1.5104175806045532]])     else:         raise NotImplementedError(f"Unsupported p={p}, n={n}")   def quantize_with_...

[View in documentation](higgs.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...n file"  from math import sqrt from typing import Optional  from ..utils import (     is_flute_available,   ...

[View in documentation](higgs.py_docs.md)

### `TuneMetaData`

Occurrences: 2

Context: ...repare_data_transposed     from flute.tune import TuneMetaData, qgemm_v2  if is_hadamard_available():     from f...

[View in documentation](higgs.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...  }   class HiggsLinear(torch.nn.Module):     def __init__(         self,         in_features: int,         ...

[View in documentation](higgs.py_docs.md)

### `accelerate`

Occurrences: 2

Context: ...the given model with HIGGS quantized layers.     `accelerate` is needed to use this method. Returns the conver...

[View in documentation](higgs.py_docs.md)

### `check_correctness`

Occurrences: 1

Context: ...      dtype=dtype,         device=device,         check_correctness=False,     )      return {         "weight": weig...

[View in documentation](higgs.py_docs.md)

### `current_key_name`

Occurrences: 17

Context: ...ear(     model,     quantization_config=None,     current_key_name=None,     has_been_replaced=False,     modules_to...

[View in documentation](higgs.py_docs.md)

### `current_key_name_str`

Occurrences: 2

Context: ...zation_config.modules_to_not_convert`             current_key_name_str = ".".join(current_key_name)             if not a...

[View in documentation](higgs.py_docs.md)

### `dequantize_higgs`

Occurrences: 2

Context: ...pop(-1)     return model, has_been_replaced   def dequantize_higgs(model, current_key_name=None):     """     Dequan...

[View in documentation](higgs.py_docs.md)

### `edenn_d`

Occurrences: 1

Context: ...orm(weight, 1) / scales[:, :, None]      # Pad to edenn_d and project     weight = pad_to_block(weight, [2]...

[View in documentation](higgs.py_docs.md)

### `fast_hadamard_transform`

Occurrences: 1

Context: ...a, qgemm_v2  if is_hadamard_available():     from fast_hadamard_transform import hadamard_transform   def pad_to_block(tens...

[View in documentation](higgs.py_docs.md)

### `flute.integrations.higgs`

Occurrences: 1

Context: ...rch import nn   if is_flute_available():     from flute.integrations.higgs import prepare_data_transposed     from flute.tun...

[View in documentation](higgs.py_docs.md)

### `flute.tune`

Occurrences: 1

Context: ...ons.higgs import prepare_data_transposed     from flute.tune import TuneMetaData, qgemm_v2  if is_hadamard_ava...

[View in documentation](higgs.py_docs.md)

### `forward`

Occurrences: 2

Context: ...xternally because architecture dependent      def forward(self, x):         x = pad_to_block(x, [-1], self....

[View in documentation](higgs.py_docs.md)

### `get_higgs_grid`

Occurrences: 2

Context: ...al.pad(tensor, pad_dims, "constant", value)   def get_higgs_grid(p: int, n: int) -> "torch.Tensor":     if (p, n) ...

[View in documentation](higgs.py_docs.md)

### `group_size`

Occurrences: 11

Context: ...ize_with_higgs(weight, bits: int = 4, p: int = 2, group_size: int = 256, hadamard_size: int = 1024):     asser...

[View in documentation](higgs.py_docs.md)

### `had_block_size`

Occurrences: 3

Context: ...damard_transform   def pad_to_block(tensor, dims, had_block_size, value=0):     pad_dims = [0 for _ in range(2 * l...

[View in documentation](higgs.py_docs.md)

### `hadamard_size`

Occurrences: 14

Context: ...bits: int = 4, p: int = 2, group_size: int = 256, hadamard_size: int = 1024):     assert len(weight.shape) == 2, ...

[View in documentation](higgs.py_docs.md)

### `hadamard_transform`

Occurrences: 2

Context: ...ilable():     from fast_hadamard_transform import hadamard_transform   def pad_to_block(tensor, dims, had_block_size, ...

[View in documentation](higgs.py_docs.md)

### `has_been_replaced`

Occurrences: 7

Context: ...ation_config=None,     current_key_name=None,     has_been_replaced=False,     modules_to_not_convert=None, ):     ""...

[View in documentation](higgs.py_docs.md)

### `in_features`

Occurrences: 13

Context: ....Module):     def __init__(         self,         in_features: int,         out_features: int,         num_bits...

[View in documentation](higgs.py_docs.md)

### `init_empty_weights`

Occurrences: 2

Context: ... by the user.     """      from accelerate import init_empty_weights      for name, module in model.named_children(): ...

[View in documentation](higgs.py_docs.md)

### `is_flute_available`

Occurrences: 2

Context: ...typing import Optional  from ..utils import (     is_flute_available,     is_hadamard_available,     is_torch_availabl...

[View in documentation](higgs.py_docs.md)

### `is_hadamard_available`

Occurrences: 2

Context: ...from ..utils import (     is_flute_available,     is_hadamard_available,     is_torch_available, )   if is_torch_availabl...

[View in documentation](higgs.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...s_flute_available,     is_hadamard_available,     is_torch_available, )   if is_torch_available():     import torch   ...

[View in documentation](higgs.py_docs.md)

### `math`

Occurrences: 1

Context: ...e for LUT-quantized LLMs) integration file"  from math import sqrt from typing import Optional  from ..u...

[View in documentation](higgs.py_docs.md)

### `modules_to_not_convert`

Occurrences: 5

Context: ...t_key_name=None,     has_been_replaced=False,     modules_to_not_convert=None, ):     """     Public method that recursive...

[View in documentation](higgs.py_docs.md)

### `named_children`

Occurrences: 2

Context: ...init_empty_weights      for name, module in model.named_children():         if current_key_name is None:          ...

[View in documentation](higgs.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...y torch.nn.Linear layers.     """      with torch.no_grad():         for name, module in model.named_childr...

[View in documentation](higgs.py_docs.md)

### `num_bits`

Occurrences: 10

Context: ...oup_size, dim=1),         grid.to(dtype),         num_bits=bits,         group_size=group_size,         vect...

[View in documentation](higgs.py_docs.md)

### `out_features`

Occurrences: 12

Context: ...(         self,         in_features: int,         out_features: int,         num_bits: int,         bias=True,  ...

[View in documentation](higgs.py_docs.md)

### `pad_dims`

Occurrences: 3

Context: ...block(tensor, dims, had_block_size, value=0):     pad_dims = [0 for _ in range(2 * len(tensor.shape))]     f...

[View in documentation](higgs.py_docs.md)

### `pad_to_block`

Occurrences: 4

Context: ...adamard_transform import hadamard_transform   def pad_to_block(tensor, dims, had_block_size, value=0):     pad_d...

[View in documentation](higgs.py_docs.md)

### `prepare_data_transposed`

Occurrences: 2

Context: ...lable():     from flute.integrations.higgs import prepare_data_transposed     from flute.tune import TuneMetaData, qgemm_v2...

[View in documentation](higgs.py_docs.md)

### `quantization_config`

Occurrences: 8

Context: ...)   def replace_with_higgs_linear(     model,     quantization_config=None,     current_key_name=None,     has_been_rep...

[View in documentation](higgs.py_docs.md)

### `quantize_with_higgs`

Occurrences: 1

Context: ...plementedError(f"Unsupported p={p}, n={n}")   def quantize_with_higgs(weight, bits: int = 4, p: int = 2, group_size: in...

[View in documentation](higgs.py_docs.md)

### `register_parameter`

Occurrences: 1

Context: ...quires_grad=False)         else:             self.register_parameter("bias", None)          self.workspace = None  # m...

[View in documentation](higgs.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...are_data_transposed(         codes,         torch.repeat_interleave(scales.to(dtype), hadamard_size // group_size, di...

[View in documentation](higgs.py_docs.md)

### `replace_with_higgs_linear`

Occurrences: 2

Context: ...hadamard_size=self.hadamard_size,         )   def replace_with_higgs_linear(     model,     quantization_config=None,     cur...

[View in documentation](higgs.py_docs.md)

### `requires_grad`

Occurrences: 5

Context: ...), dtype=torch.int16, device=device),             requires_grad=False,         )         self.scales = nn.Paramet...

[View in documentation](higgs.py_docs.md)

### `requires_grad_`

Occurrences: 1

Context: ...d errors                     model._modules[name].requires_grad_(False)         if len(list(module.children())) > ...

[View in documentation](higgs.py_docs.md)

### `source_cls`

Occurrences: 1

Context: ...ht later                     model._modules[name].source_cls = type(module)                     # Force requir...

[View in documentation](higgs.py_docs.md)

### `sqrt`

Occurrences: 2

Context: ...antized LLMs) integration file"  from math import sqrt from typing import Optional  from ..utils import ...

[View in documentation](higgs.py_docs.md)

### `torch`

Occurrences: 37

Context: ...vailable, )   if is_torch_available():     import torch     from torch import nn   if is_flute_available(...

[View in documentation](higgs.py_docs.md)

### `tune_metadata`

Occurrences: 5

Context: ...amard_size)      weight, scales, tables, tables2, tune_metadata = prepare_data_transposed(         codes,        ...

[View in documentation](higgs.py_docs.md)

### `typing`

Occurrences: 1

Context: ...Ms) integration file"  from math import sqrt from typing import Optional  from ..utils import (     is_flu...

[View in documentation](higgs.py_docs.md)

### `vector_size`

Occurrences: 1

Context: ...bits=bits,         group_size=group_size,         vector_size=p,         dtype=dtype,         device=device,   ...

[View in documentation](higgs.py_docs.md)

