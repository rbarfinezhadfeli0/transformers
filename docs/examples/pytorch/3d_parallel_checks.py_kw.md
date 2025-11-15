# Keywords: 3d_parallel_checks.py

**File**: `examples/pytorch/3d_parallel_checks.py`
**Keywords extracted**: 189

---

## Keyword Index

### `AppState`

Occurrences: 3

Context: ...st.is_initialized():         state_dict = {"app": AppState(model, optimizer)}         dcp.save(             ...

[View in documentation](3d_parallel_checks.py_docs.md)

### `AssertionError`

Occurrences: 1

Context: ..._tensors[i], rtol=rtol, atol=atol)         except AssertionError as e:             if not_sync:                 co...

[View in documentation](3d_parallel_checks.py_docs.md)

### `AutoModelForCausalLM`

Occurrences: 3

Context: ...port DistributedSampler  from transformers import AutoModelForCausalLM, AutoTokenizer   ignore_sanity_checks = int(os.en...

[View in documentation](3d_parallel_checks.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...r  from transformers import AutoModelForCausalLM, AutoTokenizer   ignore_sanity_checks = int(os.environ.get("IGNO...

[View in documentation](3d_parallel_checks.py_docs.md)

### `ContextParallelCollator`

Occurrences: 1

Context: ...ted.ReduceOp.AVG, group=mesh.get_group())   class ContextParallelCollator:     """Collator for context parallel training th...

[View in documentation](3d_parallel_checks.py_docs.md)

### `DTensor`

Occurrences: 18

Context: ...dingStrategy from torch.distributed.tensor import DTensor from torch.distributed.tensor.experimental import...

[View in documentation](3d_parallel_checks.py_docs.md)

### `DataLoader`

Occurrences: 3

Context: ...Backend, sdpa_kernel from torch.utils.data import DataLoader, default_collate from torch.utils.data.distribute...

[View in documentation](3d_parallel_checks.py_docs.md)

### `DeviceMesh`

Occurrences: 7

Context: ...tateful from torch.distributed.device_mesh import DeviceMesh from torch.distributed.fsdp import FullyShardedDa...

[View in documentation](3d_parallel_checks.py_docs.md)

### `DistributedSampler`

Occurrences: 2

Context: ..._collate from torch.utils.data.distributed import DistributedSampler  from transformers import AutoModelForCausalLM, A...

[View in documentation](3d_parallel_checks.py_docs.md)

### `FullyShardedDataParallel`

Occurrences: 1

Context: ...ort DeviceMesh from torch.distributed.fsdp import FullyShardedDataParallel as FSDP from torch.distributed.fsdp import Shardi...

[View in documentation](3d_parallel_checks.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](3d_parallel_checks.py_docs.md)

### `Iterable`

Occurrences: 4

Context: ...ort logging import os from collections.abc import Iterable from contextlib import nullcontext from typing im...

[View in documentation](3d_parallel_checks.py_docs.md)

### `Optional`

Occurrences: 2

Context: ... contextlib import nullcontext from typing import Optional  import torch import torch.distributed as dist im...

[View in documentation](3d_parallel_checks.py_docs.md)

### `ReduceOp`

Occurrences: 3

Context: ...s, group=world_mesh["dp_cp"].get_group(), op=dist.ReduceOp.AVG)                 current_loss = loss.item()  ...

[View in documentation](3d_parallel_checks.py_docs.md)

### `Returns`

Occurrences: 1

Context: ...nn.Module): The model to get parameters from      Returns:         Iterable[torch.Tensor]: An iterator over...

[View in documentation](3d_parallel_checks.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...data, op.data, rtol=0, atol=0):             raise RuntimeError(f"Parameters out of sync: model param {mp.data} !...

[View in documentation](3d_parallel_checks.py_docs.md)

### `SDPBackend`

Occurrences: 3

Context: ...t context_parallel from torch.nn.attention import SDPBackend, sdpa_kernel from torch.utils.data import DataLoa...

[View in documentation](3d_parallel_checks.py_docs.md)

### `ShardingStrategy`

Occurrences: 2

Context: ...rallel as FSDP from torch.distributed.fsdp import ShardingStrategy from torch.distributed.tensor import DTensor from...

[View in documentation](3d_parallel_checks.py_docs.md)

### `Stateful`

Occurrences: 2

Context: ...from torch.distributed.checkpoint.stateful import Stateful from torch.distributed.device_mesh import DeviceM...

[View in documentation](3d_parallel_checks.py_docs.md)

### `TinyStories`

Occurrences: 5

Context: ..._name,                     "dataset": "roneneldan/TinyStories-1M",                     "seq_len": seq_len,     ...

[View in documentation](3d_parallel_checks.py_docs.md)

### `__call__`

Occurrences: 1

Context: ... = None):         self.cp_mesh = cp_mesh      def __call__(self, batch: dict[str, torch.Tensor]) -> dict[str...

[View in documentation](3d_parallel_checks.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ng that splits sequences into chunks."""      def __init__(self, cp_mesh: Optional[DeviceMesh] = None):     ...

[View in documentation](3d_parallel_checks.py_docs.md)

### `_cp_options`

Occurrences: 2

Context: ...distributed.tensor.experimental._attention import _cp_options              _cp_options.enable_load_balance = Fa...

[View in documentation](3d_parallel_checks.py_docs.md)

### `all_gather`

Occurrences: 1

Context: ...ocal_tensor) for _ in range(world_size)]     dist.all_gather(gathered_tensors, local_tensor, group=pg)      # ...

[View in documentation](3d_parallel_checks.py_docs.md)

### `all_reduce`

Occurrences: 3

Context: ... or dp_mesh.size() > 1):                     dist.all_reduce(loss, group=world_mesh["dp_cp"].get_group(), op=d...

[View in documentation](3d_parallel_checks.py_docs.md)

### `all_reduce_grads`

Occurrences: 2

Context: ... grads across dp_cp if applicable                 all_reduce_grads(model, world_mesh, use_ddp=use_ddp)              ...

[View in documentation](3d_parallel_checks.py_docs.md)

### `all_tokens`

Occurrences: 4

Context: ...xamples):         # Flatten all sequences         all_tokens = []         for input_ids in examples["input_ids...

