# Keywords: generic.py

**File**: `src/transformers/utils/generic.py`
**Keywords extracted**: 216

---

## Keyword Index

### `AbstractContextManager`

Occurrences: 2

Context: ..., Iterable, MutableMapping from contextlib import AbstractContextManager, ExitStack, contextmanager from dataclasses impor...

[View in documentation](generic.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...UserDict, defaultdict from collections.abc import Callable, Iterable, MutableMapping from contextlib import ...

[View in documentation](generic.py_docs.md)

### `ContextManagers`

Occurrences: 2

Context: ...H = "pt"     NUMPY = "np"     MLX = "mlx"   class ContextManagers:     """     Wrapper for `contextlib.ExitStack` w...

[View in documentation](generic.py_docs.md)

### `DistributedDataParallel`

Occurrences: 1

Context: ...nchronize gradients when using `torch.nn.parallel.DistributedDataParallel` with         `static_graph=True` with modules th...

[View in documentation](generic.py_docs.md)

### `Enum`

Occurrences: 3

Context: ... dataclass, fields, is_dataclass from enum import Enum from functools import partial, wraps from typing ...

[View in documentation](generic.py_docs.md)

### `ExitStack`

Occurrences: 3

Context: ...ng from contextlib import AbstractContextManager, ExitStack, contextmanager from dataclasses import dataclass...

[View in documentation](generic.py_docs.md)

### `ExplicitEnum`

Occurrences: 3

Context: ..._module__}.{ModelOutput.__name__}",     )   class ExplicitEnum(str, Enum):     """     Enum with more explicit e...

[View in documentation](generic.py_docs.md)

### `GeneralInterface`

Occurrences: 1

Context: ...    return wrapper      return wrapped_fn   class GeneralInterface(MutableMapping):     """     Dict-like object kee...

[View in documentation](generic.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](generic.py_docs.md)

### `KeyException`

Occurrences: 1

Context: ...titem__(self, key, value):         # Will raise a KeyException if needed         super().__setitem__(key, value)...

[View in documentation](generic.py_docs.md)

### `LongTensor`

Occurrences: 4

Context: ...o compute the loss.         cu_seq_lens_q (`torch.LongTensor`, *optional*)             Gets cumulative sequenc...

[View in documentation](generic.py_docs.md)

### `ModelOutput`

Occurrences: 17

Context: ...valid JSON file.")     return config_dict   class ModelOutput(OrderedDict):     """     Base class for all mode...

[View in documentation](generic.py_docs.md)

### `MutableMapping`

Occurrences: 4

Context: ...t from collections.abc import Callable, Iterable, MutableMapping from contextlib import AbstractContextManager, Ex...

[View in documentation](generic.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ... tempfile import warnings from collections import OrderedDict, UserDict, defaultdict from collections.abc impor...

[View in documentation](generic.py_docs.md)

### `OutputRecorder`

Occurrences: 3

Context: ...  @dataclass @requires(backends=("torch",)) class OutputRecorder:     """     Configuration for recording outputs ...

[View in documentation](generic.py_docs.md)

### `PaddingStrategy`

Occurrences: 1

Context: ...ls._value2member_map_.keys())}"         )   class PaddingStrategy(ExplicitEnum):     """     Possible values for th...

[View in documentation](generic.py_docs.md)

### `PreTrainedModel`

Occurrences: 1

Context: ... arguments to be passed to the forward pass of a `PreTrainedModel`.      Attributes:         num_items_in_batch (`O...

[View in documentation](generic.py_docs.md)

### `PreTrainedTokenizerBase`

Occurrences: 2

Context: ...  Possible values for the `padding` argument in [`PreTrainedTokenizerBase.__call__`]. Useful for tab-completion in an     I...

[View in documentation](generic.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...lx(x)   def to_py_obj(obj):     """     Convert a PyTorch tensor, Numpy array or python list to a python li...

[View in documentation](generic.py_docs.md)

### `QuestionAnswering`

Occurrences: 1

Context: ...= inspect.signature(model_class.forward)      if "QuestionAnswering" in model_name:         return [p for p in signat...

[View in documentation](generic.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...alse):     if use_temp_dir:         with tempfile.TemporaryDirectory() as tmp_dir:             yield tmp_dir     else:...

[View in documentation](generic.py_docs.md)

### `TensorType`

Occurrences: 1

Context: ...max_length"     DO_NOT_PAD = "do_not_pad"   class TensorType(ExplicitEnum):     """     Possible values for th...

[View in documentation](generic.py_docs.md)

### `TransformersKwargs`

Occurrences: 1

Context: ...     return wrapper      return decorator   class TransformersKwargs(TypedDict, total=False):     """     Keyword argu...

[View in documentation](generic.py_docs.md)

### `TypeError`

Occurrences: 7

Context: ...ass and not is_dataclass(self):             raise TypeError(                 f"{self.__module__}.{self.__clas...

[View in documentation](generic.py_docs.md)

### `TypedDict`

Occurrences: 2

Context: ... partial, wraps from typing import Any, Optional, TypedDict  import numpy as np  from ..utils import logging ...

[View in documentation](generic.py_docs.md)

### `UserDict`

Occurrences: 3

Context: ...ort warnings from collections import OrderedDict, UserDict, defaultdict from collections.abc import Callable...

[View in documentation](generic.py_docs.md)

### `UserWarning`

Occurrences: 2

Context: ...red: {invalid_kwargs_names}",                     UserWarning,                     stacklevel=2,               ...

[View in documentation](generic.py_docs.md)

### `ValueError`

Occurrences: 11

Context: ...', 'no', 'f', 'false', 'off', and '0'.     Raises ValueError if 'val' is anything else.     """     val = val....

[View in documentation](generic.py_docs.md)

### `__delitem__`

Occurrences: 3

Context: ...                    self[field.name] = v      def __delitem__(self, *args, **kwargs):         raise Exception(f...

[View in documentation](generic.py_docs.md)

### `__enter__`

Occurrences: 1

Context: ...anagers         self.stack = ExitStack()      def __enter__(self):         for context_manager in self.contex...

[View in documentation](generic.py_docs.md)

### `__exit__`

Occurrences: 2

Context: ...elf.stack.enter_context(context_manager)      def __exit__(self, *args, **kwargs):         self.stack.__exit...

[View in documentation](generic.py_docs.md)

### `__getitem__`

Occurrences: 3

Context: ... class for all model outputs as dataclass. Has a `__getitem__` that allows indexing by integer or slice (like a...

[View in documentation](generic.py_docs.md)

### `__init__`

Occurrences: 5

Context: ...module__}.{cls.__name__}",             )      def __init__(self, *args, **kwargs):         super().__init__(...

[View in documentation](generic.py_docs.md)

### `__init_subclass__`

Occurrences: 2

Context: ... a tuple     before.      </Tip>     """      def __init_subclass__(cls) -> None:         """Register subclasses as p...

[View in documentation](generic.py_docs.md)

### `__iter__`

Occurrences: 1

Context: ...y):         del self._local_mapping[key]      def __iter__(self):         # Ensure we use all keys, with the...

[View in documentation](generic.py_docs.md)

### `__len__`

Occurrences: 1

Context: ..._global_mapping, **self._local_mapping})      def __len__(self):         return len(self._global_mapping.ke...

[View in documentation](generic.py_docs.md)

### `__post_init__`

Occurrences: 1

Context: ...the @dataclass decorator."             )      def __post_init__(self):         """Check the ModelOutput dataclass...

[View in documentation](generic.py_docs.md)

### `__reduce__`

Occurrences: 3

Context: ...         super().__setattr__(key, value)      def __reduce__(self):         if not is_dataclass(self):        ...

[View in documentation](generic.py_docs.md)

### `__setattr__`

Occurrences: 4

Context: ...e:             return self.to_tuple()[k]      def __setattr__(self, name, value):         if name in self.keys(...

[View in documentation](generic.py_docs.md)

### `__setitem__`

Occurrences: 5

Context: ... value is not None:             # Don't call self.__setitem__ to avoid recursion errors             super().__s...

[View in documentation](generic.py_docs.md)

### `_flatten_dict`

Occurrences: 2

Context: ...nested dict into a single level dict."""      def _flatten_dict(d, parent_key="", delimiter="."):         for k, ...

[View in documentation](generic.py_docs.md)

### `_get_frameworks_and_test_func`

Occurrences: 4

Context: ...swith("<class 'mlx."):         return "mlx"   def _get_frameworks_and_test_func(x):     """     Returns an (ordered since we are ...

[View in documentation](generic.py_docs.md)

### `_is_mlx`

Occurrences: 2

Context: ...False     return isinstance(x, torch.dtype)   def _is_mlx(x):     import mlx.core as mx      return isinsta...

[View in documentation](generic.py_docs.md)

### `_missing_`

Occurrences: 1

Context: ...missing values.     """      @classmethod     def _missing_(cls, value):         raise ValueError(           ...

[View in documentation](generic.py_docs.md)

### `_model_output_flatten`

Occurrences: 3

Context: ...pytree_node(                 cls,                 _model_output_flatten,                 partial(_model_output_unflatten,...

[View in documentation](generic.py_docs.md)

### `_model_output_unflatten`

Occurrences: 3

Context: ...   _model_output_flatten,                 partial(_model_output_unflatten, output_type=cls),                 serialized_typ...

[View in documentation](generic.py_docs.md)

### `all_args`

Occurrences: 6

Context: ...tr(self.config, "return_dict", True)              all_args = kwargs.copy()             if "kwargs" in all_ar...

[View in documentation](generic.py_docs.md)

### `allowed_extra_arg`

Occurrences: 3

Context: ...         @filter_out_non_signature_kwargs(extra=["allowed_extra_arg"])         def my_function(arg1, arg2, **kwargs):...

[View in documentation](generic.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...f"`output_attentions=True` is not supported with `attn_implementation` other than {supported_attn}. "                  ...

[View in documentation](generic.py_docs.md)

### `can_return_loss`

Occurrences: 1

Context: ...       self.stack.__exit__(*args, **kwargs)   def can_return_loss(model_class):     """     Check if a given model ...

[View in documentation](generic.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ...alse if is_torch_available():     # required for @can_return_tuple decorator to work with torchdynamo     import tor...

[View in documentation](generic.py_docs.md)

### `capture_flags`

Occurrences: 5

Context: ...can_record_outputs is None by default             capture_flags = _CAN_RECORD_REGISTRY.get(str(self.__class__)) o...

[View in documentation](generic.py_docs.md)

### `capture_tasks`

Occurrences: 3

Context: ...if any(recordable_keys.values()):                 capture_tasks = []                 for key, layer_specs in capt...

[View in documentation](generic.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...ne = None     class_name: str | None = None   def check_model_inputs(tie_last_hidden_states=True):     """     Decorat...

[View in documentation](generic.py_docs.md)

### `class_fields`

Occurrences: 9

Context: ...lass decorator has been used.         """         class_fields = fields(self)          # Safety and consistency ...

[View in documentation](generic.py_docs.md)

### `class_name`

Occurrences: 7

Context: ...eeded), e.g., "transformer.layer.3.attn".         class_name (Optional[str]): Name of the class to which the h...

[View in documentation](generic.py_docs.md)

### `cls_prefix`

Occurrences: 4

Context: ...       if is_instance_method:                     cls_prefix = args[0].__class__.__name__ + "."               ...

[View in documentation](generic.py_docs.md)

### `co_varnames`

Occurrences: 2

Context: ... None             if "use_cache" in func.__code__.co_varnames:                 use_cache_arg_index = func.__cod...

[View in documentation](generic.py_docs.md)

### `collected_outputs`

Occurrences: 19

Context: ...recordable_keys["output_attentions"]              collected_outputs = defaultdict(tuple)             monkey_patched_l...

[View in documentation](generic.py_docs.md)

### `collections`

Occurrences: 2

Context: ...on import os import tempfile import warnings from collections import OrderedDict, UserDict, defaultdict from co...

[View in documentation](generic.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ns import OrderedDict, UserDict, defaultdict from collections.abc import Callable, Iterable, MutableMapping from co...

[View in documentation](generic.py_docs.md)

### `config_attn`

Occurrences: 2

Context: ...paged", "flex_attention", "sdpa"]                 config_attn = getattr(self.config, "_attn_implementation", No...

[View in documentation](generic.py_docs.md)

### `config_dict`

Occurrences: 8

Context: ... reader:             text = reader.read()         config_dict = json.loads(text)     except json.JSONDecodeErro...

[View in documentation](generic.py_docs.md)

### `context_manager`

Occurrences: 2

Context: ...ExitStack()      def __enter__(self):         for context_manager in self.context_managers:             self.stack....

[View in documentation](generic.py_docs.md)

### `context_managers`

Occurrences: 4

Context: ...astcore` library.     """      def __init__(self, context_managers: list[AbstractContextManager]):         self.cont...

[View in documentation](generic.py_docs.md)

### `contextlib`

Occurrences: 2

Context: ...bc import Callable, Iterable, MutableMapping from contextlib import AbstractContextManager, ExitStack, context...

[View in documentation](generic.py_docs.md)

### `cu_seq_lens_k`

Occurrences: 2

Context: ...mulative sequence length for query state.         cu_seq_lens_k (`torch.LongTensor`, *optional*)             Gets...

[View in documentation](generic.py_docs.md)

### `cu_seq_lens_q`

Occurrences: 2

Context: ...ng the router logits to compute the loss.         cu_seq_lens_q (`torch.LongTensor`, *optional*)             Gets...

[View in documentation](generic.py_docs.md)

### `dataclass`

Occurrences: 9

Context: ...ExitStack, contextmanager from dataclasses import dataclass, fields, is_dataclass from enum import Enum from ...

[View in documentation](generic.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...actContextManager, ExitStack, contextmanager from dataclasses import dataclass, fields, is_dataclass from enum ...

[View in documentation](generic.py_docs.md)

### `debug_io`

Occurrences: 1

Context: ...              try:                 if kwargs.get("debug_io", False):                     with model_addition...

[View in documentation](generic.py_docs.md)

### `debug_io_dir`

Occurrences: 1

Context: ...ontext(                         self, kwargs.get("debug_io_dir", "model_debug"), kwargs.get("prune_layers")     ...

[View in documentation](generic.py_docs.md)

### `decorator`

Occurrences: 9

Context: ...available():     # required for @can_return_tuple decorator to work with torchdynamo     import torch      fr...

[View in documentation](generic.py_docs.md)

### `del_attribute_from_modules`

Occurrences: 2

Context: ...ttribute_for_modules(submodule, key, value)   def del_attribute_from_modules(module: "torch.nn.Module", key: str):     """    ...

[View in documentation](generic.py_docs.md)

### `distutils.util`

Occurrences: 1

Context: ...     _is_torch_available = True   # vendored from distutils.util def strtobool(val):     """Convert a string repre...

[View in documentation](generic.py_docs.md)

### `do_not_pad`

Occurrences: 1

Context: ..."     MAX_LENGTH = "max_length"     DO_NOT_PAD = "do_not_pad"   class TensorType(ExplicitEnum):     """     Po...

[View in documentation](generic.py_docs.md)

### `eager_paged`

Occurrences: 1

Context: ...lse):                 supported_attn = ["eager", "eager_paged", "flex_attention", "sdpa"]                 confi...

[View in documentation](generic.py_docs.md)

### `end_positions`

Occurrences: 1

Context: ...ters if "label" in p or p in ("start_positions", "end_positions")]     else:         return [p for p in signature...

[View in documentation](generic.py_docs.md)

### `enter_context`

Occurrences: 1

Context: ... in self.context_managers:             self.stack.enter_context(context_manager)      def __exit__(self, *args, *...

[View in documentation](generic.py_docs.md)

### `enum`

Occurrences: 1

Context: ...asses import dataclass, fields, is_dataclass from enum import Enum from functools import partial, wraps ...

[View in documentation](generic.py_docs.md)

### `expand_dims`

Occurrences: 4

Context: ...not supported for squeeze: {type(array)}.")   def expand_dims(array, axis):     """     Framework-agnostic vers...

[View in documentation](generic.py_docs.md)

### `extra_params_to_pass`

Occurrences: 2

Context: ..."         ```     """     extra = extra or []     extra_params_to_pass = set(extra)      def decorator(func):         si...

[View in documentation](generic.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 2

Context: ...and isinstance(x, torch.Tensor) else int(x)   def filter_out_non_signature_kwargs(extra: list | None = None):     """     Decorator...

[View in documentation](generic.py_docs.md)

### `find_labels`

Occurrences: 1

Context: ...:             return True      return False   def find_labels(model_class):     """     Find the labels used by...

[View in documentation](generic.py_docs.md)

### `first_field`

Occurrences: 8

Context: ...not have more than one required field.")          first_field = getattr(self, class_fields[0].name)         oth...

[View in documentation](generic.py_docs.md)

### `first_field_iterator`

Occurrences: 4

Context: ...   iterator = first_field.items()                 first_field_iterator = True             else:                 try:    ...

[View in documentation](generic.py_docs.md)

### `flatten_dict`

Occurrences: 2

Context: ... p in signature.parameters if "label" in p]   def flatten_dict(d: MutableMapping, parent_key: str = "", delimite...

[View in documentation](generic.py_docs.md)

### `flex_attention`

Occurrences: 1

Context: ...       supported_attn = ["eager", "eager_paged", "flex_attention", "sdpa"]                 config_attn = getattr(s...

[View in documentation](generic.py_docs.md)

### `framework_to_numpy`

Occurrences: 2

Context: ...ray or python list to a Numpy array.     """      framework_to_numpy = {         "pt": lambda obj: obj.detach().cpu()....

[View in documentation](generic.py_docs.md)

### `framework_to_py_obj`

Occurrences: 2

Context: ...s         return [to_py_obj(o) for o in obj]      framework_to_py_obj = {         "pt": lambda obj: obj.tolist(),      ...

[View in documentation](generic.py_docs.md)

### `framework_to_test`

Occurrences: 3

Context: ...r first, then Numpy, then the others.     """     framework_to_test = {         "pt": is_torch_tensor,         "np": ...

[View in documentation](generic.py_docs.md)

### `framework_to_test_func`

Occurrences: 6

Context: ... the frameworks with the corresponding tests.     framework_to_test_func = _get_frameworks_and_test_func(x)     for test_f...

[View in documentation](generic.py_docs.md)

### `from`

Occurrences: 17

Context: ...rt json import os import tempfile import warnings from collections import OrderedDict, UserDict, default...

[View in documentation](generic.py_docs.md)

### `function_named_args`

Occurrences: 4

Context: ...c):         sig = inspect.signature(func)         function_named_args = set(sig.parameters.keys())         valid_kwargs...

[View in documentation](generic.py_docs.md)

### `functools`

Occurrences: 1

Context: ..., fields, is_dataclass from enum import Enum from functools import partial, wraps from typing import Any, Opt...

[View in documentation](generic.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...es   _CAN_RECORD_REGISTRY = {}   logger = logging.get_logger(__name__)  _is_torch_available = False if is_torc...

[View in documentation](generic.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...he is not None:                 if getattr(self, "gradient_checkpointing", False) and self.training and use_cache:        ...

[View in documentation](generic.py_docs.md)

### `hidden_states`

Occurrences: 5

Context: ...to `True`):             Whether to overwrite `out.hidden_states[-1]` with the `out.last_hidden_state`.           ...

[View in documentation](generic.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...rt numpy as np  from ..utils import logging from .import_utils import is_mlx_available, is_torch_available, is_t...

[View in documentation](generic.py_docs.md)

### `infer_framework_from_repr`

Occurrences: 3

Context: ... ValueError(f"invalid truth value {val!r}")   def infer_framework_from_repr(x):     """     Tries to guess the framework of a...

[View in documentation](generic.py_docs.md)

### `inner_dict`

Occurrences: 2

Context: ...f, k):         if isinstance(k, str):             inner_dict = dict(self.items())             return inner_dic...

[View in documentation](generic.py_docs.md)

### `inspect`

Occurrences: 4

Context: ...er the License. """ Generic utilities """  import inspect import json import os import tempfile import warn...

[View in documentation](generic.py_docs.md)

### `invalid_arg`

Occurrences: 2

Context: ... my_function(arg1=1, arg2=2, allowed_extra_arg=3, invalid_arg=4)         # This will print: 1 2 {"allowed_extra...

[View in documentation](generic.py_docs.md)

### `invalid_kwargs`

Occurrences: 4

Context: ...wargs):             valid_kwargs = {}             invalid_kwargs = {}              for k, v in kwargs.items():    ...

[View in documentation](generic.py_docs.md)

### `invalid_kwargs_names`

Occurrences: 4

Context: ...v              if invalid_kwargs:                 invalid_kwargs_names = [f"'{k}'" for k in invalid_kwargs]             ...

[View in documentation](generic.py_docs.md)

### `is_class_method`

Occurrences: 2

Context: ...ce_method = "self" in function_named_args         is_class_method = "cls" in function_named_args          # Mark fu...

[View in documentation](generic.py_docs.md)

### `is_dataclass`

Occurrences: 3

Context: ...anager from dataclasses import dataclass, fields, is_dataclass from enum import Enum from functools import parti...

[View in documentation](generic.py_docs.md)

### `is_dir`

Occurrences: 2

Context: ..._file = os.path.isfile(pretrained_model_path)     is_dir = os.path.isdir(pretrained_model_path)      # pre...

[View in documentation](generic.py_docs.md)

### `is_file`

Occurrences: 2

Context: ...ined_model_path = str(pretrained_model_path)      is_file = os.path.isfile(pretrained_model_path)     is_di...

[View in documentation](generic.py_docs.md)

### `is_instance_method`

Occurrences: 2

Context: ...    # Required for better warning message         is_instance_method = "self" in function_named_args         is_class_...

[View in documentation](generic.py_docs.md)

### `is_mlx_array`

Occurrences: 2

Context: ...sor,         "np": is_numpy_array,         "mlx": is_mlx_array,     }     preferred_framework = infer_framework_...

[View in documentation](generic.py_docs.md)

### `is_mlx_available`

Occurrences: 2

Context: ... ..utils import logging from .import_utils import is_mlx_available, is_torch_available, is_torch_fx_proxy, requires ...

[View in documentation](generic.py_docs.md)

### `is_modeloutput_subclass`

Occurrences: 2

Context: ...that the current class is not ModelOutput         is_modeloutput_subclass = self.__class__ != ModelOutput          if is_mo...

[View in documentation](generic.py_docs.md)

### `is_numpy_array`

Occurrences: 7

Context: ... = {         "pt": is_torch_tensor,         "np": is_numpy_array,         "mlx": is_mlx_array,     }     preferred...

[View in documentation](generic.py_docs.md)

### `is_tensor`

Occurrences: 3

Context: ...ject `x` from its repr (brittle but will help in `is_tensor` to try the     frameworks in a smart order, with...

[View in documentation](generic.py_docs.md)

### `is_timm_config_dict`

Occurrences: 3

Context: ..._q: int | None     max_length_k: int | None   def is_timm_config_dict(config_dict: dict[str, Any]) -> bool:     """Chec...

[View in documentation](generic.py_docs.md)

### `is_timm_local_checkpoint`

Occurrences: 1

Context: ...     return "pretrained_cfg" in config_dict   def is_timm_local_checkpoint(pretrained_model_path: str) -> bool:     """     ...

[View in documentation](generic.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...gging from .import_utils import is_mlx_available, is_torch_available, is_torch_fx_proxy, requires   _CAN_RECORD_REGIST...

[View in documentation](generic.py_docs.md)

### `is_torch_device`

Occurrences: 1

Context: ...h_available and isinstance(x, torch.Tensor)   def is_torch_device(x):     """     Tests if `x` is a torch device or...

[View in documentation](generic.py_docs.md)

### `is_torch_dtype`

Occurrences: 1

Context: ...h_available and isinstance(x, torch.device)   def is_torch_dtype(x):     """     Tests if `x` is a torch dtype or ...

[View in documentation](generic.py_docs.md)

### `is_torch_fx_proxy`

Occurrences: 2

Context: ...tils import is_mlx_available, is_torch_available, is_torch_fx_proxy, requires   _CAN_RECORD_REGISTRY = {}   logger = ...

[View in documentation](generic.py_docs.md)

### `is_torch_tensor`

Occurrences: 7

Context: ....     """     framework_to_test = {         "pt": is_torch_tensor,         "np": is_numpy_array,         "mlx": is_...

[View in documentation](generic.py_docs.md)

### `is_tracing`

Occurrences: 2

Context: ...int(x)      return x.to(torch.int64) if torch.jit.is_tracing() and isinstance(x, torch.Tensor) else int(x)   d...

[View in documentation](generic.py_docs.md)

### `json`

Occurrences: 9

Context: ... """ Generic utilities """  import inspect import json import os import tempfile import warnings from co...

[View in documentation](generic.py_docs.md)

### `json_file`

Occurrences: 3

Context: ...k](obj)      return obj   def safe_load_json_file(json_file: str):     "A helper to load safe config files an...

[View in documentation](generic.py_docs.md)

### `kwargs_without_recordable`

Occurrences: 2

Context: ...kwargs` in the decorated function                 kwargs_without_recordable = {k: v for k, v in kwargs.items() if k not in re...

[View in documentation](generic.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...o overwrite `out.hidden_states[-1]` with the `out.last_hidden_state`.             This is true for all language model...

[View in documentation](generic.py_docs.md)

### `layer_name`

Occurrences: 4

Context: ...tionally record only at a specific index.         layer_name (Optional[str]): Name of the submodule to target ...

[View in documentation](generic.py_docs.md)

### `layer_specs`

Occurrences: 5

Context: ...      capture_tasks = []                 for key, layer_specs in capture_flags.items():                     if ...

[View in documentation](generic.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ypedDict  import numpy as np  from ..utils import logging from .import_utils import is_mlx_available, is_to...

[View in documentation](generic.py_docs.md)

### `make_capture_wrapper`

Occurrences: 2

Context: ...erWarning,                     )              def make_capture_wrapper(module, orig_forward, key, index):               ...

[View in documentation](generic.py_docs.md)

### `mapping`

Occurrences: 3

Context: ...   Dict-like object keeping track of a class-wide mapping, as well as a local one. Allows to have library-w...

[View in documentation](generic.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...   """      LONGEST = "longest"     MAX_LENGTH = "max_length"     DO_NOT_PAD = "do_not_pad"   class TensorType...

[View in documentation](generic.py_docs.md)

### `max_length_k`

Occurrences: 2

Context: ... Maximum sequence length for query state.         max_length_k (`int`, *optional*):             Maximum sequence...

[View in documentation](generic.py_docs.md)

### `max_length_q`

Occurrences: 2

Context: ...cumulative sequence length for key state.         max_length_q (`int`, *optional*):             Maximum sequence...

[View in documentation](generic.py_docs.md)

### `mlx.core`

Occurrences: 1

Context: ...ance(x, torch.dtype)   def _is_mlx(x):     import mlx.core as mx      return isinstance(x, mx.array)   def i...

[View in documentation](generic.py_docs.md)

### `model_addition_debugger_context`

Occurrences: 2

Context: ...rt torch      from ..model_debugging_utils import model_addition_debugger_context      _is_torch_available = True   # vendored from...

[View in documentation](generic.py_docs.md)

### `model_class`

Occurrences: 7

Context: ...k.__exit__(*args, **kwargs)   def can_return_loss(model_class):     """     Check if a given model can return l...

[View in documentation](generic.py_docs.md)

### `model_debug`

Occurrences: 1

Context: ...                self, kwargs.get("debug_io_dir", "model_debug"), kwargs.get("prune_layers")                    ...

[View in documentation](generic.py_docs.md)

### `model_debugging_utils`

Occurrences: 1

Context: ...ork with torchdynamo     import torch      from ..model_debugging_utils import model_addition_debugger_context      _is_t...

[View in documentation](generic.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...ass (`type`): The class of the model.     """     model_name = model_class.__name__     signature = inspect.si...

[View in documentation](generic.py_docs.md)

### `monkey_patched_layers`

Occurrences: 3

Context: ...ollected_outputs = defaultdict(tuple)             monkey_patched_layers = []              # Check attention implementatio...

[View in documentation](generic.py_docs.md)

### `my_function`

Occurrences: 3

Context: ...e_kwargs(extra=["allowed_extra_arg"])         def my_function(arg1, arg2, **kwargs):             print(arg1, ar...

[View in documentation](generic.py_docs.md)

### `name`

Occurrences: 17

Context: ...      first_field = getattr(self, class_fields[0].name)         other_fields_are_none = all(getattr(self...

[View in documentation](generic.py_docs.md)

### `named_modules`

Occurrences: 1

Context: ...specs))                  for name, module in self.named_modules():                     for key, specs in capture_...

[View in documentation](generic.py_docs.md)

### `num_items_in_batch`

Occurrences: 2

Context: ... of a `PreTrainedModel`.      Attributes:         num_items_in_batch (`Optional[torch.Tensor]`, *optional*):          ...

[View in documentation](generic.py_docs.md)

### `numpy`

Occurrences: 5

Context: ...om typing import Any, Optional, TypedDict  import numpy as np  from ..utils import logging from .import_u...

[View in documentation](generic.py_docs.md)

### `orig_forward`

Occurrences: 3

Context: ...  )              def make_capture_wrapper(module, orig_forward, key, index):                 @wraps(orig_forward...

[View in documentation](generic.py_docs.md)

### `original_exception`

Occurrences: 2

Context: ... *args, **kwargs)             except TypeError as original_exception:                 # If we get a TypeError, it's po...

[View in documentation](generic.py_docs.md)

### `original_forward`

Occurrences: 5

Context: ... Monkey patch forward                             original_forward = module.forward                             modu...

[View in documentation](generic.py_docs.md)

### `other_fields_are_none`

Occurrences: 2

Context: ...eld = getattr(self, class_fields[0].name)         other_fields_are_none = all(getattr(self, field.name) is None for field...

[View in documentation](generic.py_docs.md)

### `output_attentions`

Occurrences: 8

Context: ... states computed during the forward pass.         output_attentions (`Optional[bool]`, *optional*):             Turn ...

[View in documentation](generic.py_docs.md)

### `output_cross_attentions`

Occurrences: 1

Context: ...recordable_keys:                 recordable_keys["output_cross_attentions"] = recordable_keys["output_attentions"]         ...

[View in documentation](generic.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...when you are doing gradient accumulation.         output_hidden_states (`Optional[bool]`, *optional*):             Most ...

[View in documentation](generic.py_docs.md)

### `output_router_logits`

Occurrences: 2

Context: ...return the intermediary attention scores.         output_router_logits (`Optional[bool]`, *optional*):             For M...

[View in documentation](generic.py_docs.md)

### `output_type`

Occurrences: 4

Context: ...                 partial(_model_output_unflatten, output_type=cls),                 serialized_type_name=f"{cls...

[View in documentation](generic.py_docs.md)

### `parent_key`

Occurrences: 5

Context: ...abel" in p]   def flatten_dict(d: MutableMapping, parent_key: str = "", delimiter: str = "."):     """Flatten ...

[View in documentation](generic.py_docs.md)

### `partial`

Occurrences: 3

Context: ...class from enum import Enum from functools import partial, wraps from typing import Any, Optional, TypedDic...

[View in documentation](generic.py_docs.md)

### `preferred_framework`

Occurrences: 5

Context: ...mpy_array,         "mlx": is_mlx_array,     }     preferred_framework = infer_framework_from_repr(x)     # We will test...

[View in documentation](generic.py_docs.md)

### `pretrained_cfg`

Occurrences: 1

Context: ...config dict is a timm config dict."""     return "pretrained_cfg" in config_dict   def is_timm_local_checkpoint(pr...

[View in documentation](generic.py_docs.md)

### `pretrained_model_path`

Occurrences: 12

Context: ...fg" in config_dict   def is_timm_local_checkpoint(pretrained_model_path: str) -> bool:     """     Checks whether a check...

[View in documentation](generic.py_docs.md)

### `prune_layers`

Occurrences: 1

Context: ...s.get("debug_io_dir", "model_debug"), kwargs.get("prune_layers")                     ):                         ...

[View in documentation](generic.py_docs.md)

### `recordable_keys`

Occurrences: 8

Context: ... # there is a weak ref for executorch             recordable_keys = {                 f"output_{k}": all_args.get( ...

[View in documentation](generic.py_docs.md)

### `register`

Occurrences: 2

Context: ...      # Class instance object, so that a call to `register` can be reflected into all other files correctly,...

[View in documentation](generic.py_docs.md)

### `register_pytree_node`

Occurrences: 3

Context: ...able:             from torch.utils._pytree import register_pytree_node              register_pytree_node(               ...

[View in documentation](generic.py_docs.md)

### `reshape`

Occurrences: 5

Context: ...t supported for transpose: {type(array)}.")   def reshape(array, newshape):     """     Framework-agnostic ...

[View in documentation](generic.py_docs.md)

### `return_dict`

Occurrences: 13

Context: ...o wrap model method, to call output.to_tuple() if return_dict=False passed as a kwarg or     use_return_dict=Fa...

[View in documentation](generic.py_docs.md)

### `return_dict_passed`

Occurrences: 3

Context: ...dict if hasattr(self, "config") else True         return_dict_passed = kwargs.pop("return_dict", return_dict)         ...

[View in documentation](generic.py_docs.md)

### `return_loss`

Occurrences: 1

Context: ...  for p in signature.parameters:         if p == "return_loss" and signature.parameters[p].default is True:    ...

[View in documentation](generic.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...plicitEnum):     """     Possible values for the `return_tensors` argument in [`PreTrainedTokenizerBase.__call__`]...

[View in documentation](generic.py_docs.md)

### `safe_load_json_file`

Occurrences: 1

Context: ...rk_to_numpy[framework](obj)      return obj   def safe_load_json_file(json_file: str):     "A helper to load safe confi...

[View in documentation](generic.py_docs.md)

### `serialized_type_name`

Occurrences: 2

Context: ...tput_unflatten, output_type=cls),                 serialized_type_name=f"{cls.__module__}.{cls.__name__}",             )...

[View in documentation](generic.py_docs.md)

### `set_attn_implementation`

Occurrences: 1

Context: ...tn}. "                         "Please use `model.set_attn_implementation('eager')` to enable capturing attention outputs."...

[View in documentation](generic.py_docs.md)

### `set_attribute_for_modules`

Occurrences: 2

Context: ..._config_dict(config_dict)      return False   def set_attribute_for_modules(module: "torch.nn.Module", key: str, value: Any):...

[View in documentation](generic.py_docs.md)

### `setdefault`

Occurrences: 2

Context: ... a {self.__class__.__name__} instance.")      def setdefault(self, *args, **kwargs):         raise Exception(f...

[View in documentation](generic.py_docs.md)

### `squeeze`

Occurrences: 6

Context: ...not supported for reshape: {type(array)}.")   def squeeze(array, axis=None):     """     Framework-agnostic...

[View in documentation](generic.py_docs.md)

### `start_positions`

Occurrences: 1

Context: ...in signature.parameters if "label" in p or p in ("start_positions", "end_positions")]     else:         return [p f...

[View in documentation](generic.py_docs.md)

### `static_graph`

Occurrences: 1

Context: ...n.parallel.DistributedDataParallel` with         `static_graph=True` with modules that output `ModelOutput` subc...

[View in documentation](generic.py_docs.md)

### `strtobool`

Occurrences: 1

Context: ...lable = True   # vendored from distutils.util def strtobool(val):     """Convert a string representation of t...

[View in documentation](generic.py_docs.md)

### `sub_configs`

Occurrences: 3

Context: ...ig, "_attn_implementation", None)                 sub_configs = [getattr(self.config, key, None) for key in sel...

[View in documentation](generic.py_docs.md)

### `sub_configs_attn`

Occurrences: 2

Context: ...r key in self.config.sub_configs]                 sub_configs_attn = [                     getattr(config, "_attn_im...

[View in documentation](generic.py_docs.md)

### `supported_attn`

Occurrences: 4

Context: ....get("output_attentions", False):                 supported_attn = ["eager", "eager_paged", "flex_attention", "sdp...

[View in documentation](generic.py_docs.md)

### `target_class`

Occurrences: 7

Context: ... from a model via hooks.      Attributes:         target_class (Type): The class (e.g., nn.Module) to which the ...

[View in documentation](generic.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ... """  import inspect import json import os import tempfile import warnings from collections import OrderedDi...

[View in documentation](generic.py_docs.md)

### `tensor_size`

Occurrences: 2

Context: ...supported for expand_dims: {type(array)}.")   def tensor_size(array):     """     Framework-agnostic version of...

[View in documentation](generic.py_docs.md)

### `test_func`

Occurrences: 6

Context: ...t_func = _get_frameworks_and_test_func(x)     for test_func in framework_to_test_func.values():         if te...

[View in documentation](generic.py_docs.md)

### `tie_last_hidden_states`

Occurrences: 3

Context: ..._name: str | None = None   def check_model_inputs(tie_last_hidden_states=True):     """     Decorator to intercept specifi...

[View in documentation](generic.py_docs.md)

### `tmp_dir`

Occurrences: 2

Context: ...ir:         with tempfile.TemporaryDirectory() as tmp_dir:             yield tmp_dir     else:         yiel...

[View in documentation](generic.py_docs.md)

### `to_numpy`

Occurrences: 2

Context: ...n obj.tolist()     else:         return obj   def to_numpy(obj):     """     Convert a PyTorch tensor, Numpy...

[View in documentation](generic.py_docs.md)

### `to_py_obj`

Occurrences: 3

Context: ...e if not is_mlx_available() else _is_mlx(x)   def to_py_obj(obj):     """     Convert a PyTorch tensor, Numpy...

[View in documentation](generic.py_docs.md)

### `to_tuple`

Occurrences: 7

Context: ...delOutput` directly. Use the [`~utils.ModelOutput.to_tuple`] method to convert it to a tuple     before.    ...

[View in documentation](generic.py_docs.md)

### `torch`

Occurrences: 36

Context: ...ple decorator to work with torchdynamo     import torch      from ..model_debugging_utils import model_ad...

[View in documentation](generic.py_docs.md)

### `torch.utils._pytree`

Occurrences: 2

Context: ...         if _is_torch_available:             from torch.utils._pytree import register_pytree_node              register...

[View in documentation](generic.py_docs.md)

### `torch_float`

Occurrences: 1

Context: ...and isinstance(x, torch.Tensor) else int(x)   def torch_float(x):     """     Casts an input to a torch float32...

[View in documentation](generic.py_docs.md)

### `torch_int`

Occurrences: 1

Context: ...supported for tensor_size: {type(array)}.")   def torch_int(x):     """     Casts an input to a torch int64 t...

[View in documentation](generic.py_docs.md)

### `transpose`

Occurrences: 4

Context: ...tmp_dir     else:         yield working_dir   def transpose(array, axes=None):     """     Framework-agnostic...

[View in documentation](generic.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt Enum from functools import partial, wraps from typing import Any, Optional, TypedDict  import numpy as ...

[View in documentation](generic.py_docs.md)

### `update`

Occurrences: 5

Context: ... a {self.__class__.__name__} instance.")      def update(self, *args, **kwargs):         raise Exception(f...

[View in documentation](generic.py_docs.md)

### `use_cache`

Occurrences: 16

Context: ...       use_cache_arg_index = None             if "use_cache" in func.__code__.co_varnames:                 us...

[View in documentation](generic.py_docs.md)

### `use_cache_arg_index`

Occurrences: 9

Context: ...  def wrapper(self, *args, **kwargs):             use_cache_arg_index = None             if "use_cache" in func.__code_...

[View in documentation](generic.py_docs.md)

### `use_return_dict`

Occurrences: 1

Context: ...e() if return_dict=False passed as a kwarg or     use_return_dict=False is set in the config.      Note:         ou...

[View in documentation](generic.py_docs.md)

### `use_temp_dir`

Occurrences: 2

Context: ...ntextmanager def working_or_temp_dir(working_dir, use_temp_dir: bool = False):     if use_temp_dir:         with...

[View in documentation](generic.py_docs.md)

### `valid_keys`

Occurrences: 1

Context: ...cls._global_mapping.update({key: value})      def valid_keys(self) -> list[str]:         return list(self.keys...

[View in documentation](generic.py_docs.md)

### `valid_kwargs`

Occurrences: 3

Context: ...        def wrapper(*args, **kwargs):             valid_kwargs = {}             invalid_kwargs = {}             ...

[View in documentation](generic.py_docs.md)

### `valid_kwargs_to_pass`

Occurrences: 2

Context: ...n_named_args = set(sig.parameters.keys())         valid_kwargs_to_pass = function_named_args.union(extra_params_to_pass)...

[View in documentation](generic.py_docs.md)

### `vision_hidden_states`

Occurrences: 2

Context: ...  pass                     elif hasattr(outputs, "vision_hidden_states"):                         collected_outputs[key]...

[View in documentation](generic.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...raining and use_cache:                     logger.warning_once(                         "`use_cache=True` is inc...

[View in documentation](generic.py_docs.md)

### `warnings`

Occurrences: 3

Context: ...pect import json import os import tempfile import warnings from collections import OrderedDict, UserDict, de...

[View in documentation](generic.py_docs.md)

### `working_dir`

Occurrences: 2

Context: ...miter))   @contextmanager def working_or_temp_dir(working_dir, use_temp_dir: bool = False):     if use_temp_dir...

[View in documentation](generic.py_docs.md)

### `working_or_temp_dir`

Occurrences: 1

Context: ...(d, parent_key, delimiter))   @contextmanager def working_or_temp_dir(working_dir, use_temp_dir: bool = False):     if ...

[View in documentation](generic.py_docs.md)

### `wrapped_fn`

Occurrences: 2

Context: ...ision models (e.g. CLIP, SigLIP)     """      def wrapped_fn(func):         @wraps(func)         def wrapper(s...

[View in documentation](generic.py_docs.md)

### `wrapped_forward`

Occurrences: 2

Context: ...         @wraps(orig_forward)                 def wrapped_forward(*args, **kwargs):                     if key == "...

[View in documentation](generic.py_docs.md)

### `wrapper`

Occurrences: 6

Context: ...e_kwargs = True          @wraps(func)         def wrapper(*args, **kwargs):             valid_kwargs = {}  ...

[View in documentation](generic.py_docs.md)

