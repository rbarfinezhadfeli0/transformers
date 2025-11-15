# Keywords: accelerate.py

**File**: `src/transformers/integrations/accelerate.py`
**Keywords extracted**: 147

---

## Keyword Index

### `DeepSpeed`

Occurrences: 1

Context: ...ed_zero3_enabled():             raise ValueError("DeepSpeed Zero-3 is not compatible with passing a `device_m...

[View in documentation](accelerate.py_docs.md)

### `HfQuantizer`

Occurrences: 5

Context: ...port PreTrainedModel     from ..quantizers import HfQuantizer   logger = logging.get_logger(__name__)   @contex...

[View in documentation](accelerate.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](accelerate.py_docs.md)

### `ModelClass`

Occurrences: 1

Context: ... manager or global device with `from_config`, or `ModelClass(config)`"             )         device_map = devi...

[View in documentation](accelerate.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ...ample:      ```py     >>> from collections import OrderedDict     >>> import torch.nn as nn      >>> model = nn...

[View in documentation](accelerate.py_docs.md)

### `PreTrainedModel`

Occurrences: 5

Context: ...f TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel     from ..quantizers import HfQuantizer   logger...

[View in documentation](accelerate.py_docs.md)

### `QuantizationMethod`

Occurrences: 3

Context: ...ogging, ) from ..utils.quantization_config import QuantizationMethod from .deepspeed import is_deepspeed_zero3_enabled...

[View in documentation](accelerate.py_docs.md)

### `RuntimeError`

Occurrences: 2

Context: ...ontext == torch.device("meta"):             raise RuntimeError(                 "You are using `from_pretrained`...

[View in documentation](accelerate.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...ntextlib import contextmanager from typing import TYPE_CHECKING  from ..utils import (     is_accelerate_availabl...

[View in documentation](accelerate.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...)}         except RuntimeError:             raise ValueError(                 "When passing device_map as a st...

[View in documentation](accelerate.py_docs.md)

### `_get_device_map`

Occurrences: 1

Context: ...zero, max_memory[0])      return max_memory   def _get_device_map(     model: "PreTrainedModel",     device_map: di...

[View in documentation](accelerate.py_docs.md)

### `accelerate`

Occurrences: 7

Context: ... Some of the functions here are derived from the `accelerate` library, with some tweaks for better performance...

[View in documentation](accelerate.py_docs.md)

### `accelerate.utils`

Occurrences: 1

Context: ...rt dispatch_model, infer_auto_device_map     from accelerate.utils import check_tied_parameters_on_same_device, get_...

[View in documentation](accelerate.py_docs.md)

### `accelerate_disk_offload`

Occurrences: 1

Context: ... == ""}         )     return new_device_map   def accelerate_disk_offload(     disk_offload_folder,     checkpoint_files,  ...

[View in documentation](accelerate.py_docs.md)

### `accelerate_dispatch`

Occurrences: 1

Context: ..._params, device_map)      return device_map   def accelerate_dispatch(model, hf_quantizer, device_map, offload_folder, ...

[View in documentation](accelerate.py_docs.md)

### `accelerator_max_memory`

Occurrences: 5

Context: ... # Check the number of accelerators available     accelerator_max_memory = copy.deepcopy(max_memory)     _, _ = accelerato...

[View in documentation](accelerate.py_docs.md)

### `adjust_max_memory`

Occurrences: 1

Context: ...e:             inferred_max_memory = hf_quantizer.adjust_max_memory(inferred_max_memory)          # `inferred_max_mem...

[View in documentation](accelerate.py_docs.md)

### `adjust_target_dtype`

Occurrences: 1

Context: ...not None:             target_dtype = hf_quantizer.adjust_target_dtype(target_dtype)          no_split_modules = model._...

[View in documentation](accelerate.py_docs.md)

### `all_module_sizes`

Occurrences: 3

Context: ...l graph) and the corresponding sizes.     """     all_module_sizes = defaultdict(int)     leaves_module_sizes = defa...

[View in documentation](accelerate.py_docs.md)

### `all_named_parameters`

Occurrences: 3

Context: ...   # get ALL model parameters and their names     all_named_parameters = dict(model.named_parameters(remove_duplicate=Fa...

[View in documentation](accelerate.py_docs.md)

### `check_and_set_device_map`

Occurrences: 1

Context: ... weight, tied in tied_param_groups.items()]   def check_and_set_device_map(device_map: "torch.device | int | str | dict | No...

[View in documentation](accelerate.py_docs.md)

### `check_tied_parameters_on_same_device`

Occurrences: 2

Context: ..._auto_device_map     from accelerate.utils import check_tied_parameters_on_same_device, get_max_memory  if TYPE_CHECKING:     from ..mod...

[View in documentation](accelerate.py_docs.md)

### `checkpoint_files`

Occurrences: 5

Context: ...lerate_disk_offload(     disk_offload_folder,     checkpoint_files,     device_map,     checkpoint_keys,     sharded...

[View in documentation](accelerate.py_docs.md)

### `checkpoint_keys`

Occurrences: 3

Context: ...folder,     checkpoint_files,     device_map,     checkpoint_keys,     sharded_metadata,     dtype, ):     disk_onl...

[View in documentation](accelerate.py_docs.md)

### `class_name`

Occurrences: 4

Context: ...submodule = model.get_submodule(name)             class_name = submodule.__class__.__name__             if cla...

[View in documentation](accelerate.py_docs.md)

### `collections`

Occurrences: 2

Context: ...e. """  import copy import inspect import os from collections import defaultdict from contextlib import context...

[View in documentation](accelerate.py_docs.md)

### `compute_module_sizes`

Occurrences: 2

Context: ...erate`"             )     return device_map   def compute_module_sizes(     model: "PreTrainedModel", hf_quantizer: "HfQ...

[View in documentation](accelerate.py_docs.md)

### `contextlib`

Occurrences: 1

Context: ...mport os from collections import defaultdict from contextlib import contextmanager from typing import TYPE_CHE...

[View in documentation](accelerate.py_docs.md)

### `contextmanager`

Occurrences: 3

Context: ...ections import defaultdict from contextlib import contextmanager from typing import TYPE_CHECKING  from ..utils im...

[View in documentation](accelerate.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](accelerate.py_docs.md)

### `defaultdict`

Occurrences: 4

Context: ... import inspect import os from collections import defaultdict from contextlib import contextmanager from typing...

[View in documentation](accelerate.py_docs.md)

### `device_id`

Occurrences: 3

Context: ... ignore them)     gpus_idx_list = sorted(         device_id for device_id, device_mem in max_memory.items() i...

[View in documentation](accelerate.py_docs.md)

### `device_in_context`

Occurrences: 3

Context: ...one and not is_deepspeed_zero3_enabled():         device_in_context = get_torch_context_manager_or_global_device()   ...

[View in documentation](accelerate.py_docs.md)

### `device_map`

Occurrences: 53

Context: ...ispatch`].     Make sure to overwrite the default device_map param for [`load_checkpoint_and_dispatch`], other...

