# Keywords: tpu.py

**File**: `src/transformers/integrations/tpu.py`
**Keywords extracted**: 16

---

## Keyword Index

### `DataLoader`

Occurrences: 2

Context: ... under the License.  from torch.utils.data import DataLoader  from ..utils import is_torch_xla_available   def...

[View in documentation](tpu.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](tpu.py_docs.md)

### `MpDeviceLoader`

Occurrences: 2

Context: ...r as pl          assert isinstance(dataloader, pl.MpDeviceLoader), (             "The dataloader must be a `torch_...

[View in documentation](tpu.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...Loader`."         )          # This is to support PyTorch/XLA FSDP via SPMD.         # Here we shard the in...

[View in documentation](tpu.py_docs.md)

### `ShardingSpec`

Occurrences: 1

Context: ...istributed.spmd as xs          sharding_spec = xs.ShardingSpec(xs.get_global_mesh(), ("fsdp", None))         dat...

[View in documentation](tpu.py_docs.md)

### `get_global_mesh`

Occurrences: 1

Context: ...as xs          sharding_spec = xs.ShardingSpec(xs.get_global_mesh(), ("fsdp", None))         dataloader._parallel_l...

[View in documentation](tpu.py_docs.md)

### `input_sharding`

Occurrences: 1

Context: ...one))         dataloader._parallel_loader_kwargs["input_sharding"] = sharding_spec         return dataloader     e...

[View in documentation](tpu.py_docs.md)

### `is_torch_xla_available`

Occurrences: 2

Context: ...utils.data import DataLoader  from ..utils import is_torch_xla_available   def tpu_spmd_dataloader(dataloader: DataLoader)...

[View in documentation](tpu.py_docs.md)

### `parallel_loader`

Occurrences: 2

Context: ...available():         import torch_xla.distributed.parallel_loader as pl          assert isinstance(dataloader, pl.M...

[View in documentation](tpu.py_docs.md)

### `sharding_spec`

Occurrences: 2

Context: ... import torch_xla.distributed.spmd as xs          sharding_spec = xs.ShardingSpec(xs.get_global_mesh(), ("fsdp", ...

[View in documentation](tpu.py_docs.md)

### `torch.utils.data`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from torch.utils.data import DataLoader  from ..utils import is_torch_x...

[View in documentation](tpu.py_docs.md)

### `torch_xla`

Occurrences: 3

Context: ...:     if is_torch_xla_available():         import torch_xla.distributed.parallel_loader as pl          assert...

[View in documentation](tpu.py_docs.md)

### `torch_xla.distributed.parallel_loader`

Occurrences: 2

Context: ...:     if is_torch_xla_available():         import torch_xla.distributed.parallel_loader as pl          assert isinstance(dataloader, pl.M...

[View in documentation](tpu.py_docs.md)

### `torch_xla.distributed.spmd`

Occurrences: 1

Context: ...ta's 0th dim across the fsdp axis.         import torch_xla.distributed.spmd as xs          sharding_spec = xs.ShardingSpec(xs...

[View in documentation](tpu.py_docs.md)

### `tpu_spmd_dataloader`

Occurrences: 1

Context: ... from ..utils import is_torch_xla_available   def tpu_spmd_dataloader(dataloader: DataLoader):     if is_torch_xla_avai...

[View in documentation](tpu.py_docs.md)

