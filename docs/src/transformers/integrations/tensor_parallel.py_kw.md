# Keywords: tensor_parallel.py

**File**: `src/transformers/integrations/tensor_parallel.py`
**Keywords extracted**: 207

---

## Keyword Index

### `ColwiseParallel`

Occurrences: 7

Context: ...run_check=False)         return parameter   class ColwiseParallel(TensorParallelLayer):     """     General tensor ...

[View in documentation](tensor_parallel.py_docs.md)

### `DTensor`

Occurrences: 41

Context: ...ailable:     from torch.distributed.tensor import DTensor, Placement, Replicate, Shard   def initialize_ten...

[View in documentation](tensor_parallel.py_docs.md)

### `DistributedConfig`

Occurrences: 2

Context: ...t from torch import nn  from ..distributed import DistributedConfig from ..utils import is_torch_greater_or_equal, lo...

[View in documentation](tensor_parallel.py_docs.md)

### `GatherParallel`

Occurrences: 3

Context: ... bit unconventional, you need local tensors class GatherParallel(TensorParallelLayer):     """     Simple class us...

[View in documentation](tensor_parallel.py_docs.md)

### `GeneralInterface`

Occurrences: 2

Context: ...ter_or_equal, logging from ..utils.generic import GeneralInterface   logger = logging.get_logger(__name__)  # Cache ...

[View in documentation](tensor_parallel.py_docs.md)

### `GroupedGemmParallel`

Occurrences: 2

Context: ...uires_grad=parameter.is_floating_point())   class GroupedGemmParallel(TensorParallelLayer):     """     Applies Expert ...

[View in documentation](tensor_parallel.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](tensor_parallel.py_docs.md)

### `IsolatedParallel`

Occurrences: 3

Context: ...prepare_output_fn, None, None),         )   class IsolatedParallel(TensorParallelLayer):     """     This class is u...

