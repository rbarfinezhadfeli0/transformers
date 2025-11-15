# Keywords: core_model_loading.py

**File**: `src/transformers/core_model_loading.py`
**Keywords extracted**: 166

---

## Keyword Index

### `ALL_PARALLEL_STYLES`

Occurrences: 2

Context: ... torch  from .integrations.tensor_parallel import ALL_PARALLEL_STYLES, DTensor, Replicate, TensorParallelLayer from .ut...

[View in documentation](core_model_loading.py_docs.md)

### `AutoForCausal`

Occurrences: 1

Context: ...h_mismatched_shapes for AutoModel.from_pretrained(AutoForCausal, vocab=10)         for t in target_key.split("|")...

[View in documentation](core_model_loading.py_docs.md)

### `AutoModel`

Occurrences: 1

Context: ..._key = []  # test_load_with_mismatched_shapes for AutoModel.from_pretrained(AutoForCausal, vocab=10)         ...

[View in documentation](core_model_loading.py_docs.md)

### `Chunk`

Occurrences: 4

Context: ...Tensor:         raise NotImplementedError   class Chunk(ConversionOps):     """Split a tensor along ``dim...

[View in documentation](core_model_loading.py_docs.md)

### `Concatenate`

Occurrences: 4

Context: ...s is not None else None         self.reverse_op = Concatenate      def convert(self, value: torch.Tensor, *args...

[View in documentation](core_model_loading.py_docs.md)

### `ConversionEntry`

Occurrences: 5

Context: ...ne."             )   @dataclass(slots=True) class ConversionEntry:     weight_converter: WeightConverter     collec...

[View in documentation](core_model_loading.py_docs.md)

### `ConversionOps`

Occurrences: 14

Context: ...None     return name_map.get(m.lastgroup)   class ConversionOps:     """Base class for weight conversion operatio...

[View in documentation](core_model_loading.py_docs.md)

### `DTensor`

Occurrences: 3

Context: ...tions.tensor_parallel import ALL_PARALLEL_STYLES, DTensor, Replicate, TensorParallelLayer from .utils impor...

[View in documentation](core_model_loading.py_docs.md)

### `DeviceMesh`

Occurrences: 1

Context: ...e,     device_mesh: torch.distributed.device_mesh.DeviceMesh | None = None, ):     """     Convert a state dic...

[View in documentation](core_model_loading.py_docs.md)

### `Fp8Quantize`

Occurrences: 2

Context: ...        from .integrations.finegrained_fp8 import Fp8Quantize                      converter.quantization_opera...

[View in documentation](core_model_loading.py_docs.md)

### `Future`

Occurrences: 3

Context: ...tableSet, Sequence from concurrent.futures import Future, ThreadPoolExecutor from contextlib import contex...

[View in documentation](core_model_loading.py_docs.md)

### `HfQuantizer`

Occurrences: 2

Context: ...mport PreTrainedModel     from .quantizers import HfQuantizer   logger = logging.get_logger(__name__)  str_to_t...

[View in documentation](core_model_loading.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](core_model_loading.py_docs.md)

### `MergeModulelist`

Occurrences: 4

Context: ...n torch.cat(tuple(tensors), dim=self.dim)   class MergeModulelist(Concatenate):     """     Merge a list of tensors...

[View in documentation](core_model_loading.py_docs.md)

### `MutableMapping`

Occurrences: 3

Context: ...ns import defaultdict from collections.abc import MutableMapping, MutableSet, Sequence from concurrent.futures imp...

[View in documentation](core_model_loading.py_docs.md)

### `MutableSet`

Occurrences: 3

Context: ...tdict from collections.abc import MutableMapping, MutableSet, Sequence from concurrent.futures import Future, ...

[View in documentation](core_model_loading.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...gs, **kwargs     ) -> torch.Tensor:         raise NotImplementedError   class Chunk(ConversionOps):     """Split a tens...

[View in documentation](core_model_loading.py_docs.md)

### `PermuteForRope`

Occurrences: 1

Context: ...ppend(list(splits))         return result   class PermuteForRope(ConversionOps):     """     Applies the permutati...

