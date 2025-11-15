# Keywords: image_processing_base.py

**File**: `src/transformers/image_processing_base.py`
**Keywords extracted**: 110

---

## Keyword Index

### `AssertionError`

Occurrences: 1

Context: ...os.path.isfile(save_directory):             raise AssertionError(f"Provided path ({save_directory}) should be a di...

[View in documentation](image_processing_base.py_docs.md)

### `AttributeError`

Occurrences: 1

Context: ...     setattr(self, key, value)             except AttributeError as err:                 logger.error(f"Can't set ...

[View in documentation](image_processing_base.py_docs.md)

### `AutoImageProcessor`

Occurrences: 4

Context: ...     def register_for_auto_class(cls, auto_class="AutoImageProcessor"):         """         Register this class with a...

[View in documentation](image_processing_base.py_docs.md)

### `BaseBatchFeature`

Occurrences: 2

Context: ... .feature_extraction_utils import BatchFeature as BaseBatchFeature from .image_utils import is_valid_image, load_ima...

[View in documentation](image_processing_base.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...object_save from .feature_extraction_utils import BatchFeature as BaseBatchFeature from .image_utils import is_v...

[View in documentation](image_processing_base.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](image_processing_base.py_docs.md)

### `ImageProcessingMixin`

Occurrences: 18

Context: ...cessorType = TypeVar("ImageProcessorType", bound="ImageProcessingMixin")   logger = logging.get_logger(__name__)   # TOD...

[View in documentation](image_processing_base.py_docs.md)

### `ImageProcessorType`

Occurrences: 4

Context: ...json_file, ) from .utils.hub import cached_file   ImageProcessorType = TypeVar("ImageProcessorType", bound="ImageProce...

[View in documentation](image_processing_base.py_docs.md)

### `PathLike`

Occurrences: 12

Context: ...     pretrained_model_name_or_path: Union[str, os.PathLike],         cache_dir: Optional[Union[str, os.PathL...

[View in documentation](image_processing_base.py_docs.md)

### `PushToHubMixin`

Occurrences: 3

Context: ...    IMAGE_PROCESSOR_NAME,     PROCESSOR_NAME,     PushToHubMixin,     copy_func,     download_url,     is_offline_...

[View in documentation](image_processing_base.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...sor_type here to convert the lists of integers in PyTorch/Numpy Tensors at             initialization.     ...

[View in documentation](image_processing_base.py_docs.md)

### `TensorType`

Occurrences: 1

Context: ...s', etc.).         tensor_type (`Union[None, str, TensorType]`, *optional*):             You can give a tensor...

[View in documentation](image_processing_base.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...image_url_or_urls         else:             raise TypeError(f"only a single or a list of entries is supported...

[View in documentation](image_processing_base.py_docs.md)

### `TypeVar`

Occurrences: 2

Context: ... json import os from typing import Any, Optional, TypeVar, Union  import numpy as np  from .dynamic_module_...

[View in documentation](image_processing_base.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...sattr(auto_module, auto_class):             raise ValueError(f"{auto_class} is not a valid auto class.")      ...

[View in documentation](image_processing_base.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ractors.     """      _auto_class = None      def __init__(self, **kwargs):         """Set elements of `kwar...

[View in documentation](image_processing_base.py_docs.md)

### `__repr__`

Occurrences: 1

Context: ...     writer.write(self.to_json_string())      def __repr__(self):         return f"{self.__class__.__name__}...

[View in documentation](image_processing_base.py_docs.md)

### `_set_processor_class`

Occurrences: 1

Context: ...} for {self}")                 raise err      def _set_processor_class(self, processor_class: str):         """Sets proc...

[View in documentation](image_processing_base.py_docs.md)

### `auto_class`

Occurrences: 8

Context: ...@classmethod     def register_for_auto_class(cls, auto_class="AutoImageProcessor"):         """         Regist...

[View in documentation](image_processing_base.py_docs.md)

### `auto_module`

Occurrences: 2

Context: ...ame__          import transformers.models.auto as auto_module          if not hasattr(auto_module, auto_class):...

[View in documentation](image_processing_base.py_docs.md)

### `cache`

Occurrences: 3

Context: ... should be cached if the                 standard cache should not be used.             force_download (`...

[View in documentation](image_processing_base.py_docs.md)

### `cache_dir`

Occurrences: 10

Context: ...el_name_or_path: Union[str, os.PathLike],         cache_dir: Optional[Union[str, os.PathLike]] = None,       ...

[View in documentation](image_processing_base.py_docs.md)

### `cached_file`

Occurrences: 4

Context: ...    safe_load_json_file, ) from .utils.hub import cached_file   ImageProcessorType = TypeVar("ImageProcessorTyp...

[View in documentation](image_processing_base.py_docs.md)

### `commit_message`

Occurrences: 4

Context: ...ist_ok=True)          if push_to_hub:             commit_message = kwargs.pop("commit_message", None)             ...

[View in documentation](image_processing_base.py_docs.md)

### `copy`

Occurrences: 5

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](image_processing_base.py_docs.md)

### `copy_func`

Occurrences: 2

Context: ...NAME,     PROCESSOR_NAME,     PushToHubMixin,     copy_func,     download_url,     is_offline_mode,     is_re...

[View in documentation](image_processing_base.py_docs.md)

### `custom_object_save`

Occurrences: 2

Context: ...rt numpy as np  from .dynamic_module_utils import custom_object_save from .feature_extraction_utils import BatchFeatur...

[View in documentation](image_processing_base.py_docs.md)

### `do_normalize`

Occurrences: 4

Context: ...ined(             "openai/clip-vit-base-patch32", do_normalize=False, foo=False         )         assert image_p...

[View in documentation](image_processing_base.py_docs.md)

### `download_url`

Occurrences: 2

Context: ...SSOR_NAME,     PushToHubMixin,     copy_func,     download_url,     is_offline_mode,     is_remote_url,     logg...

[View in documentation](image_processing_base.py_docs.md)

### `dynamic_module_utils`

Occurrences: 1

Context: ...tional, TypeVar, Union  import numpy as np  from .dynamic_module_utils import custom_object_save from .feature_extractio...

[View in documentation](image_processing_base.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...not a file")          os.makedirs(save_directory, exist_ok=True)          if push_to_hub:             commit...

[View in documentation](image_processing_base.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...amic_module_utils import custom_object_save from .feature_extraction_utils import BatchFeature as BaseBatchFeature from .ima...

[View in documentation](image_processing_base.py_docs.md)

### `feature_extractor`

Occurrences: 1

Context: ...g containing all the attributes that make up this feature_extractor instance in JSON format.         """         dict...

[View in documentation](image_processing_base.py_docs.md)

### `feature_extractor_type`

Occurrences: 1

Context: ...and its value are misleading.         kwargs.pop("feature_extractor_type", None)         # Pop "processor_class" as it sho...

[View in documentation](image_processing_base.py_docs.md)

### `fetch_images`

Occurrences: 2

Context: ...")          cls._auto_class = auto_class      def fetch_images(self, image_url_or_urls: Union[str, list[str], li...

[View in documentation](image_processing_base.py_docs.md)

### `file_type`

Occurrences: 1

Context: ....pop("_from_auto", False)          user_agent = {"file_type": "image processor", "from_auto_class": from_auto...

[View in documentation](image_processing_base.py_docs.md)

### `files_timestamps`

Occurrences: 2

Context: ... self._create_repo(repo_id, **kwargs)             files_timestamps = self._get_files_timestamps(save_directory)     ...

[View in documentation](image_processing_base.py_docs.md)

### `force_download`

Occurrences: 10

Context: ...Optional[Union[str, os.PathLike]] = None,         force_download: bool = False,         local_files_only: bool = F...

[View in documentation](image_processing_base.py_docs.md)

### `from_auto_class`

Occurrences: 3

Context: ...line = kwargs.pop("_from_pipeline", None)         from_auto_class = kwargs.pop("_from_auto", False)          user_a...

[View in documentation](image_processing_base.py_docs.md)

### `from_dict`

Occurrences: 3

Context: ...model_name_or_path, **kwargs)          return cls.from_dict(image_processor_dict, **kwargs)      def save_pre...

[View in documentation](image_processing_base.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...          return output      @classmethod     def from_json_file(cls, json_file: Union[str, os.PathLike]):        ...

[View in documentation](image_processing_base.py_docs.md)

### `from_pipeline`

Occurrences: 3

Context: ...ocessor_filename", IMAGE_PROCESSOR_NAME)          from_pipeline = kwargs.pop("_from_pipeline", None)         from...

[View in documentation](image_processing_base.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...class = processor_class      @classmethod     def from_pretrained(         cls: type[ImageProcessorType],         p...

[View in documentation](image_processing_base.py_docs.md)

### `get_image_processor_dict`

Occurrences: 2

Context: ...token          image_processor_dict, kwargs = cls.get_image_processor_dict(pretrained_model_name_or_path, **kwargs)         ...

[View in documentation](image_processing_base.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ... bound="ImageProcessingMixin")   logger = logging.get_logger(__name__)   # TODO: Move BatchFeature to be impor...

[View in documentation](image_processing_base.py_docs.md)

### `huggingface.co`

Occurrences: 7

Context: ...r hosted inside a model repo on                   huggingface.co.                 - a path to a *directory* contai...

[View in documentation](image_processing_base.py_docs.md)

### `image_processing_config`

Occurrences: 1

Context: ...enai/clip-vit-base-patch32"         )  # Download image_processing_config from huggingface.co and cache.         image_proc...

[View in documentation](image_processing_base.py_docs.md)

### `image_processing_utils`

Occurrences: 10

Context: ... # TODO: Move BatchFeature to be imported by both image_processing_utils and image_processing_utils_fast # We override the...

[View in documentation](image_processing_base.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...to be imported by both image_processing_utils and image_processing_utils_fast # We override the class string here, but logic is...

[View in documentation](image_processing_base.py_docs.md)

### `image_processor`

Occurrences: 20

Context: ...       - a string, the *model id* of a pretrained image_processor hosted inside a model repo on                   h...

[View in documentation](image_processing_base.py_docs.md)

### `image_processor_dict`

Occurrences: 16

Context: ...one:             kwargs["token"] = token          image_processor_dict, kwargs = cls.get_image_processor_dict(pretrained...

[View in documentation](image_processing_base.py_docs.md)

### `image_processor_file`

Occurrences: 5

Context: ...isdir(pretrained_model_name_or_path):             image_processor_file = os.path.join(pretrained_model_name_or_path, ima...

[View in documentation](image_processing_base.py_docs.md)

### `image_processor_filename`

Occurrences: 7

Context: ...        specify the folder name here.             image_processor_filename (`str`, *optional*, defaults to `"config.json"`):...

[View in documentation](image_processing_base.py_docs.md)

### `image_processor_type`

Occurrences: 1

Context: ...ut = copy.deepcopy(self.__dict__)         output["image_processor_type"] = self.__class__.__name__          return outpu...

[View in documentation](image_processing_base.py_docs.md)

### `image_processor_utils`

Occurrences: 1

Context: ...nstantiating a         image processor of type [`~image_processor_utils.ImageProcessingMixin`] using `from_dict`.        ...

[View in documentation](image_processing_base.py_docs.md)

### `image_url_or_urls`

Occurrences: 8

Context: ...to_class = auto_class      def fetch_images(self, image_url_or_urls: Union[str, list[str], list[list[str]]]):        ...

[View in documentation](image_processing_base.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ils import BatchFeature as BaseBatchFeature from .image_utils import is_valid_image, load_image from .utils imp...

[View in documentation](image_processing_base.py_docs.md)

### `is_local`

Occurrences: 3

Context: ...path = str(pretrained_model_name_or_path)         is_local = os.path.isdir(pretrained_model_name_or_path)   ...

[View in documentation](image_processing_base.py_docs.md)

### `is_offline_mode`

Occurrences: 2

Context: ...hToHubMixin,     copy_func,     download_url,     is_offline_mode,     is_remote_url,     logging,     safe_load_js...

[View in documentation](image_processing_base.py_docs.md)

### `is_remote_url`

Occurrences: 2

Context: ..._func,     download_url,     is_offline_mode,     is_remote_url,     logging,     safe_load_json_file, ) from .ut...

[View in documentation](image_processing_base.py_docs.md)

### `is_valid_image`

Occurrences: 2

Context: ...ture as BaseBatchFeature from .image_utils import is_valid_image, load_image from .utils import (     IMAGE_PROCES...

[View in documentation](image_processing_base.py_docs.md)

### `json`

Occurrences: 7

Context: ...mitations under the License.   import copy import json import os from typing import Any, Optional, TypeV...

[View in documentation](image_processing_base.py_docs.md)

### `json_file`

Occurrences: 3

Context: ...put      @classmethod     def from_json_file(cls, json_file: Union[str, os.PathLike]):         """         In...

[View in documentation](image_processing_base.py_docs.md)

### `json_file_path`

Occurrences: 3

Context: ...ort_keys=True) + "\n"      def to_json_file(self, json_file_path: Union[str, os.PathLike]):         """         Sa...

[View in documentation](image_processing_base.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...hFeature from .image_utils import is_valid_image, load_image from .utils import (     IMAGE_PROCESSOR_NAME,   ...

[View in documentation](image_processing_base.py_docs.md)

### `local_files_only`

Occurrences: 12

Context: ...ne,         force_download: bool = False,         local_files_only: bool = False,         token: Optional[Union[str,...

[View in documentation](image_processing_base.py_docs.md)

### `method`

Occurrences: 5

Context: ... of lists/arrays/tensors returned by the __call__ method ('pixel_values', etc.).         tensor_type (`Uni...

[View in documentation](image_processing_base.py_docs.md)

### `my_model_directory`

Occurrences: 2

Context: ...e_pretrained`] method, e.g.,                   `./my_model_directory/`.                 - a path or url to a saved ima...

[View in documentation](image_processing_base.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...ping import Any, Optional, TypeVar, Union  import numpy as np  from .dynamic_module_utils import custom_o...

[View in documentation](image_processing_base.py_docs.md)

### `object_class`

Occurrences: 1

Context: ...__doc__.format(         object="image processor", object_class="AutoImageProcessor", object_files="image process...

[View in documentation](image_processing_base.py_docs.md)

### `object_files`

Occurrences: 1

Context: ...ge processor", object_class="AutoImageProcessor", object_files="image processor file"     ) ...

[View in documentation](image_processing_base.py_docs.md)

### `output_image_processor_file`

Occurrences: 4

Context: ...ames, we can load using `from_pretrained`         output_image_processor_file = os.path.join(save_directory, IMAGE_PROCESSOR_NA...

[View in documentation](image_processing_base.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: .../arrays/tensors returned by the __call__ method ('pixel_values', etc.).         tensor_type (`Union[None, str, T...

[View in documentation](image_processing_base.py_docs.md)

### `pr_number`

Occurrences: 1

Context: ...made on the Hub, you can pass `revision="refs/pr/<pr_number>"`.                  </Tip>              return_u...

[View in documentation](image_processing_base.py_docs.md)

### `preprocessor_config`

Occurrences: 2

Context: ...e*, e.g.,                   `./my_model_directory/preprocessor_config.json`.             cache_dir (`str` or `os.PathLi...

[View in documentation](image_processing_base.py_docs.md)

### `pretrained_model_name_or_path`

Occurrences: 22

Context: ...d(         cls: type[ImageProcessorType],         pretrained_model_name_or_path: Union[str, os.PathLike],         cache_dir: Opti...

[View in documentation](image_processing_base.py_docs.md)

### `processor_class`

Occurrences: 6

Context: ...op("feature_extractor_type", None)         # Pop "processor_class" as it should be saved as private attribute      ...

[View in documentation](image_processing_base.py_docs.md)

### `processor_config`

Occurrences: 1

Context: ...ng both configs because almost all models have a `processor_config.json` but         # not all of these are nested. ...

[View in documentation](image_processing_base.py_docs.md)

### `processor_dict`

Occurrences: 3

Context: ... resolved_processor_file is not None:             processor_dict = safe_load_json_file(resolved_processor_file)   ...

[View in documentation](image_processing_base.py_docs.md)

### `push_to_hub`

Occurrences: 10

Context: ...ed(self, save_directory: Union[str, os.PathLike], push_to_hub: bool = False, **kwargs):         """         Sav...

[View in documentation](image_processing_base.py_docs.md)

### `register_for_auto_class`

Occurrences: 1

Context: ...self.to_json_string()}"      @classmethod     def register_for_auto_class(cls, auto_class="AutoImageProcessor"):         ""...

[View in documentation](image_processing_base.py_docs.md)

### `repo_id`

Occurrences: 6

Context: ...             repository you want to push to with `repo_id` (will default to the name of `save_directory` in...

[View in documentation](image_processing_base.py_docs.md)

### `resolved_image_processor_file`

Occurrences: 7

Context: ...sfile(pretrained_model_name_or_path):             resolved_image_processor_file = pretrained_model_name_or_path             resol...

[View in documentation](image_processing_base.py_docs.md)

### `resolved_processor_file`

Occurrences: 5

Context: ..._file = pretrained_model_name_or_path             resolved_processor_file = None             is_local = True         elif i...

[View in documentation](image_processing_base.py_docs.md)

### `return_unused_kwargs`

Occurrences: 6

Context: ...r_number>"`.                  </Tip>              return_unused_kwargs (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](image_processing_base.py_docs.md)

### `safe_load_json_file`

Occurrences: 3

Context: ...offline_mode,     is_remote_url,     logging,     safe_load_json_file, ) from .utils.hub import cached_file   ImageProc...

[View in documentation](image_processing_base.py_docs.md)

### `save_directory`

Occurrences: 12

Context: ...or_dict, **kwargs)      def save_pretrained(self, save_directory: Union[str, os.PathLike], push_to_hub: bool = Fal...

[View in documentation](image_processing_base.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...   [`~image_processing_utils.ImageProcessingMixin.save_pretrained`] method, e.g.,                   `./my_model_dir...

[View in documentation](image_processing_base.py_docs.md)

### `saved_model`

Occurrences: 3

Context: ...ageProcessor.from_pretrained(             "./test/saved_model/"         )  # E.g. image processor (or model) wa...

[View in documentation](image_processing_base.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ...          return json.dumps(dictionary, indent=2, sort_keys=True) + "\n"      def to_json_file(self, json_fil...

[View in documentation](image_processing_base.py_docs.md)

### `string`

Occurrences: 3

Context: ...age_processing_utils_fast # We override the class string here, but logic is the same. class BatchFeature(B...

[View in documentation](image_processing_base.py_docs.md)

### `tensor_type`

Occurrences: 2

Context: ...e __call__ method ('pixel_values', etc.).         tensor_type (`Union[None, str, TensorType]`, *optional*):    ...

[View in documentation](image_processing_base.py_docs.md)

### `that`

Occurrences: 7

Context: ...ssor object to the directory `save_directory`, so that it can be re-loaded using the         [`~image_pr...

[View in documentation](image_processing_base.py_docs.md)

### `those`

Occurrences: 1

Context: ...n`]: The image processor object instantiated from those             parameters.         """         image...

[View in documentation](image_processing_base.py_docs.md)

### `to_dict`

Occurrences: 3

Context: ...   [`~image_processing_utils.ImageProcessingMixin.to_dict`] method.             kwargs (`dict[str, Any]`): ...

[View in documentation](image_processing_base.py_docs.md)

### `to_json_file`

Occurrences: 2

Context: ...ve_directory, IMAGE_PROCESSOR_NAME)          self.to_json_file(output_image_processor_file)         logger.info(...

[View in documentation](image_processing_base.py_docs.md)

### `to_json_string`

Occurrences: 3

Context: ...      return cls(**image_processor_dict)      def to_json_string(self) -> str:         """         Serializes this...

[View in documentation](image_processing_base.py_docs.md)

### `transformers.models.auto`

Occurrences: 1

Context: ... auto_class = auto_class.__name__          import transformers.models.auto as auto_module          if not hasattr(auto_modul...

[View in documentation](image_processing_base.py_docs.md)

### `typing`

Occurrences: 1

Context: ...License.   import copy import json import os from typing import Any, Optional, TypeVar, Union  import nump...

[View in documentation](image_processing_base.py_docs.md)

### `unused_kwargs`

Occurrences: 4

Context: ...      functions returns a `Tuple(image_processor, unused_kwargs)` where *unused_kwargs* is a dictionary          ...

[View in documentation](image_processing_base.py_docs.md)

### `user_agent`

Occurrences: 6

Context: ..._class = kwargs.pop("_from_auto", False)          user_agent = {"file_type": "image processor", "from_auto_cla...

[View in documentation](image_processing_base.py_docs.md)

### `using_pipeline`

Occurrences: 1

Context: ...rom_pipeline is not None:             user_agent["using_pipeline"] = from_pipeline          if is_offline_mode() a...

[View in documentation](image_processing_base.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...date({k: v for k, v in kwargs.items() if k in cls.valid_kwargs.__annotations__})         image_processor = cls(*...

[View in documentation](image_processing_base.py_docs.md)

### `which`

Occurrences: 6

Context: ...ptional*):                 Path to a directory in which a downloaded pretrained model image processor sho...

[View in documentation](image_processing_base.py_docs.md)

### `with`

Occurrences: 10

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](image_processing_base.py_docs.md)

