# Keywords: distributed_training.py

**File**: `examples/training/distributed_training.py`
**Keywords extracted**: 20

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument(         "--local_rank"...

[View in documentation](distributed_training.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--local_rank", type=int, help="Local ra...

[View in documentation](distributed_training.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...import argparse import os  import torch import torch.distributed ...

[View in documentation](distributed_training.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ..._port=1234 \ main.py \ --backend=nccl --use_syn --batch_size=8192 --arch=resnet152    mpirun -np 4 \ -H 104.17...

[View in documentation](distributed_training.py_docs.md)

### `init_process_group`

Occurrences: 1

Context: ...k {0}\n")   def init_processes(backend):     dist.init_process_group(backend, rank=WORLD_RANK, world_size=WORLD_SIZE) ...

[View in documentation](distributed_training.py_docs.md)

### `init_processes`

Occurrences: 2

Context: ...D_RANK} has received data from rank {0}\n")   def init_processes(backend):     dist.init_process_group(backend, ra...

[View in documentation](distributed_training.py_docs.md)

### `local_rank`

Occurrences: 1

Context: ...umentParser()     parser.add_argument(         "--local_rank", type=int, help="Local rank. Necessary for using...

[View in documentation](distributed_training.py_docs.md)

### `master_addr`

Occurrences: 1

Context: ...\ --nproc_per_node=2 --nnodes=2 --node_rank=1 \ --master_addr=104.171.200.62 --master_port=1234 \ main.py \ --b...

[View in documentation](distributed_training.py_docs.md)

### `master_port`

Occurrences: 1

Context: ...=2 --node_rank=1 \ --master_addr=104.171.200.62 --master_port=1234 \ main.py \ --backend=nccl --use_syn --batch...

[View in documentation](distributed_training.py_docs.md)

### `node_rank`

Occurrences: 2

Context: ...tributed.launch \ --nproc_per_node=2 --nnodes=2 --node_rank=0 \ test_compile.py  python3 -m torch.distributed...

[View in documentation](distributed_training.py_docs.md)

### `nproc_per_node`

Occurrences: 2

Context: ...kend)  """" python-m torch.distributed.launch \ --nproc_per_node=2 --nnodes=2 --node_rank=0 \ test_compile.py  pyt...

[View in documentation](distributed_training.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...ccl", choices=["nccl", "gloo"])     args = parser.parse_args()      init_processes(backend=args.backend)  """"...

[View in documentation](distributed_training.py_docs.md)

### `rank`

Occurrences: 3

Context: ...rint(f"worker_{WORLD_RANK} has received data from rank {0}\n")   def init_processes(backend):     dist.i...

[View in documentation](distributed_training.py_docs.md)

### `rank_recv`

Occurrences: 3

Context: ...r.to(device)      if WORLD_RANK == 0:         for rank_recv in range(1, WORLD_SIZE):             dist.send(te...

[View in documentation](distributed_training.py_docs.md)

### `test_compile`

Occurrences: 1

Context: ...h \ --nproc_per_node=2 --nnodes=2 --node_rank=0 \ test_compile.py  python3 -m torch.distributed.launch \ --nproc...

[View in documentation](distributed_training.py_docs.md)

### `torch`

Occurrences: 8

Context: ...import argparse import os  import torch import torch.distributed as dist   # Environment ...

[View in documentation](distributed_training.py_docs.md)

### `torch.distributed`

Occurrences: 5

Context: ...import argparse import os  import torch import torch.distributed as dist   # Environment variables set by torch.di...

[View in documentation](distributed_training.py_docs.md)

### `use_syn`

Occurrences: 1

Context: ...2 --master_port=1234 \ main.py \ --backend=nccl --use_syn --batch_size=8192 --arch=resnet152    mpirun -np ...

[View in documentation](distributed_training.py_docs.md)

### `world_size`

Occurrences: 1

Context: ...dist.init_process_group(backend, rank=WORLD_RANK, world_size=WORLD_SIZE)     run(backend)   if __name__ == "__...

[View in documentation](distributed_training.py_docs.md)

### `your_script`

Occurrences: 2

Context: ...CUDA_VISIBLE_DEVICES=0,1,2,3,4,5,6,7 \     python your_script.py --backend nccl   to get the master IP you need...

[View in documentation](distributed_training.py_docs.md)

