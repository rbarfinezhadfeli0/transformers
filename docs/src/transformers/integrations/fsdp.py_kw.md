# Keywords: fsdp.py

**File**: `src/transformers/integrations/fsdp.py`
**Keywords extracted**: 14

---

## Keyword Index

### `FullyShardedDataParallel`

Occurrences: 1

Context: ... return isinstance(module, torch.distributed.fsdp.FullyShardedDataParallel) or getattr(         module, "_is_fsdp_managed_mo...

[View in documentation](fsdp.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](fsdp.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ... import annotations  import os from typing import TYPE_CHECKING  from ..utils import is_torch_available, strtoboo...

[View in documentation](fsdp.py_docs.md)

### `__future__`

Occurrences: 1

Context: ...issions and # limitations under the License. from __future__ import annotations  import os from typing import ...

[View in documentation](fsdp.py_docs.md)

### `annotations`

Occurrences: 1

Context: ...tations under the License. from __future__ import annotations  import os from typing import TYPE_CHECKING  from...

[View in documentation](fsdp.py_docs.md)

### `is_available`

Occurrences: 2

Context: ...e      import torch      if not torch.distributed.is_available():         return False      import torch.distrib...

[View in documentation](fsdp.py_docs.md)

### `is_fsdp_enabled`

Occurrences: 1

Context: ...ule, "_is_fsdp_managed_module", False     )   def is_fsdp_enabled():     if is_torch_available():         import to...

[View in documentation](fsdp.py_docs.md)

### `is_fsdp_managed_module`

Occurrences: 1

Context: ... if TYPE_CHECKING:     from torch import nn   def is_fsdp_managed_module(module: nn.Module) -> bool:     if not is_torch_a...

[View in documentation](fsdp.py_docs.md)

### `is_initialized`

Occurrences: 1

Context: ....is_available()             and torch.distributed.is_initialized()             and strtobool(os.environ.get("ACCEL...

[View in documentation](fsdp.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ... typing import TYPE_CHECKING  from ..utils import is_torch_available, strtobool   if TYPE_CHECKING:     from torch imp...

[View in documentation](fsdp.py_docs.md)

### `torch`

Occurrences: 8

Context: ...available, strtobool   if TYPE_CHECKING:     from torch import nn   def is_fsdp_managed_module(module: nn...

[View in documentation](fsdp.py_docs.md)

### `torch.distributed.fsdp`

Occurrences: 2

Context: ....is_available():         return False      import torch.distributed.fsdp      return isinstance(module, torch.distributed....

[View in documentation](fsdp.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rom __future__ import annotations  import os from typing import TYPE_CHECKING  from ..utils import is_torc...

[View in documentation](fsdp.py_docs.md)