[View in documentation](tensor_parallel.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ... sequence dimension. This currently supports ``nn.LayerNorm``, ``nn.Dropout``, and the     `RMSNorm python im...

[View in documentation](tensor_parallel.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...es how modules are named/numbered when using a nn.ModuleList or nn.Sequential, but will NOT match     numbers ...

[View in documentation](tensor_parallel.py_docs.md)

### `NotImplementedError`

Occurrences: 5

Context: ... to_contiguous, rank, device_mesh):         raise NotImplementedError      def prepare_module_tp(self, module: nn.Modul...

[View in documentation](tensor_parallel.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...nctools import partial, reduce from typing import Optional  import torch import torch.distributed as dist fr...

[View in documentation](tensor_parallel.py_docs.md)

### `PackedColwiseParallel`

Occurrences: 1

Context: ...isinstance(outputs, DTensor) else outputs   class PackedColwiseParallel(ColwiseParallel):     def shard_tensor(         s...

[View in documentation](tensor_parallel.py_docs.md)

### `PackedRowwiseParallel`

Occurrences: 2

Context: ...ts, self.use_local_output),             )   class PackedRowwiseParallel(RowwiseParallel):     def shard_tensor(         s...

[View in documentation](tensor_parallel.py_docs.md)

### `ParallelInterface`

Occurrences: 3

Context: ...prepare_output_fn, None, None),         )   class ParallelInterface(GeneralInterface):     # Class instance object, s...

[View in documentation](tensor_parallel.py_docs.md)

### `ParallelStyle`

Occurrences: 2

Context: ...ut, default: True.     Returns:         A :class:`ParallelStyle` object that represents Rowwise sharding of the n...

[View in documentation](tensor_parallel.py_docs.md)

### `PretrainedModel`

Occurrences: 2

Context: ...=None ):     r"""     This function is called in `PretrainedModel.post_init()`. It is responsible of adding hooks  ...

[View in documentation](tensor_parallel.py_docs.md)

### `ReduceOp`

Occurrences: 2

Context: ...or):             dist.all_reduce(outputs, op=dist.ReduceOp.SUM, async_op=False)         else:             di...

[View in documentation](tensor_parallel.py_docs.md)

### `ReplicateParallel`

Occurrences: 2

Context: ...prepare_output_fn, None, None),         )   class ReplicateParallel(TensorParallelLayer):     """     This class is u...

[View in documentation](tensor_parallel.py_docs.md)

### `RouterParallel`

Occurrences: 3

Context: ...= param.contiguous()         return param   class RouterParallel(TensorParallelLayer):     """     Allows to resha...

[View in documentation](tensor_parallel.py_docs.md)

### `RowwiseParallel`

Occurrences: 6

Context: ...uires_grad=parameter.is_floating_point())   class RowwiseParallel(TensorParallelLayer):     """     Partition a com...

[View in documentation](tensor_parallel.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...ing     # Without upcasting, the slicing causes : RuntimeError: "index_cpu" not implemented for 'Float8_e4m3fn' ...

[View in documentation](tensor_parallel.py_docs.md)

### `SequenceParallel`

Occurrences: 6

Context: ...uires_grad=parameter.is_floating_point())   class SequenceParallel(TensorParallelLayer):     """     SequenceParalle...

[View in documentation](tensor_parallel.py_docs.md)

### `TensorParallelLayer`

Occurrences: 11

Context: ... outputs, device_mesh))     return module   class TensorParallelLayer:     """     General tensor parallel layer for tr...

[View in documentation](tensor_parallel.py_docs.md)

### `ValueError`

Occurrences: 11

Context: ...ze is not None and tp_plan is None:         raise ValueError("tp_plan has to be set when tp_size is passed.") ...

[View in documentation](tensor_parallel.py_docs.md)

### `__future__`

Occurrences: 1

Context: ...issions and # limitations under the License. from __future__ import annotations  import math import operator i...

[View in documentation](tensor_parallel.py_docs.md)

### `__init__`

Occurrences: 15

Context: ...e corresponding DTensor     shard = None      def __init__(self, device_mesh=None, rank=None, empty_param=No...

[View in documentation](tensor_parallel.py_docs.md)

### `_blocks_to_block_sizes`

Occurrences: 2

Context: ...    return device_map, device_mesh, tp_size   def _blocks_to_block_sizes(total_size: int, blocks: int | list[int]) -> list...

[View in documentation](tensor_parallel.py_docs.md)

### `_get_parameter_tp_plan`

Occurrences: 4

Context: ...(\.|$)", lambda m: ".*" + m.group(1), name)   def _get_parameter_tp_plan(parameter_name: str, tp_plan: dict[str, str], is_...

[View in documentation](tensor_parallel.py_docs.md)

### `_prepare_input_fn`

Occurrences: 14

Context: ...ty_param = empty_param      @staticmethod     def _prepare_input_fn(input_layouts, desired_input_layouts, mod, inputs...

[View in documentation](tensor_parallel.py_docs.md)

### `_prepare_output_fn`

Occurrences: 14

Context: ...uts, device_mesh): ...      @staticmethod     def _prepare_output_fn(output_layouts, use_local_output, mod, outputs, d...

[View in documentation](tensor_parallel.py_docs.md)

### `accept_dev`

Occurrences: 1

Context: ...== "xpu" and not is_torch_greater_or_equal("2.8", accept_dev=True):                     backend = "ccl"       ...

[View in documentation](tensor_parallel.py_docs.md)

### `actual_sharded_dim`

Occurrences: 4

Context: ...gate and up projections together."         )      actual_sharded_dim = sharded_dim if sharded_dim >= 0 else sharded_di...

[View in documentation](tensor_parallel.py_docs.md)

### `add_tensor_parallel_hooks_to_module`

Occurrences: 2

Context: ...device_mesh, tp_plan)     return state_dict   def add_tensor_parallel_hooks_to_module(     model, module, tp_plan, layer_name, current_...

[View in documentation](tensor_parallel.py_docs.md)

### `all_reduce`

Occurrences: 2

Context: ...instance(outputs, torch.Tensor):             dist.all_reduce(outputs, op=dist.ReduceOp.SUM, async_op=False)   ...

[View in documentation](tensor_parallel.py_docs.md)

### `annotations`

Occurrences: 1

Context: ...tations under the License. from __future__ import annotations  import math import operator import os import re ...

[View in documentation](tensor_parallel.py_docs.md)

### `async_op`

Occurrences: 8

Context: ...   dist.all_reduce(outputs, op=dist.ReduceOp.SUM, async_op=False)         else:             dist.all_reduce(...

[View in documentation](tensor_parallel.py_docs.md)

### `axis_npp_abs`

Occurrences: 3

Context: ...ed_projs)     axis_ws_abs = len(prefix_shape)     axis_npp_abs = len(prefix_shape) + 1      permute_order = list...

[View in documentation](tensor_parallel.py_docs.md)

### `axis_ws_abs`

Occurrences: 3

Context: ...to be permuted (world_size, num_packed_projs)     axis_ws_abs = len(prefix_shape)     axis_npp_abs = len(prefix...

[View in documentation](tensor_parallel.py_docs.md)

### `backend_map`

Occurrences: 2

Context: ... = int(os.environ["WORLD_SIZE"])                  backend_map = {"cuda": "nccl", "cpu": "gloo", "xpu": "xccl", ...

[View in documentation](tensor_parallel.py_docs.md)

### `block_offset`

Occurrences: 4

Context: ...otal_size, blocks=2)      tensors_slices = []     block_offset = 0     for block_size in block_sizes:         sh...

[View in documentation](tensor_parallel.py_docs.md)

### `block_size`

Occurrences: 3

Context: ... tensors_slices = []     block_offset = 0     for block_size in block_sizes:         shard_block_size = block_...

[View in documentation](tensor_parallel.py_docs.md)

### `block_sizes`

Occurrences: 2

Context: ...hape[dim]     world_size = device_mesh.size()     block_sizes = _blocks_to_block_sizes(total_size=total_size, b...

[View in documentation](tensor_parallel.py_docs.md)

### `colwise_rep`

Occurrences: 1

Context: ...       "rowwise": RowwiseParallel(),             "colwise_rep": ColwiseParallel(output_layouts=Replicate()),   ...

[View in documentation](tensor_parallel.py_docs.md)

### `convert_local_tensor_to_dtensor`

Occurrences: 2

Context: ...ES: ParallelInterface = ParallelInterface()   def convert_local_tensor_to_dtensor(     parameter: torch.Tensor, parameter_name: str...

[View in documentation](tensor_parallel.py_docs.md)

### `corresponding`

Occurrences: 4

Context: ...ard receives one slice from the gate part and the corresponding slice from the up part.      For instance:     • ...

[View in documentation](tensor_parallel.py_docs.md)

### `current_device`

Occurrences: 6

Context: ...          device_type = "cpu"  # fallback         current_device = getattr(torch, device_type)         if not torc...

[View in documentation](tensor_parallel.py_docs.md)

### `current_module_plan`

Occurrences: 6

Context: ...o_module(     model, module, tp_plan, layer_name, current_module_plan, device_mesh, parameter_name=None ):     r"""    ...

[View in documentation](tensor_parallel.py_docs.md)

### `current_shard_plan`

Occurrences: 5

Context: ...can i loop over modules?     rank = int(rank)     current_shard_plan = _get_parameter_tp_plan(parameter_name, tp_plan)...

[View in documentation](tensor_parallel.py_docs.md)

### `desired_input_layouts`

Occurrences: 23

Context: ...icmethod     def _prepare_input_fn(input_layouts, desired_input_layouts, mod, inputs, device_mesh): ...      @staticmetho...

[View in documentation](tensor_parallel.py_docs.md)

### `device_map`

Occurrences: 8

Context: ...ne, tp_size: int | None = None, device_mesh=None, device_map=None ):     r"""     Sets up the device mesh and ...

[View in documentation](tensor_parallel.py_docs.md)

### `device_mesh`

Occurrences: 134

Context: ...ict[str, str] | None, tp_size: int | None = None, device_mesh=None, device_map=None ):     r"""     Sets up the...

[View in documentation](tensor_parallel.py_docs.md)

### `device_type`

Occurrences: 14

Context: ...accelerator is available, it returns CPU.         device_type = torch._C._get_accelerator().type         if dev...

[View in documentation](tensor_parallel.py_docs.md)

### `distribute_model`

Occurrences: 1

Context: ...ot sharded: {', '.join(unsharded_layers)}")   def distribute_model(model, tp_plan, distributed_config, device_mesh, ...

[View in documentation](tensor_parallel.py_docs.md)

### `distribute_module`

Occurrences: 6

Context: ...=torch.int64)  # empty allocates memory....   def distribute_module(     module: nn.Module,     device_mesh=None,    ...

[View in documentation](tensor_parallel.py_docs.md)

### `distributed_config`

Occurrences: 7

Context: ...layers)}")   def distribute_model(model, tp_plan, distributed_config, device_mesh, tp_size):     model._tp_size = tp_s...

[View in documentation](tensor_parallel.py_docs.md)

### `empty_param`

Occurrences: 56

Context: ....float8_e4m3fn, }   def get_packed_weights(param, empty_param, device_mesh, rank, dim):     """     When weight...

[View in documentation](tensor_parallel.py_docs.md)

### `ep_rank`

Occurrences: 10

Context: ...):         empty_param = self.empty_param         ep_rank = self.rank         device_mesh = self.device_mes...

[View in documentation](tensor_parallel.py_docs.md)

### `ep_router`

Occurrences: 1

Context: ...rouped_gemm": GroupedGemmParallel(),             "ep_router": RouterParallel(),         }         if is_torch...

[View in documentation](tensor_parallel.py_docs.md)

### `ep_size`

Occurrences: 5

Context: ...p the masking index.         """         ep_rank, ep_size = device_mesh.get_local_rank(), device_mesh.size(...

[View in documentation](tensor_parallel.py_docs.md)

### `expected_keys`

Occurrences: 2

Context: ...ssign=True)     return param   def verify_tp_plan(expected_keys: list[str], tp_plan: dict[str, str] | None):     ...

[View in documentation](tensor_parallel.py_docs.md)

### `expert_parallel_group`

Occurrences: 1

Context: ...t_layouts, mod, inputs, device_mesh):         mod.expert_parallel_group = device_mesh.get_group()         if inputs and i...

[View in documentation](tensor_parallel.py_docs.md)

### `final_ordered_tensor`

Occurrences: 2

Context: ...e should be the same as reconstructed_tensor.     final_ordered_tensor = tensor_permuted.reshape_as(packed_parameter)   ...

[View in documentation](tensor_parallel.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ...           distributed_config = DistributedConfig.from_dict(distributed_config)         model.config.distribu...

[View in documentation](tensor_parallel.py_docs.md)

### `from_local`

Occurrences: 11

Context: ...sor, DTensor):             input_tensor = DTensor.from_local(input_tensor, device_mesh, input_layouts, run_che...

[View in documentation](tensor_parallel.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...te_param     r"""     This function is called in `from_pretrained` when loading a model's checkpoints.     It recei...

[View in documentation](tensor_parallel.py_docs.md)

### `full_tensor`

Occurrences: 2

Context: ...e_proj and up_proj) and then sharded,     DTensor.full_tensor() might produce an interleaved layout like [G0, U...

[View in documentation](tensor_parallel.py_docs.md)

### `functools`

Occurrences: 1

Context: ...ort math import operator import os import re from functools import partial, reduce from typing import Optiona...

[View in documentation](tensor_parallel.py_docs.md)

### `gate`

Occurrences: 5

Context: ...ng the last dimension, you need to interleave the gate and up values:      Now, if we shard along the la...

[View in documentation](tensor_parallel.py_docs.md)

### `gate_proj`

Occurrences: 3

Context: ...shard gets its correct share.     So if you have: gate_proj       ( 16, 5120, 8190)     and             up_pr...

[View in documentation](tensor_parallel.py_docs.md)

### `gate_up_proj`

Occurrences: 4

Context: ... rank, dim):     """     When weights are packed (gate_up_proj), we need to make sure each shard gets its correc...

[View in documentation](tensor_parallel.py_docs.md)

### `generic_keys`

Occurrences: 3

Context: ... """      if tp_plan is None:         return      generic_keys = {replace_layer_number_by_wildcard(key) for key ...

[View in documentation](tensor_parallel.py_docs.md)

### `generic_param_name`

Occurrences: 10

Context: ... parent classes for `post_init` calls     """     generic_param_name = replace_layer_number_by_wildcard(parameter_name...

[View in documentation](tensor_parallel.py_docs.md)

### `get_dtype`

Occurrences: 1

Context: ...ck_offset += block_size      slice_dtype = slice_.get_dtype()     # Handle F8_E4M3 dtype by converting to flo...

[View in documentation](tensor_parallel.py_docs.md)

### `get_group`

Occurrences: 1

Context: ...:         mod.expert_parallel_group = device_mesh.get_group()         if inputs and isinstance(inputs[0], DTe...

[View in documentation](tensor_parallel.py_docs.md)

### `get_local_rank`

Occurrences: 1

Context: ...       """         ep_rank, ep_size = device_mesh.get_local_rank(), device_mesh.size()         if mod.num_experts ...

[View in documentation](tensor_parallel.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...eneric import GeneralInterface   logger = logging.get_logger(__name__)  # Cache this result has it's a C FFI c...

[View in documentation](tensor_parallel.py_docs.md)

### `get_packed_weights`

Occurrences: 6

Context: ...nt64,     "F8_E4M3": torch.float8_e4m3fn, }   def get_packed_weights(param, empty_param, device_mesh, rank, dim):     ...

[View in documentation](tensor_parallel.py_docs.md)

### `get_rank`

Occurrences: 1

Context: ...ter_tp_plan(parameter_name, tp_plan)      if dist.get_rank() == 0:         if current_shard_plan is None:   ...

[View in documentation](tensor_parallel.py_docs.md)

### `get_shape`

Occurrences: 6

Context: ...empty_param.dim() == 3 and dim == 1 and len(param.get_shape()) == 2:         dim = 0     elif empty_param.dim...

[View in documentation](tensor_parallel.py_docs.md)

### `get_submodule`

Occurrences: 1

Context: ...an = model.tp_plan or {}     module_to_tp = model.get_submodule(param_name)  # TODO: can i loop over modules?    ...

[View in documentation](tensor_parallel.py_docs.md)

### `get_tensor_shard`

Occurrences: 5

Context: ...parameter)      return final_ordered_tensor   def get_tensor_shard(param, empty_param, device_mesh, rank, dim, tenso...

[View in documentation](tensor_parallel.py_docs.md)

### `get_world_size`

Occurrences: 1

Context: ...ize if tp_size is not None else torch.distributed.get_world_size()         device_mesh = torch.distributed.init_de...

[View in documentation](tensor_parallel.py_docs.md)

### `global_num_experts`

Occurrences: 8

Context: ...k         device_mesh = self.device_mesh          global_num_experts = empty_param.shape[0]         if global_num_expe...

[View in documentation](tensor_parallel.py_docs.md)

### `grouped_gemm`

Occurrences: 1

Context: ...   "replicate": ReplicateParallel(),             "grouped_gemm": GroupedGemmParallel(),             "ep_router":...

[View in documentation](tensor_parallel.py_docs.md)

### `index_cpu`

Occurrences: 1

Context: ...ut upcasting, the slicing causes : RuntimeError: "index_cpu" not implemented for 'Float8_e4m3fn'     casted =...

[View in documentation](tensor_parallel.py_docs.md)

### `init_device_mesh`

Occurrences: 3

Context: ...ld_size()         device_mesh = torch.distributed.init_device_mesh(tp_device.type, (tp_size,))     else:         if ...

[View in documentation](tensor_parallel.py_docs.md)

### `init_process_group`

Occurrences: 1

Context: ...ackend = "ccl"                  torch.distributed.init_process_group(backend=backend, rank=rank, world_size=world_size...

[View in documentation](tensor_parallel.py_docs.md)

### `initialize_tensor_parallelism`

Occurrences: 1

Context: ...import DTensor, Placement, Replicate, Shard   def initialize_tensor_parallelism(     tp_plan: str | dict[str, str] | None, tp_siz...

[View in documentation](tensor_parallel.py_docs.md)

### `input_fn`

Occurrences: 3

Context: ...     module: nn.Module,     device_mesh=None,     input_fn=None,     output_fn=None, ) -> nn.Module:     """...

[View in documentation](tensor_parallel.py_docs.md)

### `input_layouts`

Occurrences: 33

Context: ...aram      @staticmethod     def _prepare_input_fn(input_layouts, desired_input_layouts, mod, inputs, device_mesh)...

[View in documentation](tensor_parallel.py_docs.md)

### `input_tensor`

Occurrences: 34

Context: ...ut placements/sharding with input_layouts         input_tensor = inputs[0]         if isinstance(input_tensor, D...

[View in documentation](tensor_parallel.py_docs.md)

### `is_available`

Occurrences: 1

Context: ... _torch_distributed_available = torch.distributed.is_available()   if is_torch_greater_or_equal("2.5") and _torc...

[View in documentation](tensor_parallel.py_docs.md)

### `is_contiguous`

Occurrences: 2

Context: ...empty_param, parameter_name, param_casting_dtype, is_contiguous, rank, device_mesh ):  # TODO: rename to shard_an...

[View in documentation](tensor_parallel.py_docs.md)

### `is_floating_point`

Occurrences: 6

Context: ...n nn.Parameter(parameter, requires_grad=parameter.is_floating_point())      @staticmethod     def _prepare_output_fn(...

[View in documentation](tensor_parallel.py_docs.md)

### `is_initialized`

Occurrences: 1

Context: ...ch, device_type)         if not torch.distributed.is_initialized():             try:                 rank = int(os...

[View in documentation](tensor_parallel.py_docs.md)

### `is_torch_greater_or_equal`

Occurrences: 6

Context: ...uted import DistributedConfig from ..utils import is_torch_greater_or_equal, logging from ..utils.generic import GeneralInter...

[View in documentation](tensor_parallel.py_docs.md)

### `is_weight`

Occurrences: 4

Context: ...lan(parameter_name: str, tp_plan: dict[str, str], is_weight=True) -> str | None:     """     Get the TP style...

[View in documentation](tensor_parallel.py_docs.md)

### `layer_name`

Occurrences: 3

Context: ...llel_hooks_to_module(     model, module, tp_plan, layer_name, current_module_plan, device_mesh, parameter_name...

[View in documentation](tensor_parallel.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...dule_to_tp, param_type, param)     # module_to_tp.load_state_dict({param_type: param}, strict=False, assign=True)  ...

[View in documentation](tensor_parallel.py_docs.md)

### `local_colwise`

Occurrences: 3

Context: ...Parallel(input_layouts=Replicate()),             "local_colwise": ColwiseParallel(use_dtensor=False),            ...

[View in documentation](tensor_parallel.py_docs.md)

### `local_num_experts`

Occurrences: 6

Context: ... {device_mesh.size()} != 0"             )         local_num_experts = global_num_experts // device_mesh.size()       ...

[View in documentation](tensor_parallel.py_docs.md)

### `local_packed_rowwise`

Occurrences: 3

Context: ...         "gather": GatherParallel(),             "local_packed_rowwise": PackedRowwiseParallel(use_dtensor=False),      ...

[View in documentation](tensor_parallel.py_docs.md)

### `local_rank`

Occurrences: 2

Context: ...   rank = int(os.environ["RANK"])                 local_rank = int(os.environ["LOCAL_RANK"])                 w...

[View in documentation](tensor_parallel.py_docs.md)

### `local_rowwise`

Occurrences: 3

Context: ... ColwiseParallel(use_dtensor=False),             "local_rowwise": RowwiseParallel(use_dtensor=False),            ...

[View in documentation](tensor_parallel.py_docs.md)

### `masked_fill`

Occurrences: 4

Context: ..._experts]         router_indices = router_indices.masked_fill((router_indices // num_local_experts) != ep_rank,...

[View in documentation](tensor_parallel.py_docs.md)

### `math`

Occurrences: 2

Context: ...cense. from __future__ import annotations  import math import operator import os import re from functool...

[View in documentation](tensor_parallel.py_docs.md)

### `mesh_dim_names`

Occurrences: 1

Context: ....ndim > 1:             if "tp" not in device_mesh.mesh_dim_names:                 raise ValueError(               ...

[View in documentation](tensor_parallel.py_docs.md)

### `mesh_shape`

Occurrences: 2

Context: ...n the mesh to get the total number of devices     mesh_shape = device_mesh.shape     world_size = reduce(opera...

[View in documentation](tensor_parallel.py_docs.md)

### `model_plan`

Occurrences: 5

Context: ..._plan, dict):         model.tp_plan = tp_plan     model_plan = model.tp_plan     if model_plan is not None and...

[View in documentation](tensor_parallel.py_docs.md)

### `module_name`

Occurrences: 2

Context: ...elif is_weight and "." in generic_param_name and (module_name := generic_param_name.rsplit(".", 1)[0]) in tp_pl...

[View in documentation](tensor_parallel.py_docs.md)

### `module_to_tp`

Occurrences: 4

Context: ...ameter_name     tp_plan = model.tp_plan or {}     module_to_tp = model.get_submodule(param_name)  # TODO: can i ...

[View in documentation](tensor_parallel.py_docs.md)

### `named_modules`

Occurrences: 1

Context: ...ALLEL_STYLES}")         for name, module in model.named_modules():             if not getattr(module, "_is_hooked...

[View in documentation](tensor_parallel.py_docs.md)

### `num_blocks`

Occurrences: 4

Context: ... tensor that was sharded     world_size: int,     num_blocks: int = 2, ) -> torch.Tensor:     """     Reorders...

[View in documentation](tensor_parallel.py_docs.md)

### `num_experts`

Occurrences: 3

Context: ...t_local_rank(), device_mesh.size()         if mod.num_experts % ep_size != 0:             raise ValueError(    ...

[View in documentation](tensor_parallel.py_docs.md)

### `num_local_expert`

Occurrences: 4

Context: ...p_k = 4, and 128experts.         With EP = 8. The num_local_expert should be 128/8 = 16         Imagine router_indic...

[View in documentation](tensor_parallel.py_docs.md)

### `num_local_experts`

Occurrences: 8

Context: ..._experts} % {ep_size} != 0"             )         num_local_experts = mod.num_experts // ep_size         router_score...

[View in documentation](tensor_parallel.py_docs.md)

### `num_packed_projs`

Occurrences: 5

Context: ...rld_size: The tensor parallel world size.         num_packed_projs: The number of projections that were packed toget...

[View in documentation](tensor_parallel.py_docs.md)

### `operator`

Occurrences: 2

Context: ...__future__ import annotations  import math import operator import os import re from functools import partial...

[View in documentation](tensor_parallel.py_docs.md)

### `original_block_size_on_dim`

Occurrences: 2

Context: ... = packed_parameter.shape[actual_sharded_dim]     original_block_size_on_dim = total_size_on_sharded_dim // num_blocks     sha...

[View in documentation](tensor_parallel.py_docs.md)

### `output_fn`

Occurrences: 3

Context: ...ule,     device_mesh=None,     input_fn=None,     output_fn=None, ) -> nn.Module:     """     Copy pasted fro...

[View in documentation](tensor_parallel.py_docs.md)

### `output_layouts`

Occurrences: 27

Context: ......      @staticmethod     def _prepare_output_fn(output_layouts, use_local_output, mod, outputs, device_mesh): .....

[View in documentation](tensor_parallel.py_docs.md)

### `packed_colwise`

Occurrences: 1

Context: ...s colwise it should not use this. Layer should be packed_colwise     # to inform that it needs to read form a pack...

[View in documentation](tensor_parallel.py_docs.md)

### `packed_parameter`

Occurrences: 7

Context: ..._to_dtype[slice_dtype])   def repack_weights(     packed_parameter: torch.Tensor,     sharded_dim: int,  # The dimen...

[View in documentation](tensor_parallel.py_docs.md)

### `parallelize_module`

Occurrences: 2

Context: ...>>> from torch.distributed.tensor.parallel import parallelize_module, SequenceParallel         >>> from torch.distribu...

[View in documentation](tensor_parallel.py_docs.md)

### `param_casting_dtype`

Occurrences: 42

Context: ...tion_tensor(self, param, empty_param, param_type, param_casting_dtype, to_contiguous, rank, device_mesh):         raise...

[View in documentation](tensor_parallel.py_docs.md)

### `param_dim`

Occurrences: 4

Context: ...sion along which to shard the tensor.     """     param_dim = empty_param.ndim     # Flatten the mesh to get ...

[View in documentation](tensor_parallel.py_docs.md)

### `param_name`

Occurrences: 6

Context: ...work well with `.view` for instance)      """     param_name, param_type = parameter_name.rsplit(".", 1) if "....

[View in documentation](tensor_parallel.py_docs.md)

### `param_type`

Occurrences: 33

Context: ...   def partition_tensor(self, param, empty_param, param_type, param_casting_dtype, to_contiguous, rank, device...

[View in documentation](tensor_parallel.py_docs.md)

### `parameter_name`

Occurrences: 15

Context: ... + m.group(1), name)   def _get_parameter_tp_plan(parameter_name: str, tp_plan: dict[str, str], is_weight=True) ->...

[View in documentation](tensor_parallel.py_docs.md)

### `parent_param_name`

Occurrences: 2

Context: ...(key)         elif "." in generic_param_name and (parent_param_name := generic_param_name.rsplit(".", 1)[0]) in tp_pl...

[View in documentation](tensor_parallel.py_docs.md)

### `part_size`

Occurrences: 2

Context: ...l_size} in proportional blocks: {blocks}"         part_size = total_size // total_blocks         return [part...

[View in documentation](tensor_parallel.py_docs.md)

### `partial`

Occurrences: 12

Context: ...perator import os import re from functools import partial, reduce from typing import Optional  import torch...

[View in documentation](tensor_parallel.py_docs.md)

### `partition_tensor`

Occurrences: 11

Context: ..._output, mod, outputs, device_mesh): ...      def partition_tensor(self, param, empty_param, param_type, param_casti...

[View in documentation](tensor_parallel.py_docs.md)

### `permute_order`

Occurrences: 6

Context: ...pe)     axis_npp_abs = len(prefix_shape) + 1      permute_order = list(range(tensor_view.ndim))     permute_order...

[View in documentation](tensor_parallel.py_docs.md)

### `post_forwards`

Occurrences: 1

Context: ... is the place where we add the `pre_forward` and `post_forwards` hooks. These are defined     for each `TensorPar...

[View in documentation](tensor_parallel.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...cases seamlessly! but     not parent classes for `post_init` calls     """     generic_param_name = replace_l...

[View in documentation](tensor_parallel.py_docs.md)

### `pre_forward`

Occurrences: 1

Context: ...p_plan`.      This is the place where we add the `pre_forward` and `post_forwards` hooks. These are defined    ...

[View in documentation](tensor_parallel.py_docs.md)

### `prefix_shape`

Occurrences: 4

Context: ...e = original_block_size_on_dim // world_size      prefix_shape = packed_parameter.shape[:actual_sharded_dim]    ...

[View in documentation](tensor_parallel.py_docs.md)

### `prepare_module_tp`

Occurrences: 6

Context: ...mesh):         raise NotImplementedError      def prepare_module_tp(self, module: nn.Module, device_mesh) -> nn.Modul...

[View in documentation](tensor_parallel.py_docs.md)

### `reconstructed_tensor`

Occurrences: 3

Context: ...eration to get_packed_weights.      Args:         reconstructed_tensor: The tensor reconstructed from DTensor (e.g., via...

[View in documentation](tensor_parallel.py_docs.md)

### `reduce_scatter`

Occurrences: 1

Context: ...o replicate -> allreduce         # 2. to shard -> reduce_scatter         if outputs.placements != output_layouts: ...

[View in documentation](tensor_parallel.py_docs.md)

### `register_forward_hook`

Occurrences: 1

Context: ...     if output_fn is not None:             module.register_forward_hook(lambda mod, inputs, outputs: output_fn(mod, outpu...

[View in documentation](tensor_parallel.py_docs.md)

### `register_forward_pre_hook`

Occurrences: 1

Context: ...      if input_fn is not None:             module.register_forward_pre_hook(lambda mod, inputs: input_fn(mod, inputs, device_...

[View in documentation](tensor_parallel.py_docs.md)

### `repack_weights`

Occurrences: 1

Context: ...return tensor.to(str_to_dtype[slice_dtype])   def repack_weights(     packed_parameter: torch.Tensor,     sharded_...

[View in documentation](tensor_parallel.py_docs.md)

### `replace_layer_number_by_wildcard`

Occurrences: 3

Context: ...locks         return [single_size] * blocks   def replace_layer_number_by_wildcard(name: str) -> str:     """     Replace the number...

[View in documentation](tensor_parallel.py_docs.md)

### `replace_state_dict_local_with_dtensor`

Occurrences: 1

Context: ..., device_mesh, placements, run_check=False)   def replace_state_dict_local_with_dtensor(     state_dict: dict[str, torch.Tensor],     tp_...

[View in documentation](tensor_parallel.py_docs.md)

### `requires_grad`

Occurrences: 6

Context: ...         )         return nn.Parameter(parameter, requires_grad=parameter.is_floating_point())      @staticmethod...

[View in documentation](tensor_parallel.py_docs.md)

### `reshape_as`

Occurrences: 1

Context: ...ensor.     final_ordered_tensor = tensor_permuted.reshape_as(packed_parameter)      return final_ordered_tenso...

[View in documentation](tensor_parallel.py_docs.md)

### `router_indices`

Occurrences: 16

Context: ...local_expert should be 128/8 = 16         Imagine router_indices being:         [ 52,  42, 119,  67],         [102...

[View in documentation](tensor_parallel.py_docs.md)

### `router_scores`

Occurrences: 4

Context: ...ocal_experts = mod.num_experts // ep_size         router_scores, router_indices = outputs         router_scores =...

[View in documentation](tensor_parallel.py_docs.md)

### `rowwise_rep`

Occurrences: 1

Context: ...arallel(output_layouts=Replicate()),             "rowwise_rep": RowwiseParallel(input_layouts=Replicate()),    ...

[View in documentation](tensor_parallel.py_docs.md)

### `run_check`

Occurrences: 11

Context: ...m_local(input_tensor, device_mesh, input_layouts, run_check=False)          return input_tensor      @staticm...

[View in documentation](tensor_parallel.py_docs.md)

### `sequence_dim`

Occurrences: 3

Context: ...he sequence dimension.      Keyword Args:         sequence_dim (int, optional):             The sequence dimensi...

[View in documentation](tensor_parallel.py_docs.md)

### `sequence_parallel`

Occurrences: 1

Context: ...dRowwiseParallel(use_dtensor=False),             "sequence_parallel": SequenceParallel(),             "replicate": Re...

[View in documentation](tensor_parallel.py_docs.md)

### `sequence_sharding`

Occurrences: 1

Context: ...tput         self.use_dtensor = True         self.sequence_sharding = (Shard(sequence_dim),)         self.use_local_o...

[View in documentation](tensor_parallel.py_docs.md)

### `set_device`

Occurrences: 2

Context: ...type != "cpu":                     current_device.set_device(local_rank)              except Exception as e:  ...

[View in documentation](tensor_parallel.py_docs.md)

### `shard_and_distribute_module`

Occurrences: 1

Context: ..._repr__()}\nTP Plan: {current_module_plan}"   def shard_and_distribute_module(     model, param, empty_param, parameter_name, p...

[View in documentation](tensor_parallel.py_docs.md)

### `shard_and_distribute_param`

Occurrences: 1

Context: ...ntiguous, rank, device_mesh ):  # TODO: rename to shard_and_distribute_param     r"""     This function is called in `from_pre...