[View in documentation](accelerate.py_docs.md)

### `device_map_kwargs`

Occurrences: 5

Context: ...load_folder, offload_index, offload_buffers):     device_map_kwargs = {         "device_map": device_map,         "of...

[View in documentation](accelerate.py_docs.md)

### `device_mem`

Occurrences: 2

Context: ...x_list = sorted(         device_id for device_id, device_mem in max_memory.items() if isinstance(device_id, in...

[View in documentation](accelerate.py_docs.md)

### `device_name`

Occurrences: 11

Context: ...ch we can use to allocate parameters.         for device_name in inferred_max_memory:             if isinstance...

[View in documentation](accelerate.py_docs.md)

### `disk_offload_folder`

Occurrences: 4

Context: ...new_device_map   def accelerate_disk_offload(     disk_offload_folder,     checkpoint_files,     device_map,     checkp...

[View in documentation](accelerate.py_docs.md)

### `disk_offload_index`

Occurrences: 3

Context: ..._only_shard_files(device_map, weight_map)         disk_offload_index = {             name: {                 "safetens...

[View in documentation](accelerate.py_docs.md)

### `disk_only_shard_files`

Occurrences: 3

Context: ...int_keys,     sharded_metadata,     dtype, ):     disk_only_shard_files = []     if disk_offload_folder is not None:     ...

[View in documentation](accelerate.py_docs.md)

### `dispatch_model`

Occurrences: 4

Context: ...ccelerate_available():     from accelerate import dispatch_model, infer_auto_device_map     from accelerate.utils ...

[View in documentation](accelerate.py_docs.md)

### `dtype_size`

Occurrences: 3

Context: ...         if hf_quantizer is not None:             dtype_size = hf_quantizer.param_element_size(model, name)   ...

[View in documentation](accelerate.py_docs.md)

### `element_size`

Occurrences: 1

Context: ...ame)         else:             dtype_size = param.element_size()         size = param.numel() * dtype_size      ...

[View in documentation](accelerate.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...ot None:         os.makedirs(disk_offload_folder, exist_ok=True)     is_offloaded_safetensors = checkpoint_f...

[View in documentation](accelerate.py_docs.md)

### `expand_device_map`

Occurrences: 2

Context: ...ontent.items() if set(devices) == {"disk"}]   def expand_device_map(device_map, param_names):     """     Expand a de...

[View in documentation](accelerate.py_docs.md)

### `files_content`

Occurrences: 3

Context: ...ining only weights offloaded to disk.     """     files_content = defaultdict(list)     for weight_name, filename...

[View in documentation](accelerate.py_docs.md)

### `find_tied_parameters`

Occurrences: 3

Context: ...h, torch_function_name, old_torch_function)   def find_tied_parameters(model: "nn.Module", **kwargs):     """     Find t...

[View in documentation](accelerate.py_docs.md)

### `force_hooks`

Occurrences: 2

Context: ...t the hooks for single GPU envs     if (         "force_hooks" in inspect.signature(dispatch_model).parameters ...

[View in documentation](accelerate.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...e, use the context manager or global device with `from_config`, or `ModelClass(config)`"             )         ...

[View in documentation](accelerate.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...ise RuntimeError(                 "You are using `from_pretrained` with a meta device context manager or `torch.set...

[View in documentation](accelerate.py_docs.md)

### `get_balanced_memory`

Occurrences: 2

Context: ...eturn all_module_sizes, leaves_module_sizes   def get_balanced_memory(     model: "PreTrainedModel",     max_memory: di...

[View in documentation](accelerate.py_docs.md)

### `get_disk_only_shard_files`

Occurrences: 2

Context: ... dispatch_model(model, **device_map_kwargs)   def get_disk_only_shard_files(device_map, weight_map):     """     Returns the ...

[View in documentation](accelerate.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ....quantizers import HfQuantizer   logger = logging.get_logger(__name__)   @contextmanager def init_empty_weight...

[View in documentation](accelerate.py_docs.md)

### `get_max_memory`

Occurrences: 3

Context: ...tils import check_tied_parameters_on_same_device, get_max_memory  if TYPE_CHECKING:     from ..modeling_utils impo...

[View in documentation](accelerate.py_docs.md)

### `get_special_dtypes_update`

Occurrences: 1

Context: ...t None:             special_dtypes = hf_quantizer.get_special_dtypes_update(model, dtype)          target_dtype = dtype      ...

[View in documentation](accelerate.py_docs.md)

### `get_submodule`

Occurrences: 1

Context: ...           continue             submodule = model.get_submodule(name)             class_name = submodule.__class_...

[View in documentation](accelerate.py_docs.md)

### `get_torch_context_manager_or_global_device`

Occurrences: 2

Context: ...ct | str | None:     from ..modeling_utils import get_torch_context_manager_or_global_device      # Potentially detect context manager or glob...

[View in documentation](accelerate.py_docs.md)

### `gpus_idx_list`

Occurrences: 2

Context: ... the our max_memory list - let's ignore them)     gpus_idx_list = sorted(         device_id for device_id, device...

[View in documentation](accelerate.py_docs.md)

### `hf_quantizer`

Occurrences: 22

Context: ...mpute_module_sizes(     model: "PreTrainedModel", hf_quantizer: "HfQuantizer | None" ) -> tuple[dict[str, int], ...

[View in documentation](accelerate.py_docs.md)

### `include_buffers`

Occurrences: 11

Context: ..._name__)   @contextmanager def init_empty_weights(include_buffers: bool = False):     """     A context manager und...

[View in documentation](accelerate.py_docs.md)

### `infer_auto_device_map`

Occurrences: 3

Context: ...ble():     from accelerate import dispatch_model, infer_auto_device_map     from accelerate.utils import check_tied_param...

[View in documentation](accelerate.py_docs.md)

### `inferred_max_memory`

Occurrences: 10

Context: ...       if device_map != "sequential":             inferred_max_memory = get_balanced_memory(                 model,    ...

[View in documentation](accelerate.py_docs.md)

### `init_empty_weights`

Occurrences: 4

Context: ...ogging.get_logger(__name__)   @contextmanager def init_empty_weights(include_buffers: bool = False):     """     A con...

[View in documentation](accelerate.py_docs.md)

### `init_on_device`

Occurrences: 4

Context: ...h is not     called.      </Tip>     """     with init_on_device(torch.device("meta"), include_buffers=include_buf...

[View in documentation](accelerate.py_docs.md)

### `inspect`

Occurrences: 4

Context: ...d simplicity/ease of use. """  import copy import inspect import os from collections import defaultdict fro...

[View in documentation](accelerate.py_docs.md)

### `is_accelerate_available`

Occurrences: 3

Context: ...g import TYPE_CHECKING  from ..utils import (     is_accelerate_available,     is_torch_available,     is_torch_xpu_availab...

[View in documentation](accelerate.py_docs.md)

### `is_deepspeed_zero3_enabled`

Occurrences: 4

Context: ... import QuantizationMethod from .deepspeed import is_deepspeed_zero3_enabled from .fsdp import is_fsdp_enabled   if is_torch_a...

[View in documentation](accelerate.py_docs.md)

### `is_fsdp_enabled`

Occurrences: 2

Context: ...port is_deepspeed_zero3_enabled from .fsdp import is_fsdp_enabled   if is_torch_available():     import torch     i...

[View in documentation](accelerate.py_docs.md)

### `is_offloaded_safetensors`

Occurrences: 4

Context: ....makedirs(disk_offload_folder, exist_ok=True)     is_offloaded_safetensors = checkpoint_files is not None and checkpoint_fil...

[View in documentation](accelerate.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: .....utils import (     is_accelerate_available,     is_torch_available,     is_torch_xpu_available,     logging, ) from ...

[View in documentation](accelerate.py_docs.md)

### `is_torch_xpu_available`

Occurrences: 2

Context: ...accelerate_available,     is_torch_available,     is_torch_xpu_available,     logging, ) from ..utils.quantization_config ...

[View in documentation](accelerate.py_docs.md)

### `leave_modules_sizes`

Occurrences: 3

Context: ...      break  # only one device      module_sizes, leave_modules_sizes = compute_module_sizes(model, hf_quantizer)     p...

[View in documentation](accelerate.py_docs.md)

### `leaves_module_sizes`

Occurrences: 3

Context: ...  """     all_module_sizes = defaultdict(int)     leaves_module_sizes = defaultdict(int)     for name, param in model.s...

[View in documentation](accelerate.py_docs.md)

### `load_checkpoint_and_dispatch`

Occurrences: 2

Context: ...t. To load weights inside your empty model, see [`load_checkpoint_and_dispatch`].     Make sure to overwrite the default device_...

[View in documentation](accelerate.py_docs.md)

### `low_zero`

Occurrences: 8

Context: ...   hf_quantizer: "HfQuantizer | None" = None,     low_zero: bool = False, ):     """     Compute a `max_memo...

[View in documentation](accelerate.py_docs.md)

### `max_memory`

Occurrences: 32

Context: ...alanced_memory(     model: "PreTrainedModel",     max_memory: dict[int | str, int | str] | None = None,     no...

[View in documentation](accelerate.py_docs.md)

### `mean_leaves`

Occurrences: 2

Context: ...lues()) if len(no_split_children) > 0 else 0      mean_leaves = int(sum(leave_modules_sizes.values()) / max(len...

[View in documentation](accelerate.py_docs.md)

### `memory_allocated`

Occurrences: 2

Context: ...orch.xpu.memory_reserved(device_name) - torch.xpu.memory_allocated(device_name)                 else:               ...

[View in documentation](accelerate.py_docs.md)

### `memory_reserved`

Occurrences: 2

Context: ...():                     unused_memory = torch.xpu.memory_reserved(device_name) - torch.xpu.memory_allocated(device_...

[View in documentation](accelerate.py_docs.md)

### `min_zero`

Occurrences: 2

Context: ...r_gpu, max_memory[idx])      if low_zero:         min_zero = max(0, module_sizes[""] - sum([max_memory[i] fo...

[View in documentation](accelerate.py_docs.md)

### `model_size`

Occurrences: 1

Context: ...m_devices)      # We can't just set the memory to model_size // num_devices as it will end being too small: ea...

[View in documentation](accelerate.py_docs.md)

### `modeling_utils`

Occurrences: 2

Context: ...ice, get_max_memory  if TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel     from ..quantizers impo...

[View in documentation](accelerate.py_docs.md)

### `module_sizes`

Occurrences: 4

Context: ...                    break  # only one device      module_sizes, leave_modules_sizes = compute_module_sizes(model...

[View in documentation](accelerate.py_docs.md)

### `name_parts`

Occurrences: 3

Context: ...        size = param.numel() * dtype_size         name_parts = name.split(".")         for idx in range(len(na...

[View in documentation](accelerate.py_docs.md)

### `named_parameters`

Occurrences: 2

Context: ...their names     all_named_parameters = dict(model.named_parameters(remove_duplicate=False))      # get ONLY unique n...

[View in documentation](accelerate.py_docs.md)

### `names`

Occurrences: 7

Context: ...    list[list[str]]: A list of lists of parameter names being all tied together.      Example:      ```py...

[View in documentation](accelerate.py_docs.md)

### `new_device_map`

Occurrences: 3

Context: ...respondence parameter name to device.     """     new_device_map = {}     for module, device in device_map.items()...

[View in documentation](accelerate.py_docs.md)

### `no_duplicate_named_parameters`

Occurrences: 3

Context: ...multiple names, it will be included only once     no_duplicate_named_parameters = dict(model.named_parameters(remove_duplicate=Tr...

[View in documentation](accelerate.py_docs.md)

### `no_split_block`

Occurrences: 1

Context: ...t_module_classes]      # Identify the size of the no_split_block modules     buffer = 0     if len(no_split_module...

[View in documentation](accelerate.py_docs.md)

### `no_split_children`

Occurrences: 6

Context: ...     if len(no_split_module_classes) > 0:         no_split_children = {}         for name, size in module_sizes.items...

[View in documentation](accelerate.py_docs.md)

### `no_split_module_classes`

Occurrences: 12

Context: ...ry: dict[int | str, int | str] | None = None,     no_split_module_classes: list[str] | None = None,     hf_quantizer: "HfQu...

[View in documentation](accelerate.py_docs.md)

### `no_split_modules`

Occurrences: 3

Context: ...ntizer.adjust_target_dtype(target_dtype)          no_split_modules = model._get_no_split_modules(device_map)        ...

[View in documentation](accelerate.py_docs.md)

### `num_devices`

Occurrences: 7

Context: ...ne), accelerator_max_memory.pop("disk", None)     num_devices = len([d for d in accelerator_max_memory if accel...

[View in documentation](accelerate.py_docs.md)

### `offload_buffers`

Occurrences: 4

Context: ...tizer, device_map, offload_folder, offload_index, offload_buffers):     device_map_kwargs = {         "device_map":...

[View in documentation](accelerate.py_docs.md)

### `offload_dir`

Occurrences: 1

Context: ...gs = {         "device_map": device_map,         "offload_dir": offload_folder,         "offload_index": offloa...

[View in documentation](accelerate.py_docs.md)

### `offload_folder`

Occurrences: 3

Context: ...elerate_dispatch(model, hf_quantizer, device_map, offload_folder, offload_index, offload_buffers):     device_map_...

[View in documentation](accelerate.py_docs.md)

### `offload_index`

Occurrences: 3

Context: ...(model, hf_quantizer, device_map, offload_folder, offload_index, offload_buffers):     device_map_kwargs = {     ...

[View in documentation](accelerate.py_docs.md)

### `old_register_buffer`

Occurrences: 3

Context: ...egister_parameter     if include_buffers:         old_register_buffer = nn.Module.register_buffer      def register_emp...

[View in documentation](accelerate.py_docs.md)

### `old_register_parameter`

Occurrences: 3

Context: ...ith device:             yield         return      old_register_parameter = nn.Module.register_parameter     if include_buf...

[View in documentation](accelerate.py_docs.md)

### `old_torch_function`

Occurrences: 2

Context: ..._register_buffer         for torch_function_name, old_torch_function in tensor_constructors_to_patch.items():         ...

[View in documentation](accelerate.py_docs.md)

### `param_cls`

Occurrences: 2

Context: ... param)         if param is not None:             param_cls = type(module._parameters[name])             kwar...

[View in documentation](accelerate.py_docs.md)

### `param_device_map`

Occurrences: 2

Context: ...       )     if is_offloaded_safetensors:         param_device_map = expand_device_map(device_map, checkpoint_keys) ...

[View in documentation](accelerate.py_docs.md)

### `param_element_size`

Occurrences: 1

Context: ...s not None:             dtype_size = hf_quantizer.param_element_size(model, name)         else:             dtype_size...

[View in documentation](accelerate.py_docs.md)

### `param_name`

Occurrences: 4

Context: ...all_named_parameters[tied_param_name]         for param_name, param in no_duplicate_named_parameters.items(): ...

[View in documentation](accelerate.py_docs.md)

### `param_names`

Occurrences: 2

Context: ... == {"disk"}]   def expand_device_map(device_map, param_names):     """     Expand a device map to return the c...

[View in documentation](accelerate.py_docs.md)

### `patch_tensor_constructor`

Occurrences: 2

Context: ...       tensor_constructors_to_patch = {}      def patch_tensor_constructor(fn):         def wrapper(*args, **kwargs):       ...

[View in documentation](accelerate.py_docs.md)

### `per_gpu`

Occurrences: 3

Context: ...s = compute_module_sizes(model, hf_quantizer)     per_gpu = module_sizes[""] // (num_devices - 1 if low_zer...

[View in documentation](accelerate.py_docs.md)

### `quant_method`

Occurrences: 2

Context: ...None         and hf_quantizer.quantization_config.quant_method == QuantizationMethod.HQQ     ):         device_m...

[View in documentation](accelerate.py_docs.md)

### `quantization_config`

Occurrences: 3

Context: ..._torch_xpu_available,     logging, ) from ..utils.quantization_config import QuantizationMethod from .deepspeed import ...

[View in documentation](accelerate.py_docs.md)

### `register_buffer`

Occurrences: 3

Context: ..._buffers:         old_register_buffer = nn.Module.register_buffer      def register_empty_parameter(module, name, p...

[View in documentation](accelerate.py_docs.md)

### `register_empty_buffer`

Occurrences: 2

Context: ...._parameters[name].to(device), **kwargs)      def register_empty_buffer(module, name, buffer, persistent=True):         o...

[View in documentation](accelerate.py_docs.md)

### `register_empty_parameter`

Occurrences: 2

Context: ...ister_buffer = nn.Module.register_buffer      def register_empty_parameter(module, name, param):         old_register_parame...

[View in documentation](accelerate.py_docs.md)

### `register_parameter`

Occurrences: 3

Context: ...   return      old_register_parameter = nn.Module.register_parameter     if include_buffers:         old_register_buff...

[View in documentation](accelerate.py_docs.md)

### `remove_duplicate`

Occurrences: 2

Context: ...ll_named_parameters = dict(model.named_parameters(remove_duplicate=False))      # get ONLY unique named parameters, ...

[View in documentation](accelerate.py_docs.md)

### `requires_grad`

Occurrences: 2

Context: ...le._parameters[name].__dict__             kwargs["requires_grad"] = param.requires_grad             module._param...

[View in documentation](accelerate.py_docs.md)

### `safetensors_file`

Occurrences: 1

Context: ...ad_index = {             name: {                 "safetensors_file": file,                 "weight_name": name,     ...

[View in documentation](accelerate.py_docs.md)

### `set_default_device`

Occurrences: 2

Context: ...ned` with a meta device context manager or `torch.set_default_device('meta')`.\n"                 "This is an anti-pat...

[View in documentation](accelerate.py_docs.md)

### `sharded_metadata`

Occurrences: 2

Context: ...t_files,     device_map,     checkpoint_keys,     sharded_metadata,     dtype, ):     disk_only_shard_files = []    ...

[View in documentation](accelerate.py_docs.md)

### `skip_keys`

Occurrences: 2

Context: ..."offload_buffers": offload_buffers,     }     if "skip_keys" in inspect.signature(dispatch_model).parameters:...

[View in documentation](accelerate.py_docs.md)

### `some_device`

Occurrences: 1

Context: ...As such you can't do something like     `model.to(some_device)` with it. To load weights inside your empty mode...

[View in documentation](accelerate.py_docs.md)

### `special_dtypes`

Occurrences: 4

Context: ...  """     if isinstance(device_map, str):         special_dtypes = {}         if hf_quantizer is not None:        ...

[View in documentation](accelerate.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...s = defaultdict(int)     for name, param in model.state_dict().items():         if hf_quantizer is not None:  ...

[View in documentation](accelerate.py_docs.md)

### `str_dtype`

Occurrences: 2

Context: ...d_device_map(device_map, checkpoint_keys)         str_dtype = str(dtype).replace("torch.", "") if dtype is no...

[View in documentation](accelerate.py_docs.md)

### `target_dtype`

Occurrences: 4

Context: ....get_special_dtypes_update(model, dtype)          target_dtype = dtype         if hf_quantizer is not None:     ...

[View in documentation](accelerate.py_docs.md)

### `tensor_constructors_to_patch`

Occurrences: 4

Context: ...h tensor creation     if include_buffers:         tensor_constructors_to_patch = {             torch_function_name: getattr(torc...

[View in documentation](accelerate.py_docs.md)

### `tied_param`

Occurrences: 2

Context: ... for tied_param_name in tied_param_names:         tied_param = all_named_parameters[tied_param_name]         f...

[View in documentation](accelerate.py_docs.md)

### `tied_param_groups`

Occurrences: 5

Context: ...dentify this, we need to group them together.     tied_param_groups = {}     for tied_param_name in tied_param_names:...

[View in documentation](accelerate.py_docs.md)

### `tied_param_name`

Occurrences: 3

Context: ...them together.     tied_param_groups = {}     for tied_param_name in tied_param_names:         tied_param = all_nam...

[View in documentation](accelerate.py_docs.md)

### `tied_param_names`

Occurrences: 3

Context: ...the two sets will give us the tied parameters     tied_param_names = set(all_named_parameters.keys()) - set(no_dupli...

[View in documentation](accelerate.py_docs.md)

### `tied_params`

Occurrences: 2

Context: ...ce_map)      elif device_map is not None:         tied_params = find_tied_parameters(model)         # check if ...

[View in documentation](accelerate.py_docs.md)

### `torch`

Occurrences: 28

Context: ...sdp_enabled   if is_torch_available():     import torch     import torch.nn as nn  if is_accelerate_avail...

[View in documentation](accelerate.py_docs.md)

### `torch.nn`

Occurrences: 5

Context: ...is_torch_available():     import torch     import torch.nn as nn  if is_accelerate_available():     from acc...

[View in documentation](accelerate.py_docs.md)

### `torch_function_name`

Occurrences: 8

Context: ...     tensor_constructors_to_patch = {             torch_function_name: getattr(torch, torch_function_name)             ...

[View in documentation](accelerate.py_docs.md)

### `tp_plan`

Occurrences: 1

Context: ...lueError(                 "Using a `device_map`, `tp_plan`, `torch.device` context manager or setting `torc...

[View in documentation](accelerate.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ltdict from contextlib import contextmanager from typing import TYPE_CHECKING  from ..utils import (     i...

[View in documentation](accelerate.py_docs.md)

### `unused_memory`

Occurrences: 3

Context: ... if is_torch_xpu_available():                     unused_memory = torch.xpu.memory_reserved(device_name) - torch....

[View in documentation](accelerate.py_docs.md)

### `user_not_set_max_memory`

Occurrences: 2

Context: ...  """     # Get default / clean up max_memory     user_not_set_max_memory = max_memory is None     max_memory = get_max_mem...

[View in documentation](accelerate.py_docs.md)

### `validate_environment`

Occurrences: 1

Context: ...f_quantizer is not None:             hf_quantizer.validate_environment(device_map=device_map)      elif device_map is no...

[View in documentation](accelerate.py_docs.md)

### `weight_map`

Occurrences: 7

Context: ...args)   def get_disk_only_shard_files(device_map, weight_map):     """     Returns the list of shard files con...

[View in documentation](accelerate.py_docs.md)

### `weight_name`

Occurrences: 7

Context: ..."""     files_content = defaultdict(list)     for weight_name, filename in weight_map.items():         while le...

[View in documentation](accelerate.py_docs.md)

### `wrapper`

Occurrences: 2

Context: ...    def patch_tensor_constructor(fn):         def wrapper(*args, **kwargs):             kwargs["device"] = ...

[View in documentation](accelerate.py_docs.md)

