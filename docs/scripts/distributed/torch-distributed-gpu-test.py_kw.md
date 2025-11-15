# Keywords: torch-distributed-gpu-test.py

**File**: `scripts/distributed/torch-distributed-gpu-test.py`
**Keywords extracted**: 20

---

## Keyword Index

### `ReduceOp`

Occurrences: 1

Context: ...dist.all_reduce(torch.ones(1).to(device), op=dist.ReduceOp.SUM)     dist.barrier()      # test cuda is avail...

[View in documentation](torch-distributed-gpu-test.py_docs.md)

### `all_reduce`

Occurrences: 1

Context: ...uted     dist.init_process_group("nccl")     dist.all_reduce(torch.ones(1).to(device), op=dist.ReduceOp.SUM)  ...

[View in documentation](torch-distributed-gpu-test.py_docs.md)

### `fcntl`

Occurrences: 5

Context: ...PORT \ # torch-distributed-gpu-test.py' #  import fcntl import os import socket  import torch import torc...

[View in documentation](torch-distributed-gpu-test.py_docs.md)

### `get_rank`

Occurrences: 1

Context: ...da(local_rank)      # global rank     rank = dist.get_rank()     world_size = dist.get_world_size()      pri...

[View in documentation](torch-distributed-gpu-test.py_docs.md)

### `get_world_size`

Occurrences: 1

Context: ...     rank = dist.get_rank()     world_size = dist.get_world_size()      printflock(f"{gpu} is OK (global rank: {ra...

[View in documentation](torch-distributed-gpu-test.py_docs.md)

### `init_process_group`

Occurrences: 1

Context: ...cal_rank}]"  try:     # test distributed     dist.init_process_group("nccl")     dist.all_reduce(torch.ones(1).to(devi...

[View in documentation](torch-distributed-gpu-test.py_docs.md)

### `is_available`

Occurrences: 1

Context: ... available and can allocate memory     torch.cuda.is_available()     torch.ones(1).cuda(local_rank)      # globa...

[View in documentation](torch-distributed-gpu-test.py_docs.md)

### `local_rank`

Occurrences: 5

Context: ...lly:             fcntl.flock(fh, fcntl.LOCK_UN)   local_rank = int(os.environ["LOCAL_RANK"]) torch.cuda.set_de...

[View in documentation](torch-distributed-gpu-test.py_docs.md)

### `master_addr`

Occurrences: 2

Context: ...distributed-gpu-test.py # # You may need to add --master_addr $MASTER_ADDR --master_port $MASTER_PORT if using ...

[View in documentation](torch-distributed-gpu-test.py_docs.md)

### `master_port`

Occurrences: 2

Context: ... You may need to add --master_addr $MASTER_ADDR --master_port $MASTER_PORT if using a custom addr:port # # You ...

[View in documentation](torch-distributed-gpu-test.py_docs.md)

### `node_rank`

Occurrences: 1

Context: ..._per_node $GPUS_PER_NODE --nnodes $SLURM_NNODES --node_rank $SLURM_PROCID \ # --master_addr $MASTER_ADDR --ma...

[View in documentation](torch-distributed-gpu-test.py_docs.md)

### `nproc_per_node`

Occurrences: 3

Context: ... and nodes: # # python -m torch.distributed.run --nproc_per_node 2 --nnodes 1 torch-distributed-gpu-test.py # # Yo...

[View in documentation](torch-distributed-gpu-test.py_docs.md)

### `printflock`

Occurrences: 4

Context: ...port torch import torch.distributed as dist   def printflock(*msgs):     """solves multi-process interleaved p...

[View in documentation](torch-distributed-gpu-test.py_docs.md)

### `rdzv_backend`

Occurrences: 1

Context: ... API: --rdzv_endpoint $MASTER_ADDR:$MASTER_PORT --rdzv_backend c10d # # use torch.distributed.launch instead of ...

[View in documentation](torch-distributed-gpu-test.py_docs.md)

### `rdzv_endpoint`

Occurrences: 1

Context: ...om addr:port # # You can also use the rdzv API: --rdzv_endpoint $MASTER_ADDR:$MASTER_PORT --rdzv_backend c10d # #...

[View in documentation](torch-distributed-gpu-test.py_docs.md)

### `set_device`

Occurrences: 1

Context: ...l_rank = int(os.environ["LOCAL_RANK"]) torch.cuda.set_device(local_rank) device = torch.device("cuda", local_r...

[View in documentation](torch-distributed-gpu-test.py_docs.md)

### `socket`

Occurrences: 2

Context: ...ted-gpu-test.py' #  import fcntl import os import socket  import torch import torch.distributed as dist   ...

[View in documentation](torch-distributed-gpu-test.py_docs.md)

### `torch`

Occurrences: 20

Context: ...#!/usr/bin/env python  # # This a `torch.distributed` diagnostics script that checks that ...

[View in documentation](torch-distributed-gpu-test.py_docs.md)

### `torch.distributed`

Occurrences: 7

Context: ...#!/usr/bin/env python  # # This a `torch.distributed` diagnostics script that checks that all GPUs in ...

[View in documentation](torch-distributed-gpu-test.py_docs.md)

### `world_size`

Occurrences: 2

Context: ...     # global rank     rank = dist.get_rank()     world_size = dist.get_world_size()      printflock(f"{gpu} i...

[View in documentation](torch-distributed-gpu-test.py_docs.md)

