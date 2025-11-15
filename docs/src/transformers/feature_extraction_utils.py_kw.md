# Keywords: feature_extraction_utils.py

**File**: `src/transformers/feature_extraction_utils.py`
**Keywords extracted**: 130

---

## Keyword Index

### `AssertionError`

Occurrences: 1

Context: ...os.path.isfile(save_directory):             raise AssertionError(f"Provided path ({save_directory}) should be a di...

[View in documentation](feature_extraction_utils.py_docs.md)

### `AttributeError`

Occurrences: 2

Context: ...[item]         except KeyError:             raise AttributeError      def __getstate__(self):         return {"dat...

[View in documentation](feature_extraction_utils.py_docs.md)

### `AutoFeatureExtractor`

Occurrences: 4

Context: ...     def register_for_auto_class(cls, auto_class="AutoFeatureExtractor"):         """         Register this class with a...

[View in documentation](feature_extraction_utils.py_docs.md)

### `BatchFeature`

Occurrences: 5

Context: ...torType", bound="FeatureExtractionMixin")   class BatchFeature(UserDict):     r"""     Holds the output of the [...

[View in documentation](feature_extraction_utils.py_docs.md)

### `FeatureExtractionMixin`

Occurrences: 22

Context: ...ype of feature extractor class that inherits from FeatureExtractionMixin SpecificFeatureExtractorType = TypeVar("SpecificF...

[View in documentation](feature_extraction_utils.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ...d issues with tokenizers casting `LongTensor` to `FloatTensor`         def maybe_to(v):             # check if ...

[View in documentation](feature_extraction_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](feature_extraction_utils.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...f not is_torch_available():                 raise ImportError("Unable to convert output to PyTorch tensors form...

[View in documentation](feature_extraction_utils.py_docs.md)

### `KeyError`

Occurrences: 2

Context: ...n self.data[item]         else:             raise KeyError("Indexing with integers is not available when usi...

[View in documentation](feature_extraction_utils.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ... tensors to avoid issues with tokenizers casting `LongTensor` to `FloatTensor`         def maybe_to(v):       ...

[View in documentation](feature_extraction_utils.py_docs.md)

### `PathLike`

Occurrences: 12

Context: ...     pretrained_model_name_or_path: Union[str, os.PathLike],         cache_dir: Optional[Union[str, os.PathL...

[View in documentation](feature_extraction_utils.py_docs.md)

### `PreTrainedFeatureExtractor`

Occurrences: 1

Context: ...xtractor   logger = logging.get_logger(__name__)  PreTrainedFeatureExtractor = Union["SequenceFeatureExtractor"]  # type hinti...

[View in documentation](feature_extraction_utils.py_docs.md)

### `PushToHubMixin`

Occurrences: 3

Context: ...  FEATURE_EXTRACTOR_NAME,     PROCESSOR_NAME,     PushToHubMixin,     TensorType,     copy_func,     download_url,...

[View in documentation](feature_extraction_utils.py_docs.md)

### `PyTorch`

Occurrences: 4

Context: ...sor_type here to convert the lists of integers in PyTorch/Numpy Tensors at             initialization.     ...

[View in documentation](feature_extraction_utils.py_docs.md)

### `SequenceFeatureExtractor`

Occurrences: 5

Context: ...   from .feature_extraction_sequence_utils import SequenceFeatureExtractor   logger = logging.get_logger(__name__)  PreTrain...

[View in documentation](feature_extraction_utils.py_docs.md)

### `SpecificFeatureExtractorType`

Occurrences: 4

Context: ...r class that inherits from FeatureExtractionMixin SpecificFeatureExtractorType = TypeVar("SpecificFeatureExtractorType", bound="...

[View in documentation](feature_extraction_utils.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...om collections import UserDict from typing import TYPE_CHECKING, Any, Optional, TypeVar, Union  import numpy as n...

[View in documentation](feature_extraction_utils.py_docs.md)

### `TensorType`

Occurrences: 11

Context: ...NAME,     PROCESSOR_NAME,     PushToHubMixin,     TensorType,     copy_func,     download_url,     is_numpy_ar...

[View in documentation](feature_extraction_utils.py_docs.md)

### `TypeVar`

Occurrences: 2

Context: ... from typing import TYPE_CHECKING, Any, Optional, TypeVar, Union  import numpy as np  from .dynamic_module_...

[View in documentation](feature_extraction_utils.py_docs.md)

### `UserDict`

Occurrences: 2

Context: ...opy import json import os from collections import UserDict from typing import TYPE_CHECKING, Any, Optional, ...

[View in documentation](feature_extraction_utils.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...= "overflowing_values":                     raise ValueError("Unable to create tensor returning overflowing va...

[View in documentation](feature_extraction_utils.py_docs.md)

### `__getattr__`

Occurrences: 1

Context: ... using Python based feature extractors")      def __getattr__(self, item: str):         try:             return...

[View in documentation](feature_extraction_utils.py_docs.md)

### `__getitem__`

Occurrences: 1

Context: ...vert_to_tensors(tensor_type=tensor_type)      def __getitem__(self, item: str) -> Any:         """         If t...

[View in documentation](feature_extraction_utils.py_docs.md)

### `__getstate__`

Occurrences: 1

Context: ...yError:             raise AttributeError      def __getstate__(self):         return {"data": self.data}      de...

[View in documentation](feature_extraction_utils.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...s at             initialization.     """      def __init__(self, data: Optional[dict[str, Any]] = None, tens...

[View in documentation](feature_extraction_utils.py_docs.md)

### `__repr__`

Occurrences: 1

Context: ...     writer.write(self.to_json_string())      def __repr__(self):         return f"{self.__class__.__name__}...

[View in documentation](feature_extraction_utils.py_docs.md)

### `__setstate__`

Occurrences: 1

Context: ...elf):         return {"data": self.data}      def __setstate__(self, state):         if "data" in state:        ...

[View in documentation](feature_extraction_utils.py_docs.md)

### `_get_is_as_tensor_fns`

Occurrences: 2

Context: ...e:             self.data = state["data"]      def _get_is_as_tensor_fns(self, tensor_type: Optional[Union[str, TensorType...

[View in documentation](feature_extraction_utils.py_docs.md)

### `_set_processor_class`

Occurrences: 1

Context: ...} for {self}")                 raise err      def _set_processor_class(self, processor_class: str):         """Sets proc...

[View in documentation](feature_extraction_utils.py_docs.md)

### `as_tensor`

Occurrences: 6

Context: ...lled.")             import torch              def as_tensor(value):                 if isinstance(value, (lis...

[View in documentation](feature_extraction_utils.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...ned by the __call__/pad methods ('input_values', 'attention_mask',             etc.).         tensor_type (`Union[...

[View in documentation](feature_extraction_utils.py_docs.md)

### `audio_processor`

Occurrences: 2

Context: ...     if "feature_extractor" in processor_dict or "audio_processor" in processor_dict:                 feature_extra...

[View in documentation](feature_extraction_utils.py_docs.md)

### `auto_class`

Occurrences: 8

Context: ...@classmethod     def register_for_auto_class(cls, auto_class="AutoFeatureExtractor"):         """         Regi...

[View in documentation](feature_extraction_utils.py_docs.md)

### `auto_module`

Occurrences: 2

Context: ...ame__          import transformers.models.auto as auto_module          if not hasattr(auto_module, auto_class):...

[View in documentation](feature_extraction_utils.py_docs.md)

### `cache`

Occurrences: 5

Context: ... should be cached if the                 standard cache should not be used.             force_download (`...

[View in documentation](feature_extraction_utils.py_docs.md)

### `cache_dir`

Occurrences: 10

Context: ...el_name_or_path: Union[str, os.PathLike],         cache_dir: Optional[Union[str, os.PathLike]] = None,       ...

[View in documentation](feature_extraction_utils.py_docs.md)

### `cached_file`

Occurrences: 4

Context: ...    safe_load_json_file, ) from .utils.hub import cached_file   if TYPE_CHECKING:     from .feature_extraction_...

[View in documentation](feature_extraction_utils.py_docs.md)

### `collections`

Occurrences: 1

Context: ...tors. """  import copy import json import os from collections import UserDict from typing import TYPE_CHECKING,...

[View in documentation](feature_extraction_utils.py_docs.md)

### `commit_message`

Occurrences: 4

Context: ...ist_ok=True)          if push_to_hub:             commit_message = kwargs.pop("commit_message", None)             ...

[View in documentation](feature_extraction_utils.py_docs.md)

### `convert_to_tensors`

Occurrences: 2

Context: ...one):         super().__init__(data)         self.convert_to_tensors(tensor_type=tensor_type)      def __getitem__(sel...

[View in documentation](feature_extraction_utils.py_docs.md)

### `copy`

Occurrences: 4

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](feature_extraction_utils.py_docs.md)

### `copy_func`

Occurrences: 2

Context: ...SOR_NAME,     PushToHubMixin,     TensorType,     copy_func,     download_url,     is_numpy_array,     is_off...

[View in documentation](feature_extraction_utils.py_docs.md)

### `custom_object_save`

Occurrences: 2

Context: ...rt numpy as np  from .dynamic_module_utils import custom_object_save from .utils import (     FEATURE_EXTRACTOR_NAME, ...

[View in documentation](feature_extraction_utils.py_docs.md)

### `download_url`

Occurrences: 2

Context: ...ushToHubMixin,     TensorType,     copy_func,     download_url,     is_numpy_array,     is_offline_mode,     is_...

[View in documentation](feature_extraction_utils.py_docs.md)

### `dynamic_module_utils`

Occurrences: 1

Context: ...tional, TypeVar, Union  import numpy as np  from .dynamic_module_utils import custom_object_save from .utils import (   ...

[View in documentation](feature_extraction_utils.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...not a file")          os.makedirs(save_directory, exist_ok=True)          if push_to_hub:             commit...

[View in documentation](feature_extraction_utils.py_docs.md)

### `feature_extraction_config`

Occurrences: 1

Context: ...acebook/wav2vec2-base-960h"         )  # Download feature_extraction_config from huggingface.co and cache.         feature_ex...

[View in documentation](feature_extraction_utils.py_docs.md)

### `feature_extraction_sequence_utils`

Occurrences: 1

Context: ... import cached_file   if TYPE_CHECKING:     from .feature_extraction_sequence_utils import SequenceFeatureExtractor   logger = loggin...

[View in documentation](feature_extraction_utils.py_docs.md)

### `feature_extraction_utils`

Occurrences: 10

Context: ...pe:         r"""         Instantiate a type of [`~feature_extraction_utils.FeatureExtractionMixin`] from a feature extractor...

[View in documentation](feature_extraction_utils.py_docs.md)

### `feature_extractor`

Occurrences: 23

Context: ...       - a string, the *model id* of a pretrained feature_extractor hosted inside a model repo on                   h...

[View in documentation](feature_extraction_utils.py_docs.md)

### `feature_extractor_dict`

Occurrences: 15

Context: ...one:             kwargs["token"] = token          feature_extractor_dict, kwargs = cls.get_feature_extractor_dict(pretrain...

[View in documentation](feature_extraction_utils.py_docs.md)

### `feature_extractor_file`

Occurrences: 6

Context: ...isdir(pretrained_model_name_or_path):             feature_extractor_file = os.path.join(pretrained_model_name_or_path, FEA...

[View in documentation](feature_extraction_utils.py_docs.md)

### `feature_extractor_type`

Occurrences: 1

Context: ...ut = copy.deepcopy(self.__dict__)         output["feature_extractor_type"] = self.__class__.__name__         if "mel_filte...

[View in documentation](feature_extraction_utils.py_docs.md)

### `file_type`

Occurrences: 1

Context: ....pop("_from_auto", False)          user_agent = {"file_type": "feature extractor", "from_auto_class": from_au...

[View in documentation](feature_extraction_utils.py_docs.md)

### `files_timestamps`

Occurrences: 2

Context: ... self._create_repo(repo_id, **kwargs)             files_timestamps = self._get_files_timestamps(save_directory)     ...

[View in documentation](feature_extraction_utils.py_docs.md)

### `force_download`

Occurrences: 10

Context: ...Optional[Union[str, os.PathLike]] = None,         force_download: bool = False,         local_files_only: bool = F...

[View in documentation](feature_extraction_utils.py_docs.md)

### `from_auto_class`

Occurrences: 3

Context: ...line = kwargs.pop("_from_pipeline", None)         from_auto_class = kwargs.pop("_from_auto", False)          user_a...

[View in documentation](feature_extraction_utils.py_docs.md)

### `from_dict`

Occurrences: 3

Context: ...model_name_or_path, **kwargs)          return cls.from_dict(feature_extractor_dict, **kwargs)      def save_p...

[View in documentation](feature_extraction_utils.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...]         return output      @classmethod     def from_json_file(cls, json_file: Union[str, os.PathLike]) -> "Feat...

[View in documentation](feature_extraction_utils.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...ue, np.ndarray):                     return torch.from_numpy(value)                 else:                     ...

[View in documentation](feature_extraction_utils.py_docs.md)

### `from_pipeline`

Occurrences: 3

Context: ... revision = kwargs.pop("revision", None)          from_pipeline = kwargs.pop("_from_pipeline", None)         from...

[View in documentation](feature_extraction_utils.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...class = processor_class      @classmethod     def from_pretrained(         cls: type[SpecificFeatureExtractorType],...

[View in documentation](feature_extraction_utils.py_docs.md)

### `get_feature_extractor_dict`

Occurrences: 2

Context: ...ken          feature_extractor_dict, kwargs = cls.get_feature_extractor_dict(pretrained_model_name_or_path, **kwargs)         ...

[View in documentation](feature_extraction_utils.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...mport SequenceFeatureExtractor   logger = logging.get_logger(__name__)  PreTrainedFeatureExtractor = Union["Se...

[View in documentation](feature_extraction_utils.py_docs.md)

### `huggingface.co`

Occurrences: 5

Context: ...r hosted inside a model repo on                   huggingface.co.                 - a path to a *directory* contai...

[View in documentation](feature_extraction_utils.py_docs.md)

### `input_values`

Occurrences: 2

Context: ...ys/tensors returned by the __call__/pad methods ('input_values', 'attention_mask',             etc.).         te...

[View in documentation](feature_extraction_utils.py_docs.md)

### `is_floating_point`

Occurrences: 1

Context: ...         if isinstance(v, torch.Tensor) and torch.is_floating_point(v):                 # cast and send to device    ...

[View in documentation](feature_extraction_utils.py_docs.md)

### `is_local`

Occurrences: 3

Context: ...path = str(pretrained_model_name_or_path)         is_local = os.path.isdir(pretrained_model_name_or_path)   ...

[View in documentation](feature_extraction_utils.py_docs.md)

### `is_numpy_array`

Occurrences: 2

Context: ... TensorType,     copy_func,     download_url,     is_numpy_array,     is_offline_mode,     is_remote_url,     is_t...

[View in documentation](feature_extraction_utils.py_docs.md)

### `is_offline_mode`

Occurrences: 2

Context: ...y_func,     download_url,     is_numpy_array,     is_offline_mode,     is_remote_url,     is_torch_available,     i...

[View in documentation](feature_extraction_utils.py_docs.md)

### `is_remote_url`

Occurrences: 2

Context: ...url,     is_numpy_array,     is_offline_mode,     is_remote_url,     is_torch_available,     is_torch_device,    ...

[View in documentation](feature_extraction_utils.py_docs.md)

### `is_tensor`

Occurrences: 6

Context: ...          return torch.tensor(value)              is_tensor = torch.is_tensor         else:              def ...

[View in documentation](feature_extraction_utils.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...rray,     is_offline_mode,     is_remote_url,     is_torch_available,     is_torch_device,     is_torch_dtype,     log...

[View in documentation](feature_extraction_utils.py_docs.md)

### `is_torch_device`

Occurrences: 2

Context: ...e,     is_remote_url,     is_torch_available,     is_torch_device,     is_torch_dtype,     logging,     requires_ba...

[View in documentation](feature_extraction_utils.py_docs.md)

### `is_torch_dtype`

Occurrences: 2

Context: ...     is_torch_available,     is_torch_device,     is_torch_dtype,     logging,     requires_backends,     safe_loa...

[View in documentation](feature_extraction_utils.py_docs.md)

### `json`

Occurrences: 6

Context: ...ommon feature extractors. """  import copy import json import os from collections import UserDict from t...

[View in documentation](feature_extraction_utils.py_docs.md)

### `json_file`

Occurrences: 3

Context: ...put      @classmethod     def from_json_file(cls, json_file: Union[str, os.PathLike]) -> "FeatureExtractionMi...

[View in documentation](feature_extraction_utils.py_docs.md)

### `json_file_path`

Occurrences: 3

Context: ...ort_keys=True) + "\n"      def to_json_file(self, json_file_path: Union[str, os.PathLike]):         """         Sa...

[View in documentation](feature_extraction_utils.py_docs.md)

### `local`

Occurrences: 3

Context: ...NAME             try:                 # Load from local folder or from cache or download from model Hub a...

[View in documentation](feature_extraction_utils.py_docs.md)

### `local_files_only`

Occurrences: 12

Context: ...ne,         force_download: bool = False,         local_files_only: bool = False,         token: Optional[Union[str,...

[View in documentation](feature_extraction_utils.py_docs.md)

### `maybe_to`

Occurrences: 2

Context: ...casting `LongTensor` to `FloatTensor`         def maybe_to(v):             # check if v is a floating point ...

[View in documentation](feature_extraction_utils.py_docs.md)

### `mel_filters`

Occurrences: 2

Context: ...ctor_type"] = self.__class__.__name__         if "mel_filters" in output:             del output["mel_filters"]...

[View in documentation](feature_extraction_utils.py_docs.md)

### `method`

Occurrences: 4

Context: ...on_utils.FeatureExtractionMixin.save_pretrained`] method, e.g.,                   `./my_model_directory/`....

[View in documentation](feature_extraction_utils.py_docs.md)

### `model`

Occurrences: 8

Context: ... can be either:                  - a string, the *model id* of a pretrained feature_extractor hosted insi...

[View in documentation](feature_extraction_utils.py_docs.md)

### `my_model_directory`

Occurrences: 2

Context: ...e_pretrained`] method, e.g.,                   `./my_model_directory/`.                 - a path or url to a saved fea...

[View in documentation](feature_extraction_utils.py_docs.md)

### `non_blocking`

Occurrences: 5

Context: ...   To enable asynchronous data transfer, set the `non_blocking` flag in `kwargs` (defaults to `False`).         ...

[View in documentation](feature_extraction_utils.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...E_CHECKING, Any, Optional, TypeVar, Union  import numpy as np  from .dynamic_module_utils import custom_o...

[View in documentation](feature_extraction_utils.py_docs.md)

### `object_class`

Occurrences: 1

Context: ...doc__.format(         object="feature extractor", object_class="AutoFeatureExtractor", object_files="feature ext...

[View in documentation](feature_extraction_utils.py_docs.md)

### `object_files`

Occurrences: 1

Context: ... extractor", object_class="AutoFeatureExtractor", object_files="feature extractor file"     ) ...

[View in documentation](feature_extraction_utils.py_docs.md)

### `output_feature_extractor_file`

Occurrences: 4

Context: ...ames, we can load using `from_pretrained`         output_feature_extractor_file = os.path.join(save_directory, FEATURE_EXTRACTOR_...

[View in documentation](feature_extraction_utils.py_docs.md)

### `overflowing_values`

Occurrences: 1

Context: ...  except:  # noqa E722                 if key == "overflowing_values":                     raise ValueError("Unable to...

[View in documentation](feature_extraction_utils.py_docs.md)

### `pr_number`

Occurrences: 1

Context: ...made on the Hub, you can pass `revision="refs/pr/<pr_number>"`.                  </Tip>              return_u...

[View in documentation](feature_extraction_utils.py_docs.md)

### `preprocessor_config`

Occurrences: 2

Context: ...e*, e.g.,                   `./my_model_directory/preprocessor_config.json`.             cache_dir (`str` or `os.PathLi...

[View in documentation](feature_extraction_utils.py_docs.md)

### `pretrained_model_name_or_path`

Occurrences: 22

Context: ... cls: type[SpecificFeatureExtractorType],         pretrained_model_name_or_path: Union[str, os.PathLike],         cache_dir: Opti...

[View in documentation](feature_extraction_utils.py_docs.md)

### `processor_class`

Occurrences: 6

Context: ...ents of `kwargs` as attributes."""         # Pop "processor_class" as it should be saved as private attribute      ...

[View in documentation](feature_extraction_utils.py_docs.md)

### `processor_config`

Occurrences: 1

Context: ...ng both configs because almost all models have a `processor_config.json` but         # not all of these are nested. ...

[View in documentation](feature_extraction_utils.py_docs.md)

### `processor_dict`

Occurrences: 5

Context: ... resolved_processor_file is not None:             processor_dict = safe_load_json_file(resolved_processor_file)   ...

[View in documentation](feature_extraction_utils.py_docs.md)

### `push_to_hub`

Occurrences: 10

Context: ...ed(self, save_directory: Union[str, os.PathLike], push_to_hub: bool = False, **kwargs):         """         Sav...

[View in documentation](feature_extraction_utils.py_docs.md)

### `register_for_auto_class`

Occurrences: 1

Context: ...self.to_json_string()}"      @classmethod     def register_for_auto_class(cls, auto_class="AutoFeatureExtractor"):         ...

[View in documentation](feature_extraction_utils.py_docs.md)

### `repo_id`

Occurrences: 6

Context: ...             repository you want to push to with `repo_id` (will default to the name of `save_directory` in...

[View in documentation](feature_extraction_utils.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...orch_device,     is_torch_dtype,     logging,     requires_backends,     safe_load_json_file, ) from .utils.hub impor...

[View in documentation](feature_extraction_utils.py_docs.md)

### `resolved_feature_extractor_file`

Occurrences: 7

Context: ...sfile(pretrained_model_name_or_path):             resolved_feature_extractor_file = pretrained_model_name_or_path             resol...

[View in documentation](feature_extraction_utils.py_docs.md)

### `resolved_processor_file`

Occurrences: 5

Context: ..._file = pretrained_model_name_or_path             resolved_processor_file = None             is_local = True         elif i...

[View in documentation](feature_extraction_utils.py_docs.md)

### `return_attention_mask`

Occurrences: 4

Context: ...ained(             "facebook/wav2vec2-base-960h", return_attention_mask=False, foo=False         )         assert feature...

[View in documentation](feature_extraction_utils.py_docs.md)

### `return_unused_kwargs`

Occurrences: 6

Context: ...r_number>"`.                  </Tip>              return_unused_kwargs (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](feature_extraction_utils.py_docs.md)

### `safe_load_json_file`

Occurrences: 3

Context: ...ch_dtype,     logging,     requires_backends,     safe_load_json_file, ) from .utils.hub import cached_file   if TYPE_C...

[View in documentation](feature_extraction_utils.py_docs.md)

### `save_directory`

Occurrences: 12

Context: ...or_dict, **kwargs)      def save_pretrained(self, save_directory: Union[str, os.PathLike], push_to_hub: bool = Fal...

[View in documentation](feature_extraction_utils.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...`~feature_extraction_utils.FeatureExtractionMixin.save_pretrained`] method, e.g.,                   `./my_model_dir...

[View in documentation](feature_extraction_utils.py_docs.md)

### `saved_model`

Occurrences: 3

Context: ...ureExtractor.from_pretrained(             "./test/saved_model/"         )  # E.g. feature_extractor (or model) ...

[View in documentation](feature_extraction_utils.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ...          return json.dumps(dictionary, indent=2, sort_keys=True) + "\n"      def to_json_file(self, json_fil...

[View in documentation](feature_extraction_utils.py_docs.md)

### `tensor_type`

Occurrences: 15

Context: ...es', 'attention_mask',             etc.).         tensor_type (`Union[None, str, TensorType]`, *optional*):    ...

[View in documentation](feature_extraction_utils.py_docs.md)

### `that`

Occurrences: 7

Context: ...g: specifying the type of feature extractor class that inherits from FeatureExtractionMixin SpecificFeat...

[View in documentation](feature_extraction_utils.py_docs.md)

### `those`

Occurrences: 1

Context: ...]: The feature extractor object instantiated from those             parameters.         """         retur...

[View in documentation](feature_extraction_utils.py_docs.md)

### `to_dict`

Occurrences: 3

Context: ...`~feature_extraction_utils.FeatureExtractionMixin.to_dict`] method.             kwargs (`dict[str, Any]`): ...

[View in documentation](feature_extraction_utils.py_docs.md)

### `to_json_file`

Occurrences: 2

Context: ..._directory, FEATURE_EXTRACTOR_NAME)          self.to_json_file(output_feature_extractor_file)         logger.inf...

[View in documentation](feature_extraction_utils.py_docs.md)

### `to_json_string`

Occurrences: 3

Context: ...    return cls(**feature_extractor_dict)      def to_json_string(self) -> str:         """         Serializes this...

[View in documentation](feature_extraction_utils.py_docs.md)

### `to_remove`

Occurrences: 3

Context: ...e feature_extractor with kwargs if needed         to_remove = []         for key, value in kwargs.items():   ...

[View in documentation](feature_extraction_utils.py_docs.md)

### `torch`

Occurrences: 9

Context: ...t, PyTorch is not installed.")             import torch              def as_tensor(value):               ...

[View in documentation](feature_extraction_utils.py_docs.md)

### `transformers.models.auto`

Occurrences: 1

Context: ... auto_class = auto_class.__name__          import transformers.models.auto as auto_module          if not hasattr(auto_modul...

[View in documentation](feature_extraction_utils.py_docs.md)

### `typing`

Occurrences: 1

Context: ...n import os from collections import UserDict from typing import TYPE_CHECKING, Any, Optional, TypeVar, Uni...

[View in documentation](feature_extraction_utils.py_docs.md)

### `unused_kwargs`

Occurrences: 4

Context: ...    functions returns a `Tuple(feature_extractor, unused_kwargs)` where *unused_kwargs* is a dictionary          ...

[View in documentation](feature_extraction_utils.py_docs.md)

### `user_agent`

Occurrences: 6

Context: ..._class = kwargs.pop("_from_auto", False)          user_agent = {"file_type": "feature extractor", "from_auto_c...

[View in documentation](feature_extraction_utils.py_docs.md)

### `using_pipeline`

Occurrences: 1

Context: ...rom_pipeline is not None:             user_agent["using_pipeline"] = from_pipeline          if is_offline_mode() a...

[View in documentation](feature_extraction_utils.py_docs.md)

### `value_lens`

Occurrences: 2

Context: ..., (list, tuple, np.ndarray)):                     value_lens = [len(val) for val in value]                    ...

[View in documentation](feature_extraction_utils.py_docs.md)

### `which`

Occurrences: 6

Context: ...ptional*):                 Path to a directory in which a downloaded pretrained model feature extractor s...

[View in documentation](feature_extraction_utils.py_docs.md)

### `with`

Occurrences: 15

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](feature_extraction_utils.py_docs.md)

