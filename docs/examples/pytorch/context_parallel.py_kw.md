# Keywords: context_parallel.py

**File**: `examples/pytorch/context_parallel.py`
**Keywords extracted**: 36

---

## Keyword Index

### `AutoModelForCausalLM`

Occurrences: 2

Context: ...utedDataParallel as DDP  from transformers import AutoModelForCausalLM from transformers.loss.loss_utils import ForCausa...

[View in documentation](context_parallel.py_docs.md)

### `DistributedDataParallel`

Occurrences: 1

Context: ...ackend, sdpa_kernel from torch.nn.parallel import DistributedDataParallel as DDP  from transformers import AutoModelForCaus...

[View in documentation](context_parallel.py_docs.md)

### `ForCausalLMLoss`

Occurrences: 2

Context: ...CausalLM from transformers.loss.loss_utils import ForCausalLMLoss   world_size = int(os.environ.get("WORLD_SIZE", "...

[View in documentation](context_parallel.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](context_parallel.py_docs.md)

### `SDPBackend`

Occurrences: 2

Context: ...t context_parallel from torch.nn.attention import SDPBackend, sdpa_kernel from torch.nn.parallel import Distri...

[View in documentation](context_parallel.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...nd = SDPBackend.FLASH_ATTENTION  # prepare inputs batch_size = 1 seq_len = 128  input_ids = torch.randint(low=...

[View in documentation](context_parallel.py_docs.md)

### `buffer_seq_dims`

Occurrences: 3

Context: ...buffers = (input_ids, shift_labels, position_ids) buffer_seq_dims = (1, 1, 1) # `no_restore_buffers=set(buffers)` i...

[View in documentation](context_parallel.py_docs.md)

### `context_parallel`

Occurrences: 4

Context: ...from torch.distributed.tensor.experimental import context_parallel from torch.nn.attention import SDPBackend, sdpa_k...

[View in documentation](context_parallel.py_docs.md)

### `cp_mesh`

Occurrences: 2

Context: ...rld_size = int(os.environ.get("WORLD_SIZE", "1")) cp_mesh = init_device_mesh("cuda", (world_size,)) rank = ...

[View in documentation](context_parallel.py_docs.md)

### `device_ids`

Occurrences: 1

Context: ... # so training could be synced model = DDP(model, device_ids=[rank])  # prepare for CP buffers = (input_ids, s...

[View in documentation](context_parallel.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...ForCausalLM.from_pretrained(repo_id, dtype=dtype, device_map=device) optimizer = torch.optim.Adam(model.parame...

[View in documentation](context_parallel.py_docs.md)

### `device_mesh`

Occurrences: 1

Context: ... torch.distributed as dist from torch.distributed.device_mesh import init_device_mesh from torch.distributed.te...

[View in documentation](context_parallel.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...Coder-0.5B-Instruct" model = AutoModelForCausalLM.from_pretrained(repo_id, dtype=dtype, device_map=device) optimize...

[View in documentation](context_parallel.py_docs.md)

### `get_node_local_rank`

Occurrences: 1

Context: ...h("cuda", (world_size,)) rank = torch.distributed.get_node_local_rank()  device = "cuda" dtype = torch.bfloat16 sdpa_ba...

[View in documentation](context_parallel.py_docs.md)

### `ignore_index`

Occurrences: 2

Context: ...h=64, size=(batch_size, seq_len), device=device)  ignore_index = -100 # When using CP, we need to use `shift_lab...

[View in documentation](context_parallel.py_docs.md)

### `init_device_mesh`

Occurrences: 2

Context: ...as dist from torch.distributed.device_mesh import init_device_mesh from torch.distributed.tensor.experimental import...

[View in documentation](context_parallel.py_docs.md)

### `input_ids`

Occurrences: 8

Context: ...N  # prepare inputs batch_size = 1 seq_len = 128  input_ids = torch.randint(low=8, high=64, size=(batch_size,...

[View in documentation](context_parallel.py_docs.md)

### `loss_utils`

Occurrences: 1

Context: ...mport AutoModelForCausalLM from transformers.loss.loss_utils import ForCausalLMLoss   world_size = int(os.envi...

[View in documentation](context_parallel.py_docs.md)

### `no_restore_buffers`

Occurrences: 6

Context: ...els, position_ids) buffer_seq_dims = (1, 1, 1) # `no_restore_buffers=set(buffers)` is required if `loss.backward` is o...

[View in documentation](context_parallel.py_docs.md)

### `position_ids`

Occurrences: 5

Context: ...hift_labels = shift_labels[..., 1:].contiguous()  position_ids = (     torch.cumsum(torch.ones(size=input_ids.si...

[View in documentation](context_parallel.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...dcast(position_ids, src=0)  # model and optimizer repo_id = "Qwen/Qwen2.5-Coder-0.5B-Instruct" model = Auto...

[View in documentation](context_parallel.py_docs.md)

### `sdpa_backend`

Occurrences: 2

Context: ...al_rank()  device = "cuda" dtype = torch.bfloat16 sdpa_backend = SDPBackend.FLASH_ATTENTION  # prepare inputs ba...

[View in documentation](context_parallel.py_docs.md)

### `sdpa_kernel`

Occurrences: 2

Context: ...rallel from torch.nn.attention import SDPBackend, sdpa_kernel from torch.nn.parallel import DistributedDataPara...

[View in documentation](context_parallel.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ....FLASH_ATTENTION  # prepare inputs batch_size = 1 seq_len = 128  input_ids = torch.randint(low=8, high=64, ...

[View in documentation](context_parallel.py_docs.md)

### `shift_labels`

Occurrences: 11

Context: ...ore_index = -100 # When using CP, we need to use `shift_labels` shift_labels = torch.nn.functional.pad(input_ids...

[View in documentation](context_parallel.py_docs.md)

### `torch`

Occurrences: 13

Context: ... limitations under the License. import os  import torch import torch.distributed as dist from torch.distr...

[View in documentation](context_parallel.py_docs.md)

### `torch.distributed`

Occurrences: 4

Context: ...under the License. import os  import torch import torch.distributed as dist from torch.distributed.device_mesh import...

[View in documentation](context_parallel.py_docs.md)

### `torch.distributed.device_mesh`

Occurrences: 1

Context: ...mport torch import torch.distributed as dist from torch.distributed.device_mesh import init_device_mesh from torch.distributed.te...

[View in documentation](context_parallel.py_docs.md)

### `torch.distributed.tensor.experimental`

Occurrences: 1

Context: ...tributed.device_mesh import init_device_mesh from torch.distributed.tensor.experimental import context_parallel from torch.nn.attention i...

[View in documentation](context_parallel.py_docs.md)

### `torch.nn.attention`

Occurrences: 1

Context: ....tensor.experimental import context_parallel from torch.nn.attention import SDPBackend, sdpa_kernel from torch.nn.para...

[View in documentation](context_parallel.py_docs.md)

### `torch.nn.parallel`

Occurrences: 1

Context: ....nn.attention import SDPBackend, sdpa_kernel from torch.nn.parallel import DistributedDataParallel as DDP  from trans...

[View in documentation](context_parallel.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...allel import DistributedDataParallel as DDP  from transformers import AutoModelForCausalLM from transformers.los...

[View in documentation](context_parallel.py_docs.md)

### `transformers.loss.loss_utils`

Occurrences: 1

Context: ...rom transformers import AutoModelForCausalLM from transformers.loss.loss_utils import ForCausalLMLoss   world_size = int(os.envi...

[View in documentation](context_parallel.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...del.zero_grad() optimizer.zero_grad()  # For loss vocab_size = model.config.vocab_size  # so training could be...

[View in documentation](context_parallel.py_docs.md)

### `world_size`

Occurrences: 2

Context: ...sformers.loss.loss_utils import ForCausalLMLoss   world_size = int(os.environ.get("WORLD_SIZE", "1")) cp_mesh ...

[View in documentation](context_parallel.py_docs.md)

### `zero_grad`

Occurrences: 2

Context: ...model.parameters(), lr=1e-5)  model.train() model.zero_grad() optimizer.zero_grad()  # For loss vocab_size = ...

[View in documentation](context_parallel.py_docs.md)