[View in documentation](core_model_loading.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ...if TYPE_CHECKING:     from .modeling_utils import PreTrainedModel     from .quantizers import HfQuantizer   logger ...

[View in documentation](core_model_loading.py_docs.md)

### `SkipLayer`

Occurrences: 3

Context: ...yer_name] = f"{extras} |Error: {e}"         raise SkipLayer()   def set_param_for_module(     model: PreTrain...

[View in documentation](core_model_loading.py_docs.md)

### `SplitModulelist`

Occurrences: 4

Context: ...per().__init__(dim=dim)         self.reverse_op = SplitModulelist      @torch.no_grad     def convert(self, value: ...

[View in documentation](core_model_loading.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ... from functools import partial from typing import TYPE_CHECKING, Any, Optional, Union  import torch  from .integr...

[View in documentation](core_model_loading.py_docs.md)

### `TensorParallelLayer`

Occurrences: 3

Context: ...l import ALL_PARALLEL_STYLES, DTensor, Replicate, TensorParallelLayer from .utils import is_torch_greater_or_equal, log...

[View in documentation](core_model_loading.py_docs.md)

### `ThreadPoolExecutor`

Occurrences: 2

Context: ..., Sequence from concurrent.futures import Future, ThreadPoolExecutor from contextlib import contextmanager from datacl...

[View in documentation](core_model_loading.py_docs.md)

### `TypeError`

Occurrences: 2

Context: ...ot isinstance(value, Sequence):             raise TypeError("SplitModulelist expects a sequence of tensors.")...

[View in documentation](core_model_loading.py_docs.md)

### `ValueError`

Occurrences: 9

Context: ...unks is None and sizes is None:             raise ValueError("`chunks` or `sizes` must be provided for Chunk o...

[View in documentation](core_model_loading.py_docs.md)

### `WeightConverter`

Occurrences: 6

Context: ...        return out   @dataclass(slots=True) class WeightConverter:     r"""     A weight convert that acts on a pat...

[View in documentation](core_model_loading.py_docs.md)

### `__future__`

Occurrences: 1

Context: ...e helpers for loading model checkpoints."""  from __future__ import annotations  import itertools import os im...

[View in documentation](core_model_loading.py_docs.md)

### `__init__`

Occurrences: 6

Context: ..."""      reverse_op: type[ConversionOps]      def __init__(self, dim: int = 0, chunks: Optional[int] = None,...

[View in documentation](core_model_loading.py_docs.md)

### `__post_init__`

Occurrences: 1

Context: ...peration: Optional[ConversionOps] = None      def __post_init__(self):         if not isinstance(self.source_keys...

[View in documentation](core_model_loading.py_docs.md)

### `_apply`

Occurrences: 3

Context: ...""      def __init__(self):         pass      def _apply(self, tensor: torch.Tensor) -> torch.Tensor:     ...

[View in documentation](core_model_loading.py_docs.md)

### `_format_op_name`

Occurrences: 2

Context: ...    yield     except Exception as e:          def _format_op_name(curr_op: Union[list[ConversionOps], ConversionOps...

[View in documentation](core_model_loading.py_docs.md)

### `_glob_to_regex_src`

Occurrences: 2

Context: ..., }   logger = logging.get_logger(__name__)   def _glob_to_regex_src(glob: str, *, digits_only: bool = True) -> str:  ...

[View in documentation](core_model_loading.py_docs.md)

### `_job`

Occurrences: 4

Context: ...read_pool, tensor, dtype=None) -> Future:     def _job():         return _materialize_copy(tensor, dtype...

[View in documentation](core_model_loading.py_docs.md)

### `_materialize_copy`

Occurrences: 2

Context: ...nt() or 8) * 2)  # NVMe: 8-16; HDD/NFS: 2-4   def _materialize_copy(tensor, dtype=None):     tensor = tensor[...]    ...

[View in documentation](core_model_loading.py_docs.md)

### `abstractmethod`

Occurrences: 2

Context: ...ort itertools import os import re from abc import abstractmethod from collections import defaultdict from collecti...

[View in documentation](core_model_loading.py_docs.md)

### `alt_src`

Occurrences: 3

Context: ...pend(f"(?P<{name}>{prefix_src}{pat_src}.*)")      alt_src = "|".join(parts).replace("\\^", "^").replace("\\...

[View in documentation](core_model_loading.py_docs.md)

### `annotations`

Occurrences: 1

Context: ...ing model checkpoints."""  from __future__ import annotations  import itertools import os import re from abc im...

[View in documentation](core_model_loading.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...s captured from '*').     """      prefix = model.base_model_prefix     tp_plan = tp_plan or {}  # {glob_pattern: pla...

[View in documentation](core_model_loading.py_docs.md)

### `build_glob_alt`

Occurrences: 5

Context: ..."(.+)"     return glob.replace(r"\*", star)   def build_glob_alt(     globs: list[str], ) -> tuple[re.Pattern, dic...

[View in documentation](core_model_loading.py_docs.md)

### `by_conversion_pattern`

Occurrences: 5

Context: ...v[0]))     # 1. Create the conversion entries     by_conversion_pattern: dict[str, ConversionEntry] = {}     for original...

[View in documentation](core_model_loading.py_docs.md)

### `collected_tensors`

Occurrences: 4

Context: ...nEntry:     weight_converter: WeightConverter     collected_tensors: dict = field(default_factory=lambda: defaultdict...

[View in documentation](core_model_loading.py_docs.md)

### `collections`

Occurrences: 2

Context: ... os import re from abc import abstractmethod from collections import defaultdict from collections.abc import Mu...

[View in documentation](core_model_loading.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ctmethod from collections import defaultdict from collections.abc import MutableMapping, MutableSet, Sequence from ...

[View in documentation](core_model_loading.py_docs.md)

### `compiled_regex`

Occurrences: 1

Context: ...o finally get which pattern matched.     Returns (compiled_regex, name->glob map).      Example:      ```py     >>...

[View in documentation](core_model_loading.py_docs.md)

### `concrete_target_keys`

Occurrences: 5

Context: ...})                 pbar.refresh()                 concrete_target_keys = layer_name.split("|")                 try:     ...

[View in documentation](core_model_loading.py_docs.md)

### `concurrent.futures`

Occurrences: 1

Context: ... import MutableMapping, MutableSet, Sequence from concurrent.futures import Future, ThreadPoolExecutor from contextlib...

[View in documentation](core_model_loading.py_docs.md)

### `contextlib`

Occurrences: 1

Context: ...nt.futures import Future, ThreadPoolExecutor from contextlib import contextmanager from dataclasses import dat...

[View in documentation](core_model_loading.py_docs.md)

### `contextmanager`

Occurrences: 2

Context: ...Future, ThreadPoolExecutor from contextlib import contextmanager from dataclasses import dataclass, field from fun...

[View in documentation](core_model_loading.py_docs.md)

### `convert`

Occurrences: 12

Context: ... type[ConversionOps]      @abstractmethod     def convert(         self, value: Union[dict[str, torch.Tenso...

[View in documentation](core_model_loading.py_docs.md)

### `convert_and_load_state_dict_in_model`

Occurrences: 1

Context: ...ing of the current layer only."""      pass   def convert_and_load_state_dict_in_model(     model: PreTrainedModel,     state_dict: dict...

[View in documentation](core_model_loading.py_docs.md)

### `converter_key`

Occurrences: 5

Context: ...ntry_key, ConversionEntry(converter))             converter_key = sub_with_extractor(matched_pattern)         els...

[View in documentation](core_model_loading.py_docs.md)

### `cpu_count`

Occurrences: 1

Context: ...defaultdict(dict))   GLOBAL_WORKERS = min(16, (os.cpu_count() or 8) * 2)  # NVMe: 8-16; HDD/NFS: 2-4   def _m...

[View in documentation](core_model_loading.py_docs.md)

### `curr_op`

Occurrences: 5

Context: ...cept Exception as e:          def _format_op_name(curr_op: Union[list[ConversionOps], ConversionOps, None])...

[View in documentation](core_model_loading.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...lib import contextmanager from dataclasses import dataclass, field from functools import partial from typing ...

[View in documentation](core_model_loading.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...ecutor from contextlib import contextmanager from dataclasses import dataclass, field from functools import par...

[View in documentation](core_model_loading.py_docs.md)

### `default_factory`

Occurrences: 2

Context: ... None     operations: list[ConversionOps] = field(default_factory=list, repr=False)      distributed_operation: Opt...

[View in documentation](core_model_loading.py_docs.md)

### `defaultdict`

Occurrences: 2

Context: ...abc import abstractmethod from collections import defaultdict from collections.abc import MutableMapping, Mutab...

[View in documentation](core_model_loading.py_docs.md)

### `device_map`

Occurrences: 4

Context: ...| None,     dtype: torch.dtype | None = None,     device_map: dict | None = None,     dtype_plan: dict | None ...

[View in documentation](core_model_loading.py_docs.md)

### `device_mesh`

Occurrences: 6

Context: ..._value,                     distributed_operation.device_mesh,                     getattr(distributed_operatio...

[View in documentation](core_model_loading.py_docs.md)

### `digits_only`

Occurrences: 3

Context: ...(__name__)   def _glob_to_regex_src(glob: str, *, digits_only: bool = True) -> str:     """     Convert a glob ...

[View in documentation](core_model_loading.py_docs.md)

### `distributed_operation`

Occurrences: 12

Context: ...)     - target_keys: str | list[str] | None     - distributed_operation / operations / quantization_operations are ALWAYS...

[View in documentation](core_model_loading.py_docs.md)

### `dot_natural_key`

Occurrences: 2

Context: ...dx)[0]      return thread_pool.submit(_job)   def dot_natural_key(s: str):     parts = s.split(".")     for i, p in...

[View in documentation](core_model_loading.py_docs.md)

### `dtype_plan`

Occurrences: 5

Context: ...e = None,     device_map: dict | None = None,     dtype_plan: dict | None = None,     device_mesh: torch.distr...

[View in documentation](core_model_loading.py_docs.md)

### `dtype_policy_alt`

Occurrences: 2

Context: ...p_name = build_glob_alt(list(tp_plan.keys()))     dtype_policy_alt, dtype_policy_by_group_name = build_glob_alt(list...

[View in documentation](core_model_loading.py_docs.md)

### `dtype_policy_by_group_name`

Occurrences: 2

Context: ...b_alt(list(tp_plan.keys()))     dtype_policy_alt, dtype_policy_by_group_name = build_glob_alt(list(dtype_plan.keys()))      st...

[View in documentation](core_model_loading.py_docs.md)

### `empty_param`

Occurrences: 7

Context: ...             new_target_key.append(t)             empty_param = meta_model_state_dict.get(t)             # If i...

[View in documentation](core_model_loading.py_docs.md)

### `entry_key`

Occurrences: 3

Context: ...("*", r"(\d+)"), string=original_key)             entry_key = "|".join(converter.target_keys)             tar...

[View in documentation](core_model_loading.py_docs.md)

### `exact_target_key`

Occurrences: 1

Context: ...obj_or_key}     device_map = device_map or {}  # {exact_target_key: device}     dtype_plan = dtype_plan or {}  # {gl...

[View in documentation](core_model_loading.py_docs.md)

### `first_target_key`

Occurrences: 3

Context: ...              _dtype = empty_param.dtype          first_target_key = new_target_key[0]         target_key = "|".join...

[View in documentation](core_model_loading.py_docs.md)

### `from_iterable`

Occurrences: 1

Context: ...AL_WORKERS)      _patterns = list(itertools.chain.from_iterable([k.source_keys for k in weight_mapping]))     sou...

[View in documentation](core_model_loading.py_docs.md)

### `from_local`

Occurrences: 1

Context: ...s not None:                 param_value = DTensor.from_local(                     param_value,                ...

[View in documentation](core_model_loading.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ... # test_load_with_mismatched_shapes for AutoModel.from_pretrained(AutoForCausal, vocab=10)         for t in target_...

[View in documentation](core_model_loading.py_docs.md)

### `functools`

Occurrences: 1

Context: ...ger from dataclasses import dataclass, field from functools import partial from typing import TYPE_CHECKING, ...

[View in documentation](core_model_loading.py_docs.md)

### `get_logger`

Occurrences: 2

Context: ....quantizers import HfQuantizer   logger = logging.get_logger(__name__)  str_to_torch_dtype = {     "BOOL": tor...

[View in documentation](core_model_loading.py_docs.md)

### `get_submodule`

Occurrences: 1

Context: ...r_name.rpartition(".")         module_obj = model.get_submodule(module_path) if module_path else model         pa...

[View in documentation](core_model_loading.py_docs.md)

### `glob_pattern`

Occurrences: 3

Context: ...base_model_prefix     tp_plan = tp_plan or {}  # {glob_pattern: plan_obj_or_key}     device_map = device_map or ...

[View in documentation](core_model_loading.py_docs.md)

### `inverse_converter`

Occurrences: 2

Context: ...value in state_dict.items():         for pattern, inverse_converter in reverse_key_mapping:             # TODO FIXME ...

[View in documentation](core_model_loading.py_docs.md)

### `inverse_converters`

Occurrences: 4

Context: ...d(future)      # 2. Actually convert the ckpt     inverse_converters = {}     keys = list(by_conversion_pattern.keys()...

[View in documentation](core_model_loading.py_docs.md)

### `is_available`

Occurrences: 1

Context: ... _torch_distributed_available = torch.distributed.is_available() _is_dtensor_available = _torch_distributed_avai...

[View in documentation](core_model_loading.py_docs.md)

### `is_floating_point`

Occurrences: 1

Context: ....Parameter(param_value, requires_grad=param_value.is_floating_point())          # Remove from missing keys (it's eith...

[View in documentation](core_model_loading.py_docs.md)

### `is_torch_greater_or_equal`

Occurrences: 2

Context: ...Replicate, TensorParallelLayer from .utils import is_torch_greater_or_equal, logging   _torch_distributed_available = torch.d...

[View in documentation](core_model_loading.py_docs.md)

### `itertools`

Occurrences: 2

Context: ...s."""  from __future__ import annotations  import itertools import os import re from abc import abstractmetho...

[View in documentation](core_model_loading.py_docs.md)

### `layer_name`

Occurrences: 18

Context: ...turn parts   @contextmanager def log_to_misc(     layer_name: str,     misc: MutableMapping[str, str],     ext...

[View in documentation](core_model_loading.py_docs.md)

### `log_to_misc`

Occurrences: 6

Context: ...] = int(p)     return parts   @contextmanager def log_to_misc(     layer_name: str,     misc: MutableMapping[st...

[View in documentation](core_model_loading.py_docs.md)

### `match_glob`

Occurrences: 4

Context: ...)         raise e      return reg, name_map   def match_glob(key: str, alt: re.Pattern, name_map: dict[str, st...

[View in documentation](core_model_loading.py_docs.md)

### `matched_dtype_pattern`

Occurrences: 3

Context: ...e:                 _dtype = dtype                 matched_dtype_pattern = match_glob(t, dtype_policy_alt, dtype_policy_by...

[View in documentation](core_model_loading.py_docs.md)

### `matched_pattern`

Occurrences: 5

Context: ...  for original_key, tensor in state_dict:         matched_pattern = match_glob(original_key, weight_pattern_alt, we...

[View in documentation](core_model_loading.py_docs.md)

### `matched_tp_pattern`

Occurrences: 2

Context: ...ure = None         if device_mesh:             if matched_tp_pattern := match_glob(first_target_key, tp_plan_alt, tp_p...

[View in documentation](core_model_loading.py_docs.md)

### `max_workers`

Occurrences: 1

Context: ... thread_pool     thread_pool = ThreadPoolExecutor(max_workers=GLOBAL_WORKERS)      _patterns = list(itertools.c...

[View in documentation](core_model_loading.py_docs.md)

### `meta_model_state_dict`

Occurrences: 6

Context: ...ping or {}  # {glob_pattern: WeightConverter}     meta_model_state_dict = model.state_dict()     missing_keys = set(meta_...

[View in documentation](core_model_loading.py_docs.md)

### `mismatch_keys`

Occurrences: 5

Context: ...yer_name: str,     param_value: torch.Tensor,     mismatch_keys: MutableSet[tuple[str, torch.Size, torch.Size]], ...

[View in documentation](core_model_loading.py_docs.md)

### `missing`

Occurrences: 2

Context: ...value.is_floating_point())          # Remove from missing keys (it's either mismatched, or all good)       ...

[View in documentation](core_model_loading.py_docs.md)

### `missing_keys`

Occurrences: 5

Context: ...tableSet[tuple[str, torch.Size, torch.Size]],     missing_keys: MutableSet[str],     misc: MutableMapping[str, A...

[View in documentation](core_model_loading.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ensor import DTensor  if TYPE_CHECKING:     from .modeling_utils import PreTrainedModel     from .quantizers impor...

[View in documentation](core_model_loading.py_docs.md)

### `module_obj`

Occurrences: 5

Context: ..., param_name = layer_name.rpartition(".")         module_obj = model.get_submodule(module_path) if module_path...

[View in documentation](core_model_loading.py_docs.md)

### `module_path`

Occurrences: 3

Context: ...og_to_misc(layer_name, misc, layer_name):         module_path, _, param_name = layer_name.rpartition(".")      ...

[View in documentation](core_model_loading.py_docs.md)

### `n_heads`

Occurrences: 3

Context: ...Tensor:         dim1, dim2 = tensor.shape         n_heads = self.config.getattr("num_attention_heads", 1)  ...

[View in documentation](core_model_loading.py_docs.md)

### `n_replace`

Occurrences: 2

Context: ....sub(r"\(.*\)", "", replacement)             key, n_replace = re.subn(pattern, replacement, key)             ...

[View in documentation](core_model_loading.py_docs.md)

### `name_map`

Occurrences: 5

Context: ...tch_.lastgroup])     mlp.*.w1     ```     """     name_map: dict[str, str] = {}     parts: list[str] = []   ...

[View in documentation](core_model_loading.py_docs.md)

### `new_target_key`

Occurrences: 4

Context: ...Entry(converter))          _dtype = dtype         new_target_key = []  # test_load_with_mismatched_shapes for Auto...

[View in documentation](core_model_loading.py_docs.md)

### `no_grad`

Occurrences: 4

Context: ...= dim         self.reverse_op = Chunk      @torch.no_grad     def convert(self, value: Sequence[torch.Tenso...

[View in documentation](core_model_loading.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...nsor.shape         n_heads = self.config.getattr("num_attention_heads", 1)          tensor = tensor.view(n_heads, dim1 ...

[View in documentation](core_model_loading.py_docs.md)

### `op_name`

Occurrences: 7

Context: ...       return curr_op.__class__.__name__          op_name = _format_op_name(op)         if isinstance(extra...

[View in documentation](core_model_loading.py_docs.md)

### `original_key`

Occurrences: 5

Context: ..._pattern: dict[str, ConversionEntry] = {}     for original_key, tensor in state_dict:         matched_pattern = ...

[View in documentation](core_model_loading.py_docs.md)

### `original_state_dict`

Occurrences: 3

Context: ...apping = [(v, k) for k, v in mapping.items()]     original_state_dict = {}     for key, value in state_dict.items():   ...

[View in documentation](core_model_loading.py_docs.md)

### `output_value`

Occurrences: 2

Context: ...                )                          for k, output_value in realized_value.items():                       ...

[View in documentation](core_model_loading.py_docs.md)

### `param_casting_dtype`

Occurrences: 1

Context: ...      return sharding_method.shard_tensor(tensor, param_casting_dtype=dtype, tensor_idx=tensor_idx)[0]      return thre...

[View in documentation](core_model_loading.py_docs.md)

### `param_name`

Occurrences: 5

Context: ..._name, misc, layer_name):         module_path, _, param_name = layer_name.rpartition(".")         module_obj =...

[View in documentation](core_model_loading.py_docs.md)

### `param_needs_quantization`

Occurrences: 1

Context: ...           if quantizer is not None and quantizer.param_needs_quantization(model, t):                 if quantizer.__class__...

[View in documentation](core_model_loading.py_docs.md)

### `param_value`

Occurrences: 17

Context: ... model: PreTrainedModel,     layer_name: str,     param_value: torch.Tensor,     mismatch_keys: MutableSet[tupl...

[View in documentation](core_model_loading.py_docs.md)

### `partial`

Occurrences: 2

Context: ...ses import dataclass, field from functools import partial from typing import TYPE_CHECKING, Any, Optional, ...

[View in documentation](core_model_loading.py_docs.md)

### `pat_src`

Occurrences: 5

Context: ...name = f"g{i}"         name_map[name] = g         pat_src = _glob_to_regex_src(g)         prefix_src = ""  ...

[View in documentation](core_model_loading.py_docs.md)

### `plan_obj_or_key`

Occurrences: 1

Context: ...fix     tp_plan = tp_plan or {}  # {glob_pattern: plan_obj_or_key}     device_map = device_map or {}  # {exact_targ...

[View in documentation](core_model_loading.py_docs.md)

### `prefix_src`

Occurrences: 4

Context: ...g         pat_src = _glob_to_regex_src(g)         prefix_src = ""         if pat_src.startswith("*"):         ...

[View in documentation](core_model_loading.py_docs.md)

### `quant_config`

Occurrences: 1

Context: ...                      {k: realized_value.pop(k)}, quant_config=quantizer.quantization_config                    ...

[View in documentation](core_model_loading.py_docs.md)

### `quant_state_keys`

Occurrences: 1

Context: ...    TODO: for BNB we need to collect model.weight.quant_state_keys     """      source_keys: Union[str, list[str]]  ...

[View in documentation](core_model_loading.py_docs.md)

### `quantization_config`

Occurrences: 1

Context: ...k: realized_value.pop(k)}, quant_config=quantizer.quantization_config                                         )        ...

[View in documentation](core_model_loading.py_docs.md)

### `quantization_operation`

Occurrences: 3

Context: ...eration: Optional[TensorParallelLayer] = None     quantization_operation: Optional[ConversionOps] = None      def __post_i...

[View in documentation](core_model_loading.py_docs.md)

### `quantization_operations`

Occurrences: 1

Context: ...| None     - distributed_operation / operations / quantization_operations are ALWAYS lists.      TODO: for BNB we need to c...

[View in documentation](core_model_loading.py_docs.md)

### `realized_value`

Occurrences: 5

Context: ...t_keys), operations):                             realized_value = {                                 k: t for k, t...

[View in documentation](core_model_loading.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...    param_value = torch.nn.Parameter(param_value, requires_grad=param_value.is_floating_point())          # Remov...

[View in documentation](core_model_loading.py_docs.md)

### `reverse_key_mapping`

Occurrences: 2

Context: ...IDK why but setting this will fail all llava.     reverse_key_mapping = [(v, k) for k, v in mapping.items()]     origin...

[View in documentation](core_model_loading.py_docs.md)

### `reverse_op`

Occurrences: 7

Context: ...lass, will be used when saving the checkpoint     reverse_op: type[ConversionOps]      @abstractmethod     def...

[View in documentation](core_model_loading.py_docs.md)

### `revert_weight_conversion`

Occurrences: 1

Context: ...tch_keys, misc   # TODO this is not done yet! def revert_weight_conversion(model, state_dict):     mapping = getattr(model, ...

[View in documentation](core_model_loading.py_docs.md)

### `run_check`

Occurrences: 1

Context: ...ation, "shard", Replicate()),                     run_check=False,                     shape=ref.size(),     ...

[View in documentation](core_model_loading.py_docs.md)

### `set_param_for_module`

Occurrences: 2

Context: ...ras} |Error: {e}"         raise SkipLayer()   def set_param_for_module(     model: PreTrainedModel,     layer_name: str,...

[View in documentation](core_model_loading.py_docs.md)

### `set_postfix`

Occurrences: 1

Context: ...              pbar.update(1)                 pbar.set_postfix({"Materializing param": layer_name})             ...

[View in documentation](core_model_loading.py_docs.md)

### `shard_index`

Occurrences: 2

Context: ...ether we collected stuffs or not.                 shard_index = len(entry.collected_tensors[target_key].get(con...

[View in documentation](core_model_loading.py_docs.md)

### `shard_tensor`

Occurrences: 1

Context: ...e:     def _job():         return sharding_method.shard_tensor(tensor, param_casting_dtype=dtype, tensor_idx=ten...

[View in documentation](core_model_loading.py_docs.md)

### `sharding_method`

Occurrences: 2

Context: ...)   def spawn_tp_materialize(thread_pool, tensor, sharding_method, tensor_idx, dtype=None) -> Future:     def _job(...

[View in documentation](core_model_loading.py_docs.md)

### `source_keys`

Occurrences: 11

Context: ...fic.     {"model.layers.1.experts.*": [], }     - source_keys: str | list[str] (wildcards '*' match digits)    ...

[View in documentation](core_model_loading.py_docs.md)

### `source_to_target`

Occurrences: 2

Context: ...ble([k.source_keys for k in weight_mapping]))     source_to_target = {sk: k for k in weight_mapping for sk in k.sour...

[View in documentation](core_model_loading.py_docs.md)

### `spawn_materialize`

Occurrences: 2

Context: ...tensor = tensor.to(dtype)     return tensor   def spawn_materialize(thread_pool, tensor, dtype=None) -> Future:     d...

[View in documentation](core_model_loading.py_docs.md)

### `spawn_tp_materialize`

Occurrences: 2

Context: ...dtype)      return thread_pool.submit(_job)   def spawn_tp_materialize(thread_pool, tensor, sharding_method, tensor_idx,...

[View in documentation](core_model_loading.py_docs.md)

### `split_sizes`

Occurrences: 2

Context: ...list[list[torch.Tensor]] = []         for tensor, split_sizes in zip(value, self.sizes):             if not isi...

[View in documentation](core_model_loading.py_docs.md)

### `state_dict`

Occurrences: 9

Context: ...te_dict_in_model(     model: PreTrainedModel,     state_dict: dict[str, Any],     weight_mapping: dict[str, We...

[View in documentation](core_model_loading.py_docs.md)

### `str_to_torch_dtype`

Occurrences: 1

Context: ...uantizer   logger = logging.get_logger(__name__)  str_to_torch_dtype = {     "BOOL": torch.bool,     "U8": torch.uint8...

[View in documentation](core_model_loading.py_docs.md)

### `sub_with_extractor`

Occurrences: 3

Context: ...attern]  # TODO make sure its the ref             sub_with_extractor = partial(re.sub, matched_pattern.replace("*", r"...

[View in documentation](core_model_loading.py_docs.md)

### `target_key`

Occurrences: 6

Context: ...key = "|".join(converter.target_keys)             target_key = "|".join(map(sub_with_extractor, [k.replace("*"...

[View in documentation](core_model_loading.py_docs.md)

### `target_keys`

Occurrences: 14

Context: ...tr | list[str] (wildcards '*' match digits)     - target_keys: str | list[str] | None     - distributed_operati...

[View in documentation](core_model_loading.py_docs.md)

### `targets_were_none`

Occurrences: 3

Context: ...    self.source_keys = [self.source_keys]         targets_were_none = False         if not isinstance(self.target_key...

[View in documentation](core_model_loading.py_docs.md)

### `tensor_idx`

Occurrences: 3

Context: ...materialize(thread_pool, tensor, sharding_method, tensor_idx, dtype=None) -> Future:     def _job():         r...

[View in documentation](core_model_loading.py_docs.md)

### `tensor_parallel`

Occurrences: 1

Context: ...Optional, Union  import torch  from .integrations.tensor_parallel import ALL_PARALLEL_STYLES, DTensor, Replicate, T...

[View in documentation](core_model_loading.py_docs.md)

### `tensors_for_this_layer`

Occurrences: 2

Context: ...converter.operations]             for layer_name, tensors_for_this_layer in group.collected_tensors.items():              ...

[View in documentation](core_model_loading.py_docs.md)

### `test_load_with_mismatched_shapes`

Occurrences: 1

Context: ...    _dtype = dtype         new_target_key = []  # test_load_with_mismatched_shapes for AutoModel.from_pretrained(AutoForCausal, voca...

[View in documentation](core_model_loading.py_docs.md)

### `thread_pool`

Occurrences: 9

Context: ...(dtype)     return tensor   def spawn_materialize(thread_pool, tensor, dtype=None) -> Future:     def _job():  ...

[View in documentation](core_model_loading.py_docs.md)

### `to_local`

Occurrences: 1

Context: ...cal                     param_value = param_value.to_local()             if param_name not in module_obj._bu...

[View in documentation](core_model_loading.py_docs.md)

### `torch`

Occurrences: 53

Context: ...mport TYPE_CHECKING, Any, Optional, Union  import torch  from .integrations.tensor_parallel import ALL_PA...

[View in documentation](core_model_loading.py_docs.md)

### `torch.distributed.tensor`

Occurrences: 1

Context: ...r_equal("2.5") if _is_dtensor_available:     from torch.distributed.tensor import DTensor  if TYPE_CHECKING:     from .model...

[View in documentation](core_model_loading.py_docs.md)

### `tp_layer`

Occurrences: 2

Context: ...uted_operation", {}) is None:                     tp_layer = ALL_PARALLEL_STYLES[model.tp_plan[matched_tp_pa...

[View in documentation](core_model_loading.py_docs.md)

### `tp_plan`

Occurrences: 5

Context: ...t_mapping: dict[str, WeightConverter] | None,     tp_plan: dict[str, str] | None,     quantizer: HfQuantize...

[View in documentation](core_model_loading.py_docs.md)

### `tp_plan_alt`

Occurrences: 2

Context: ...ern_by_group_name = build_glob_alt(_patterns)     tp_plan_alt, tp_plan_by_group_name = build_glob_alt(list(tp_p...

[View in documentation](core_model_loading.py_docs.md)

### `tp_plan_by_group_name`

Occurrences: 2

Context: ...name = build_glob_alt(_patterns)     tp_plan_alt, tp_plan_by_group_name = build_glob_alt(list(tp_plan.keys()))     dtype_...

[View in documentation](core_model_loading.py_docs.md)

### `typing`

Occurrences: 1

Context: ...taclass, field from functools import partial from typing import TYPE_CHECKING, Any, Optional, Union  impor...

[View in documentation](core_model_loading.py_docs.md)

### `unexpected_keys`

Occurrences: 5

Context: ...s())      misc = {}     mismatch_keys = set()     unexpected_keys = set()     # Global thread_pool     thread_pool ...

[View in documentation](core_model_loading.py_docs.md)

### `use_dtensor`

Occurrences: 4

Context: ...   ref = getattr(module_obj, param_name)          use_dtensor = hasattr(distributed_operation, "use_dtensor") a...

[View in documentation](core_model_loading.py_docs.md)

### `weight_converter`

Occurrences: 2

Context: ...@dataclass(slots=True) class ConversionEntry:     weight_converter: WeightConverter     collected_tensors: dict = fi...

[View in documentation](core_model_loading.py_docs.md)

### `weight_mapping`

Occurrences: 5

Context: ...TrainedModel,     state_dict: dict[str, Any],     weight_mapping: dict[str, WeightConverter] | None,     tp_plan: ...

[View in documentation](core_model_loading.py_docs.md)

### `weight_pattern_alt`

Occurrences: 2

Context: ... k in weight_mapping for sk in k.source_keys}     weight_pattern_alt, weight_pattern_by_group_name = build_glob_alt(_p...

[View in documentation](core_model_loading.py_docs.md)

### `weight_pattern_by_group_name`

Occurrences: 2

Context: ... for sk in k.source_keys}     weight_pattern_alt, weight_pattern_by_group_name = build_glob_alt(_patterns)     tp_plan_alt, tp_p...

[View in documentation](core_model_loading.py_docs.md)