[View in documentation](3d_parallel_checks.py_docs.md)

### `assert_close`

Occurrences: 5

Context: ...el.named_parameters()):             torch.testing.assert_close(                 param1.to_local(),              ...

[View in documentation](3d_parallel_checks.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...ut_ids"][:, start_idx:end_idx]             batch["attention_mask"] = batch["attention_mask"][:, start_idx:end_idx]...

[View in documentation](3d_parallel_checks.py_docs.md)

### `batch`

Occurrences: 44

Context: ...or CP     global_batch_size = 8  # Desired global batch size     seq_len = 1024  # Sequence length     nu...

[View in documentation](3d_parallel_checks.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ...e_columns=tokenized_dataset.column_names,         batch_size=1000,  # Process in batches for efficiency       ...

[View in documentation](3d_parallel_checks.py_docs.md)

### `bucket_cap_mb`

Occurrences: 1

Context: ...P         # replicate(model, device_mesh=dp_mesh, bucket_cap_mb=100)         # assert len(list(model.parameters()...

[View in documentation](3d_parallel_checks.py_docs.md)

### `buffer_seq_dims`

Occurrences: 1

Context: ...eed to add attention mask                         buffer_seq_dims=[1, 1, 1],                     )                 ...

[View in documentation](3d_parallel_checks.py_docs.md)

### `check_params_sync`

Occurrences: 1

Context: ...ch().mul_(clip_coef)      return total_norm   def check_params_sync(model_params, original_params):     """     Check...

[View in documentation](3d_parallel_checks.py_docs.md)

### `checkpoint_id`

Occurrences: 2

Context: ...e(             state_dict=state_dict,             checkpoint_id=CHECKPOINT_DIR,         )         logger.info(f"S...

[View in documentation](3d_parallel_checks.py_docs.md)

### `checkpoint_tp`

Occurrences: 1

Context: ... = "unsloth/Llama-3.2-1B"      CHECKPOINT_DIR = f"checkpoint_tp{tp_size}_dp{dp_size}_cp{cp_size}"      # Initiali...

[View in documentation](3d_parallel_checks.py_docs.md)

### `chunk_size`

Occurrences: 3

Context: ... {self.cp_mesh.size()}"             )             chunk_size = seq_len // self.cp_mesh.size()             cp_r...

[View in documentation](3d_parallel_checks.py_docs.md)

### `clip_coef`

Occurrences: 3

Context: ...otal_norm.full_tensor()      # Clip gradients     clip_coef = max_norm / (total_norm + 1e-6)     if clip_coef...

[View in documentation](3d_parallel_checks.py_docs.md)

### `clip_grad_norm_`

Occurrences: 5

Context: ...clip gradients                 if hasattr(model, "clip_grad_norm_"):                     # when using FSDP or DDP, ...

[View in documentation](3d_parallel_checks.py_docs.md)

### `collate_fn`

Occurrences: 3

Context: ...nction since sequences are already packed     def collate_fn(batch):         input_ids = torch.tensor([item["i...

[View in documentation](3d_parallel_checks.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... test_train.py """  import logging import os from collections.abc import Iterable from contextlib import nullcontex...

[View in documentation](3d_parallel_checks.py_docs.md)

### `column_names`

Occurrences: 1

Context: ...ed=True,         remove_columns=tokenized_dataset.column_names,         batch_size=1000,  # Process in batches f...

[View in documentation](3d_parallel_checks.py_docs.md)

### `context_parallel`

Occurrences: 2

Context: ...from torch.distributed.tensor.experimental import context_parallel from torch.nn.attention import SDPBackend, sdpa_k...

[View in documentation](3d_parallel_checks.py_docs.md)

### `contextlib`

Occurrences: 1

Context: ...port os from collections.abc import Iterable from contextlib import nullcontext from typing import Optional  i...

[View in documentation](3d_parallel_checks.py_docs.md)

### `cp_context`

Occurrences: 2

Context: ... this to attention implementation                 cp_context = (                     nullcontext()            ...

[View in documentation](3d_parallel_checks.py_docs.md)

### `cp_dp`

Occurrences: 1

Context: ...cp_mesh)                  # allreduce loss across cp_dp before logging                 if dist.is_initial...

[View in documentation](3d_parallel_checks.py_docs.md)

### `cp_mesh`

Occurrences: 22

Context: ...["tp"]         dp_mesh = world_mesh["dp"]         cp_mesh = world_mesh["cp"]         world_mesh["dp", "cp"]...

[View in documentation](3d_parallel_checks.py_docs.md)

### `cp_rank`

Occurrences: 2

Context: ...size = seq_len // self.cp_mesh.size()             cp_rank = self.cp_mesh.get_local_rank()             start...

[View in documentation](3d_parallel_checks.py_docs.md)

### `cp_size`

Occurrences: 9

Context: ...dp_size = int(os.environ.get("DP_SIZE", "4"))     cp_size = int(os.environ.get("CP_SIZE", "1"))  # Add CP s...

[View in documentation](3d_parallel_checks.py_docs.md)

### `create_packed_sequences`

Occurrences: 2

Context: ...ataset)}")      # Create packed sequences     def create_packed_sequences(examples):         # Flatten all sequences       ...

