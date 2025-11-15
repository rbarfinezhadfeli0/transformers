# Keywords: initialization.py

**File**: `src/transformers/initialization.py`
**Keywords extracted**: 28

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](initialization.py_docs.md)

### `MultiHeadAttention`

Occurrences: 1

Context: ...als (e.g in torch.nn.modules,             # where MultiHeadAttention lives), so the function name is binded at import ...

[View in documentation](initialization.py_docs.md)

### `collections`

Occurrences: 1

Context: ... # limitations under the License. import sys from collections import defaultdict from contextlib import context...

[View in documentation](initialization.py_docs.md)

### `constant_`

Occurrences: 4

Context: ...form_,     "normal_": torch.nn.init.normal_,     "constant_": torch.nn.init.constant_,     "ones_": torch.nn....

[View in documentation](initialization.py_docs.md)

### `contextlib`

Occurrences: 1

Context: ...port sys from collections import defaultdict from contextlib import contextmanager  import torch   # Record al...

[View in documentation](initialization.py_docs.md)

### `contextmanager`

Occurrences: 2

Context: ...ections import defaultdict from contextlib import contextmanager  import torch   # Record all the torch primitives...

[View in documentation](initialization.py_docs.md)

### `copy_`

Occurrences: 2

Context: ...std, generator=generator)     return tensor   def copy_(tensor: torch.Tensor, other: torch.Tensor) -> tor...

[View in documentation](initialization.py_docs.md)

### `defaultdict`

Occurrences: 2

Context: ...r the License. import sys from collections import defaultdict from contextlib import contextmanager  import tor...

[View in documentation](initialization.py_docs.md)

### `dirac_`

Occurrences: 4

Context: ...init.zeros_,     "eye_": torch.nn.init.eye_,     "dirac_": torch.nn.init.dirac_,     "xavier_uniform_": to...

[View in documentation](initialization.py_docs.md)

### `eye_`

Occurrences: 4

Context: ...t.ones_,     "zeros_": torch.nn.init.zeros_,     "eye_": torch.nn.init.eye_,     "dirac_": torch.nn.init...

[View in documentation](initialization.py_docs.md)

### `fan_in`

Occurrences: 2

Context: ... torch.Tensor,     a: float = 0,     mode: str = "fan_in",     nonlinearity: str = "leaky_relu",     gener...

[View in documentation](initialization.py_docs.md)

### `guard_torch_init_functions`

Occurrences: 1

Context: ...y_(other)     return tensor   @contextmanager def guard_torch_init_functions():     """     Guard the `torch.nn.init` primitiv...

[View in documentation](initialization.py_docs.md)

### `kaiming_normal_`

Occurrences: 4

Context: ...g_uniform_": torch.nn.init.kaiming_uniform_,     "kaiming_normal_": torch.nn.init.kaiming_normal_,     "trunc_norma...

[View in documentation](initialization.py_docs.md)

### `kaiming_uniform_`

Occurrences: 4

Context: ...vier_normal_": torch.nn.init.xavier_normal_,     "kaiming_uniform_": torch.nn.init.kaiming_uniform_,     "kaiming_no...

[View in documentation](initialization.py_docs.md)

### `leaky_relu`

Occurrences: 2

Context: ...   mode: str = "fan_in",     nonlinearity: str = "leaky_relu",     generator: torch.Generator | None = None, )...

[View in documentation](initialization.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ... "_is_hf_initialized", False):         with torch.no_grad():             return tensor.copy_(other)     ret...

[View in documentation](initialization.py_docs.md)

### `normal_`

Occurrences: 4

Context: ... = {     "uniform_": torch.nn.init.uniform_,     "normal_": torch.nn.init.normal_,     "constant_": torch.n...

[View in documentation](initialization.py_docs.md)

### `ones_`

Occurrences: 4

Context: ..._,     "constant_": torch.nn.init.constant_,     "ones_": torch.nn.init.ones_,     "zeros_": torch.nn.ini...

[View in documentation](initialization.py_docs.md)

### `orthogonal_`

Occurrences: 4

Context: ...trunc_normal_": torch.nn.init.trunc_normal_,     "orthogonal_": torch.nn.init.orthogonal_,     "sparse_": torch...

[View in documentation](initialization.py_docs.md)

### `sparse_`

Occurrences: 4

Context: ...   "orthogonal_": torch.nn.init.orthogonal_,     "sparse_": torch.nn.init.sparse_, }   def uniform_(     te...

[View in documentation](initialization.py_docs.md)

### `time`

Occurrences: 1

Context: ... lives), so the function name is binded at import time and just doing             # `setattr(torch.nn.in...

[View in documentation](initialization.py_docs.md)

### `torch`

Occurrences: 64

Context: ...ict from contextlib import contextmanager  import torch   # Record all the torch primitives in advance, s...

[View in documentation](initialization.py_docs.md)

### `torch.nn.init`

Occurrences: 17

Context: ...managers TORCH_INIT_FUNCTIONS = {     "uniform_": torch.nn.init.uniform_,     "normal_": torch.nn.init.normal_,  ...

[View in documentation](initialization.py_docs.md)

### `trunc_normal_`

Occurrences: 4

Context: ...ing_normal_": torch.nn.init.kaiming_normal_,     "trunc_normal_": torch.nn.init.trunc_normal_,     "orthogonal_":...

[View in documentation](initialization.py_docs.md)

### `uniform_`

Occurrences: 4

Context: ...in context managers TORCH_INIT_FUNCTIONS = {     "uniform_": torch.nn.init.uniform_,     "normal_": torch.nn...

[View in documentation](initialization.py_docs.md)

### `xavier_normal_`

Occurrences: 4

Context: ...er_uniform_": torch.nn.init.xavier_uniform_,     "xavier_normal_": torch.nn.init.xavier_normal_,     "kaiming_unif...

[View in documentation](initialization.py_docs.md)

### `xavier_uniform_`

Occurrences: 5

Context: ...it.eye_,     "dirac_": torch.nn.init.dirac_,     "xavier_uniform_": torch.nn.init.xavier_uniform_,     "xavier_norm...

[View in documentation](initialization.py_docs.md)

### `zeros_`

Occurrences: 4

Context: ...constant_,     "ones_": torch.nn.init.ones_,     "zeros_": torch.nn.init.zeros_,     "eye_": torch.nn.init...

[View in documentation](initialization.py_docs.md)

