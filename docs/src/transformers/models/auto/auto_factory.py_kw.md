# Keywords: auto_factory.py

**File**: `src/transformers/models/auto/auto_factory.py`
**Keywords extracted**: 150

---

## Keyword Index

### `AutoConfig`

Occurrences: 5

Context: ...uires_backends, ) from .configuration_auto import AutoConfig, model_type_to_module_name, replace_list_option_i...

[View in documentation](auto_factory.py_docs.md)

### `AutoModel`

Occurrences: 2

Context: ...uration class {config.__class__} for this kind of AutoModel: {cls.__name__}.\n"             f"Model type shou...

[View in documentation](auto_factory.py_docs.md)

### `BaseAutoModelClass`

Occurrences: 11

Context: ...asses of the library when created     with the [`~BaseAutoModelClass.from_pretrained`] class method or the [`~BaseAuto...

[View in documentation](auto_factory.py_docs.md)

### `GenerationMixin`

Occurrences: 8

Context: ..._torch_available():     from ...generation import GenerationMixin   logger = logging.get_logger(__name__)  _T = Typ...

[View in documentation](auto_factory.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](auto_factory.py_docs.md)

### `Iterator`

Occurrences: 2

Context: ...ns import OrderedDict from collections.abc import Iterator from typing import Any, TypeVar, Union  from ...c...

[View in documentation](auto_factory.py_docs.md)

### `KeyError`

Occurrences: 2

Context: ...attr_from_module(mtype, model_name)         raise KeyError(key)      def _load_attr_from_module(self, model_...

[View in documentation](auto_factory.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ...lib import json import os from collections import OrderedDict from collections.abc import Iterator from typing ...

[View in documentation](auto_factory.py_docs.md)

### `PathLike`

Occurrences: 3

Context: ...      pretrained_model_name_or_path (`str` or `os.PathLike`):                 Can be either:                ...

[View in documentation](auto_factory.py_docs.md)

### `PreTrainedConfig`

Occurrences: 16

Context: ...ypeVar, Union  from ...configuration_utils import PreTrainedConfig from ...dynamic_module_utils import get_class_fro...

[View in documentation](auto_factory.py_docs.md)

### `PreTrainedModel`

Occurrences: 6

Context: ...odel weights saved using                       [`~PreTrainedModel.save_pretrained`], e.g., `./my_model_directory/`....

[View in documentation](auto_factory.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...heritance of `model_class`, if `model_class` is a PyTorch model.      This function is used for backwards c...

[View in documentation](auto_factory.py_docs.md)

### `TimmBackboneConfig`

Occurrences: 3

Context: ...mm"])         from ...models.timm_backbone import TimmBackboneConfig          config = kwargs.pop("config", TimmBackbo...

[View in documentation](auto_factory.py_docs.md)

### `TypeVar`

Occurrences: 2

Context: ...tions.abc import Iterator from typing import Any, TypeVar, Union  from ...configuration_utils import PreTra...

[View in documentation](auto_factory.py_docs.md)

### `ValueError`

Occurrences: 9

Context: ...ass._from_config(config, **kwargs)          raise ValueError(             f"Unrecognized configuration class {...

[View in documentation](auto_factory.py_docs.md)

### `_BaseAutoBackboneClass`

Occurrences: 1

Context: ...ig_class, model_class, exist_ok=exist_ok)   class _BaseAutoBackboneClass(_BaseAutoModelClass):     # Base class for auto b...

[View in documentation](auto_factory.py_docs.md)

### `_BaseAutoModelClass`

Occurrences: 4

Context: ... defaults.     return supported_models[0]   class _BaseAutoModelClass:     # Base class for auto models.     _model_map...

[View in documentation](auto_factory.py_docs.md)

### `__bool__`

Occurrences: 1

Context: ...ept KeyError:             return default      def __bool__(self) -> bool:         return bool(self.keys())  ...

[View in documentation](auto_factory.py_docs.md)

### `__contains__`

Occurrences: 1

Context: ...nfig]]:         return iter(self.keys())      def __contains__(self, item: type) -> bool:         if item in sel...

[View in documentation](auto_factory.py_docs.md)

### `__getitem__`

Occurrences: 2

Context: ...(common_keys) + len(self._extra_content)      def __getitem__(self, key: type[PreTrainedConfig]) -> _LazyAutoMa...

[View in documentation](auto_factory.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...This class cannot be instantiated directly using `__init__()` (throws an error). """  FROM_CONFIG_DOCSTRING ...

[View in documentation](auto_factory.py_docs.md)

### `__iter__`

Occurrences: 1

Context: ...tems + list(self._extra_content.items())      def __iter__(self) -> Iterator[type[PreTrainedConfig]]:       ...

[View in documentation](auto_factory.py_docs.md)

### `__len__`

Occurrences: 1

Context: ..._content = {}         self._modules = {}      def __len__(self) -> int:         common_keys = set(self._con...

[View in documentation](auto_factory.py_docs.md)

### `_get_model_class`

Occurrences: 3

Context: ...put_attentions         True         ``` """   def _get_model_class(config, model_mapping):     supported_models = mo...

[View in documentation](auto_factory.py_docs.md)

### `_load_attr_from_module`

Occurrences: 7

Context: ...model_mapping[model_type]             return self._load_attr_from_module(model_type, model_name)          # Maybe there wa...

[View in documentation](auto_factory.py_docs.md)

### `_load_timm_backbone_from_pretrained`

Occurrences: 2

Context: ...  _model_mapping = None      @classmethod     def _load_timm_backbone_from_pretrained(cls, pretrained_model_name_or_path, *model_args, ...

[View in documentation](auto_factory.py_docs.md)

### `_prepare_config_for_auto_class`

Occurrences: 1

Context: ...l_mapping)}."         )      @classmethod     def _prepare_config_for_auto_class(cls, config: PreTrainedConfig) -> PreTrainedConfi...

[View in documentation](auto_factory.py_docs.md)

### `adapter_config`

Occurrences: 2

Context: ... "r", encoding="utf-8") as f:                     adapter_config = json.load(f)                      adapter_kwarg...

[View in documentation](auto_factory.py_docs.md)

### `adapter_kwargs`

Occurrences: 9

Context: ...t_hash = kwargs.pop("_commit_hash", None)         adapter_kwargs = kwargs.pop("adapter_kwargs", None)          tok...

[View in documentation](auto_factory.py_docs.md)

### `add_generation_mixin_to_remote_model`

Occurrences: 3

Context: ...("code_revision", None)             model_class = add_generation_mixin_to_remote_model(model_class)             return model_class._from...

[View in documentation](auto_factory.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ... class:                  List options             attn_implementation (`str`, *optional*):                 The attentio...

[View in documentation](auto_factory.py_docs.md)

### `auto_class`

Occurrences: 2

Context: ...              model_class.register_for_auto_class(auto_class=cls)             _ = kwargs.pop("code_revision", ...

[View in documentation](auto_factory.py_docs.md)

### `auto_class_update`

Occurrences: 1

Context: ...e base model classes of the library "     )   def auto_class_update(cls, checkpoint_for_example: str = "google-bert/b...

[View in documentation](auto_factory.py_docs.md)

### `auto_map`

Occurrences: 6

Context: ... None)         has_remote_code = hasattr(config, "auto_map") and cls.__name__ in config.auto_map         has...

[View in documentation](auto_factory.py_docs.md)

### `base_model_name_or_path`

Occurrences: 1

Context: ...  pretrained_model_name_or_path = adapter_config["base_model_name_or_path"]          if not isinstance(config, PreTrainedCo...

[View in documentation](auto_factory.py_docs.md)

### `cache_dir`

Occurrences: 2

Context: ...pretrained`] is not a simpler option.             cache_dir (`str` or `os.PathLike`, *optional*):            ...

[View in documentation](auto_factory.py_docs.md)

### `cached_file`

Occurrences: 2

Context: ..._code from ...utils import (     CONFIG_NAME,     cached_file,     copy_func,     extract_commit_hash,     find...

[View in documentation](auto_factory.py_docs.md)

### `cannot`

Occurrences: 1

Context: ...s.from_config`] class     method.      This class cannot be instantiated directly using `__init__()` (thro...

[View in documentation](auto_factory.py_docs.md)

### `checkpoint_for_example`

Occurrences: 4

Context: ... the library "     )   def auto_class_update(cls, checkpoint_for_example: str = "google-bert/bert-base-cased", head_doc: s...

[View in documentation](auto_factory.py_docs.md)

### `checkpoint_placeholder`

Occurrences: 5

Context: ...         >>> config = AutoConfig.from_pretrained("checkpoint_placeholder")         >>> model = BaseAutoModelClass.from_con...

[View in documentation](auto_factory.py_docs.md)

### `class`

Occurrences: 23

Context: ...CLASS_DOCSTRING = """     This is a generic model class that will be instantiated as one of the model cla...

[View in documentation](auto_factory.py_docs.md)

### `class_docstring`

Occurrences: 2

Context: ... = cls._model_mapping     name = cls.__name__     class_docstring = insert_head_doc(CLASS_DOCSTRING, head_doc=head_...

[View in documentation](auto_factory.py_docs.md)

### `class_ref`

Occurrences: 11

Context: ...l_mapping         if has_remote_code:             class_ref = config.auto_map[cls.__name__]             if "-...

[View in documentation](auto_factory.py_docs.md)

### `code_revision`

Occurrences: 9

Context: ...ent on the Hub on your local machine.             code_revision (`str`, *optional*, defaults to `"main"`):       ...

[View in documentation](auto_factory.py_docs.md)

### `collections`

Occurrences: 2

Context: ... copy import importlib import json import os from collections import OrderedDict from collections.abc import It...

[View in documentation](auto_factory.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...mport os from collections import OrderedDict from collections.abc import Iterator from typing import Any, TypeVar, ...

[View in documentation](auto_factory.py_docs.md)

### `commit_hash`

Occurrences: 7

Context: ...ision = kwargs.pop("code_revision", None)         commit_hash = kwargs.pop("_commit_hash", None)         adapte...

[View in documentation](auto_factory.py_docs.md)

### `common_keys`

Occurrences: 2

Context: ...dules = {}      def __len__(self) -> int:         common_keys = set(self._config_mapping.keys()).intersection(s...

[View in documentation](auto_factory.py_docs.md)

### `config_class`

Occurrences: 10

Context: ...g, cls._model_mapping)             if model_class.config_class == config.sub_configs.get("text_config", None):  ...

[View in documentation](auto_factory.py_docs.md)

### `config_mapping`

Occurrences: 4

Context: ... values when it is accessed.      Args:         - config_mapping: The map model type to config class         - mod...

[View in documentation](auto_factory.py_docs.md)

### `configuration_auto`

Occurrences: 1

Context: ...able,     logging,     requires_backends, ) from .configuration_auto import AutoConfig, model_type_to_module_name, rep...

[View in documentation](auto_factory.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...r from typing import Any, TypeVar, Union  from ...configuration_utils import PreTrainedConfig from ...dynamic_module_ut...

[View in documentation](auto_factory.py_docs.md)

### `copy`

Occurrences: 4

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](auto_factory.py_docs.md)

### `copy_func`

Occurrences: 3

Context: ...ls import (     CONFIG_NAME,     cached_file,     copy_func,     extract_commit_hash,     find_adapter_config...

[View in documentation](auto_factory.py_docs.md)

### `dynamic_module_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...dynamic_module_utils import get_class_from_dynamic_module, resolve_tru...

[View in documentation](auto_factory.py_docs.md)

### `exist_ok`

Occurrences: 7

Context: ...      cls.register(config.__class__, model_class, exist_ok=True)                 model_class.register_for_au...

[View in documentation](auto_factory.py_docs.md)

### `extract_commit_hash`

Occurrences: 2

Context: ... CONFIG_NAME,     cached_file,     copy_func,     extract_commit_hash,     find_adapter_config_file,     is_peft_availa...

[View in documentation](auto_factory.py_docs.md)

### `features_only`

Occurrences: 5

Context: ....pop("num_channels", config.num_channels)         features_only = kwargs.pop("features_only", config.features_onl...

[View in documentation](auto_factory.py_docs.md)

### `find_adapter_config_file`

Occurrences: 2

Context: ...file,     copy_func,     extract_commit_hash,     find_adapter_config_file,     is_peft_available,     is_torch_available,  ...

[View in documentation](auto_factory.py_docs.md)

### `force_download`

Occurrences: 2

Context: ...   standard cache should not be used.             force_download (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](auto_factory.py_docs.md)

### `from_config`

Occurrences: 13

Context: ...ained`] class method or the [`~BaseAutoModelClass.from_config`] class     method.      This class cannot be ins...

[View in documentation](auto_factory.py_docs.md)

### `from_config_docstring`

Occurrences: 6

Context: ... = copy_func(_BaseAutoModelClass.from_config)     from_config_docstring = insert_head_doc(FROM_CONFIG_DOCSTRING, head_doc...

[View in documentation](auto_factory.py_docs.md)

### `from_pretrained`

Occurrences: 22

Context: ...y when created     with the [`~BaseAutoModelClass.from_pretrained`] class method or the [`~BaseAutoModelClass.from_...

[View in documentation](auto_factory.py_docs.md)

### `from_pretrained_docstring`

Occurrences: 10

Context: ...  cls.from_config = classmethod(from_config)      from_pretrained_docstring = FROM_PRETRAINED_TORCH_DOCSTRING     from_pretra...

[View in documentation](auto_factory.py_docs.md)

### `get_class_from_dynamic_module`

Occurrences: 3

Context: ...TrainedConfig from ...dynamic_module_utils import get_class_from_dynamic_module, resolve_trust_remote_code from ...utils import (...

[View in documentation](auto_factory.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...eration import GenerationMixin   logger = logging.get_logger(__name__)  _T = TypeVar("_T") # Tokenizers will d...

[View in documentation](auto_factory.py_docs.md)

### `get_text_config`

Occurrences: 1

Context: ...t_config", None):                 config = config.get_text_config()             return model_class.from_pretrained(...

[View in documentation](auto_factory.py_docs.md)

### `get_values`

Occurrences: 2

Context: ...classmethod(from_pretrained)     return cls   def get_values(model_mapping):     result = []     for model in ...

[View in documentation](auto_factory.py_docs.md)

### `getattribute_from_module`

Occurrences: 4

Context: ...    result.append(model)      return result   def getattribute_from_module(module, attr):     if attr is None:         retur...

[View in documentation](auto_factory.py_docs.md)

### `has_custom_generate_in_class`

Occurrences: 2

Context: ...    # `prepare_inputs_for_generation` method.     has_custom_generate_in_class = hasattr(model_class, "generate") and "Generatio...

[View in documentation](auto_factory.py_docs.md)

### `has_custom_prepare_inputs`

Occurrences: 2

Context: ...       getattr(model_class, "generate")     )     has_custom_prepare_inputs = hasattr(model_class, "prepare_inputs_for_genera...

[View in documentation](auto_factory.py_docs.md)

### `has_local_code`

Occurrences: 6

Context: ...map") and cls.__name__ in config.auto_map         has_local_code = type(config) in cls._model_mapping         if h...

[View in documentation](auto_factory.py_docs.md)

### `has_remote_code`

Occurrences: 8

Context: ...e = kwargs.pop("trust_remote_code", None)         has_remote_code = hasattr(config, "auto_map") and cls.__name__ in...

[View in documentation](auto_factory.py_docs.md)

### `head_doc`

Occurrences: 10

Context: ..._args, **kwargs)   def insert_head_doc(docstring, head_doc: str = ""):     if len(head_doc) > 0:         ret...

[View in documentation](auto_factory.py_docs.md)

### `hub_kwargs`

Occurrences: 9

Context: ...ubfolder",             "token",         ]         hub_kwargs = {name: kwargs.pop(name) for name in hub_kwargs_...

[View in documentation](auto_factory.py_docs.md)

### `hub_kwargs_names`

Occurrences: 2

Context: ...ode")         kwargs["_from_auto"] = True         hub_kwargs_names = [             "cache_dir",             "force_d...

[View in documentation](auto_factory.py_docs.md)

### `huggingface.co`

Occurrences: 5

Context: ...lClass          >>> # Download configuration from huggingface.co and cache.         >>> config = AutoConfig.from_p...

[View in documentation](auto_factory.py_docs.md)

### `import_module`

Occurrences: 2

Context: ...he top level.     transformers_module = importlib.import_module("transformers")      if module != transformers_mo...

[View in documentation](auto_factory.py_docs.md)

### `importlib`

Occurrences: 3

Context: ... build auto-model classes."""  import copy import importlib import json import os from collections import Ord...

[View in documentation](auto_factory.py_docs.md)

### `initialization`

Occurrences: 1

Context: ... to the configuration class                       initialization function ([`~PreTrainedConfig.from_pretrained`])....

[View in documentation](auto_factory.py_docs.md)

### `insert_head_doc`

Occurrences: 4

Context: ..._model_name_or_path, *model_args, **kwargs)   def insert_head_doc(docstring, head_doc: str = ""):     if len(head_d...

[View in documentation](auto_factory.py_docs.md)

### `is_peft_available`

Occurrences: 2

Context: ...ct_commit_hash,     find_adapter_config_file,     is_peft_available,     is_torch_available,     logging,     require...

[View in documentation](auto_factory.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...d_adapter_config_file,     is_peft_available,     is_torch_available,     logging,     requires_backends, ) from .conf...

[View in documentation](auto_factory.py_docs.md)

### `items`

Occurrences: 6

Context: ...config_mapping = {v: k for k, v in config_mapping.items()}         self._model_mapping = model_mapping   ...

[View in documentation](auto_factory.py_docs.md)

### `json`

Occurrences: 3

Context: ... classes."""  import copy import importlib import json import os from collections import OrderedDict fro...

[View in documentation](auto_factory.py_docs.md)

### `keys`

Occurrences: 10

Context: ...ot to also return a dictionary containing missing keys, unexpected keys and error messages.             ...

[View in documentation](auto_factory.py_docs.md)

### `kwargs_orig`

Occurrences: 5

Context: ...isinstance(config, PreTrainedConfig):             kwargs_orig = copy.deepcopy(kwargs)             # ensure not ...

[View in documentation](auto_factory.py_docs.md)

### `local_files_only`

Occurrences: 2

Context: ..., unexpected keys and error messages.             local_files_only(`bool`, *optional*, defaults to `False`):        ...

[View in documentation](auto_factory.py_docs.md)

### `mapping_items`

Occurrences: 2

Context: ...eTrainedConfig], _LazyAutoMappingValue]]:         mapping_items = [             (                 self._load_attr...

[View in documentation](auto_factory.py_docs.md)

### `mapping_keys`

Occurrences: 2

Context: ...ys(self) -> list[type[PreTrainedConfig]]:         mapping_keys = [             self._load_attr_from_module(key, ...

[View in documentation](auto_factory.py_docs.md)

### `mapping_values`

Occurrences: 2

Context: ...ues(self) -> list[_LazyAutoMappingValue]:         mapping_values = [             self._load_attr_from_module(key, ...

[View in documentation](auto_factory.py_docs.md)

### `maybe_adapter_path`

Occurrences: 3

Context: ...     adapter_kwargs["token"] = token              maybe_adapter_path = find_adapter_config_file(                 pretr...

[View in documentation](auto_factory.py_docs.md)

### `method`

Occurrences: 6

Context: ...the [`~BaseAutoModelClass.from_pretrained`] class method or the [`~BaseAutoModelClass.from_config`] class ...

[View in documentation](auto_factory.py_docs.md)

### `methods`

Occurrences: 2

Context: ...f"`{self.__class__.__name__}.from_config(config)` methods."         )      @classmethod     def from_config...

[View in documentation](auto_factory.py_docs.md)

### `model_args`

Occurrences: 8

Context: ...ned`], e.g., `./my_model_directory/`.             model_args (additional positional arguments, *optional*):   ...

[View in documentation](auto_factory.py_docs.md)

### `model_class`

Occurrences: 38

Context: ...        repo_id = config.name_or_path             model_class = get_class_from_dynamic_module(class_ref, repo_i...

[View in documentation](auto_factory.py_docs.md)

### `model_class_with_generation_mixin`

Occurrences: 2

Context: ...te_in_class or has_custom_prepare_inputs:         model_class_with_generation_mixin = type(             model_class.__name__, (model_...

[View in documentation](auto_factory.py_docs.md)

### `model_mapping`

Occurrences: 10

Context: ...ue         ``` """   def _get_model_class(config, model_mapping):     supported_models = model_mapping[type(confi...

[View in documentation](auto_factory.py_docs.md)

### `model_name`

Occurrences: 4

Context: ...if model_type in self._model_mapping:             model_name = self._model_mapping[model_type]             ret...

[View in documentation](auto_factory.py_docs.md)

### `model_type`

Occurrences: 12

Context: ...el class to instantiate is selected based on the `model_type` property of the config object (either         pa...

[View in documentation](auto_factory.py_docs.md)

### `model_type_to_module_name`

Occurrences: 2

Context: ...ds, ) from .configuration_auto import AutoConfig, model_type_to_module_name, replace_list_option_in_docstrings   if is_torch_...

[View in documentation](auto_factory.py_docs.md)

### `model_types`

Occurrences: 2

Context: ... model types associated with this config.         model_types = [k for k, v in self._config_mapping.items() if ...

[View in documentation](auto_factory.py_docs.md)

### `module_name`

Occurrences: 5

Context: ...attr_from_module(self, model_type, attr):         module_name = model_type_to_module_name(model_type)         i...

[View in documentation](auto_factory.py_docs.md)

### `my_model_directory`

Occurrences: 1

Context: ...   [`~PreTrainedModel.save_pretrained`], e.g., `./my_model_directory/`.             model_args (additional positional ...

[View in documentation](auto_factory.py_docs.md)

### `name_or_path`

Occurrences: 1

Context: ...           else:                 repo_id = config.name_or_path             model_class = get_class_from_dynamic_...

[View in documentation](auto_factory.py_docs.md)

### `name_to_model`

Occurrences: 3

Context: ...st, tuple)):         return supported_models      name_to_model = {model.__name__: model for model in supported_m...

[View in documentation](auto_factory.py_docs.md)

### `num_channels`

Occurrences: 5

Context: ...ding_info=True` when loading from timm")          num_channels = kwargs.pop("num_channels", config.num_channels)...

[View in documentation](auto_factory.py_docs.md)

### `out_features`

Occurrences: 2

Context: ...g", TimmBackboneConfig())          if kwargs.get("out_features") is not None:             raise ValueError("Cann...

[View in documentation](auto_factory.py_docs.md)

### `out_indices`

Occurrences: 5

Context: ...ackbone", config.use_pretrained_backbone)         out_indices = kwargs.pop("out_indices", config.out_indices)  ...

[View in documentation](auto_factory.py_docs.md)

### `output_attentions`

Occurrences: 3

Context: ...d) and initiate the model (e.g.,                 `output_attentions=True`). Behaves differently depending on whether ...

[View in documentation](auto_factory.py_docs.md)

### `output_loading_info`

Occurrences: 3

Context: ...The proxies are used on each request.             output_loading_info(`bool`, *optional*, defaults to `False`):        ...

[View in documentation](auto_factory.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 3

Context: ...atible if it had its own `generate` and/or     # `prepare_inputs_for_generation` method.     has_custom_generate_in_class = hasat...

[View in documentation](auto_factory.py_docs.md)

### `pretrained_model_name_or_path`

Occurrences: 20

Context: ...her         passed as an argument or loaded from `pretrained_model_name_or_path` if possible), or when it's missing, by         f...

[View in documentation](auto_factory.py_docs.md)

### `quantization_config`

Occurrences: 7

Context: ...s.pop("dtype")             # to not overwrite the quantization_config if config has a quantization_config             i...

[View in documentation](auto_factory.py_docs.md)

### `register`

Occurrences: 8

Context: ...       if not has_local_code:                 cls.register(config.__class__, model_class, exist_ok=True)    ...

[View in documentation](auto_factory.py_docs.md)

### `register_for_auto_class`

Occurrences: 2

Context: ...class, exist_ok=True)                 model_class.register_for_auto_class(auto_class=cls)             _ = kwargs.pop("code_...

[View in documentation](auto_factory.py_docs.md)

### `replace_list_option_in_docstrings`

Occurrences: 3

Context: ...uto import AutoConfig, model_type_to_module_name, replace_list_option_in_docstrings   if is_torch_available():     from ...generation...

[View in documentation](auto_factory.py_docs.md)

### `repo_id`

Occurrences: 3

Context: ...            if "--" in class_ref:                 repo_id, class_ref = class_ref.split("--")             el...

[View in documentation](auto_factory.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...ailable,     is_torch_available,     logging,     requires_backends, ) from .configuration_auto import AutoConfig, mo...

[View in documentation](auto_factory.py_docs.md)

### `resolve_trust_remote_code`

Occurrences: 3

Context: ...odule_utils import get_class_from_dynamic_module, resolve_trust_remote_code from ...utils import (     CONFIG_NAME,     cache...

[View in documentation](auto_factory.py_docs.md)

### `resolved_config_file`

Occurrences: 2

Context: ...e commit hash as soon as possible                 resolved_config_file = cached_file(                     pretrained_mod...

[View in documentation](auto_factory.py_docs.md)

### `return_unused_kwargs`

Occurrences: 1

Context: ...   pretrained_model_name_or_path,                 return_unused_kwargs=True,                 code_revision=code_revision...

[View in documentation](auto_factory.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...ed using                       [`~PreTrainedModel.save_pretrained`], e.g., `./my_model_directory/`.             mod...

[View in documentation](auto_factory.py_docs.md)

### `saved`

Occurrences: 3

Context: ... A path to a *directory* containing model weights saved using                       [`~PreTrainedModel.sa...

[View in documentation](auto_factory.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 2

Context: ...ementation of the attention), `"sdpa"` (using [`F.scaled_dot_product_attention`](https://pytorch.org/docs/master/generated/torch...

[View in documentation](auto_factory.py_docs.md)

### `shortcut_placeholder`

Occurrences: 1

Context: ...ed_docstring = from_pretrained_docstring.replace("shortcut_placeholder", shortcut)     from_pretrained.__doc__ = from_pr...

[View in documentation](auto_factory.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...nfig.json* is found in the directory.             state_dict (*dict[str, torch.Tensor]*, *optional*):         ...

[View in documentation](auto_factory.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...            if model_class.config_class == config.sub_configs.get("text_config", None):                 config ...

[View in documentation](auto_factory.py_docs.md)

### `supported_models`

Occurrences: 5

Context: ... def _get_model_class(config, model_mapping):     supported_models = model_mapping[type(config)]     if not isinstan...

[View in documentation](auto_factory.py_docs.md)

### `text_config`

Occurrences: 1

Context: ...del_class.config_class == config.sub_configs.get("text_config", None):                 config = config.get_text...

[View in documentation](auto_factory.py_docs.md)

### `that`

Occurrences: 8

Context: ...DOCSTRING = """     This is a generic model class that will be instantiated as one of the model classes ...

[View in documentation](auto_factory.py_docs.md)

### `timm`

Occurrences: 3

Context: ...args):         requires_backends(cls, ["vision", "timm"])         from ...models.timm_backbone import Ti...

[View in documentation](auto_factory.py_docs.md)

### `timm_backbone`

Occurrences: 1

Context: ...s(cls, ["vision", "timm"])         from ...models.timm_backbone import TimmBackboneConfig          config = kwarg...

[View in documentation](auto_factory.py_docs.md)

### `torch_dtype`

Occurrences: 5

Context: ... values are acceptable             if kwargs.get("torch_dtype") == "auto":                 _ = kwargs.pop("torc...

[View in documentation](auto_factory.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...    Examples:          ```python         >>> from transformers import AutoConfig, BaseAutoModelClass          >>...

[View in documentation](auto_factory.py_docs.md)

### `transformers_module`

Occurrences: 5

Context: ...ry to grab the     # object at the top level.     transformers_module = importlib.import_module("transformers")      if...

[View in documentation](auto_factory.py_docs.md)

### `trust_remote_code`

Occurrences: 15

Context: ...           identifier allowed by git.             trust_remote_code (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](auto_factory.py_docs.md)

### `typing`

Occurrences: 1

Context: ...redDict from collections.abc import Iterator from typing import Any, TypeVar, Union  from ...configuration...

[View in documentation](auto_factory.py_docs.md)

### `upstream_repo`

Occurrences: 8

Context: ...            if "--" in class_ref:                 upstream_repo = class_ref.split("--")[0]             else:     ...

[View in documentation](auto_factory.py_docs.md)

### `use_model_types`

Occurrences: 1

Context: ...ption_in_docstrings(model_mapping._model_mapping, use_model_types=False)(from_config)     cls.from_config = classme...

[View in documentation](auto_factory.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 5

Context: ...op("features_only", config.features_only)         use_pretrained_backbone = kwargs.pop("use_pretrained_backbone", config.us...

[View in documentation](auto_factory.py_docs.md)

### `use_timm_backbone`

Occurrences: 3

Context: ...del_name_or_path, *model_args, **kwargs):         use_timm_backbone = kwargs.pop("use_timm_backbone", False)         ...

[View in documentation](auto_factory.py_docs.md)

### `values`

Occurrences: 5

Context: ...in the context of the config object - torch.dtype values are acceptable             if kwargs.get("torch_d...

[View in documentation](auto_factory.py_docs.md)

### `with`

Occurrences: 16

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](auto_factory.py_docs.md)

