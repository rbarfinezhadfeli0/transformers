# Keywords: peft.py

**File**: `src/transformers/integrations/peft.py`
**Keywords extracted**: 112

---

## Keyword Index

### `BaseTunerLayer`

Occurrences: 10

Context: ...  )          from peft.tuners.tuners_utils import BaseTunerLayer         from peft.utils import ModulesToSaveWrapp...

[View in documentation](peft.py_docs.md)

### `DownloadKwargs`

Occurrences: 2

Context: ...available,     logging, ) from ..utils.hub import DownloadKwargs   if is_torch_available():     import torch  if i...

[View in documentation](peft.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](peft.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...    if not is_peft_available():             raise ImportError("PEFT is not available. Please install PEFT to us...

[View in documentation](peft.py_docs.md)

### `ModulesToSaveWrapper`

Occurrences: 6

Context: ...ort BaseTunerLayer         from peft.utils import ModulesToSaveWrapper          _adapters_has_been_set = False          ...

[View in documentation](peft.py_docs.md)

### `PathLike`

Occurrences: 2

Context: ...f unset.             offload_folder (`str` or `os.PathLike`, `optional`):                 If the `device_map...

[View in documentation](peft.py_docs.md)

### `PeftAdapterMixin`

Occurrences: 1

Context: ..._vl",     "videollava",     "vipllava", ]   class PeftAdapterMixin:     """     A class containing all functions for...

[View in documentation](peft.py_docs.md)

### `PeftConfig`

Occurrences: 6

Context: ...    adapter_kwargs = {}          from peft import PeftConfig, inject_adapter_in_model, load_peft_weights      ...

[View in documentation](peft.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...ce(adapter_config, PeftConfig):             raise TypeError(f"adapter_config should be an instance of PeftCon...

[View in documentation](peft.py_docs.md)

### `ValueError`

Occurrences: 16

Context: ...mem_usage             else:                 raise ValueError(                     "The version of PEFT you are...

[View in documentation](peft.py_docs.md)

### `_dispatch_accelerate_model`

Occurrences: 2

Context: ...elf.peft_config) == 1         ):             self._dispatch_accelerate_model(                 device_map=device_map,          ...

[View in documentation](peft.py_docs.md)

### `accelerate`

Occurrences: 9

Context: ...ort torch  if is_accelerate_available():     from accelerate import dispatch_model     from accelerate.utils i...

[View in documentation](peft.py_docs.md)

### `accelerate.utils`

Occurrences: 1

Context: ...   from accelerate import dispatch_model     from accelerate.utils import get_balanced_memory, infer_auto_device_map...

[View in documentation](peft.py_docs.md)

### `active_adapter`

Occurrences: 3

Context: ...                 else:                     module.active_adapter = adapter_name                 _adapters_has_been...

[View in documentation](peft.py_docs.md)

### `active_adapters`

Occurrences: 7

Context: ...         module.disable_adapters = False      def active_adapters(self) -> list[str]:         """         If you ar...

[View in documentation](peft.py_docs.md)

### `adapter_config`

Occurrences: 7

Context: ...d_index,             )      def add_adapter(self, adapter_config, adapter_name: Optional[str] = None) -> None:    ...

[View in documentation](peft.py_docs.md)

### `adapter_config_file`

Occurrences: 2

Context: ...en")          if peft_config is None:             adapter_config_file = find_adapter_config_file(                 peft_...

[View in documentation](peft.py_docs.md)

### `adapter_kwargs`

Occurrences: 26

Context: ...alse,         is_trainable: bool = False,         adapter_kwargs: Optional[dict[str, Any]] = None,     ) -> None: ...

[View in documentation](peft.py_docs.md)

### `adapter_name`

Occurrences: 42

Context: ...     peft_model_id: Optional[str] = None,         adapter_name: Optional[str] = None,         revision: Optional...

[View in documentation](peft.py_docs.md)

### `adapter_names`

Occurrences: 8

Context: ...l_kwargs,         )      def delete_adapter(self, adapter_names: Union[list[str], str]) -> None:         """     ...

[View in documentation](peft.py_docs.md)

### `adapter_state_dict`

Occurrences: 8

Context: ..._config: Optional[dict[str, Any]] = None,         adapter_state_dict: Optional[dict[str, "torch.Tensor"]] = None,     ...

[View in documentation](peft.py_docs.md)

### `add_adapter`

Occurrences: 1

Context: ...fload_index=offload_index,             )      def add_adapter(self, adapter_config, adapter_name: Optional[str]...

[View in documentation](peft.py_docs.md)

### `allowed_name`

Occurrences: 2

Context: ... else None         if key_mapping is None and any(allowed_name in self.__class__.__name__.lower() for allowed_na...

[View in documentation](peft.py_docs.md)

### `base_model`

Occurrences: 1

Context: ...ocessed_adapter_state_dict = {}         prefix = "base_model.model."         for key, value in adapter_state_d...

[View in documentation](peft.py_docs.md)

### `base_model_name_or_path`

Occurrences: 2

Context: ...0/src/peft/mapping.py#L100         adapter_config.base_model_name_or_path = self.__dict__.get("name_or_path", None)        ...

[View in documentation](peft.py_docs.md)

### `big_modeling`

Occurrences: 2

Context: ...ttps://hf.co/docs/accelerate/main/en/usage_guides/big_modeling#designing-a-device-map).             max_memory (...

[View in documentation](peft.py_docs.md)

### `cache_dir`

Occurrences: 4

Context: ...ame_or_path,             CONFIG_NAME,             cache_dir=download_kwargs.get("cache_dir"),             for...

[View in documentation](peft.py_docs.md)

### `cached_file`

Occurrences: 2

Context: ...rsion  from ..utils import (     CONFIG_NAME,     cached_file,     check_peft_version,     extract_commit_hash,...

[View in documentation](peft.py_docs.md)

### `check_peft_version`

Occurrences: 9

Context: ...ls import (     CONFIG_NAME,     cached_file,     check_peft_version,     extract_commit_hash,     find_adapter_config...

[View in documentation](peft.py_docs.md)

### `commit_hash`

Occurrences: 3

Context: ..._kwargs.get("token")      if download_kwargs.get("commit_hash") is None:         resolved_config_file = cached_...

[View in documentation](peft.py_docs.md)

### `containing`

Occurrences: 1

Context: ..., ]   class PeftAdapterMixin:     """     A class containing all functions for loading and using adapters weig...

[View in documentation](peft.py_docs.md)

### `delete_adapter`

Occurrences: 6

Context: ...      **dispatch_model_kwargs,         )      def delete_adapter(self, adapter_names: Union[list[str], str]) -> No...

[View in documentation](peft.py_docs.md)

### `device_map`

Occurrences: 21

Context: ...one,         token: Optional[str] = None,         device_map: str = "auto",         max_memory: Optional[str] ...

[View in documentation](peft.py_docs.md)

### `disable_adapters`

Occurrences: 3

Context: ...l that supports adapters."             )      def disable_adapters(self) -> None:         r"""         If you are no...

[View in documentation](peft.py_docs.md)

### `dispatch_model`

Occurrences: 5

Context: ...ccelerate_available():     from accelerate import dispatch_model     from accelerate.utils import get_balanced_mem...

[View in documentation](peft.py_docs.md)

### `dispatch_model_kwargs`

Occurrences: 3

Context: ...erate.dispatch_model` method.         """         dispatch_model_kwargs = {}         # Safety checker for previous `accel...

[View in documentation](peft.py_docs.md)

### `download_kwargs`

Occurrences: 17

Context: ..._adapters(     pretrained_model_name_or_path,     download_kwargs: DownloadKwargs,     **adapter_kwargs, ):     if ...

[View in documentation](peft.py_docs.md)

### `enable_adapters`

Occurrences: 7

Context: ...       # The recent version of PEFT need to call `enable_adapters` instead                 if hasattr(module, "enab...

[View in documentation](peft.py_docs.md)

### `err_msg`

Occurrences: 5

Context: ...    if incompatible_keys is not None:             err_msg = ""             origin_name = peft_model_id if p...

[View in documentation](peft.py_docs.md)

### `extract_commit_hash`

Occurrences: 2

Context: ...AME,     cached_file,     check_peft_version,     extract_commit_hash,     find_adapter_config_file,     is_accelerate_...

[View in documentation](peft.py_docs.md)

### `file`

Occurrences: 4

Context: ...rsion 2.0 (the "License"); # you may not use this file except in compliance with the License. # You may ...

[View in documentation](peft.py_docs.md)

### `find_adapter_config_file`

Occurrences: 4

Context: ... check_peft_version,     extract_commit_hash,     find_adapter_config_file,     is_accelerate_available,     is_peft_availab...

[View in documentation](peft.py_docs.md)

### `force_download`

Occurrences: 4

Context: ...dir=download_kwargs.get("cache_dir"),             force_download=bool(download_kwargs.get("force_download", False)...

[View in documentation](peft.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...Additional keyword arguments passed along to the `from_pretrained` method of the adapter config and                ...

[View in documentation](peft.py_docs.md)

### `get_adapter_state_dict`

Occurrences: 1

Context: ...dapters]          return active_adapters      def get_adapter_state_dict(self, adapter_name: Optional[str] = None, state_d...

[View in documentation](peft.py_docs.md)

### `get_balanced_memory`

Occurrences: 2

Context: ...t dispatch_model     from accelerate.utils import get_balanced_memory, infer_auto_device_map  # Minimum PEFT version su...

[View in documentation](peft.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ion MIN_PEFT_VERSION = "0.5.0"   logger = logging.get_logger(__name__)   # DO NOT MODIFY, KEPT FOR BC ONLY VLM...

[View in documentation](peft.py_docs.md)

### `get_peft_model_state_dict`

Occurrences: 2

Context: ...oad an adapter first.")          from peft import get_peft_model_state_dict          if adapter_name is None:             ada...

[View in documentation](peft.py_docs.md)

### `has_modules_to_save`

Occurrences: 3

Context: ...ft.utils import ModulesToSaveWrapper              has_modules_to_save = False             for module in model.modules()...

[View in documentation](peft.py_docs.md)

### `hf_device_map`

Occurrences: 4

Context: ...       device = self.device if not hasattr(self, "hf_device_map") else list(self.hf_device_map.values())[0]      ...

[View in documentation](peft.py_docs.md)

### `importlib.metadata`

Occurrences: 3

Context: ...ions and # limitations under the License.  import importlib.metadata import inspect import json import os import re fr...

[View in documentation](peft.py_docs.md)

### `incompatible_keys`

Occurrences: 6

Context: ...w_key] = value          # Load state dict         incompatible_keys = set_peft_model_state_dict(             self, pr...

[View in documentation](peft.py_docs.md)

### `infer_auto_device_map`

Occurrences: 2

Context: ...from accelerate.utils import get_balanced_memory, infer_auto_device_map  # Minimum PEFT version supported for the integra...

[View in documentation](peft.py_docs.md)

### `inference_mode`

Occurrences: 2

Context: ...ter_kwargs,             )             peft_config.inference_mode = not is_trainable         # TODO: WE NEED TOO AP...

[View in documentation](peft.py_docs.md)

### `inject_adapter_in_model`

Occurrences: 4

Context: ...kwargs = {}          from peft import PeftConfig, inject_adapter_in_model, load_peft_weights         from peft.utils import...

[View in documentation](peft.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...er the License.  import importlib.metadata import inspect import json import os import re from typing impor...

[View in documentation](peft.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ...ct_commit_hash,     find_adapter_config_file,     is_accelerate_available,     is_peft_available,     is_torch_available,  ...

[View in documentation](peft.py_docs.md)

### `is_peft_available`

Occurrences: 3

Context: ...ter_config_file,     is_accelerate_available,     is_peft_available,     is_torch_available,     logging, ) from ..ut...

[View in documentation](peft.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ..._accelerate_available,     is_peft_available,     is_torch_available,     logging, ) from ..utils.hub import DownloadK...

[View in documentation](peft.py_docs.md)

### `is_trainable`

Occurrences: 3

Context: ...         low_cpu_mem_usage: bool = False,         is_trainable: bool = False,         adapter_kwargs: Optional[d...

[View in documentation](peft.py_docs.md)

### `json`

Occurrences: 2

Context: ...  import importlib.metadata import inspect import json import os import re from typing import Any, Optio...

[View in documentation](peft.py_docs.md)

### `key_mapping`

Occurrences: 6

Context: ...rom v0.13.0         peft_load_kwargs = {}         key_mapping = adapter_kwargs.pop("key_mapping", None) if adap...

[View in documentation](peft.py_docs.md)

### `load_adapter`

Occurrences: 1

Context: ... """      _hf_peft_config_loaded = False      def load_adapter(         self,         peft_model_id: Optional[st...

[View in documentation](peft.py_docs.md)

### `load_peft_weights`

Occurrences: 2

Context: ... peft import PeftConfig, inject_adapter_in_model, load_peft_weights         from peft.utils import set_peft_model_sta...

[View in documentation](peft.py_docs.md)

### `local_files_only`

Occurrences: 4

Context: ...oxies=download_kwargs.get("proxies"),             local_files_only=bool(download_kwargs.get("local_files_only", Fals...

[View in documentation](peft.py_docs.md)

### `lora_missing_keys`

Occurrences: 3

Context: ...ing base model keys are expected.                 lora_missing_keys = [k for k in missing_keys if "lora_" in k and ad...

[View in documentation](peft.py_docs.md)

### `low_cpu_mem_usage`

Occurrences: 7

Context: ...tional[dict[str, "torch.Tensor"]] = None,         low_cpu_mem_usage: bool = False,         is_trainable: bool = False...

[View in documentation](peft.py_docs.md)

### `low_zero`

Occurrences: 1

Context: ..._classes=no_split_module_classes,                 low_zero=(device_map == "balanced_low_0"),             )  ...

[View in documentation](peft.py_docs.md)

### `max_memory`

Occurrences: 11

Context: ...= None,         device_map: str = "auto",         max_memory: Optional[str] = None,         offload_folder: Op...

[View in documentation](peft.py_docs.md)

### `maybe_load_adapters`

Occurrences: 1

Context: ...        self._hf_peft_config_loaded = False   def maybe_load_adapters(     pretrained_model_name_or_path,     download_...

[View in documentation](peft.py_docs.md)

### `min_version`

Occurrences: 8

Context: ...e` method.         """         check_peft_version(min_version=MIN_PEFT_VERSION)          # peft only supports l...

[View in documentation](peft.py_docs.md)

### `min_version_delete_adapter`

Occurrences: 3

Context: ...eft_version(min_version=MIN_PEFT_VERSION)         min_version_delete_adapter = "0.18.0"          if not self._hf_peft_config_l...

[View in documentation](peft.py_docs.md)

### `min_version_lcmu`

Occurrences: 3

Context: ...mapping         if low_cpu_mem_usage:             min_version_lcmu = "0.13.0"             if version.parse(importlib...

[View in documentation](peft.py_docs.md)

### `missing_adapters`

Occurrences: 3

Context: ...l adapter names are present in the config         missing_adapters = [name for name in adapter_names if name not in ...

[View in documentation](peft.py_docs.md)

### `missing_keys`

Occurrences: 4

Context: ...            # Check for missing keys.             missing_keys = getattr(incompatible_keys, "missing_keys", None...

[View in documentation](peft.py_docs.md)

### `modules_to_save`

Occurrences: 1

Context: ...                    "The deleted adapter contains modules_to_save, which could not be deleted. For this to work, PE...

[View in documentation](peft.py_docs.md)

### `n_replace`

Occurrences: 2

Context: ...key_mapping.items():                     new_key, n_replace = re.subn(pattern, replacement, new_key)         ...

[View in documentation](peft.py_docs.md)

### `name_or_path`

Occurrences: 1

Context: ...nfig.base_model_name_or_path = self.__dict__.get("name_or_path", None)         inject_adapter_in_model(adapter_c...

[View in documentation](peft.py_docs.md)

### `named_modules`

Occurrences: 4

Context: ...s_been_set = False          for _, module in self.named_modules():             if isinstance(module, (BaseTunerLa...

[View in documentation](peft.py_docs.md)

### `new_key`

Occurrences: 5

Context: ...       if key.startswith(prefix):                 new_key = key[len(prefix) :]             else:           ...

[View in documentation](peft.py_docs.md)

### `no_split_module_classes`

Occurrences: 5

Context: ..._kwargs["offload_index"] = offload_index          no_split_module_classes = self._no_split_modules          if device_map !...

[View in documentation](peft.py_docs.md)

### `offload_dir`

Occurrences: 1

Context: ...f,             device_map=device_map,             offload_dir=offload_folder,             **dispatch_model_kwar...

[View in documentation](peft.py_docs.md)

### `offload_folder`

Occurrences: 7

Context: ...        max_memory: Optional[str] = None,         offload_folder: Optional[str] = None,         offload_index: Opt...

[View in documentation](peft.py_docs.md)

### `offload_index`

Occurrences: 12

Context: ...    offload_folder: Optional[str] = None,         offload_index: Optional[int] = None,         peft_config: Optio...

[View in documentation](peft.py_docs.md)

### `old_delete_adapter`

Occurrences: 2

Context: ... support for PEFT < 0.18.0 is dropped         def old_delete_adapter(model, adapter_name, prefix=None):             fr...

[View in documentation](peft.py_docs.md)

### `origin_name`

Occurrences: 3

Context: ...is not None:             err_msg = ""             origin_name = peft_model_id if peft_model_id is not None else...

[View in documentation](peft.py_docs.md)

### `packaging`

Occurrences: 1

Context: ... re from typing import Any, Optional, Union  from packaging import version  from ..utils import (     CONFIG_...

[View in documentation](peft.py_docs.md)

### `peft`

Occurrences: 28

Context: ... of PEFT     library: https://huggingface.co/docs/peft/index      Currently supported PEFT methods are a...

[View in documentation](peft.py_docs.md)

### `peft.functional`

Occurrences: 1

Context: ...rse(min_version_delete_adapter):             from peft.functional import delete_adapter         else:             d...

[View in documentation](peft.py_docs.md)

### `peft.tuners.tuners_utils`

Occurrences: 5

Context: ...peft_config.keys())}"             )          from peft.tuners.tuners_utils import BaseTunerLayer         from peft.utils imp...

[View in documentation](peft.py_docs.md)

### `peft.utils`

Occurrences: 4

Context: ..._adapter_in_model, load_peft_weights         from peft.utils import set_peft_model_state_dict          if self...

[View in documentation](peft.py_docs.md)

### `peft_config`

Occurrences: 22

Context: ...     offload_index: Optional[int] = None,         peft_config: Optional[dict[str, Any]] = None,         adapter...

[View in documentation](peft.py_docs.md)

### `peft_load_kwargs`

Occurrences: 4

Context: ...s low_cpu_mem_usage starting from v0.13.0         peft_load_kwargs = {}         key_mapping = adapter_kwargs.pop("ke...

[View in documentation](peft.py_docs.md)

### `peft_model_id`

Occurrences: 11

Context: ...alse      def load_adapter(         self,         peft_model_id: Optional[str] = None,         adapter_name: Opti...

[View in documentation](peft.py_docs.md)

### `peft_type`

Occurrences: 1

Context: ...    prefixes = [f"{self.peft_config[adapter_name].peft_type.value.lower()}_" for adapter_name in adapter_name...

[View in documentation](peft.py_docs.md)

### `pr_number`

Occurrences: 1

Context: ...made on the Hub, you can pass `revision="refs/pr/<pr_number>"`.              token (`str`, `optional`):      ...

[View in documentation](peft.py_docs.md)

### `pretrained_model_name_or_path`

Occurrences: 8

Context: ...fig_loaded = False   def maybe_load_adapters(     pretrained_model_name_or_path,     download_kwargs: DownloadKwargs,     **adapt...

[View in documentation](peft.py_docs.md)

### `processed_adapter_state_dict`

Occurrences: 3

Context: ...ded prefixes - for backward compatibility         processed_adapter_state_dict = {}         prefix = "base_model.model."        ...

[View in documentation](peft.py_docs.md)

### `resolved_config_file`

Occurrences: 2

Context: ...wnload_kwargs.get("commit_hash") is None:         resolved_config_file = cached_file(             pretrained_model_name_...

[View in documentation](peft.py_docs.md)

### `set_adapter`

Occurrences: 5

Context: ...tomatically activated. To activate it, use `model.set_adapter`.          Args:             adapter_config (`~pe...

[View in documentation](peft.py_docs.md)

### `set_peft_model_state_dict`

Occurrences: 2

Context: ... load_peft_weights         from peft.utils import set_peft_model_state_dict          if self._hf_peft_config_loaded and adapt...

[View in documentation](peft.py_docs.md)

### `state_dict`

Occurrences: 7

Context: ...ivate all adapters from the model.     - Get the `state_dict` of the active adapter.     """      _hf_peft_con...

[View in documentation](peft.py_docs.md)

### `token_from_adapter_kwargs`

Occurrences: 2

Context: ...pter_kwargs.pop("_adapter_model_path", None)      token_from_adapter_kwargs = adapter_kwargs.pop("token", None)      if _adap...

[View in documentation](peft.py_docs.md)

### `torch`

Occurrences: 10

Context: ...nloadKwargs   if is_torch_available():     import torch  if is_accelerate_available():     from accelerat...

[View in documentation](peft.py_docs.md)

### `tuners_utils`

Occurrences: 5

Context: ...keys())}"             )          from peft.tuners.tuners_utils import BaseTunerLayer         from peft.utils imp...

[View in documentation](peft.py_docs.md)

### `typing`

Occurrences: 1

Context: ...port inspect import json import os import re from typing import Any, Optional, Union  from packaging impor...

[View in documentation](peft.py_docs.md)

### `unexpected_keys`

Occurrences: 3

Context: ... keys.             if hasattr(incompatible_keys, "unexpected_keys") and len(incompatible_keys.unexpected_keys) > 0:...

[View in documentation](peft.py_docs.md)

### `usage_guides`

Occurrences: 2

Context: ...       map](https://hf.co/docs/accelerate/main/en/usage_guides/big_modeling#designing-a-device-map).            ...

[View in documentation](peft.py_docs.md)

### `v0.13.0`

Occurrences: 1

Context: ...eft only supports low_cpu_mem_usage starting from v0.13.0         peft_load_kwargs = {}         key_mapping...

[View in documentation](peft.py_docs.md)

### `version`

Occurrences: 18

Context: ...mport Any, Optional, Union  from packaging import version  from ..utils import (     CONFIG_NAME,     cache...

[View in documentation](peft.py_docs.md)