[View in documentation](3d_parallel_checks.py_docs.md)

### `current_loss`

Occurrences: 3

Context: ...et_group(), op=dist.ReduceOp.AVG)                 current_loss = loss.item()                  # Log loss and gra...

[View in documentation](3d_parallel_checks.py_docs.md)

### `datasets`

Occurrences: 1

Context: ... nn import torch.optim as optim import wandb from datasets import load_dataset from torch.distributed.checkp...

[View in documentation](3d_parallel_checks.py_docs.md)

### `default_collate`

Occurrences: 2

Context: ...a_kernel from torch.utils.data import DataLoader, default_collate from torch.utils.data.distributed import Distribu...

[View in documentation](3d_parallel_checks.py_docs.md)

### `destroy_process_group`

Occurrences: 1

Context: ...db run     if dist.is_initialized():         dist.destroy_process_group()         logger.info("Cleaned up distributed pro...

[View in documentation](3d_parallel_checks.py_docs.md)

### `device_mesh`

Occurrences: 7

Context: ...t.stateful import Stateful from torch.distributed.device_mesh import DeviceMesh from torch.distributed.fsdp imp...

[View in documentation](3d_parallel_checks.py_docs.md)

### `device_type`

Occurrences: 1

Context: ...tp_size, cp_size)         world_mesh = DeviceMesh(device_type="cuda", mesh=mesh, mesh_dim_names=("dp", "tp", "c...

[View in documentation](3d_parallel_checks.py_docs.md)

### `dp_cp`

Occurrences: 5

Context: ...   world_mesh["dp", "cp"]._flatten(mesh_dim_name="dp_cp")         logger.info(f"Created DeviceMesh: {worl...

[View in documentation](3d_parallel_checks.py_docs.md)

### `dp_mesh`

Occurrences: 20

Context: ..."cp"))         tp_mesh = world_mesh["tp"]         dp_mesh = world_mesh["dp"]         cp_mesh = world_mesh["...

[View in documentation](3d_parallel_checks.py_docs.md)

### `dp_size`

Occurrences: 11

Context: ...tp_size = int(os.environ.get("TP_SIZE", "1"))     dp_size = int(os.environ.get("DP_SIZE", "4"))     cp_size...

[View in documentation](3d_parallel_checks.py_docs.md)

### `empty_like`

Occurrences: 1

Context: ....get_world_size(pg)     gathered_tensors = [torch.empty_like(local_tensor) for _ in range(world_size)]     dis...

[View in documentation](3d_parallel_checks.py_docs.md)

### `enable_load_balance`

Occurrences: 1

Context: ...ntion import _cp_options              _cp_options.enable_load_balance = False              with sdpa_kernel(sdpa_backen...

[View in documentation](3d_parallel_checks.py_docs.md)

### `end_idx`

Occurrences: 6

Context: ...        start_idx = i * (seq_len + 1)             end_idx = start_idx + (seq_len + 1)             # Get the...

[View in documentation](3d_parallel_checks.py_docs.md)

### `eos_token`

Occurrences: 2

Context: ... is None:         tokenizer.pad_token = tokenizer.eos_token         logger.info(f"Set pad_token to eos_token:...

[View in documentation](3d_parallel_checks.py_docs.md)

### `error_if_nonfinite`

Occurrences: 1

Context: ... max_norm: float,     norm_type: float = 2.0,     error_if_nonfinite: bool = False,     foreach: bool | None = None, )...

[View in documentation](3d_parallel_checks.py_docs.md)

### `exp_avg`

Occurrences: 1

Context: ...            # Compare each state component (step, exp_avg, exp_avg_sq)                     for key, value1 ...

[View in documentation](3d_parallel_checks.py_docs.md)

### `exp_avg_sq`

Occurrences: 1

Context: ...   # Compare each state component (step, exp_avg, exp_avg_sq)                     for key, value1 in param_sta...

[View in documentation](3d_parallel_checks.py_docs.md)

### `from_local`

Occurrences: 1

Context: ...tructure                     param.grad = DTensor.from_local(                         local_grad, device_mesh=...

[View in documentation](3d_parallel_checks.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...from {model_name}")     tokenizer = AutoTokenizer.from_pretrained(model_name)     if tokenizer.pad_token is None:  ...

[View in documentation](3d_parallel_checks.py_docs.md)

### `full_sequence`

Occurrences: 3

Context: ...)             # Get the full sequence             full_sequence = all_tokens[start_idx:end_idx]             # For...

[View in documentation](3d_parallel_checks.py_docs.md)

### `full_tensor`

Occurrences: 1

Context: ...l_norm, DTensor):         total_norm = total_norm.full_tensor()      # Clip gradients     clip_coef = max_norm ...

[View in documentation](3d_parallel_checks.py_docs.md)

### `fully_shard`

Occurrences: 2

Context: ...former_block in model.model.layers:         #     fully_shard(transformer_block, mesh=dp_mesh, reshard_after_fo...

[View in documentation](3d_parallel_checks.py_docs.md)

### `gathered_tensors`

Occurrences: 22

Context: ...sses     world_size = dist.get_world_size(pg)     gathered_tensors = [torch.empty_like(local_tensor) for _ in range(...

[View in documentation](3d_parallel_checks.py_docs.md)

### `get_group`

Occurrences: 4

Context: ...  dist.all_reduce(loss, group=world_mesh["dp_cp"].get_group(), op=dist.ReduceOp.AVG)                 current_...

[View in documentation](3d_parallel_checks.py_docs.md)

### `get_local_rank`

Occurrences: 5

Context: ...rld_size}, Local rank: {local_rank}, DP: {dp_mesh.get_local_rank()}, TP: {tp_mesh.get_local_rank()}, CP: {cp_mesh....

[View in documentation](3d_parallel_checks.py_docs.md)

### `get_parameters`

Occurrences: 2

Context: ... original param {op.data}")     return True   def get_parameters(model: nn.Module) -> Iterable[torch.Tensor]:     ...

[View in documentation](3d_parallel_checks.py_docs.md)

### `get_rank`

Occurrences: 4

Context: ...st.init_process_group("nccl")         rank = dist.get_rank()         world_size = dist.get_world_size()     ...

[View in documentation](3d_parallel_checks.py_docs.md)

### `get_state_dict`

Occurrences: 2

Context: ...om torch.distributed.checkpoint.state_dict import get_state_dict, set_state_dict from torch.distributed.checkpoint...

[View in documentation](3d_parallel_checks.py_docs.md)

### `get_world_size`

Occurrences: 2

Context: ... rank = dist.get_rank()         world_size = dist.get_world_size()         local_rank = int(os.environ["LOCAL_RANK...

[View in documentation](3d_parallel_checks.py_docs.md)

### `global_batch_size`

Occurrences: 12

Context: ...    # sdpa_backend = SDPBackend.MATH # For CP     global_batch_size = 8  # Desired global batch size     seq_len = 10...

[View in documentation](3d_parallel_checks.py_docs.md)

### `ignore_sanity_checks`

Occurrences: 8

Context: ...mers import AutoModelForCausalLM, AutoTokenizer   ignore_sanity_checks = int(os.environ.get("IGNORE_SANITY", "0")) == 1 ...

[View in documentation](3d_parallel_checks.py_docs.md)

### `init_process_group`

Occurrences: 1

Context: ...iron and "WORLD_SIZE" in os.environ:         dist.init_process_group("nccl")         rank = dist.get_rank()         wo...

[View in documentation](3d_parallel_checks.py_docs.md)

### `input_ids`

Occurrences: 18

Context: ...         )         # Set labels to be the same as input_ids for Causal LM         tokenized_batch["labels"] =...

[View in documentation](3d_parallel_checks.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...       device = torch.device("cuda" if torch.cuda.is_available() else "cpu")         wandb.init(             pro...

[View in documentation](3d_parallel_checks.py_docs.md)

### `is_initialized`

Occurrences: 19

Context: ...  model_name,         device_mesh=tp_mesh if dist.is_initialized() else None,         tp_plan="auto",         dtyp...

[View in documentation](3d_parallel_checks.py_docs.md)

### `is_replicate`

Occurrences: 3

Context: ...sinstance(param, DTensor) and param.placements[0].is_replicate():                 # Replicated parameters should...

[View in documentation](3d_parallel_checks.py_docs.md)

### `is_shard`

Occurrences: 3

Context: ...sinstance(param, DTensor) and param.placements[0].is_shard():                 # Only check sharded parameter...

[View in documentation](3d_parallel_checks.py_docs.md)

### `llama_tp`

Occurrences: 1

Context: ...": 0.1,                 },                 name=f"llama_tp{tp_size}_dp{dp_size}_cp{cp_size}"                ...

[View in documentation](3d_parallel_checks.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ....optim as optim import wandb from datasets import load_dataset from torch.distributed.checkpoint.state_dict impo...

[View in documentation](3d_parallel_checks.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...ate_dict, "optim": optimizer_state_dict}      def load_state_dict(self, state_dict):         set_state_dict(       ...

[View in documentation](3d_parallel_checks.py_docs.md)

### `local_batch_size`

Occurrences: 4

Context: ... by DP size ({dp_mesh.size()})"         )         local_batch_size = global_batch_size // dp_mesh.size()     else:  ...

[View in documentation](3d_parallel_checks.py_docs.md)

### `local_grad`

Occurrences: 7

Context: ...nstance(param.grad, DTensor):                     local_grad = param.grad.to_local()                     # Ens...

[View in documentation](3d_parallel_checks.py_docs.md)

### `local_rank`

Occurrences: 5

Context: ...       world_size = dist.get_world_size()         local_rank = int(os.environ["LOCAL_RANK"])         torch.cud...

[View in documentation](3d_parallel_checks.py_docs.md)

### `local_tensor`

Occurrences: 4

Context: ...eeded     if hasattr(tensor, "to_local"):         local_tensor = tensor.to_local()     else:         local_tenso...

[View in documentation](3d_parallel_checks.py_docs.md)

### `logging`

Occurrences: 6

Context: ...dpoint=l ocalhost:29504 test_train.py """  import logging import os from collections.abc import Iterable fr...

[View in documentation](3d_parallel_checks.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...h shifted labels                     loss = model.loss_function(                         logits=logits, labels=No...

[View in documentation](3d_parallel_checks.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...examples["text"], padding=False, truncation=True, max_length=seq_len, return_tensors=None         )         # ...

[View in documentation](3d_parallel_checks.py_docs.md)

### `max_norm`

Occurrences: 4

Context: ...                 gradnorm = model.clip_grad_norm_(max_norm=1.0, norm_type=2.0)                 else:        ...

[View in documentation](3d_parallel_checks.py_docs.md)

### `mesh_dim_name`

Occurrences: 2

Context: ...esh["cp"]         world_mesh["dp", "cp"]._flatten(mesh_dim_name="dp_cp")         logger.info(f"Created DeviceMesh...

[View in documentation](3d_parallel_checks.py_docs.md)

### `mesh_dim_names`

Occurrences: 1

Context: ..._mesh = DeviceMesh(device_type="cuda", mesh=mesh, mesh_dim_names=("dp", "tp", "cp"))         tp_mesh = world_mesh[...

[View in documentation](3d_parallel_checks.py_docs.md)

### `model_name`

Occurrences: 12

Context: ...000  # Number of training steps     LR = 1e-5     model_name = "HuggingFaceTB/SmolLM2-1.7B"     # model_name =...

[View in documentation](3d_parallel_checks.py_docs.md)

### `model_params`

Occurrences: 3

Context: ...f)      return total_norm   def check_params_sync(model_params, original_params):     """     Check if original_...

[View in documentation](3d_parallel_checks.py_docs.md)

### `model_state_dict`

Occurrences: 3

Context: ...er = optimizer      def state_dict(self):         model_state_dict, optimizer_state_dict = get_state_dict(self.model...

[View in documentation](3d_parallel_checks.py_docs.md)

### `named_modules`

Occurrences: 3

Context: ... None:     """     Update model._parameters using named_modules() to ensure all parameters are properly tracked. ...

[View in documentation](3d_parallel_checks.py_docs.md)

### `named_parameters`

Occurrences: 12

Context: ...ed across all dp         for name, param in model.named_parameters():             sanity_check_tensor_sync(param, dp...

[View in documentation](3d_parallel_checks.py_docs.md)

### `new_model`

Occurrences: 5

Context: ...ing new model instance for verification")         new_model = AutoModelForCausalLM.from_pretrained(          ...

[View in documentation](3d_parallel_checks.py_docs.md)

### `new_optimizer`

Occurrences: 3

Context: ...rch.bfloat16,  # Use same dtype         )         new_optimizer = optim.AdamW(new_model.parameters(), lr=LR)     ...

[View in documentation](3d_parallel_checks.py_docs.md)

### `new_outputs`

Occurrences: 2

Context: ...    original_outputs = model(**batch)             new_outputs = new_model(**batch)             torch.testing.as...

[View in documentation](3d_parallel_checks.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...forward pass verification...")         with torch.no_grad():             # Use the last batch for verificat...

[View in documentation](3d_parallel_checks.py_docs.md)

### `norm_type`

Occurrences: 6

Context: ...   gradnorm = model.clip_grad_norm_(max_norm=1.0, norm_type=2.0)                 else:                     as...

[View in documentation](3d_parallel_checks.py_docs.md)

### `not_sync`

Occurrences: 9

Context: ...         sanity_check_tensor_sync(param, tp_mesh, not_sync=True)             elif isinstance(param, DTensor)...

[View in documentation](3d_parallel_checks.py_docs.md)

### `nproc_per_node`

Occurrences: 7

Context: ...IBLE_DEVICES=5,6,7 TP_SIZE=2 DP_SIZE=2 torchrun --nproc_per_node=4 --rdzv_endpoint=localhost:29503 test_train.py C...

[View in documentation](3d_parallel_checks.py_docs.md)

### `nullcontext`

Occurrences: 2

Context: ...ctions.abc import Iterable from contextlib import nullcontext from typing import Optional  import torch import ...

[View in documentation](3d_parallel_checks.py_docs.md)

### `num_key_value_heads`

Occurrences: 3

Context: ...ist.is_initialized():         assert model.config.num_key_value_heads % tp_mesh.size() == 0, (             f"num_key_va...

[View in documentation](3d_parallel_checks.py_docs.md)

### `num_proc`

Occurrences: 1

Context: ...000,  # Process in batches for efficiency         num_proc=60,     )     logger.info(f"Dataset packed. New s...

[View in documentation](3d_parallel_checks.py_docs.md)

### `num_replicas`

Occurrences: 1

Context: ...= DistributedSampler(             packed_dataset, num_replicas=dp_mesh.size(), rank=dp_mesh.get_local_rank(), sh...

[View in documentation](3d_parallel_checks.py_docs.md)

### `num_sequences`

Occurrences: 2

Context: ...uences of seq_len + 1 (for input + label)         num_sequences = len(all_tokens) // (seq_len + 1)         packed...

[View in documentation](3d_parallel_checks.py_docs.md)

### `num_train_steps`

Occurrences: 4

Context: ...ch size     seq_len = 1024  # Sequence length     num_train_steps = 10000  # Number of training steps     LR = 1e-5...

[View in documentation](3d_parallel_checks.py_docs.md)

### `optim_state_dict`

Occurrences: 1

Context: ....optimizer, model_state_dict=state_dict["model"], optim_state_dict=state_dict["optim"]         )   def sanity_check_...

[View in documentation](3d_parallel_checks.py_docs.md)

### `optimizer_state_dict`

Occurrences: 2

Context: ...  def state_dict(self):         model_state_dict, optimizer_state_dict = get_state_dict(self.model, self.optimizer)     ...

[View in documentation](3d_parallel_checks.py_docs.md)

### `original_outputs`

Occurrences: 2

Context: ...  # Ensure batch is on correct device             original_outputs = model(**batch)             new_outputs = new_mo...

[View in documentation](3d_parallel_checks.py_docs.md)

### `original_params`

Occurrences: 4

Context: ... total_norm   def check_params_sync(model_params, original_params):     """     Check if original_params are being ...

[View in documentation](3d_parallel_checks.py_docs.md)

### `packed_dataset`

Occurrences: 6

Context: ...d_labels}      # Apply packing to the dataset     packed_dataset = tokenized_dataset.map(         create_packed_se...

[View in documentation](3d_parallel_checks.py_docs.md)

### `packed_input_ids`

Occurrences: 3

Context: ...uences = len(all_tokens) // (seq_len + 1)         packed_input_ids = []         packed_labels = []          for i in...

[View in documentation](3d_parallel_checks.py_docs.md)

### `packed_labels`

Occurrences: 3

Context: ...eq_len + 1)         packed_input_ids = []         packed_labels = []          for i in range(num_sequences):     ...

[View in documentation](3d_parallel_checks.py_docs.md)

### `pad_token`

Occurrences: 4

Context: ...izer.from_pretrained(model_name)     if tokenizer.pad_token is None:         tokenizer.pad_token = tokenizer....

[View in documentation](3d_parallel_checks.py_docs.md)

### `param_groups`

Occurrences: 3

Context: ...                     )             elif name1 == "param_groups":                 # Compare param_groups (excludi...

[View in documentation](3d_parallel_checks.py_docs.md)

### `param_id`

Occurrences: 4

Context: ...ctionaries for each parameter                 for param_id, param_state1 in state1.items():                 ...

[View in documentation](3d_parallel_checks.py_docs.md)

### `param_name`

Occurrences: 3

Context: ...by removing 'module.' prefix if it exists         param_name = name.replace("module.", "")          # Add weig...

[View in documentation](3d_parallel_checks.py_docs.md)

### `position_ids`

Occurrences: 7

Context: ...         optimizer.zero_grad()              # Add position_ids to batch before CP sharding             batch_siz...

[View in documentation](3d_parallel_checks.py_docs.md)

### `raw_dataset`

Occurrences: 2

Context: ...logger.info("Loading TinyStories dataset...")     raw_dataset = load_dataset("roneneldan/TinyStories", split="t...

[View in documentation](3d_parallel_checks.py_docs.md)

### `rdzv_endpoint`

Occurrences: 3

Context: ...TP_SIZE=2 DP_SIZE=2 torchrun --nproc_per_node=4 --rdzv_endpoint=localhost:29503 test_train.py CP_SIZE=2 DP_SIZE=2...

[View in documentation](3d_parallel_checks.py_docs.md)

### `remove_columns`

Occurrences: 2

Context: ... raw_dataset.map(tokenize_function, batched=True, remove_columns=["text"])     logger.info(f"Dataset loaded and to...

[View in documentation](3d_parallel_checks.py_docs.md)

### `requires_grad`

Occurrences: 3

Context: ...   assert len([p for p in model.parameters() if p.requires_grad]) > 0, (         "No gradients found in model. Pr...

[View in documentation](3d_parallel_checks.py_docs.md)

### `requires_grad_`

Occurrences: 1

Context: ...               # local_grad = local_grad.detach().requires_grad_(True)                     torch.distributed.all_r...

[View in documentation](3d_parallel_checks.py_docs.md)

### `reshard_after_forward`

Occurrences: 2

Context: ...     fully_shard(transformer_block, mesh=dp_mesh, reshard_after_forward=False)         # fully_shard(model.model, mesh=dp...

[View in documentation](3d_parallel_checks.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...dding=False, truncation=True, max_length=seq_len, return_tensors=None         )         # Set labels to be the sam...

[View in documentation](3d_parallel_checks.py_docs.md)

### `safe_serialization`

Occurrences: 1

Context: ..._nondist"         model.save_pretrained(save_dir, safe_serialization=False)         tokenizer.save_pretrained(save_dir...

[View in documentation](3d_parallel_checks.py_docs.md)

### `sanity_check_tensor_sync`

Occurrences: 18

Context: ...e, param in model.named_parameters():             sanity_check_tensor_sync(param, dp_mesh)          # assert model is differ...

[View in documentation](3d_parallel_checks.py_docs.md)

### `save_dir`

Occurrences: 4

Context: ... to regular save for non-distributed case         save_dir = "test_model_nondist"         model.save_pretrai...

[View in documentation](3d_parallel_checks.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...    save_dir = "test_model_nondist"         model.save_pretrained(save_dir, safe_serialization=False)         token...

[View in documentation](3d_parallel_checks.py_docs.md)

### `sdpa_backend`

Occurrences: 3

Context: ..."CP_SIZE", "1"))  # Add CP size configuration     sdpa_backend = SDPBackend.FLASH_ATTENTION  # For CP     # sdpa...

[View in documentation](3d_parallel_checks.py_docs.md)

### `sdpa_kernel`

Occurrences: 2

Context: ...rallel from torch.nn.attention import SDPBackend, sdpa_kernel from torch.utils.data import DataLoader, default_...

[View in documentation](3d_parallel_checks.py_docs.md)

### `seq_len`

Occurrences: 16

Context: ...l_batch_size = 8  # Desired global batch size     seq_len = 1024  # Sequence length     num_train_steps = 1...

[View in documentation](3d_parallel_checks.py_docs.md)

### `set_device`

Occurrences: 1

Context: ... int(os.environ["LOCAL_RANK"])         torch.cuda.set_device(local_rank)          assert world_size == tp_size...

[View in documentation](3d_parallel_checks.py_docs.md)

### `set_rotate_method`

Occurrences: 2

Context: ...distributed.tensor.experimental._attention import set_rotate_method  # set_rotate_method("alltoall")  # rotate shards...

[View in documentation](3d_parallel_checks.py_docs.md)

### `set_state_dict`

Occurrences: 2

Context: ...uted.checkpoint.state_dict import get_state_dict, set_state_dict from torch.distributed.checkpoint.stateful import...

[View in documentation](3d_parallel_checks.py_docs.md)

### `sharding_strategy`

Occurrences: 1

Context: ...         model = FSDP(model, device_mesh=dp_mesh, sharding_strategy=ShardingStrategy.NO_SHARD)         # FSDP2       ...

[View in documentation](3d_parallel_checks.py_docs.md)

### `shift_labels`

Occurrences: 1

Context: ...                      logits=logits, labels=None, shift_labels=labels, vocab_size=model.config.vocab_size       ...

[View in documentation](3d_parallel_checks.py_docs.md)

### `start_idx`

Occurrences: 8

Context: ...       for i in range(num_sequences):             start_idx = i * (seq_len + 1)             end_idx = start_i...

[View in documentation](3d_parallel_checks.py_docs.md)

### `state_dict`

Occurrences: 13

Context: ...rt load_dataset from torch.distributed.checkpoint.state_dict import get_state_dict, set_state_dict from torch....

[View in documentation](3d_parallel_checks.py_docs.md)

### `submodules`

Occurrences: 1

Context: ...ld attr         # Recursively get parameters from submodules         for param in get_parameters(module):     ...

[View in documentation](3d_parallel_checks.py_docs.md)

### `test_model_nondist`

Occurrences: 1

Context: ...save for non-distributed case         save_dir = "test_model_nondist"         model.save_pretrained(save_dir, safe_ser...

[View in documentation](3d_parallel_checks.py_docs.md)

### `test_train`

Occurrences: 8

Context: ...-nproc_per_node=4 --rdzv_endpoint=localhost:29503 test_train.py CP_SIZE=2 DP_SIZE=2 torchrun --nproc_per_node=...

[View in documentation](3d_parallel_checks.py_docs.md)

### `to_local`

Occurrences: 11

Context: ...orch.testing.assert_close(                 param1.to_local(),                 param2.to_local(),            ...

[View in documentation](3d_parallel_checks.py_docs.md)

### `tokenize_function`

Occurrences: 2

Context: ...rain[:1%]")  # Use 1% for faster testing      def tokenize_function(examples):         # Tokenize the text without pa...

[View in documentation](3d_parallel_checks.py_docs.md)

### `tokenized_batch`

Occurrences: 4

Context: ...      # Tokenize the text without padding         tokenized_batch = tokenizer(             examples["text"], paddin...

[View in documentation](3d_parallel_checks.py_docs.md)

### `tokenized_dataset`

Occurrences: 4

Context: ..._ids"].copy()         return tokenized_batch      tokenized_dataset = raw_dataset.map(tokenize_function, batched=True...

[View in documentation](3d_parallel_checks.py_docs.md)

### `torch`

Occurrences: 57

Context: ...t nullcontext from typing import Optional  import torch import torch.distributed as dist import torch.dis...

[View in documentation](3d_parallel_checks.py_docs.md)

### `torch.distributed`

Occurrences: 15

Context: ... from typing import Optional  import torch import torch.distributed as dist import torch.distributed.checkpoint as dc...

[View in documentation](3d_parallel_checks.py_docs.md)

### `torch.distributed.checkpoint`

Occurrences: 3

Context: ...ort torch import torch.distributed as dist import torch.distributed.checkpoint as dcp import torch.nn as nn import torch.optim a...

[View in documentation](3d_parallel_checks.py_docs.md)

### `torch.distributed.checkpoint.state_dict`

Occurrences: 1

Context: ...port wandb from datasets import load_dataset from torch.distributed.checkpoint.state_dict import get_state_dict, set_state_dict from torch....

[View in documentation](3d_parallel_checks.py_docs.md)

### `torch.distributed.checkpoint.stateful`

Occurrences: 1

Context: ...e_dict import get_state_dict, set_state_dict from torch.distributed.checkpoint.stateful import Stateful from torch.distributed.device_mes...

[View in documentation](3d_parallel_checks.py_docs.md)

### `torch.distributed.device_mesh`

Occurrences: 1

Context: ...tributed.checkpoint.stateful import Stateful from torch.distributed.device_mesh import DeviceMesh from torch.distributed.fsdp imp...

[View in documentation](3d_parallel_checks.py_docs.md)

### `torch.distributed.fsdp`

Occurrences: 2

Context: ...ch.distributed.device_mesh import DeviceMesh from torch.distributed.fsdp import FullyShardedDataParallel as FSDP from torc...

[View in documentation](3d_parallel_checks.py_docs.md)

### `torch.distributed.tensor`

Occurrences: 4

Context: ...rch.distributed.fsdp import ShardingStrategy from torch.distributed.tensor import DTensor from torch.distributed.tensor.expe...

[View in documentation](3d_parallel_checks.py_docs.md)

### `torch.distributed.tensor.experimental`

Occurrences: 3

Context: ...from torch.distributed.tensor import DTensor from torch.distributed.tensor.experimental import context_parallel from torch.nn.attention i...

[View in documentation](3d_parallel_checks.py_docs.md)

### `torch.distributed.tensor.experimental._attention`

Occurrences: 2

Context: ...O, ) logger = logging.getLogger(__name__)  # from torch.distributed.tensor.experimental._attention import set_rotate_method  # set_rotate_method("al...

[View in documentation](3d_parallel_checks.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...import torch.distributed.checkpoint as dcp import torch.nn as nn import torch.optim as optim import wandb fr...

[View in documentation](3d_parallel_checks.py_docs.md)

### `torch.nn.attention`

Occurrences: 1

Context: ....tensor.experimental import context_parallel from torch.nn.attention import SDPBackend, sdpa_kernel from torch.utils.d...

[View in documentation](3d_parallel_checks.py_docs.md)

### `torch.optim`

Occurrences: 1

Context: ...ed.checkpoint as dcp import torch.nn as nn import torch.optim as optim import wandb from datasets import load_d...

[View in documentation](3d_parallel_checks.py_docs.md)

### `torch.utils.data`

Occurrences: 2

Context: ....nn.attention import SDPBackend, sdpa_kernel from torch.utils.data import DataLoader, default_collate from torch.uti...

[View in documentation](3d_parallel_checks.py_docs.md)

### `torch.utils.data.distributed`

Occurrences: 1

Context: ...tils.data import DataLoader, default_collate from torch.utils.data.distributed import DistributedSampler  from transformers impo...

[View in documentation](3d_parallel_checks.py_docs.md)

### `total_norm`

Occurrences: 7

Context: ...al norm     if norm_type == float("inf"):         total_norm = max(p.grad.detach().abs().max() for p in parame...

[View in documentation](3d_parallel_checks.py_docs.md)

### `tp_dp_test`

Occurrences: 2

Context: ...             wandb.init(                 project="tp_dp_test",                 config={                     "t...

[View in documentation](3d_parallel_checks.py_docs.md)

### `tp_mesh`

Occurrences: 16

Context: ...=mesh, mesh_dim_names=("dp", "tp", "cp"))         tp_mesh = world_mesh["tp"]         dp_mesh = world_mesh["...

[View in documentation](3d_parallel_checks.py_docs.md)

### `tp_plan`

Occurrences: 1

Context: ..._mesh if dist.is_initialized() else None,         tp_plan="auto",         dtype=torch.bfloat16,     )     l...

[View in documentation](3d_parallel_checks.py_docs.md)

### `tp_size`

Occurrences: 11

Context: ... rotate shards using all-to-all   def main():     tp_size = int(os.environ.get("TP_SIZE", "1"))     dp_size...

[View in documentation](3d_parallel_checks.py_docs.md)

### `transformer_block`

Occurrences: 2

Context: ...gStrategy.NO_SHARD)         # FSDP2         # for transformer_block in model.model.layers:         #     fully_shard(...

[View in documentation](3d_parallel_checks.py_docs.md)

### `transformers`

Occurrences: 1

Context: ....data.distributed import DistributedSampler  from transformers import AutoModelForCausalLM, AutoTokenizer   igno...

[View in documentation](3d_parallel_checks.py_docs.md)

### `typing`

Occurrences: 1

Context: ... Iterable from contextlib import nullcontext from typing import Optional  import torch import torch.distri...

[View in documentation](3d_parallel_checks.py_docs.md)

### `update_model_parameters`

Occurrences: 1

Context: ...parameters(module):             yield param   def update_model_parameters(model: nn.Module) -> None:     """     Update mod...

[View in documentation](3d_parallel_checks.py_docs.md)

### `use_ddp`

Occurrences: 6

Context: ...sing device: {device} for non-model tensors")     use_ddp = False     if dist.is_initialized() and dp_mesh....

[View in documentation](3d_parallel_checks.py_docs.md)

### `use_deterministic_algorithms`

Occurrences: 1

Context: ...s.environ.get("IGNORE_SANITY", "0")) == 1 # torch.use_deterministic_algorithms(True) torch.backends.cudnn.deterministic = True  ...

[View in documentation](3d_parallel_checks.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ... logits=logits, labels=None, shift_labels=labels, vocab_size=model.config.vocab_size                     )    ...

[View in documentation](3d_parallel_checks.py_docs.md)

### `wandb`

Occurrences: 11

Context: ...torch.nn as nn import torch.optim as optim import wandb from datasets import load_dataset from torch.dist...

[View in documentation](3d_parallel_checks.py_docs.md)

### `weight_decay`

Occurrences: 2

Context: ...                   "lr": LR,                     "weight_decay": 0.1,                 },                 name=f"...

[View in documentation](3d_parallel_checks.py_docs.md)

### `world_mesh`

Occurrences: 11

Context: ..._size).reshape(dp_size, tp_size, cp_size)         world_mesh = DeviceMesh(device_type="cuda", mesh=mesh, mesh_...

[View in documentation](3d_parallel_checks.py_docs.md)

### `world_size`

Occurrences: 9

Context: ...up("nccl")         rank = dist.get_rank()         world_size = dist.get_world_size()         local_rank = int(...

[View in documentation](3d_parallel_checks.py_docs.md)

### `zero_grad`

Occurrences: 1

Context: ...], dp_mesh, not_sync=True)              optimizer.zero_grad()              # Add position_ids to batch before...

[View in documentation](3d_parallel_checks.py_docs.md)

