# Keywords: import_utils.py

**File**: `src/transformers/utils/import_utils.py`
**Keywords extracted**: 437

---

## Keyword Index

### `AlbertConfig`

Occurrences: 4

Context: ...et(): {                 'configuration_albert': {'AlbertConfig'}             },             frozenset({'tokenize...

[View in documentation](import_utils.py_docs.md)

### `AlbertTokenizerFast`

Occurrences: 4

Context: ...: {                 'tokenization_albert_fast': {'AlbertTokenizerFast'}             },         },         'align': {   ...

[View in documentation](import_utils.py_docs.md)

### `AlignConfig`

Occurrences: 4

Context: ...set(): {                 'configuration_align': {'AlignConfig', 'AlignTextConfig', 'AlignVisionConfig'},       ...

[View in documentation](import_utils.py_docs.md)

### `AlignProcessor`

Occurrences: 4

Context: ...onConfig'},                 'processing_align': {'AlignProcessor'}             },         },         'altclip': { ...

[View in documentation](import_utils.py_docs.md)

### `AlignTextConfig`

Occurrences: 4

Context: ...          'configuration_align': {'AlignConfig', 'AlignTextConfig', 'AlignVisionConfig'},                 'processi...

[View in documentation](import_utils.py_docs.md)

### `AlignVisionConfig`

Occurrences: 4

Context: ...ation_align': {'AlignConfig', 'AlignTextConfig', 'AlignVisionConfig'},                 'processing_align': {'AlignPro...

[View in documentation](import_utils.py_docs.md)

### `AttributeError`

Occurrences: 2

Context: ...util.find_spec("IPython") is not None     except (AttributeError, ImportError, KeyError):         return False   d...

[View in documentation](import_utils.py_docs.md)

### `Backend`

Occurrences: 8

Context: ...ckend in backends:         if isinstance(backend, Backend):             available, msg = backend.is_satisfi...

[View in documentation](import_utils.py_docs.md)

### `BaseException`

Occurrences: 1

Context: ...tructure))   class OptionalDependencyNotAvailable(BaseException):     """Internally used error class for signalli...

[View in documentation](import_utils.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...ns import OrderedDict from collections.abc import Callable from enum import Enum from functools import lru_c...

[View in documentation](import_utils.py_docs.md)

### `DummyObject`

Occurrences: 2

Context: ...       raise ImportError("".join(failed))   class DummyObject(type):     """     Metaclass for the dummy object...

[View in documentation](import_utils.py_docs.md)

### `Enum`

Occurrences: 2

Context: ... collections.abc import Callable from enum import Enum from functools import lru_cache from itertools im...

[View in documentation](import_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](import_utils.py_docs.md)

### `IlyasMoutawwakil`

Occurrences: 1

Context: ...    torch.Tensor.scatter = patched_scatter      # IlyasMoutawwakil: we patch torch.compile to use the HPU backend by...

[View in documentation](import_utils.py_docs.md)

### `ImportError`

Occurrences: 6

Context: ...   if not is_torch_available():             raise ImportError("You need to install pytorch to use this method o...

[View in documentation](import_utils.py_docs.md)

### `KeyError`

Occurrences: 2

Context: ... except (importlib.metadata.PackageNotFoundError, KeyError):             # If we cannot find the metadata (b...

[View in documentation](import_utils.py_docs.md)

### `LayerNorm`

Occurrences: 2

Context: ...s moment, let's be strict of the check: check if `LayerNorm` is also supported on device, because many       ...

[View in documentation](import_utils.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...ather(input: torch.Tensor, dim: int, index: torch.LongTensor) -> torch.Tensor:         if input.dtype == torch...

[View in documentation](import_utils.py_docs.md)

### `META_ARCH_REGISTRY`

Occurrences: 1

Context: ...     try:         from detectron2.modeling import META_ARCH_REGISTRY  # noqa          return True     except Exception...

[View in documentation](import_utils.py_docs.md)

### `ModuleNotFoundError`

Occurrences: 5

Context: ...kends.append(backend)                     except (ModuleNotFoundError, RuntimeError):                         missing_b...

[View in documentation](import_utils.py_docs.md)

### `ModuleSpec`

Occurrences: 1

Context: ...CTURE_T,         module_spec: importlib.machinery.ModuleSpec | None = None,         extra_objects: dict[str, o...

[View in documentation](import_utils.py_docs.md)

### `ModuleType`

Occurrences: 4

Context: ...che from itertools import chain from types import ModuleType from typing import Any  from packaging import ver...

[View in documentation](import_utils.py_docs.md)

### `OptionalDependencyNotAvailable`

Occurrences: 1

Context: ..., self.__file__, self._import_structure))   class OptionalDependencyNotAvailable(BaseException):     """Internally used error clas...

[View in documentation](import_utils.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ...ort subprocess import sys from collections import OrderedDict from collections.abc import Callable from enum im...

[View in documentation](import_utils.py_docs.md)

### `PackageNotFoundError`

Occurrences: 1

Context: ...ribution_name)         except (importlib.metadata.PackageNotFoundError, KeyError):             # If we cannot find the m...

[View in documentation](import_utils.py_docs.md)

### `Placeholder`

Occurrences: 4

Context: ...._object_missing_backend[name]              class Placeholder(metaclass=DummyObject):                 _backends...

[View in documentation](import_utils.py_docs.md)

### `PyAv`

Occurrences: 2

Context: ...yle-ignore AV_IMPORT_ERROR = """ {0} requires the PyAv library but it was not found in your environment....

[View in documentation](import_utils.py_docs.md)

### `PyTesseract`

Occurrences: 1

Context: ...e PYTESSERACT_IMPORT_ERROR = """ {0} requires the PyTesseract library but it was not found in your environment....

[View in documentation](import_utils.py_docs.md)

### `PyTorch`

Occurrences: 9

Context: ..."2.2.0"):         logger.warning_once(f"Disabling PyTorch because PyTorch >= 2.2 is required but found {tor...

[View in documentation](import_utils.py_docs.md)

### `RuntimeError`

Occurrences: 10

Context: ...k_device:         try:             # Will raise a RuntimeError if no NPU is found             _ = torch.npu.devi...

[View in documentation](import_utils.py_docs.md)

### `SentencePiece`

Occurrences: 1

Context: ...SENTENCEPIECE_IMPORT_ERROR = """ {0} requires the SentencePiece library but it was not found in your environment....

[View in documentation](import_utils.py_docs.md)

### `TorchCodec`

Occurrences: 1

Context: ..."  TORCHCODEC_IMPORT_ERROR = """ {0} requires the TorchCodec (https://github.com/pytorch/torchcodec) library, ...

[View in documentation](import_utils.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...if not isinstance(backends, tuple):         raise TypeError("Backends should be a tuple.")      applied_backe...

[View in documentation](import_utils.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...t is_torch_greater_or_equal("2.6"):         raise ValueError(             "Due to a serious vulnerability issu...

[View in documentation](import_utils.py_docs.md)

### `VersionComparison`

Occurrences: 11

Context: ...ule = sys.modules[name]     return module   class VersionComparison(Enum):     EQUAL = operator.eq     NOT_EQUAL = op...

[View in documentation](import_utils.py_docs.md)

### `_LazyModule`

Occurrences: 6

Context: ...T = dict[BACKENDS_T, dict[str, set[str]]]   class _LazyModule(ModuleType):     """     Module class that surfac...

[View in documentation](import_utils.py_docs.md)

### `__dir__`

Occurrences: 2

Context: ...    # Needed for autocompletion in an IDE     def __dir__(self):         result = super().__dir__()        ...

[View in documentation](import_utils.py_docs.md)

### `__getattr__`

Occurrences: 1

Context: ...esult.append(attr)         return result      def __getattr__(self, name: str) -> Any:         if name in self....

[View in documentation](import_utils.py_docs.md)

### `__getattribute__`

Occurrences: 2

Context: ...that class.     """      is_dummy = True      def __getattribute__(cls, key):         if (key.startswith("_") and ke...

[View in documentation](import_utils.py_docs.md)

### `__init__`

Occurrences: 11

Context: ....com/optuna/optuna/blob/master/optuna/integration/__init__.py     def __init__(         self,         name: ...

[View in documentation](import_utils.py_docs.md)

### `__init__.py`

Occurrences: 7

Context: ....com/optuna/optuna/blob/master/optuna/integration/__init__.py     def __init__(         self,         name: str...

[View in documentation](import_utils.py_docs.md)

### `__reduce__`

Occurrences: 1

Context: ...cept Exception as e:             raise e      def __reduce__(self):         return (self.__class__, (self._nam...

[View in documentation](import_utils.py_docs.md)

### `__repr__`

Occurrences: 1

Context: ...), version.parse(self.version)         )      def __repr__(self) -> str:         return f'Backend("{self.pac...

[View in documentation](import_utils.py_docs.md)

### `_get_module`

Occurrences: 4

Context: ...e:             try:                 module = self._get_module(self._class_to_module[name])                 valu...

[View in documentation](import_utils.py_docs.md)

### `_is_package_available`

Occurrences: 130

Context: ...importlib.metadata.packages_distributions()   def _is_package_available(pkg_name: str, return_version: bool = False) -> t...

[View in documentation](import_utils.py_docs.md)

### `accelerate_available`

Occurrences: 4

Context: ...: F401      torch_musa_min_version = "0.33.0"     accelerate_available, accelerate_version = _is_package_available("acce...

[View in documentation](import_utils.py_docs.md)

### `accelerate_version`

Occurrences: 6

Context: ..._min_version = "0.33.0"     accelerate_available, accelerate_version = _is_package_available("accelerate", return_vers...

[View in documentation](import_utils.py_docs.md)

### `accept_dev`

Occurrences: 11

Context: ...f is_torch_greater_or_equal(library_version: str, accept_dev: bool = False) -> bool:     """     Accepts a lib...

[View in documentation](import_utils.py_docs.md)

### `adjacent_modules`

Occurrences: 9

Context: ...ame(module_path)      directory = module_path     adjacent_modules = []      for f in os.listdir(module_path):      ...

[View in documentation](import_utils.py_docs.md)

### `apollo_torch`

Occurrences: 1

Context: ...able() -> bool:     return _is_package_available("apollo_torch")   @lru_cache def is_torch_optimi_available() ->...

[View in documentation](import_utils.py_docs.md)

### `applied_backends`

Occurrences: 4

Context: ...ise TypeError("Backends should be a tuple.")      applied_backends = []     for backend in backends:         if back...

[View in documentation](import_utils.py_docs.md)

### `auto_gptq`

Occurrences: 1

Context: ...able() -> bool:     return _is_package_available("auto_gptq")   @lru_cache def is_gptqmodel_available() -> bo...

[View in documentation](import_utils.py_docs.md)

### `auto_round`

Occurrences: 1

Context: ...able, auto_round_version = _is_package_available("auto_round", return_version=True)     return is_available an...

[View in documentation](import_utils.py_docs.md)

### `auto_round_version`

Occurrences: 2

Context: ...AUTOROUND_MIN_VERSION) -> bool:     is_available, auto_round_version = _is_package_available("auto_round", return_vers...

[View in documentation](import_utils.py_docs.md)

### `backend_available`

Occurrences: 4

Context: ...   if hasattr(torch.backends, "mps"):             backend_available = torch.backends.mps.is_available() and torch.bac...

[View in documentation](import_utils.py_docs.md)

### `backend_line`

Occurrences: 10

Context: ...        backends = []                         for backend_line in lines[previous_index:index]:                  ...

[View in documentation](import_utils.py_docs.md)

### `backend_requirement`

Occurrences: 2

Context: ...on_str}")   class Backend:     def __init__(self, backend_requirement: str):         self.package_name, self.version_co...

[View in documentation](import_utils.py_docs.md)

### `backends_string`

Occurrences: 2

Context: ...ckends" in previous_line:                         backends_string = previous_line.split("backends=")[1].split("(")[...

[View in documentation](import_utils.py_docs.md)

### `base_requirements`

Occurrences: 4

Context: ... should have torch as a required backend.         base_requirements = ()         for string_check, requirements in BA...

[View in documentation](import_utils.py_docs.md)

### `base_version`

Occurrences: 4

Context: ... version.parse(version.parse(get_torch_version()).base_version) >= version.parse(library_version)     else:     ...

[View in documentation](import_utils.py_docs.md)

### `bitsandbytes_version`

Occurrences: 2

Context: ...SANDBYTES_MIN_VERSION) -> bool:     is_available, bitsandbytes_version = _is_package_available("bitsandbytes", return_ve...

[View in documentation](import_utils.py_docs.md)

### `call`

Occurrences: 3

Context: ...) or key == "is_dummy" or key == "mro" or key == "call":             return super().__getattribute__(key...

[View in documentation](import_utils.py_docs.md)

### `chain`

Occurrences: 4

Context: ... functools import lru_cache from itertools import chain from types import ModuleType from typing import A...

[View in documentation](import_utils.py_docs.md)

### `check_device`

Occurrences: 7

Context: ...urn False   @lru_cache def is_torch_npu_available(check_device=False) -> bool:     "Checks if `torch_npu` is ins...

[View in documentation](import_utils.py_docs.md)

### `check_is_gpu`

Occurrences: 4

Context: ...he def is_torch_xla_available(check_is_tpu=False, check_is_gpu=False) -> bool:     """     Check if `torch_xla` ...

[View in documentation](import_utils.py_docs.md)

### `check_is_tpu`

Occurrences: 4

Context: ...ailable()   @lru_cache def is_torch_xla_available(check_is_tpu=False, check_is_gpu=False) -> bool:     """     C...

[View in documentation](import_utils.py_docs.md)

### `check_output`

Occurrences: 1

Context: ...e` otherwise.     """     try:         subprocess.check_output(["ninja", "--version"])     except Exception:    ...

[View in documentation](import_utils.py_docs.md)

### `check_torch_load_is_safe`

Occurrences: 1

Context: ...except Exception as _:         return False   def check_torch_load_is_safe() -> None:     if not is_torch_greater_or_equal("...

[View in documentation](import_utils.py_docs.md)

### `clear_import_cache`

Occurrences: 1

Context: ...ad_dict.items()}         return spread_dict   def clear_import_cache() -> None:     """     Clear cached Transformers ...

[View in documentation](import_utils.py_docs.md)

### `collections`

Occurrences: 2

Context: ...e import shutil import subprocess import sys from collections import OrderedDict from collections.abc import Ca...

[View in documentation](import_utils.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...port sys from collections import OrderedDict from collections.abc import Callable from enum import Enum from functo...

[View in documentation](import_utils.py_docs.md)

### `compressed_tensors`

Occurrences: 1

Context: ...able() -> bool:     return _is_package_available("compressed_tensors")   @lru_cache def is_auto_gptq_available() -> bo...

[View in documentation](import_utils.py_docs.md)

### `configuration_albert`

Occurrences: 4

Context: ...t': {             frozenset(): {                 'configuration_albert': {'AlbertConfig'}             },             fro...

[View in documentation](import_utils.py_docs.md)

### `configuration_align`

Occurrences: 4

Context: ...n': {             frozenset(): {                 'configuration_align': {'AlignConfig', 'AlignTextConfig', 'AlignVision...

[View in documentation](import_utils.py_docs.md)

### `configuration_altclip`

Occurrences: 4

Context: ...p': {             frozenset(): {                 'configuration_altclip': {'AltCLIPConfig', 'AltCLIPTextConfig', 'AltCLIP...

[View in documentation](import_utils.py_docs.md)

### `configuration_nllb_moe`

Occurrences: 2

Context: ...  #                 # dict_keys(['models.nllb_moe.configuration_nllb_moe', 'models.sew_d.configuration_sew_d'])           ...

[View in documentation](import_utils.py_docs.md)

### `configuration_sew_d`

Occurrences: 2

Context: ...s.nllb_moe.configuration_nllb_moe', 'models.sew_d.configuration_sew_d'])                 #                 # with this,...

[View in documentation](import_utils.py_docs.md)

### `cpp_extension`

Occurrences: 1

Context: ...> bool:     r"""     Code comes from *torch.utils.cpp_extension.is_ninja_available()*. Returns `True` if the     ...

[View in documentation](import_utils.py_docs.md)

### `create_import_structure_from_path`

Occurrences: 3

Context: ...p("\"', "))          return _all   @lru_cache def create_import_structure_from_path(module_path):     """     This method takes the p...

[View in documentation](import_utils.py_docs.md)

### `current_device`

Occurrences: 2

Context: ...nfo = torch.musa.get_device_properties(torch.musa.current_device())         if f"{device_info.major}{device_info.m...

[View in documentation](import_utils.py_docs.md)

### `current_version`

Occurrences: 2

Context: ...d version of the backend"""         is_available, current_version = _is_package_available(self.package_name, return...

[View in documentation](import_utils.py_docs.md)

### `define_import_structure`

Occurrences: 1

Context: ...eturn flattened_import_structure   @lru_cache def define_import_structure(module_path: str, prefix: str | None = None) -> I...

[View in documentation](import_utils.py_docs.md)

### `detectron2`

Occurrences: 6

Context: ...tays available for some reason     # i.e. `import detectron2` and `import detectron2.modeling` still work, eve...

[View in documentation](import_utils.py_docs.md)

### `detectron2.modeling`

Occurrences: 2

Context: ...reason     # i.e. `import detectron2` and `import detectron2.modeling` still work, even though the library is uninstall...

[View in documentation](import_utils.py_docs.md)

### `device_count`

Occurrences: 3

Context: ...rror if no NPU is found             _ = torch.npu.device_count()             return torch.npu.is_available()    ...

[View in documentation](import_utils.py_docs.md)

### `device_info`

Occurrences: 3

Context: ... torch      if is_torch_musa_available():         device_info = torch.musa.get_device_properties(torch.musa.cur...

[View in documentation](import_utils.py_docs.md)

### `device_type`

Occurrences: 2

Context: ...if check_is_gpu:         return torch_xla.runtime.device_type() in ["GPU", "CUDA"]     elif check_is_tpu:      ...

[View in documentation](import_utils.py_docs.md)

### `diag_jitter`

Occurrences: 2

Context: ...ny():             jitter_value = 1e-9             diag_jitter = torch.eye(A.size(-1), dtype=A.dtype, device=A.d...

[View in documentation](import_utils.py_docs.md)

### `dict_keys`

Occurrences: 1

Context: ...he following:                 #                 # dict_keys(['models.nllb_moe.configuration_nllb_moe', 'model...

[View in documentation](import_utils.py_docs.md)

### `direct_transformers_import`

Occurrences: 1

Context: ...ng an optional dependency was not found."""   def direct_transformers_import(path: str, file="__init__.py") -> ModuleType:    ...

[View in documentation](import_utils.py_docs.md)

### `distribution_name`

Occurrences: 2

Context: ...ost always a list of length 1 anyway)             distribution_name = pkg_name if pkg_name in distributions else dist...

[View in documentation](import_utils.py_docs.md)

### `embedding_dim`

Occurrences: 3

Context: ...s use this layer.         batch, sentence_length, embedding_dim = 3, 4, 5         embedding = torch.randn(batch, ...

[View in documentation](import_utils.py_docs.md)

### `enum`

Occurrences: 1

Context: ...redDict from collections.abc import Callable from enum import Enum from functools import lru_cache from ...

[View in documentation](import_utils.py_docs.md)

### `error_message`

Occurrences: 2

Context: ...   available, msg = backend.is_satisfied, backend.error_message         else:             available, msg = BACKEN...

[View in documentation](import_utils.py_docs.md)

### `exec_module`

Occurrences: 1

Context: ...rtlib.util.module_from_spec(spec)     spec.loader.exec_module(module)     module = sys.modules[name]     return...

[View in documentation](import_utils.py_docs.md)

### `explicit_import_shortcut`

Occurrences: 3

Context: ...objects: dict[str, object] | None = None,         explicit_import_shortcut: dict[str, list[str]] | None = None,     ):      ...

[View in documentation](import_utils.py_docs.md)

### `exported_objects`

Occurrences: 3

Context: ...e decorator as well as the file backends.         exported_objects = set()         if "@requires" in file_content:  ...

[View in documentation](import_utils.py_docs.md)

### `extra_objects`

Occurrences: 5

Context: ...rtlib.machinery.ModuleSpec | None = None,         extra_objects: dict[str, object] | None = None,         explici...

[View in documentation](import_utils.py_docs.md)

### `fast_hadamard_transform`

Occurrences: 1

Context: ...able() -> bool:     return _is_package_available("fast_hadamard_transform")   @lru_cache def is_hqq_available(min_version: ...

[View in documentation](import_utils.py_docs.md)

### `fbgemm_gpu`

Occurrences: 1

Context: ...able() -> bool:     return _is_package_available("fbgemm_gpu")   @lru_cache def is_levenshtein_available() -> ...

[View in documentation](import_utils.py_docs.md)

### `fetch__all__`

Occurrences: 3

Context: ...g_"): ("vision", "torch", "torchvision"), }   def fetch__all__(file_content) -> list[str]:     """     Returns t...

[View in documentation](import_utils.py_docs.md)

### `file_content`

Occurrences: 8

Context: ...n", "torch", "torchvision"), }   def fetch__all__(file_content) -> list[str]:     """     Returns the content of...

[View in documentation](import_utils.py_docs.md)

### `find_spec`

Occurrences: 2

Context: ...y to get its version"""     spec = importlib.util.find_spec(pkg_name)     package_exists = spec is not None  ...

[View in documentation](import_utils.py_docs.md)

### `find_substring`

Occurrences: 3

Context: ...   # Modular files should not be imported     def find_substring(substring, list_):         return any(substring i...

[View in documentation](import_utils.py_docs.md)

### `fla_version`

Occurrences: 2

Context: ...h_linear_attention_available():     is_available, fla_version = _is_package_available("fla", return_version=Tru...

[View in documentation](import_utils.py_docs.md)

### `flash_attn`

Occurrences: 3

Context: ...able, flash_attn_version = _is_package_available("flash_attn", return_version=True)     if not is_available or...

[View in documentation](import_utils.py_docs.md)

### `flash_attn_version`

Occurrences: 8

Context: ...ash_attn_2_available() -> bool:     is_available, flash_attn_version = _is_package_available("flash_attn", return_vers...

[View in documentation](import_utils.py_docs.md)

### `flatten_dict`

Occurrences: 3

Context: ... return frozenset_first_import_structure      def flatten_dict(_dict, previous_key=None):         items = []    ...

[View in documentation](import_utils.py_docs.md)

### `flattened_import_structure`

Occurrences: 3

Context: ...the dict so that it references a module path.     flattened_import_structure = {}     for key, value in ordered_import_structu...

[View in documentation](import_utils.py_docs.md)

### `flute_version`

Occurrences: 2

Context: ...f is_flute_available() -> bool:     is_available, flute_version = _is_package_available("flute", return_version=T...

[View in documentation](import_utils.py_docs.md)

### `fp_quant`

Occurrences: 1

Context: ...ilable, fp_quant_version = _is_package_available("fp_quant", return_version=True)     return is_available an...

[View in documentation](import_utils.py_docs.md)

### `fp_quant_version`

Occurrences: 2

Context: ...he def is_fp_quant_available():     is_available, fp_quant_version = _is_package_available("fp_quant", return_versio...

[View in documentation](import_utils.py_docs.md)

### `from_string`

Occurrences: 2

Context: ...OR_EQUAL = operator.le      @staticmethod     def from_string(version_string: str) -> "VersionComparison":     ...

[View in documentation](import_utils.py_docs.md)

### `frozenset_first_import_structure`

Occurrences: 19

Context: ...te_frozenset(unordered_import_structure):         frozenset_first_import_structure = {}         for _key, _value in unordered_import...

[View in documentation](import_utils.py_docs.md)

### `full_version`

Occurrences: 3

Context: ...-> bool:     def get_major_and_minor_from_version(full_version):         return str(version.parse(full_version)....

[View in documentation](import_utils.py_docs.md)

### `functools`

Occurrences: 1

Context: ...ns.abc import Callable from enum import Enum from functools import lru_cache from itertools import chain from...

[View in documentation](import_utils.py_docs.md)

### `galore_torch`

Occurrences: 1

Context: ...able() -> bool:     return _is_package_available("galore_torch")   @lru_cache def is_apollo_torch_available() ->...

[View in documentation](import_utils.py_docs.md)

### `get_deterministic_debug_mode`

Occurrences: 1

Context: ...ailable():         import torch          if torch.get_deterministic_debug_mode() == 0:             return False         else:   ...

[View in documentation](import_utils.py_docs.md)

### `get_device_properties`

Occurrences: 2

Context: ...usa_available():         device_info = torch.musa.get_device_properties(torch.musa.current_device())         if f"{device...

[View in documentation](import_utils.py_docs.md)

### `get_installed_version`

Occurrences: 2

Context: ...kend: {self.package_name}"             )      def get_installed_version(self) -> str:         """Return the currently ins...

[View in documentation](import_utils.py_docs.md)

### `get_ipython`

Occurrences: 3

Context: ...qdm/tqdm/blob/master/tqdm/autonotebook.py         get_ipython = sys.modules["IPython"].get_ipython         if "...

[View in documentation](import_utils.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...version  from . import logging   logger = logging.get_logger(__name__)  # pylint: disable=invalid-name   PACKA...

[View in documentation](import_utils.py_docs.md)

### `get_major_and_minor_from_version`

Occurrences: 3

Context: ...available(min_version: str = "") -> bool:     def get_major_and_minor_from_version(full_version):         return str(version.parse(f...

[View in documentation](import_utils.py_docs.md)

### `get_torch_major_and_minor_version`

Occurrences: 1

Context: ...   return True      return False   @lru_cache def get_torch_major_and_minor_version() -> str:     torch_version = get_torch_version()...

[View in documentation](import_utils.py_docs.md)

### `get_torch_version`

Occurrences: 12

Context: ...rsion) >= version.parse("2.2.0")   @lru_cache def get_torch_version() -> str:     _, torch_version = _is_package_avai...

[View in documentation](import_utils.py_docs.md)

### `getting_started`

Occurrences: 1

Context: ...ere: https://pandas.pydata.org/pandas-docs/stable/getting_started/install.html. Please note that you may need to re...

[View in documentation](import_utils.py_docs.md)

### `gguf_version`

Occurrences: 2

Context: ...tr = GGUF_MIN_VERSION) -> bool:     is_available, gguf_version = _is_package_available("gguf", return_version=Tr...

[View in documentation](import_utils.py_docs.md)

### `habana_frameworks`

Occurrences: 5

Context: ...hpu_available():         return False      import habana_frameworks.torch.utils.experimental as htexp      # Check if...

[View in documentation](import_utils.py_docs.md)

### `habana_frameworks.torch`

Occurrences: 4

Context: ...hpu_available():         return False      import habana_frameworks.torch.utils.experimental as htexp      # Check if the d...

[View in documentation](import_utils.py_docs.md)

### `habana_frameworks.torch.utils.experimental`

Occurrences: 1

Context: ...hpu_available():         return False      import habana_frameworks.torch.utils.experimental as htexp      # Check if the device is Gaudi1 (vs...

[View in documentation](import_utils.py_docs.md)

### `hpu_backend`

Occurrences: 3

Context: ...wargs):         if kwargs.get("backend") not in ["hpu_backend", "eager"]:             logger.warning(          ...

[View in documentation](import_utils.py_docs.md)

### `hpu_backend_compile`

Occurrences: 2

Context: ...204     original_compile = torch.compile      def hpu_backend_compile(*args, **kwargs):         if kwargs.get("backend"...

[View in documentation](import_utils.py_docs.md)

### `hqq_version`

Occurrences: 2

Context: ...str = HQQ_MIN_VERSION) -> bool:     is_available, hqq_version = _is_package_available("hqq", return_version=Tru...

[View in documentation](import_utils.py_docs.md)

### `hub_version`

Occurrences: 3

Context: ...ept_dev: bool = False) -> bool:     is_available, hub_version = _is_package_available("huggingface_hub", return...

[View in documentation](import_utils.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...s_available, hub_version = _is_package_available("huggingface_hub", return_version=True)     if not is_available:  ...

[View in documentation](import_utils.py_docs.md)

### `image_processing`

Occurrences: 1

Context: ...nizers` backend        - If a file is named like `image_processing*_fast.py`, it will have a `torchvision` + `torch`...

[View in documentation](import_utils.py_docs.md)

### `image_processing_`

Occurrences: 2

Context: ...t"): ("tokenizers",),     lambda e: e.startswith("image_processing_") and e.endswith("_fast"): ("vision", "torch", "t...

[View in documentation](import_utils.py_docs.md)

### `import_module`

Occurrences: 2

Context: ... for nothing here             package = importlib.import_module(pkg_name)             package_version = getattr(p...

[View in documentation](import_utils.py_docs.md)

### `import_structure`

Occurrences: 15

Context: ...     name: str,         module_file: str,         import_structure: IMPORT_STRUCTURE_T,         module_spec: importl...

[View in documentation](import_utils.py_docs.md)

### `importlib.machinery`

Occurrences: 2

Context: ...elated to imports and our lazy inits. """  import importlib.machinery import importlib.metadata import importlib.util i...

[View in documentation](import_utils.py_docs.md)

### `importlib.metadata`

Occurrences: 6

Context: ...azy inits. """  import importlib.machinery import importlib.metadata import importlib.util import json import operator...

[View in documentation](import_utils.py_docs.md)

### `importlib.util`

Occurrences: 5

Context: ...ortlib.machinery import importlib.metadata import importlib.util import json import operator import os import re i...

[View in documentation](import_utils.py_docs.md)

### `inheriting`

Occurrences: 1

Context: ...""     Metaclass for the dummy objects. Any class inheriting from it will return the ImportError generated by ...

[View in documentation](import_utils.py_docs.md)

### `inner_fn`

Occurrences: 2

Context: ..._MAPPING. Offending backend: {backend}")      def inner_fn(fun):         fun.__backends = applied_backends  ...

[View in documentation](import_utils.py_docs.md)

### `intel_extension_for_pytorch`

Occurrences: 3

Context: ...available either via native PyTorch (>=2.6),     `intel_extension_for_pytorch` or via stock PyTorch (>=2.4) and potentially    ...

[View in documentation](import_utils.py_docs.md)

### `ipex_available`

Occurrences: 2

Context: ..."." + str(version.parse(full_version).minor)      ipex_available, ipex_version = _is_package_available("intel_exte...

[View in documentation](import_utils.py_docs.md)

### `ipex_major_and_minor`

Occurrences: 4

Context: ...r_and_minor_from_version(get_torch_version())     ipex_major_and_minor = get_major_and_minor_from_version(ipex_version) ...

[View in documentation](import_utils.py_docs.md)

### `ipex_version`

Occurrences: 3

Context: ...n.parse(full_version).minor)      ipex_available, ipex_version = _is_package_available("intel_extension_for_pyto...

[View in documentation](import_utils.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ... _is_package_available("libcst")   @lru_cache def is_accelerate_available(min_version: str = ACCELERATE_MIN_VERSION) -> boo...

[View in documentation](import_utils.py_docs.md)

### `is_apex_available`

Occurrences: 1

Context: ..._package_available("sacremoses")   @lru_cache def is_apex_available() -> bool:     return _is_package_available("apex...

[View in documentation](import_utils.py_docs.md)

### `is_apollo_torch_available`

Occurrences: 1

Context: ...ackage_available("galore_torch")   @lru_cache def is_apollo_torch_available() -> bool:     return _is_package_available("apol...

[View in documentation](import_utils.py_docs.md)

### `is_aqlm_available`

Occurrences: 1

Context: ...rn _is_package_available("apex")   @lru_cache def is_aqlm_available() -> bool:     return _is_package_available("aqlm...

[View in documentation](import_utils.py_docs.md)

### `is_auto_awq_available`

Occurrences: 1

Context: ..._is_package_available("optimum")   @lru_cache def is_auto_awq_available() -> bool:     return _is_package_available("awq"...

[View in documentation](import_utils.py_docs.md)

### `is_auto_gptq_available`

Occurrences: 1

Context: ..._available("compressed_tensors")   @lru_cache def is_auto_gptq_available() -> bool:     return _is_package_available("auto...

[View in documentation](import_utils.py_docs.md)

### `is_auto_round_available`

Occurrences: 1

Context: ...urn _is_package_available("awq")   @lru_cache def is_auto_round_available(min_version: str = AUTOROUND_MIN_VERSION) -> bool...

[View in documentation](import_utils.py_docs.md)

### `is_av_available`

Occurrences: 2

Context: ...n) >= version.parse(min_version)   @lru_cache def is_av_available() -> bool:     return _is_package_available("av")...

[View in documentation](import_utils.py_docs.md)

### `is_available`

Occurrences: 57

Context: ... @lru_cache def is_torch_available() -> bool:     is_available, torch_version = _is_package_available("torch", r...

[View in documentation](import_utils.py_docs.md)

### `is_bitsandbytes_available`

Occurrences: 1

Context: ...rse(min_version)     return True   @lru_cache def is_bitsandbytes_available(min_version: str = BITSANDBYTES_MIN_VERSION) -> b...

[View in documentation](import_utils.py_docs.md)

### `is_bs4_available`

Occurrences: 2

Context: ...rn _is_package_available("peft")   @lru_cache def is_bs4_available() -> bool:     return _is_package_available("bs4"...

[View in documentation](import_utils.py_docs.md)

### `is_built`

Occurrences: 1

Context: ...ackends.mps.is_available() and torch.backends.mps.is_built()             if min_version is not None:        ...

[View in documentation](import_utils.py_docs.md)

### `is_causal_conv1d_available`

Occurrences: 1

Context: ...rsion) >= version.parse("0.2.2")   @lru_cache def is_causal_conv1d_available() -> bool:     return is_torch_cuda_available() a...

[View in documentation](import_utils.py_docs.md)

### `is_ccl_available`

Occurrences: 2

Context: ... _is_package_available("uroman")   @lru_cache def is_ccl_available() -> bool:     return _is_package_available("torc...

[View in documentation](import_utils.py_docs.md)

### `is_coloredlogs_available`

Occurrences: 1

Context: ...urn _is_package_available("bs4")   @lru_cache def is_coloredlogs_available() -> bool:     return _is_package_available("colo...

[View in documentation](import_utils.py_docs.md)

### `is_compiling`

Occurrences: 3

Context: ...22)     # hence rather relying on `torch.compiler.is_compiling()` when possible (torch>=2.3)     try:         im...

[View in documentation](import_utils.py_docs.md)

### `is_compressed_tensors_available`

Occurrences: 1

Context: ...rsion) >= version.parse("0.2.0")   @lru_cache def is_compressed_tensors_available() -> bool:     return _is_package_available("comp...

[View in documentation](import_utils.py_docs.md)

### `is_cuda_platform`

Occurrences: 1

Context: ....is_available()     return False   @lru_cache def is_cuda_platform() -> bool:     if is_torch_available():         i...

[View in documentation](import_utils.py_docs.md)

### `is_cv2_available`

Occurrences: 2

Context: ...n) >= version.parse(MIN_VERSION)   @lru_cache def is_cv2_available() -> bool:     return _is_package_available("cv2"...

[View in documentation](import_utils.py_docs.md)

### `is_cython_available`

Occurrences: 2

Context: ...til.which("jumanpp") is not None   @lru_cache def is_cython_available() -> bool:     return _is_package_available("pyxi...

[View in documentation](import_utils.py_docs.md)

### `is_datasets_available`

Occurrences: 2

Context: ...e_available("torch_tensorrt.fx")   @lru_cache def is_datasets_available() -> bool:     return _is_package_available("data...

[View in documentation](import_utils.py_docs.md)

### `is_decord_available`

Occurrences: 2

Context: ...turn _is_package_available("av")   @lru_cache def is_decord_available() -> bool:     return _is_package_available("deco...

[View in documentation](import_utils.py_docs.md)

### `is_detectron2_available`

Occurrences: 2

Context: ...is_package_available("datasets")   @lru_cache def is_detectron2_available() -> bool:     # We need this try/except block be...

[View in documentation](import_utils.py_docs.md)

### `is_dummy`

Occurrences: 2

Context: ... to access any method of that class.     """      is_dummy = True      def __getattribute__(cls, key):      ...

[View in documentation](import_utils.py_docs.md)

### `is_eetq_available`

Occurrences: 1

Context: ...s_package_available("gptqmodel")   @lru_cache def is_eetq_available() -> bool:     return _is_package_available("eetq...

[View in documentation](import_utils.py_docs.md)

### `is_essentia_available`

Occurrences: 2

Context: ..._is_package_available("librosa")   @lru_cache def is_essentia_available() -> bool:     return _is_package_available("esse...

[View in documentation](import_utils.py_docs.md)

### `is_exporting`

Occurrences: 2

Context: ...      import torch          return torch.compiler.is_exporting()     except Exception:         try:             ...

[View in documentation](import_utils.py_docs.md)

### `is_faiss_available`

Occurrences: 2

Context: ..._package_available("torchdistx")   @lru_cache def is_faiss_available() -> bool:     return _is_package_available("fais...

[View in documentation](import_utils.py_docs.md)

### `is_fastapi_available`

Occurrences: 2

Context: ...is_package_available("pydantic")   @lru_cache def is_fastapi_available() -> bool:     return _is_package_available("fast...

[View in documentation](import_utils.py_docs.md)

### `is_fbgemm_gpu_available`

Occurrences: 1

Context: ...rn _is_package_available("eetq")   @lru_cache def is_fbgemm_gpu_available() -> bool:     return _is_package_available("fbge...

[View in documentation](import_utils.py_docs.md)

### `is_flash_attn_2_available`

Occurrences: 2

Context: ...n) >= version.parse(min_version)   @lru_cache def is_flash_attn_2_available() -> bool:     is_available, flash_attn_version =...

[View in documentation](import_utils.py_docs.md)

### `is_flash_attn_3_available`

Occurrences: 1

Context: ...)     else:         return False   @lru_cache def is_flash_attn_3_available() -> bool:     return is_torch_cuda_available() a...

[View in documentation](import_utils.py_docs.md)

### `is_flash_attn_greater_or_equal`

Occurrences: 1

Context: ...rsion) >= version.parse("2.1.0")   @lru_cache def is_flash_attn_greater_or_equal(library_version: str) -> bool:     is_available, ...

[View in documentation](import_utils.py_docs.md)

### `is_flash_attn_greater_or_equal_2_10`

Occurrences: 1

Context: ...ackage_available("flash_attn_3")   @lru_cache def is_flash_attn_greater_or_equal_2_10() -> bool:     _, flash_attn_version = _is_packag...

[View in documentation](import_utils.py_docs.md)

### `is_flash_linear_attention_available`

Occurrences: 1

Context: ...rsion) >= version.parse("2.0.4")   @lru_cache def is_flash_linear_attention_available():     is_available, fla_version = _is_package_av...

[View in documentation](import_utils.py_docs.md)

### `is_flute_available`

Occurrences: 1

Context: ...rn _is_package_available("onnx")   @lru_cache def is_flute_available() -> bool:     is_available, flute_version = _is_...

[View in documentation](import_utils.py_docs.md)

### `is_fp_quant_available`

Occurrences: 1

Context: ...n _is_package_available("quark")   @lru_cache def is_fp_quant_available():     is_available, fp_quant_version = _is_packa...

[View in documentation](import_utils.py_docs.md)

### `is_fsdp_available`

Occurrences: 1

Context: ...age_available("google.protobuf")   @lru_cache def is_fsdp_available(min_version: str = FSDP_MIN_VERSION) -> bool:    ...

[View in documentation](import_utils.py_docs.md)

### `is_ftfy_available`

Occurrences: 2

Context: ...rsion) >= version.parse("0.4.1")   @lru_cache def is_ftfy_available() -> bool:     return _is_package_available("ftfy...

[View in documentation](import_utils.py_docs.md)

### `is_g2p_en_available`

Occurrences: 2

Context: ...rn _is_package_available("ftfy")   @lru_cache def is_g2p_en_available() -> bool:     return _is_package_available("g2p_...

[View in documentation](import_utils.py_docs.md)

### `is_galore_torch_available`

Occurrences: 1

Context: ...eturn is_torchvision_available()   @lru_cache def is_galore_torch_available() -> bool:     return _is_package_available("galo...

[View in documentation](import_utils.py_docs.md)

### `is_gguf_available`

Occurrences: 1

Context: ...n _is_package_available("seqio")   @lru_cache def is_gguf_available(min_version: str = GGUF_MIN_VERSION) -> bool:    ...

[View in documentation](import_utils.py_docs.md)

### `is_gptqmodel_available`

Occurrences: 1

Context: ...s_package_available("auto_gptq")   @lru_cache def is_gptqmodel_available() -> bool:     return _is_package_available("gptq...

[View in documentation](import_utils.py_docs.md)

### `is_grokadamw_available`

Occurrences: 1

Context: ..._package_available("lomo_optim")   @lru_cache def is_grokadamw_available() -> bool:     return _is_package_available("grok...

[View in documentation](import_utils.py_docs.md)

### `is_habana_gaudi1`

Occurrences: 2

Context: ...hip is not None     return False   @lru_cache def is_habana_gaudi1() -> bool:     if not is_torch_hpu_available():  ...

[View in documentation](import_utils.py_docs.md)

### `is_hadamard_available`

Occurrences: 1

Context: ...n) >= version.parse(min_version)   @lru_cache def is_hadamard_available() -> bool:     return _is_package_available("fast...

[View in documentation](import_utils.py_docs.md)

### `is_hqq_available`

Occurrences: 1

Context: ...lable("fast_hadamard_transform")   @lru_cache def is_hqq_available(min_version: str = HQQ_MIN_VERSION) -> bool:     ...

[View in documentation](import_utils.py_docs.md)

### `is_huggingface_hub_greater_or_equal`

Occurrences: 1

Context: ...= version.parse(library_version)   @lru_cache def is_huggingface_hub_greater_or_equal(library_version: str, accept_dev: bool = False) -...

[View in documentation](import_utils.py_docs.md)

### `is_in_notebook`

Occurrences: 1

Context: ...y(tensor)     return _is_tracing   @lru_cache def is_in_notebook() -> bool:     try:         # Check if we are run...

[View in documentation](import_utils.py_docs.md)

### `is_ipex_available`

Occurrences: 2

Context: ...ajor == 2 and torch_version.minor < 6:         if is_ipex_available():             import intel_extension_for_pytorch...

[View in documentation](import_utils.py_docs.md)

### `is_jinja_available`

Occurrences: 2

Context: ...s_package_available("pyximport")   @lru_cache def is_jinja_available() -> bool:     return _is_package_available("jinj...

[View in documentation](import_utils.py_docs.md)

### `is_jit_tracing`

Occurrences: 2

Context: ...     except Exception:         return False   def is_jit_tracing() -> bool:     try:         import torch         ...

[View in documentation](import_utils.py_docs.md)

### `is_jmespath_available`

Occurrences: 1

Context: ... _is_package_available("jinja2")   @lru_cache def is_jmespath_available() -> bool:     return _is_package_available("jmes...

[View in documentation](import_utils.py_docs.md)

### `is_jumanpp_available`

Occurrences: 1

Context: ...rsion) >= version.parse("0.6.8")   @lru_cache def is_jumanpp_available() -> bool:     return _is_package_available("rhok...

[View in documentation](import_utils.py_docs.md)

### `is_kenlm_available`

Occurrences: 1

Context: ...ion()) >= version.parse("2.5.0")   @lru_cache def is_kenlm_available() -> bool:     return _is_package_available("kenl...

[View in documentation](import_utils.py_docs.md)

### `is_kernels_available`

Occurrences: 1

Context: ...n _is_package_available("kenlm")   @lru_cache def is_kernels_available(MIN_VERSION: str = KERNELS_MIN_VERSION) -> bool: ...

[View in documentation](import_utils.py_docs.md)

### `is_levenshtein_available`

Occurrences: 2

Context: ..._package_available("fbgemm_gpu")   @lru_cache def is_levenshtein_available() -> bool:     return _is_package_available("Leve...

[View in documentation](import_utils.py_docs.md)

### `is_libcst_available`

Occurrences: 1

Context: ... _is_package_available("yt_dlp")   @lru_cache def is_libcst_available() -> bool:     return _is_package_available("libc...

[View in documentation](import_utils.py_docs.md)

### `is_librosa_available`

Occurrences: 2

Context: ...package_available("pyctcdecode")   @lru_cache def is_librosa_available() -> bool:     return _is_package_available("libr...

[View in documentation](import_utils.py_docs.md)

### `is_liger_kernel_available`

Occurrences: 1

Context: ...is_package_available("blobfile")   @lru_cache def is_liger_kernel_available() -> bool:     is_available, liger_kernel_version...

[View in documentation](import_utils.py_docs.md)

### `is_lomo_available`

Occurrences: 1

Context: ... _is_package_available("optimi")   @lru_cache def is_lomo_available() -> bool:     return _is_package_available("lomo...

[View in documentation](import_utils.py_docs.md)

### `is_macos_or_newer`

Occurrences: 1

Context: ...rt (like M1/M2)         return torch.backends.mps.is_macos_or_newer(14, 0)     if is_torch_musa_available():         ...

[View in documentation](import_utils.py_docs.md)

### `is_mamba_2_ssm_available`

Occurrences: 1

Context: ...s_package_available("mamba_ssm")   @lru_cache def is_mamba_2_ssm_available() -> bool:     is_available, mamba_ssm_version = ...

[View in documentation](import_utils.py_docs.md)

### `is_mamba_ssm_available`

Occurrences: 1

Context: ...package_available("pretty_midi")   @lru_cache def is_mamba_ssm_available() -> bool:     return is_torch_cuda_available() a...

[View in documentation](import_utils.py_docs.md)

### `is_mambapy_available`

Occurrences: 1

Context: ...d _is_package_available("xlstm")   @lru_cache def is_mambapy_available() -> bool:     return is_torch_available() and _i...

[View in documentation](import_utils.py_docs.md)

### `is_matplotlib_available`

Occurrences: 1

Context: ...rn _is_package_available("rich")   @lru_cache def is_matplotlib_available() -> bool:     return _is_package_available("matp...

[View in documentation](import_utils.py_docs.md)

### `is_mistral_common_available`

Occurrences: 2

Context: ..._package_available("matplotlib")   @lru_cache def is_mistral_common_available() -> bool:     return _is_package_available("mist...

[View in documentation](import_utils.py_docs.md)

### `is_mlx_available`

Occurrences: 1

Context: ...is_package_available("jmespath")   @lru_cache def is_mlx_available() -> bool:     return _is_package_available("mlx"...

[View in documentation](import_utils.py_docs.md)

### `is_natten_available`

Occurrences: 2

Context: ...rn _is_package_available("timm")   @lru_cache def is_natten_available() -> bool:     return _is_package_available("natt...

[View in documentation](import_utils.py_docs.md)

### `is_ninja_available`

Occurrences: 2

Context: ..._package_available("torchcodec")   @lru_cache def is_ninja_available() -> bool:     r"""     Code comes from *torch.ut...

[View in documentation](import_utils.py_docs.md)

### `is_nltk_available`

Occurrences: 2

Context: ... _is_package_available("natten")   @lru_cache def is_nltk_available() -> bool:     return _is_package_available("nltk...

[View in documentation](import_utils.py_docs.md)

### `is_num2words_available`

Occurrences: 1

Context: ...urn _is_package_available("mlx")   @lru_cache def is_num2words_available() -> bool:     return _is_package_available("num2...

[View in documentation](import_utils.py_docs.md)

### `is_onnx_available`

Occurrences: 1

Context: ...package_available("coloredlogs")   @lru_cache def is_onnx_available() -> bool:     return _is_package_available("onnx...

[View in documentation](import_utils.py_docs.md)

### `is_openai_available`

Occurrences: 2

Context: ..._is_package_available("uvicorn")   @lru_cache def is_openai_available() -> bool:     return _is_package_available("open...

[View in documentation](import_utils.py_docs.md)

### `is_opentelemetry_available`

Occurrences: 1

Context: ...kage_available("mistral_common")   @lru_cache def is_opentelemetry_available() -> bool:     try:         return _is_package_av...

[View in documentation](import_utils.py_docs.md)

### `is_optimum_available`

Occurrences: 3

Context: ...)) >= version.parse(min_version)   @lru_cache def is_optimum_available() -> bool:     return _is_package_available("opti...

[View in documentation](import_utils.py_docs.md)

### `is_optimum_neuron_available`

Occurrences: 1

Context: ...package_available("Levenshtein")   @lru_cache def is_optimum_neuron_available() -> bool:     return is_optimum_available() and ...

[View in documentation](import_utils.py_docs.md)

### `is_optimum_quanto_available`

Occurrences: 2

Context: ...ev20250320 matches     2.7.0).     """     if not is_optimum_quanto_available():         return False      _, quanto_version = ...

[View in documentation](import_utils.py_docs.md)

### `is_pandas_available`

Occurrences: 2

Context: ...vailable("pytorch_quantization")   @lru_cache def is_pandas_available() -> bool:     return _is_package_available("pand...

[View in documentation](import_utils.py_docs.md)

### `is_peft_available`

Occurrences: 2

Context: ..._is_package_available("mambapy")   @lru_cache def is_peft_available() -> bool:     return _is_package_available("peft...

[View in documentation](import_utils.py_docs.md)

### `is_phonemizer_available`

Occurrences: 2

Context: ..._package_available("spqr_quant")   @lru_cache def is_phonemizer_available() -> bool:     return _is_package_available("phon...

[View in documentation](import_utils.py_docs.md)

### `is_pretty_midi_available`

Occurrences: 2

Context: ... _is_package_available("openai")   @lru_cache def is_pretty_midi_available() -> bool:     return _is_package_available("pret...

[View in documentation](import_utils.py_docs.md)

### `is_protobuf_available`

Occurrences: 2

Context: ...n) >= version.parse(min_version)   @lru_cache def is_protobuf_available() -> bool:     return _is_package_available("goog...

[View in documentation](import_utils.py_docs.md)

### `is_psutil_available`

Occurrences: 1

Context: ... _is_package_available("rjieba")   @lru_cache def is_psutil_available() -> bool:     return _is_package_available("psut...

[View in documentation](import_utils.py_docs.md)

### `is_py3nvml_available`

Occurrences: 1

Context: ... _is_package_available("psutil")   @lru_cache def is_py3nvml_available() -> bool:     return _is_package_available("py3n...

[View in documentation](import_utils.py_docs.md)

### `is_pyctcdecode_available`

Occurrences: 2

Context: ...n) >= version.parse(min_version)   @lru_cache def is_pyctcdecode_available() -> bool:     return _is_package_available("pyct...

[View in documentation](import_utils.py_docs.md)

### `is_pydantic_available`

Occurrences: 2

Context: ...is_package_available("essentia")   @lru_cache def is_pydantic_available() -> bool:     return _is_package_available("pyda...

[View in documentation](import_utils.py_docs.md)

### `is_pygments_available`

Occurrences: 1

Context: ...n) >= version.parse(min_version)   @lru_cache def is_pygments_available() -> bool:     return _is_package_available("pygm...

[View in documentation](import_utils.py_docs.md)

### `is_pytesseract_available`

Occurrences: 2

Context: ...urn _is_package_available("PIL")   @lru_cache def is_pytesseract_available() -> bool:     return _is_package_available("pyte...

[View in documentation](import_utils.py_docs.md)

### `is_pytest_available`

Occurrences: 1

Context: ...package_available("pytesseract")   @lru_cache def is_pytest_available() -> bool:     return _is_package_available("pyte...

[View in documentation](import_utils.py_docs.md)

### `is_pytorch_quantization_available`

Occurrences: 2

Context: ...n _is_package_available("spacy")   @lru_cache def is_pytorch_quantization_available() -> bool:     return _is_package_available("pyto...

[View in documentation](import_utils.py_docs.md)

### `is_quanto_greater`

Occurrences: 1

Context: ...= version.parse(library_version)   @lru_cache def is_quanto_greater(library_version: str, accept_dev: bool = False) -...

[View in documentation](import_utils.py_docs.md)

### `is_quark_available`

Occurrences: 1

Context: ...kage_available("optimum.quanto")   @lru_cache def is_quark_available() -> bool:     return _is_package_available("quar...

[View in documentation](import_utils.py_docs.md)

### `is_qutlass_available`

Occurrences: 1

Context: ...rsion) >= version.parse("0.3.2")   @lru_cache def is_qutlass_available():     is_available, qutlass_version = _is_packag...

[View in documentation](import_utils.py_docs.md)

### `is_rich_available`

Occurrences: 2

Context: ...rsion) >= version.parse("0.3.0")   @lru_cache def is_rich_available() -> bool:     return _is_package_available("rich...

[View in documentation](import_utils.py_docs.md)

### `is_rjieba_available`

Occurrences: 2

Context: ... Exception:         return False   @lru_cache def is_rjieba_available() -> bool:     return _is_package_available("rjie...

[View in documentation](import_utils.py_docs.md)

### `is_rocm_platform`

Occurrences: 1

Context: ...uda is not None     return False   @lru_cache def is_rocm_platform() -> bool:     if is_torch_available():         i...

[View in documentation](import_utils.py_docs.md)

### `is_sacremoses_available`

Occurrences: 2

Context: ..._is_package_available("py3nvml")   @lru_cache def is_sacremoses_available() -> bool:     return _is_package_available("sacr...

[View in documentation](import_utils.py_docs.md)

### `is_sagemaker_dp_enabled`

Occurrences: 1

Context: ...mportError, KeyError):         return False   def is_sagemaker_dp_enabled() -> bool:     # Get the sagemaker specific env v...

[View in documentation](import_utils.py_docs.md)

### `is_sagemaker_mp_enabled`

Occurrences: 1

Context: ...turn _is_package_available("smdistributed")   def is_sagemaker_mp_enabled() -> bool:     # Get the sagemaker specific mp pa...

[View in documentation](import_utils.py_docs.md)

### `is_satisfied`

Occurrences: 3

Context: ...d, Backend):             available, msg = backend.is_satisfied, backend.error_message         else:             ...

[View in documentation](import_utils.py_docs.md)

### `is_schedulefree_available`

Occurrences: 1

Context: ...s_package_available("grokadamw")   @lru_cache def is_schedulefree_available(min_version: str = SCHEDULEFREE_MIN_VERSION) -> b...

[View in documentation](import_utils.py_docs.md)

### `is_scipy_available`

Occurrences: 2

Context: ...n _is_package_available("faiss")   @lru_cache def is_scipy_available() -> bool:     return _is_package_available("scip...

[View in documentation](import_utils.py_docs.md)

### `is_sentencepiece_available`

Occurrences: 2

Context: ..._is_package_available("sklearn")   @lru_cache def is_sentencepiece_available() -> bool:     return _is_package_available("sent...

[View in documentation](import_utils.py_docs.md)

### `is_seqio_available`

Occurrences: 1

Context: ...ckage_available("sentencepiece")   @lru_cache def is_seqio_available() -> bool:     return _is_package_available("seqi...

[View in documentation](import_utils.py_docs.md)

### `is_sklearn_available`

Occurrences: 2

Context: ...n _is_package_available("scipy")   @lru_cache def is_sklearn_available() -> bool:     return _is_package_available("skle...

[View in documentation](import_utils.py_docs.md)

### `is_soundfile_available`

Occurrences: 1

Context: ... _is_package_available("pandas")   @lru_cache def is_soundfile_available() -> bool:     return _is_package_available("soun...

[View in documentation](import_utils.py_docs.md)

### `is_spacy_available`

Occurrences: 1

Context: ... _is_package_available("pytest")   @lru_cache def is_spacy_available() -> bool:     return _is_package_available("spac...

[View in documentation](import_utils.py_docs.md)

### `is_speech_available`

Occurrences: 2

Context: ...n) >= version.parse(min_version)   @lru_cache def is_speech_available() -> bool:     # For now this depends on torchaud...

[View in documentation](import_utils.py_docs.md)

### `is_spqr_available`

Occurrences: 1

Context: ...return is_torchaudio_available()   @lru_cache def is_spqr_available() -> bool:     return _is_package_available("spqr...

[View in documentation](import_utils.py_docs.md)

### `is_sudachi_available`

Occurrences: 1

Context: ...e("oneccl_bindings_for_pytorch")   @lru_cache def is_sudachi_available() -> bool:     return _is_package_available("suda...

[View in documentation](import_utils.py_docs.md)

### `is_sudachi_projection_available`

Occurrences: 1

Context: ...s_package_available("sudachipy")   @lru_cache def is_sudachi_projection_available() -> bool:     is_available, sudachipy_version = ...

[View in documentation](import_utils.py_docs.md)

### `is_tiktoken_available`

Occurrences: 1

Context: ...s_package_available("num2words")   @lru_cache def is_tiktoken_available() -> bool:     return _is_package_available("tikt...

[View in documentation](import_utils.py_docs.md)

### `is_timm_available`

Occurrences: 2

Context: ...s_package_available("soundfile")   @lru_cache def is_timm_available() -> bool:     return _is_package_available("timm...

[View in documentation](import_utils.py_docs.md)

### `is_tokenizers_available`

Occurrences: 2

Context: ...kage_available("optimum.neuron")   @lru_cache def is_tokenizers_available() -> bool:     return _is_package_available("toke...

[View in documentation](import_utils.py_docs.md)

### `is_torch_accelerator_available`

Occurrences: 1

Context: ...= version.parse(library_version)   @lru_cache def is_torch_accelerator_available() -> bool:     if is_torch_available():         i...

[View in documentation](import_utils.py_docs.md)

### `is_torch_available`

Occurrences: 25

Context: ...0" KERNELS_MIN_VERSION = "0.9.0"   @lru_cache def is_torch_available() -> bool:     is_available, torch_version = _is_...

[View in documentation](import_utils.py_docs.md)

### `is_torch_bf16_available_on_device`

Occurrences: 1

Context: ... Exception:         return False   @lru_cache def is_torch_bf16_available_on_device(device: str) -> bool:     if not is_torch_availab...

[View in documentation](import_utils.py_docs.md)

### `is_torch_bf16_gpu_available`

Occurrences: 2

Context: ...backend_compile      return True   @lru_cache def is_torch_bf16_gpu_available() -> bool:     if not is_torch_available():      ...

[View in documentation](import_utils.py_docs.md)

### `is_torch_cuda_available`

Occurrences: 7

Context: ..."accelerator")      return False   @lru_cache def is_torch_cuda_available() -> bool:     if is_torch_available():         i...

[View in documentation](import_utils.py_docs.md)

### `is_torch_deterministic`

Occurrences: 1

Context: ...urn fn(*args, **kwargs)      return wrapper   def is_torch_deterministic() -> bool:     """     Check whether pytorch uses...

[View in documentation](import_utils.py_docs.md)

### `is_torch_flex_attn_available`

Occurrences: 1

Context: ...    return False     return True   @lru_cache def is_torch_flex_attn_available() -> bool:     return is_torch_available() and ve...

[View in documentation](import_utils.py_docs.md)

### `is_torch_fp16_available_on_device`

Occurrences: 1

Context: ...f16_supported()     return False   @lru_cache def is_torch_fp16_available_on_device(device: str) -> bool:     if not is_torch_availab...

[View in documentation](import_utils.py_docs.md)

### `is_torch_fx_proxy`

Occurrences: 2

Context: ... except Exception:             return False   def is_torch_fx_proxy(x):     try:         import torch.fx          ret...

[View in documentation](import_utils.py_docs.md)

### `is_torch_greater_or_equal`

Occurrences: 2

Context: ...n=True)     return torch_version   @lru_cache def is_torch_greater_or_equal(library_version: str, accept_dev: bool = False) -...

[View in documentation](import_utils.py_docs.md)

### `is_torch_hpu_available`

Occurrences: 4

Context: ..._cache def is_habana_gaudi1() -> bool:     if not is_torch_hpu_available():         return False      import habana_framew...

[View in documentation](import_utils.py_docs.md)

### `is_torch_less_or_equal`

Occurrences: 1

Context: ...= version.parse(library_version)   @lru_cache def is_torch_less_or_equal(library_version: str, accept_dev: bool = False) -...

[View in documentation](import_utils.py_docs.md)

### `is_torch_mlu_available`

Occurrences: 3

Context: ...u") and torch.xpu.is_available()   @lru_cache def is_torch_mlu_available() -> bool:     """     Checks if `mlu` is availab...

[View in documentation](import_utils.py_docs.md)

### `is_torch_mps_available`

Occurrences: 2

Context: ...exp.synDeviceType.synDeviceGaudi   @lru_cache def is_torch_mps_available(min_version: str | None = None) -> bool:     if i...

[View in documentation](import_utils.py_docs.md)

### `is_torch_musa_available`

Occurrences: 3

Context: ...CK", None)      return available   @lru_cache def is_torch_musa_available(check_device=False) -> bool:     "Checks if `torc...

[View in documentation](import_utils.py_docs.md)

### `is_torch_neuroncore_available`

Occurrences: 1

Context: ... _is_package_available("g2p_en")   @lru_cache def is_torch_neuroncore_available(check_device=True) -> bool:     return is_torch_x...

[View in documentation](import_utils.py_docs.md)

### `is_torch_npu_available`

Occurrences: 2

Context: ...ckend_available     return False   @lru_cache def is_torch_npu_available(check_device=False) -> bool:     "Checks if `torc...

[View in documentation](import_utils.py_docs.md)

### `is_torch_optimi_available`

Occurrences: 1

Context: ...ackage_available("apollo_torch")   @lru_cache def is_torch_optimi_available() -> bool:     return _is_package_available("opti...

[View in documentation](import_utils.py_docs.md)

### `is_torch_tensorrt_fx_available`

Occurrences: 1

Context: ...ckage_available("torch_neuronx")   @lru_cache def is_torch_tensorrt_fx_available() -> bool:     return _is_package_available("torc...

[View in documentation](import_utils.py_docs.md)

### `is_torch_tf32_available`

Occurrences: 1

Context: ... Exception:         return False   @lru_cache def is_torch_tf32_available() -> bool:     if not is_torch_available():      ...

[View in documentation](import_utils.py_docs.md)

### `is_torch_xla_available`

Occurrences: 2

Context: ...") and torch.musa.is_available()   @lru_cache def is_torch_xla_available(check_is_tpu=False, check_is_gpu=False) -> bool: ...

[View in documentation](import_utils.py_docs.md)

### `is_torch_xpu_available`

Occurrences: 2

Context: ...u") and torch.npu.is_available()   @lru_cache def is_torch_xpu_available(check_device: bool = False) -> bool:     """     ...

[View in documentation](import_utils.py_docs.md)

### `is_torchao_available`

Occurrences: 1

Context: ..._package_available("torchaudio")   @lru_cache def is_torchao_available(min_version: str = TORCHAO_MIN_VERSION) -> bool: ...

[View in documentation](import_utils.py_docs.md)

### `is_torchaudio_available`

Occurrences: 3

Context: ...rn _is_package_available("nltk")   @lru_cache def is_torchaudio_available() -> bool:     return _is_package_available("torc...

[View in documentation](import_utils.py_docs.md)

### `is_torchcodec_available`

Occurrences: 2

Context: ... _is_package_available("decord")   @lru_cache def is_torchcodec_available() -> bool:     return _is_package_available("torc...

[View in documentation](import_utils.py_docs.md)

### `is_torchdistx_available`

Occurrences: 1

Context: ...> version.parse(library_version)   @lru_cache def is_torchdistx_available():     return _is_package_available("torchdistx")...

[View in documentation](import_utils.py_docs.md)

### `is_torchdynamo_compiling`

Occurrences: 3

Context: ...on.major) + "." + str(parsed_version.minor)   def is_torchdynamo_compiling() -> bool:     # Importing torch._dynamo causes i...

[View in documentation](import_utils.py_docs.md)

### `is_torchdynamo_exporting`

Occurrences: 1

Context: ... except Exception:             return False   def is_torchdynamo_exporting() -> bool:     try:         import torch         ...

[View in documentation](import_utils.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...is_package_available("pygments")   @lru_cache def is_torchvision_available() -> bool:     return _is_package_available("torc...

[View in documentation](import_utils.py_docs.md)

### `is_torchvision_v2_available`

Occurrences: 1

Context: ...package_available("torchvision")   @lru_cache def is_torchvision_v2_available() -> bool:     return is_torchvision_available() ...

[View in documentation](import_utils.py_docs.md)

### `is_tracing`

Occurrences: 2

Context: ...y:         import torch          return torch.jit.is_tracing()     except Exception:         return False   de...

[View in documentation](import_utils.py_docs.md)

### `is_training_run_on_sagemaker`

Occurrences: 1

Context: ...turn _is_package_available("smdistributed")   def is_training_run_on_sagemaker() -> bool:     return "SAGEMAKER_JOB_NAME" in os....

[View in documentation](import_utils.py_docs.md)

### `is_triton_available`

Occurrences: 1

Context: ...n) >= version.parse(min_version)   @lru_cache def is_triton_available(min_version: str = TRITON_MIN_VERSION) -> bool:  ...

[View in documentation](import_utils.py_docs.md)

### `is_uroman_available`

Occurrences: 2

Context: ..._package_available("phonemizer")   @lru_cache def is_uroman_available() -> bool:     return _is_package_available("urom...

[View in documentation](import_utils.py_docs.md)

### `is_uvicorn_available`

Occurrences: 2

Context: ..._is_package_available("fastapi")   @lru_cache def is_uvicorn_available() -> bool:     return _is_package_available("uvic...

[View in documentation](import_utils.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ..._package_available("tokenizers")   @lru_cache def is_vision_available() -> bool:     return _is_package_available("PIL"...

[View in documentation](import_utils.py_docs.md)

### `is_vptq_available`

Occurrences: 1

Context: ...rn _is_package_available("aqlm")   @lru_cache def is_vptq_available(min_version: str = VPTQ_MIN_VERSION) -> bool:    ...

[View in documentation](import_utils.py_docs.md)

### `is_xlstm_available`

Occurrences: 1

Context: ...ckage_available("causal_conv1d")   @lru_cache def is_xlstm_available() -> bool:     return is_torch_available() and _i...

[View in documentation](import_utils.py_docs.md)

### `is_yt_dlp_available`

Occurrences: 2

Context: ...urn _is_package_available("cv2")   @lru_cache def is_yt_dlp_available() -> bool:     return _is_package_available("yt_d...

[View in documentation](import_utils.py_docs.md)

### `itertools`

Occurrences: 1

Context: ... import Enum from functools import lru_cache from itertools import chain from types import ModuleType from ty...

[View in documentation](import_utils.py_docs.md)

### `jitter_value`

Occurrences: 2

Context: ...        if torch.isnan(output).any():             jitter_value = 1e-9             diag_jitter = torch.eye(A.size...

[View in documentation](import_utils.py_docs.md)

### `json`

Occurrences: 7

Context: ...t importlib.metadata import importlib.util import json import operator import os import re import shutil...

[View in documentation](import_utils.py_docs.md)

### `kernels_version`

Occurrences: 2

Context: ...= KERNELS_MIN_VERSION) -> bool:     is_available, kernels_version = _is_package_available("kernels", return_version...

[View in documentation](import_utils.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ..._dim, dtype=torch.float16, device=device)         layer_norm = torch.nn.LayerNorm(embedding_dim, dtype=torch.f...

[View in documentation](import_utils.py_docs.md)

### `library_version`

Occurrences: 14

Context: ...ersion   @lru_cache def is_torch_greater_or_equal(library_version: str, accept_dev: bool = False) -> bool:     """ ...

[View in documentation](import_utils.py_docs.md)

### `liger_kernel`

Occurrences: 1

Context: ...le, liger_kernel_version = _is_package_available("liger_kernel", return_version=True)     return is_available an...

[View in documentation](import_utils.py_docs.md)

### `liger_kernel_version`

Occurrences: 2

Context: ...ger_kernel_available() -> bool:     is_available, liger_kernel_version = _is_package_available("liger_kernel", return_ve...

[View in documentation](import_utils.py_docs.md)

### `logging`

Occurrences: 2

Context: ...Any  from packaging import version  from . import logging   logger = logging.get_logger(__name__)  # pylint...

[View in documentation](import_utils.py_docs.md)

### `lomo_optim`

Occurrences: 1

Context: ...able() -> bool:     return _is_package_available("lomo_optim")   @lru_cache def is_grokadamw_available() -> bo...

[View in documentation](import_utils.py_docs.md)

### `lru_cache`

Occurrences: 144

Context: ...lable from enum import Enum from functools import lru_cache from itertools import chain from types import Mod...

[View in documentation](import_utils.py_docs.md)

### `main_module`

Occurrences: 4

Context: ...ule     if "transformers" in sys.modules:         main_module = sys.modules["transformers"]         if isinstan...

[View in documentation](import_utils.py_docs.md)

### `mamba_ssm`

Occurrences: 2

Context: ...torch_cuda_available() and _is_package_available("mamba_ssm")   @lru_cache def is_mamba_2_ssm_available() -> ...

[View in documentation](import_utils.py_docs.md)

### `mamba_ssm_version`

Occurrences: 2

Context: ...amba_2_ssm_available() -> bool:     is_available, mamba_ssm_version = _is_package_available("mamba_ssm", return_versi...

[View in documentation](import_utils.py_docs.md)

### `min_version`

Occurrences: 26

Context: ...viceGaudi   @lru_cache def is_torch_mps_available(min_version: str | None = None) -> bool:     if is_torch_avai...

[View in documentation](import_utils.py_docs.md)

### `missing_backends`

Occurrences: 10

Context: ...dule in import_structure.items():                 missing_backends = []                  # This ensures that if a mo...

[View in documentation](import_utils.py_docs.md)

### `mistral_common`

Occurrences: 1

Context: ...able() -> bool:     return _is_package_available("mistral_common")   @lru_cache def is_opentelemetry_available() -...

[View in documentation](import_utils.py_docs.md)

### `mod_name`

Occurrences: 6

Context: ... transformers modules     transformers_modules = [mod_name for mod_name in sys.modules if mod_name.startswit...

[View in documentation](import_utils.py_docs.md)

### `modeling_modernbert`

Occurrences: 1

Context: ...6eaa76576128b0/src/transformers/models/modernbert/modeling_modernbert.py#L204     original_compile = torch.compile     ...

[View in documentation](import_utils.py_docs.md)

### `modeling_xxx`

Occurrences: 1

Context: ...y default.         # For example, any file named `modeling_xxx.py`         # should have torch as a required bac...

[View in documentation](import_utils.py_docs.md)

### `module`

Occurrences: 28

Context: ... False     # Lastly, check if the `smdistributed` module is present.     return _is_package_available("smd...

[View in documentation](import_utils.py_docs.md)

### `module_file`

Occurrences: 5

Context: ..._init__(         self,         name: str,         module_file: str,         import_structure: IMPORT_STRUCTURE_...

[View in documentation](import_utils.py_docs.md)

### `module_from_spec`

Occurrences: 1

Context: ...rch_locations=[path])     module = importlib.util.module_from_spec(spec)     spec.loader.exec_module(module)     mod...

[View in documentation](import_utils.py_docs.md)

### `module_keys`

Occurrences: 3

Context: ...ls.nllb_moe'                 # }                  module_keys = set(                     chain(*[[k.rsplit(".",...

[View in documentation](import_utils.py_docs.md)

### `module_name`

Occurrences: 20

Context: ...ame not in self._class_to_module:                 module_name = f"transformers.{name}"             else:       ...

[View in documentation](import_utils.py_docs.md)

### `module_path`

Occurrences: 11

Context: ... @lru_cache def create_import_structure_from_path(module_path):     """     This method takes the path to a fil...

[View in documentation](import_utils.py_docs.md)

### `module_requirements`

Occurrences: 12

Context: ...djacent_modules if "modular_" not in module]      module_requirements = {}     for module_name in adjacent_modules:    ...

[View in documentation](import_utils.py_docs.md)

### `module_spec`

Occurrences: 3

Context: ...    import_structure: IMPORT_STRUCTURE_T,         module_spec: importlib.machinery.ModuleSpec | None = None,   ...

[View in documentation](import_utils.py_docs.md)

### `mpi_options`

Occurrences: 5

Context: ... the sagemaker specific framework parameters from mpi_options variable.     mpi_options = os.getenv("SM_FRAMEWO...

[View in documentation](import_utils.py_docs.md)

### `name`

Occurrences: 33

Context: ...g.get_logger(__name__)  # pylint: disable=invalid-name   PACKAGE_DISTRIBUTION_MAPPING = importlib.metada...

[View in documentation](import_utils.py_docs.md)

### `nested_import_structure`

Occurrences: 2

Context: ...rn import_structure   def spread_import_structure(nested_import_structure):     """     This method takes as input an unord...

[View in documentation](import_utils.py_docs.md)

### `nllb_moe`

Occurrences: 3

Context: ...           #                 # dict_keys(['models.nllb_moe.configuration_nllb_moe', 'models.sew_d.configurat...

[View in documentation](import_utils.py_docs.md)

### `object_name`

Occurrences: 3

Context: ...tartswith("class") else 4                         object_name = line[start_index:].split("(")[0].strip(":")    ...

[View in documentation](import_utils.py_docs.md)

### `objects`

Occurrences: 13

Context: ... is uninstalled     # (the package exists but the objects are not reachable) - so here we explicitly try to...

[View in documentation](import_utils.py_docs.md)

### `oneccl_bind_pt`

Occurrences: 2

Context: ...onment. You can install it with pip: `pip install oneccl_bind_pt -f https://developer.intel.com/ipex-whl-stable` P...

[View in documentation](import_utils.py_docs.md)

### `oneccl_bindings_for_pytorch`

Occurrences: 1

Context: ..._available("torch_ccl") or _is_package_available("oneccl_bindings_for_pytorch")   @lru_cache def is_sudachi_available() -> bool...

[View in documentation](import_utils.py_docs.md)

### `operator`

Occurrences: 7

Context: ...metadata import importlib.util import json import operator import os import re import shutil import subproce...

[View in documentation](import_utils.py_docs.md)

### `ordered_import_structure`

Occurrences: 5

Context: ...propagate them up the     # import structure.     ordered_import_structure = nested_import_structure      # 6 is a number th...

[View in documentation](import_utils.py_docs.md)

### `original_cholesky`

Occurrences: 3

Context: ...orch.take_along_dim = patched_take_along_dim      original_cholesky = torch.linalg.cholesky      def safe_cholesky(A,...

[View in documentation](import_utils.py_docs.md)

### `original_compile`

Occurrences: 2

Context: ...models/modernbert/modeling_modernbert.py#L204     original_compile = torch.compile      def hpu_backend_compile(*arg...

[View in documentation](import_utils.py_docs.md)

### `original_gather`

Occurrences: 3

Context: ...ved once bug is fixed but for now we need it.     original_gather = torch.gather      def patched_gather(input: tor...

[View in documentation](import_utils.py_docs.md)

### `original_scatter`

Occurrences: 3

Context: ...t      torch.linalg.cholesky = safe_cholesky      original_scatter = torch.scatter      def patched_scatter(        ...

[View in documentation](import_utils.py_docs.md)

### `original_take_along_dim`

Occurrences: 3

Context: ...her     torch.Tensor.gather = patched_gather      original_take_along_dim = torch.take_along_dim      def patched_take_alon...

[View in documentation](import_utils.py_docs.md)

### `package_exists`

Occurrences: 4

Context: ...    spec = importlib.util.find_spec(pkg_name)     package_exists = spec is not None     package_version = "N/A"   ...

[View in documentation](import_utils.py_docs.md)

### `package_name`

Occurrences: 7

Context: ...t__(self, backend_requirement: str):         self.package_name, self.version_comparison, self.version = split_pa...

[View in documentation](import_utils.py_docs.md)

### `package_version`

Occurrences: 5

Context: ...g_name)     package_exists = spec is not None     package_version = "N/A"     if package_exists and return_version:...

[View in documentation](import_utils.py_docs.md)

### `package_version_str`

Occurrences: 3

Context: ...on_string]   @lru_cache def split_package_version(package_version_str) -> tuple[str, str, str]:     pattern = r"([a-zA-...

[View in documentation](import_utils.py_docs.md)

### `packages`

Occurrences: 2

Context: ...APPING[pkg_name]             # In most cases, the packages are well-behaved and both have the same name. If ...

[View in documentation](import_utils.py_docs.md)

### `packages_distributions`

Occurrences: 1

Context: ...PACKAGE_DISTRIBUTION_MAPPING = importlib.metadata.packages_distributions()   def _is_package_available(pkg_name: str, retu...

[View in documentation](import_utils.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...es import ModuleType from typing import Any  from packaging import version  from . import logging   logger = ...

[View in documentation](import_utils.py_docs.md)

### `parsed_version`

Occurrences: 3

Context: ... torch_version == "N/A":         return "N/A"     parsed_version = version.parse(torch_version)     return str(par...

[View in documentation](import_utils.py_docs.md)

### `patched_gather`

Occurrences: 3

Context: ...d it.     original_gather = torch.gather      def patched_gather(input: torch.Tensor, dim: int, index: torch.LongT...

[View in documentation](import_utils.py_docs.md)

### `patched_scatter`

Occurrences: 3

Context: ...ky      original_scatter = torch.scatter      def patched_scatter(         input: torch.Tensor, dim: int, index: to...

[View in documentation](import_utils.py_docs.md)

### `patched_take_along_dim`

Occurrences: 2

Context: ...al_take_along_dim = torch.take_along_dim      def patched_take_along_dim(input: torch.Tensor, indices: torch.LongTensor, d...

[View in documentation](import_utils.py_docs.md)

### `pkg_name`

Occurrences: 8

Context: ...kages_distributions()   def _is_package_available(pkg_name: str, return_version: bool = False) -> tuple[bool...

[View in documentation](import_utils.py_docs.md)

### `pretty_midi`

Occurrences: 4

Context: ...able() -> bool:     return _is_package_available("pretty_midi")   @lru_cache def is_mamba_ssm_available() -> bo...

[View in documentation](import_utils.py_docs.md)

### `previous_index`

Occurrences: 4

Context: ...ule_name[:-3]          previous_line = ""         previous_index = 0          # Some files have some requirements ...

[View in documentation](import_utils.py_docs.md)

### `previous_key`

Occurrences: 3

Context: ...rst_import_structure      def flatten_dict(_dict, previous_key=None):         items = []         for _key, _valu...

[View in documentation](import_utils.py_docs.md)

### `previous_line`

Occurrences: 5

Context: ...x         module_name = module_name[:-3]          previous_line = ""         previous_index = 0          # Some f...

[View in documentation](import_utils.py_docs.md)

### `processing_align`

Occurrences: 4

Context: ...xtConfig', 'AlignVisionConfig'},                 'processing_align': {'AlignProcessor'}             },         },   ...

[View in documentation](import_utils.py_docs.md)

### `processing_altclip`

Occurrences: 4

Context: ...Config', 'AltCLIPVisionConfig'},                 'processing_altclip': {'AltCLIPProcessor'},             }         }  ...

[View in documentation](import_utils.py_docs.md)

### `propagate_frozenset`

Occurrences: 4

Context: ...CLIPProcessor'}         }     }      """      def propagate_frozenset(unordered_import_structure):         frozenset_fi...

[View in documentation](import_utils.py_docs.md)

### `propagated_frozenset`

Occurrences: 2

Context: ...evel when we handle them.                         propagated_frozenset = propagate_frozenset({k: v})                    ...

[View in documentation](import_utils.py_docs.md)

### `pytorch_cndev_based_mlu_check_previous_value`

Occurrences: 3

Context: ...ort torch     import torch_mlu  # noqa: F401      pytorch_cndev_based_mlu_check_previous_value = os.environ.get("PYTORCH_CNDEV_BASED_MLU_CHECK")...

[View in documentation](import_utils.py_docs.md)

### `pytorch_quantization`

Occurrences: 2

Context: ...able() -> bool:     return _is_package_available("pytorch_quantization")   @lru_cache def is_pandas_available() -> bool:...

[View in documentation](import_utils.py_docs.md)

### `quanto_version`

Occurrences: 3

Context: ..._quanto_available():         return False      _, quanto_version = _is_package_available("optimum.quanto", return_...

[View in documentation](import_utils.py_docs.md)

### `qutlass_version`

Occurrences: 2

Context: ...che def is_qutlass_available():     is_available, qutlass_version = _is_package_available("qutlass", return_version...

[View in documentation](import_utils.py_docs.md)

### `requires`

Occurrences: 54

Context: ...ron   # docstyle-ignore AV_IMPORT_ERROR = """ {0} requires the PyAv library but it was not found in your env...

[View in documentation](import_utils.py_docs.md)

### `requires_backend`

Occurrences: 1

Context: ... it will return the ImportError generated by     `requires_backend` each time a user tries to access any method of t...

[View in documentation](import_utils.py_docs.md)

### `requires_backends`

Occurrences: 3

Context: ...ble, MISTRAL_COMMON_IMPORT_ERROR)),     ] )   def requires_backends(obj, backends):     if not isinstance(backends, (...

[View in documentation](import_utils.py_docs.md)

### `return_version`

Occurrences: 31

Context: ...ions()   def _is_package_available(pkg_name: str, return_version: bool = False) -> tuple[bool, str] | bool:     ""...

[View in documentation](import_utils.py_docs.md)

### `safe_cholesky`

Occurrences: 2

Context: ...riginal_cholesky = torch.linalg.cholesky      def safe_cholesky(A, *args, **kwargs):         output = original_ch...

[View in documentation](import_utils.py_docs.md)

### `sagemaker_distributed_dataparallel_enabled`

Occurrences: 3

Context: ...     try:         # Parse it and check the field "sagemaker_distributed_dataparallel_enabled".         sagemaker_params = json.loads(sagemaker...

[View in documentation](import_utils.py_docs.md)

### `sagemaker_mpi_enabled`

Occurrences: 1

Context: ...oads(mpi_options)         if not mpi_options.get("sagemaker_mpi_enabled", False):             return False     except jso...

[View in documentation](import_utils.py_docs.md)

### `sagemaker_params`

Occurrences: 4

Context: ...   # Get the sagemaker specific env variable.     sagemaker_params = os.getenv("SM_FRAMEWORK_PARAMS", "{}")     try:...

[View in documentation](import_utils.py_docs.md)

### `schedulefree_version`

Occurrences: 2

Context: ...EDULEFREE_MIN_VERSION) -> bool:     is_available, schedulefree_version = _is_package_available("schedulefree", return_ve...

[View in documentation](import_utils.py_docs.md)

### `sentence_length`

Occurrences: 2

Context: ...y         # models use this layer.         batch, sentence_length, embedding_dim = 3, 4, 5         embedding = torc...

[View in documentation](import_utils.py_docs.md)

### `set_deterministic_debug_mode`

Occurrences: 1

Context: ...uses deterministic algorithms by looking if torch.set_deterministic_debug_mode() is set to 1 or 2"     """     if is_torch_avail...

[View in documentation](import_utils.py_docs.md)

### `sew_d`

Occurrences: 3

Context: ...'models.nllb_moe.configuration_nllb_moe', 'models.sew_d.configuration_sew_d'])                 #         ...

[View in documentation](import_utils.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...t json import operator import os import re import shutil import subprocess import sys from collections imp...

[View in documentation](import_utils.py_docs.md)

### `skip_line`

Occurrences: 4

Context: ...opied from statements, docs, etc.                 skip_line = False                  if "@requires" in previo...

[View in documentation](import_utils.py_docs.md)

### `smp_options`

Occurrences: 5

Context: ...  # Get the sagemaker specific mp parameters from smp_options variable.     smp_options = os.getenv("SM_HP_MP_P...

[View in documentation](import_utils.py_docs.md)

### `spec_from_file_location`

Occurrences: 1

Context: ...s.path.join(path, file)     spec = importlib.util.spec_from_file_location(name, location, submodule_search_locations=[path]...

[View in documentation](import_utils.py_docs.md)

### `split_package_version`

Occurrences: 2

Context: ...ring_to_operator[version_string]   @lru_cache def split_package_version(package_version_str) -> tuple[str, str, str]:    ...

[View in documentation](import_utils.py_docs.md)

### `spqr_quant`

Occurrences: 1

Context: ...able() -> bool:     return _is_package_available("spqr_quant")   @lru_cache def is_phonemizer_available() -> b...

[View in documentation](import_utils.py_docs.md)

### `spread_dict`

Occurrences: 5

Context: ...reate_import_structure_from_path(module_path)     spread_dict = spread_import_structure(import_structure)      ...

[View in documentation](import_utils.py_docs.md)

### `spread_import_structure`

Occurrences: 2

Context: ...port_structure}     return import_structure   def spread_import_structure(nested_import_structure):     """     This method...

[View in documentation](import_utils.py_docs.md)

### `start_index`

Occurrences: 6

Context: ...ll__" not in file_content:         return []      start_index = None     lines = file_content.splitlines()     ...

[View in documentation](import_utils.py_docs.md)

### `statements`

Occurrences: 1

Context: ...      # This is what enables having # Copied from statements, docs, etc.                 skip_line = False    ...

[View in documentation](import_utils.py_docs.md)

### `string_check`

Occurrences: 2

Context: ...ckend.         base_requirements = ()         for string_check, requirements in BASE_FILE_REQUIREMENTS.items(): ...

[View in documentation](import_utils.py_docs.md)

### `string_to_operator`

Occurrences: 2

Context: ...sion_string: str) -> "VersionComparison":         string_to_operator = {             "=": VersionComparison.EQUAL.valu...

[View in documentation](import_utils.py_docs.md)

### `structure`

Occurrences: 11

Context: ...he path to a file/a folder and returns the import structure.     If a file is given, it will return the impor...

[View in documentation](import_utils.py_docs.md)

### `submodule_search_locations`

Occurrences: 1

Context: ...tlib.util.spec_from_file_location(name, location, submodule_search_locations=[path])     module = importlib.util.module_from_s...

[View in documentation](import_utils.py_docs.md)

### `subprocess`

Occurrences: 2

Context: ...operator import os import re import shutil import subprocess import sys from collections import OrderedDict fr...

[View in documentation](import_utils.py_docs.md)

### `sudachipy_version`

Occurrences: 2

Context: ...projection_available() -> bool:     is_available, sudachipy_version = _is_package_available("sudachipy", return_versi...

[View in documentation](import_utils.py_docs.md)

### `sys.modules`

Occurrences: 9

Context: ... are running inside Marimo         if "marimo" in sys.modules:             return True         # Test adapted f...

[View in documentation](import_utils.py_docs.md)

### `take_along_dim`

Occurrences: 2

Context: ...tched_gather      original_take_along_dim = torch.take_along_dim      def patched_take_along_dim(input: torch.Tens...

[View in documentation](import_utils.py_docs.md)

### `that`

Occurrences: 76

Context: ...mple), try to import directly.             # Note that this branch will almost never be run, so we do no...

[View in documentation](import_utils.py_docs.md)

### `these`

Occurrences: 2

Context: ...ith this, we don't only want to be able to import these explicitly, we want to be able to import         ...

[View in documentation](import_utils.py_docs.md)

### `this`

Occurrences: 20

Context: ...e, Version 2.0 (the "License"); # you may not use this file except in compliance with the License. # You...

[View in documentation](import_utils.py_docs.md)

### `tokenization_albert_fast`

Occurrences: 4

Context: ...    frozenset({'tokenizers'}): {                 'tokenization_albert_fast': {'AlbertTokenizerFast'}             },         ...

[View in documentation](import_utils.py_docs.md)

### `torch`

Occurrences: 133

Context: ...available, torch_version = _is_package_available("torch", return_version=True)     if is_available and ve...

[View in documentation](import_utils.py_docs.md)

### `torch._dynamo`

Occurrences: 3

Context: ..._torchdynamo_compiling() -> bool:     # Importing torch._dynamo causes issues with PyTorch profiler (https://gith...

[View in documentation](import_utils.py_docs.md)

### `torch.fx`

Occurrences: 3

Context: ...def is_torch_fx_proxy(x):     try:         import torch.fx          return isinstance(x, torch.fx.Proxy)    ...

[View in documentation](import_utils.py_docs.md)

### `torch_ccl`

Occurrences: 1

Context: ...able() -> bool:     return _is_package_available("torch_ccl") or _is_package_available("oneccl_bindings_for_p...

[View in documentation](import_utils.py_docs.md)

### `torch_hpu_min_accelerate_version`

Occurrences: 2

Context: ...ameworks.torch")     ):         return False      torch_hpu_min_accelerate_version = "1.5.0"     accelerate_available, accelerate_ve...

[View in documentation](import_utils.py_docs.md)

### `torch_major_and_minor`

Occurrences: 2

Context: ... or not ipex_available:         return False      torch_major_and_minor = get_major_and_minor_from_version(get_torch_vers...

[View in documentation](import_utils.py_docs.md)

### `torch_mlu`

Occurrences: 2

Context: ...s_torch_available() or not _is_package_available("torch_mlu"):         return False      import torch     imp...

[View in documentation](import_utils.py_docs.md)

### `torch_musa`

Occurrences: 3

Context: ...able(check_device=False) -> bool:     "Checks if `torch_musa` is installed and potentially if a MUSA is in the...

[View in documentation](import_utils.py_docs.md)

### `torch_musa_min_version`

Occurrences: 2

Context: ...rt torch     import torch_musa  # noqa: F401      torch_musa_min_version = "0.33.0"     accelerate_available, accelerate_v...

[View in documentation](import_utils.py_docs.md)

### `torch_neuronx`

Occurrences: 1

Context: ..._torch_xla_available() and _is_package_available("torch_neuronx")   @lru_cache def is_torch_tensorrt_fx_available...

[View in documentation](import_utils.py_docs.md)

### `torch_npu`

Occurrences: 3

Context: ...able(check_device=False) -> bool:     "Checks if `torch_npu` is installed and potentially if a NPU is in the ...

[View in documentation](import_utils.py_docs.md)

### `torch_only_method`

Occurrences: 1

Context: ...t.gov/vuln/detail/CVE-2025-32434"         )   def torch_only_method(fn: Callable) -> Callable:     def wrapper(*args,...

[View in documentation](import_utils.py_docs.md)

### `torch_tensorrt`

Occurrences: 2

Context: ...able() -> bool:     return _is_package_available("torch_tensorrt") and _is_package_available("torch_tensorrt.fx") ...

[View in documentation](import_utils.py_docs.md)

### `torch_version`

Occurrences: 14

Context: ...f is_torch_available() -> bool:     is_available, torch_version = _is_package_available("torch", return_version=T...

[View in documentation](import_utils.py_docs.md)

### `torch_xla`

Occurrences: 5

Context: ...heck_is_gpu=False) -> bool:     """     Check if `torch_xla` is available. To train a native pytorch job in a...

[View in documentation](import_utils.py_docs.md)

### `torch_xla_available`

Occurrences: 2

Context: ...s_tpu and check_is_gpu cannot both be true."      torch_xla_available = USE_TORCH_XLA in ENV_VARS_TRUE_VALUES and _is_p...

[View in documentation](import_utils.py_docs.md)

### `torchao_version`

Occurrences: 2

Context: ...= TORCHAO_MIN_VERSION) -> bool:     is_available, torchao_version = _is_package_available("torchao", return_version...

[View in documentation](import_utils.py_docs.md)

### `tqdm.autonotebook`

Occurrences: 1

Context: ...          return True         # Test adapted from tqdm.autonotebook: https://github.com/tqdm/tqdm/blob/master/tqdm/au...

[View in documentation](import_utils.py_docs.md)

### `transformers_modules`

Occurrences: 2

Context: ...e.     """     # Get all transformers modules     transformers_modules = [mod_name for mod_name in sys.modules if mod_na...

[View in documentation](import_utils.py_docs.md)

### `triton_version`

Occurrences: 2

Context: ... = TRITON_MIN_VERSION) -> bool:     is_available, triton_version = _is_package_available("triton", return_version=...

[View in documentation](import_utils.py_docs.md)

### `types`

Occurrences: 1

Context: ...import lru_cache from itertools import chain from types import ModuleType from typing import Any  from pa...

[View in documentation](import_utils.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ls import chain from types import ModuleType from typing import Any  from packaging import version  from ....

[View in documentation](import_utils.py_docs.md)

### `unordered_import_structure`

Occurrences: 2

Context: ...    }     }      """      def propagate_frozenset(unordered_import_structure):         frozenset_first_import_structure = {}  ...

[View in documentation](import_utils.py_docs.md)

### `version`

Occurrences: 118

Context: ...ype from typing import Any  from packaging import version  from . import logging   logger = logging.get_log...

[View in documentation](import_utils.py_docs.md)

### `version_comparison`

Occurrences: 4

Context: ...equirement: str):         self.package_name, self.version_comparison, self.version = split_package_version(backend_req...

[View in documentation](import_utils.py_docs.md)

### `version_string`

Occurrences: 2

Context: ...perator.le      @staticmethod     def from_string(version_string: str) -> "VersionComparison":         string_to_o...

[View in documentation](import_utils.py_docs.md)

### `video_processing_`

Occurrences: 1

Context: ...sing_"): ("vision",),     lambda e: e.startswith("video_processing_"): ("vision", "torch", "torchvision"), }   def fe...

[View in documentation](import_utils.py_docs.md)

### `vptq_version`

Occurrences: 2

Context: ...tr = VPTQ_MIN_VERSION) -> bool:     is_available, vptq_version = _is_package_available("vptq", return_version=Tr...

[View in documentation](import_utils.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ...version) < version.parse("2.2.0"):         logger.warning_once(f"Disabling PyTorch because PyTorch >= 2.2 is req...

[View in documentation](import_utils.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...s vulnerability issue in `torch.load`, even with `weights_only=True`, we now require users "             "to upg...

[View in documentation](import_utils.py_docs.md)

### `wrapper`

Occurrences: 2

Context: ...ch_only_method(fn: Callable) -> Callable:     def wrapper(*args, **kwargs):         if not is_torch_availab...

[View in documentation](import_utils.py_docs.md)

### `yt_dlp`

Occurrences: 2

Context: ...able() -> bool:     return _is_package_available("yt_dlp")   @lru_cache def is_libcst_available() -> bool:...

[View in documentation](import_utils.py_docs.md)