[View in documentation](tensor_parallel.py_docs.md)

### `shard_block_size`

Occurrences: 3

Context: ...et = 0     for block_size in block_sizes:         shard_block_size = block_size // world_size         start = rank *...

[View in documentation](tensor_parallel.py_docs.md)

### `shard_chunk_size`

Occurrences: 5

Context: ...dim = total_size_on_sharded_dim // num_blocks     shard_chunk_size = original_block_size_on_dim // world_size      p...

[View in documentation](tensor_parallel.py_docs.md)

### `shard_size`

Occurrences: 3

Context: ...len(param.get_shape()) == 2:         dim = 0      shard_size = math.ceil(empty_param.size(dim) / world_size)  ...

[View in documentation](tensor_parallel.py_docs.md)

### `shard_tensor`

Occurrences: 12

Context: ..., async_op=False)         return outputs      def shard_tensor(         self,         param,         param_type=...

[View in documentation](tensor_parallel.py_docs.md)

### `sharded`

Occurrences: 21

Context: ...The dimension index in the global tensor that was sharded     world_size: int,     num_blocks: int = 2, ) -...

[View in documentation](tensor_parallel.py_docs.md)

### `sharded_dim`

Occurrences: 5

Context: ..._weights(     packed_parameter: torch.Tensor,     sharded_dim: int,  # The dimension index in the global tensor...

[View in documentation](tensor_parallel.py_docs.md)

### `sharded_mod`

Occurrences: 1

Context: ...mension :class:`DTensor`.         >>>         >>> sharded_mod = parallelize_module(m, tp_mesh, {"norm": Sequenc...

[View in documentation](tensor_parallel.py_docs.md)

### `single_size`

Occurrences: 2

Context: ...f"Prepacked is not divisible by {blocks}"         single_size = total_size // blocks         return [single_siz...

[View in documentation](tensor_parallel.py_docs.md)

### `slice_dtype`

Occurrences: 4

Context: ...t + stop)         block_offset += block_size      slice_dtype = slice_.get_dtype()     # Handle F8_E4M3 dtype b...

[View in documentation](tensor_parallel.py_docs.md)

### `slice_indices`

Occurrences: 3

Context: ...ch.empty([], dtype=torch.int64, device=rank)      slice_indices = [slice(None)] * len(param.get_shape())      if ...

[View in documentation](tensor_parallel.py_docs.md)

### `state_dict`

Occurrences: 4

Context: ...   def replace_state_dict_local_with_dtensor(     state_dict: dict[str, torch.Tensor],     tp_plan: dict[str, ...

[View in documentation](tensor_parallel.py_docs.md)

### `str_to_dtype`

Occurrences: 2

Context: ...    return tp_plan[module_name]     return None   str_to_dtype = {     "BOOL": torch.bool,     "U8": torch.uint8...

[View in documentation](tensor_parallel.py_docs.md)

### `suffix_shape`

Occurrences: 2

Context: ...= packed_parameter.shape[:actual_sharded_dim]     suffix_shape = packed_parameter.shape[actual_sharded_dim + 1 :...

[View in documentation](tensor_parallel.py_docs.md)

### `tensor_idx`

Occurrences: 16

Context: ...shard(param, empty_param, device_mesh, rank, dim, tensor_idx: Optional[int] = None):     """     Generalized t...

[View in documentation](tensor_parallel.py_docs.md)

### `tensor_index`

Occurrences: 1

Context: ...     # tensor on a certain device (with the input tensor_index)     dimensions = param.get_shape()      if empty...

[View in documentation](tensor_parallel.py_docs.md)

### `tensor_permuted`

Occurrences: 2

Context: ...er[axis_npp_abs], permute_order[axis_ws_abs]      tensor_permuted = tensor_view.permute(*permute_order)      # Resh...

[View in documentation](tensor_parallel.py_docs.md)

### `tensor_view`

Occurrences: 3

Context: ...ed_parameter.shape[actual_sharded_dim + 1 :]      tensor_view = packed_parameter.view(         *prefix_shape,  ...

[View in documentation](tensor_parallel.py_docs.md)

### `tensors_slices`

Occurrences: 5

Context: ...block_sizes(total_size=total_size, blocks=2)      tensors_slices = []     block_offset = 0     for block_size in b...

[View in documentation](tensor_parallel.py_docs.md)

### `that`

Occurrences: 30

Context: ...rom the TP plan.      The TP plan is a dictionary that maps parameter names to TP styles.     The parame...

[View in documentation](tensor_parallel.py_docs.md)

### `to_contiguous`

Occurrences: 31

Context: ...am, empty_param, param_type, param_casting_dtype, to_contiguous, rank, device_mesh):         raise NotImplemented...

[View in documentation](tensor_parallel.py_docs.md)

### `to_local`

Occurrences: 7

Context: ...puts[0], DTensor):             inputs = inputs[0].to_local()         return inputs      @staticmethod     de...

[View in documentation](tensor_parallel.py_docs.md)

### `top_k`

Occurrences: 1

Context: ...         """         Imagine if you had 4 tokens, top_k = 4, and 128experts.         With EP = 8. The num...

[View in documentation](tensor_parallel.py_docs.md)

### `torch`

Occurrences: 55

Context: ...rtial, reduce from typing import Optional  import torch import torch.distributed as dist from torch impor...

[View in documentation](tensor_parallel.py_docs.md)

### `torch.distributed`

Occurrences: 10

Context: ... from typing import Optional  import torch import torch.distributed as dist from torch import nn  from ..distributed ...

[View in documentation](tensor_parallel.py_docs.md)

### `torch.distributed.device_mesh`

Occurrences: 1

Context: ...llelize_module, SequenceParallel         >>> from torch.distributed.device_mesh import init_device_mesh         >>> ...         >...

[View in documentation](tensor_parallel.py_docs.md)

### `torch.distributed.tensor`

Occurrences: 2

Context: ..."2.5") and _torch_distributed_available:     from torch.distributed.tensor import DTensor, Placement, Replicate, Shard   def...

[View in documentation](tensor_parallel.py_docs.md)

### `torch.distributed.tensor.parallel`

Occurrences: 1

Context: ...  >>> # xdoctest: +SKIP(failing)         >>> from torch.distributed.tensor.parallel import parallelize_module, SequenceParallel      ...

[View in documentation](tensor_parallel.py_docs.md)

### `total_blocks`

Occurrences: 3

Context: ...     """     if isinstance(blocks, list):         total_blocks = sum(blocks)         assert total_size % total_b...

[View in documentation](tensor_parallel.py_docs.md)

### `total_size`

Occurrences: 12

Context: ...device_mesh, tp_size   def _blocks_to_block_sizes(total_size: int, blocks: int | list[int]) -> list[int]:     ...

[View in documentation](tensor_parallel.py_docs.md)

### `total_size_on_sharded_dim`

Occurrences: 2

Context: ...>= 0 else sharded_dim + packed_parameter.ndim     total_size_on_sharded_dim = packed_parameter.shape[actual_sharded_dim]     ...

[View in documentation](tensor_parallel.py_docs.md)

### `tp_device`

Occurrences: 4

Context: ...dex = current_device.current_device()             tp_device = torch.device(device_type, index)             de...

[View in documentation](tensor_parallel.py_docs.md)

### `tp_layer`

Occurrences: 8

Context: ..."     if current_module_plan is not None:         tp_layer = ALL_PARALLEL_STYLES[current_module_plan]       ...

[View in documentation](tensor_parallel.py_docs.md)

### `tp_mesh`

Occurrences: 2

Context: ...tains a "norm" nn.LayerNorm submodule         >>> tp_mesh = init_device_mesh("cuda", (8,))         >>>     ...

[View in documentation](tensor_parallel.py_docs.md)

### `tp_plan`

Occurrences: 33

Context: ...e, Shard   def initialize_tensor_parallelism(     tp_plan: str | dict[str, str] | None, tp_size: int | None...

[View in documentation](tensor_parallel.py_docs.md)

### `tp_size`

Occurrences: 11

Context: ...lelism(     tp_plan: str | dict[str, str] | None, tp_size: int | None = None, device_mesh=None, device_map=...

[View in documentation](tensor_parallel.py_docs.md)

### `tp_style`

Occurrences: 6

Context: ... if "." in parameter_name else parameter_name     tp_style = _get_parameter_tp_plan(parameter_name, tp_plan)...

[View in documentation](tensor_parallel.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ort re from functools import partial, reduce from typing import Optional  import torch import torch.distri...

[View in documentation](tensor_parallel.py_docs.md)

### `unsharded_layers`

Occurrences: 5

Context: ...er_by_wildcard(key) for key in expected_keys}     unsharded_layers = set(generic_keys)     unused_rules = tp_plan   ...

[View in documentation](tensor_parallel.py_docs.md)

### `unused_rules`

Occurrences: 5

Context: ...eys}     unsharded_layers = set(generic_keys)     unused_rules = tp_plan      for key in generic_keys:         p...

[View in documentation](tensor_parallel.py_docs.md)

### `up_proj`

Occurrences: 3

Context: ..._proj       ( 16, 5120, 8190)     and             up_proj         ( 16, 5120, 8190)     packed as       gat...

[View in documentation](tensor_parallel.py_docs.md)

### `use_dtensor`

Occurrences: 26

Context: ...sor parallel layer for transformers.     """      use_dtensor = True     device_mesh = None     rank = None    ...

[View in documentation](tensor_parallel.py_docs.md)

### `use_local_output`

Occurrences: 33

Context: ...method     def _prepare_output_fn(output_layouts, use_local_output, mod, outputs, device_mesh): ...      def partiti...

[View in documentation](tensor_parallel.py_docs.md)

### `used`

Occurrences: 8

Context: ...ard.         empty_param (torch.Tensor): A tensor used for shape reference.         device_mesh (torch.T...

[View in documentation](tensor_parallel.py_docs.md)

### `verify_tp_plan`

Occurrences: 1

Context: ...strict=False, assign=True)     return param   def verify_tp_plan(expected_keys: list[str], tp_plan: dict[str, str]...

[View in documentation](tensor_parallel.py_docs.md)

### `world_size`

Occurrences: 17

Context: ...k = int(os.environ["LOCAL_RANK"])                 world_size = int(os.environ["WORLD_SIZE"])                  ...

[View in documentation](tensor_parallel.py_docs.md)

