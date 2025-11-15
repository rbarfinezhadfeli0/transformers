# Keywords: video_processing_auto.py

**File**: `src/transformers/models/auto/video_processing_auto.py`
**Keywords extracted**: 109

---

## Keyword Index

### `AttributeError`

Occurrences: 1

Context: ...rn getattr(module, class_name)             except AttributeError:                 continue      for extractor in V...

[View in documentation](video_processing_auto.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...ation_auto import (     CONFIG_MAPPING_NAMES,     AutoConfig,     model_type_to_module_name,     replace_list_...

[View in documentation](video_processing_auto.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: ... = video_processor_class_inferred             if "AutoImageProcessor" in config_dict.get("auto_map", {}):             ...

[View in documentation](video_processing_auto.py_docs.md)

### `AutoVideoProcessor`

Occurrences: 15

Context: ...rmissions and # limitations under the License. """AutoVideoProcessor class."""  import importlib import os from collec...

[View in documentation](video_processing_auto.py_docs.md)

### `BaseVideoProcessor`

Occurrences: 5

Context: ...rt requires from ...video_processing_utils import BaseVideoProcessor from .auto_factory import _LazyAutoMapping from ....

[View in documentation](video_processing_auto.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](video_processing_auto.py_docs.md)

### `ImageProcessor`

Occurrences: 2

Context: ...r_class_inferred = image_processor_class.replace("ImageProcessor", "VideoProcessor")                  # Some model...

[View in documentation](video_processing_auto.py_docs.md)

### `InstructBlipVideoVideoProcessor`

Occurrences: 2

Context: ...4vVideoProcessor"),             ("instructblip", "InstructBlipVideoVideoProcessor"),             ("instructblipvideo", "InstructBli...

[View in documentation](video_processing_auto.py_docs.md)

### `LlavaNextVideoVideoProcessor`

Occurrences: 1

Context: ...deoProcessor"),             ("llava_next_video", "LlavaNextVideoVideoProcessor"),             ("llava_onevision", "LlavaOnevisio...

[View in documentation](video_processing_auto.py_docs.md)

### `LlavaOnevisionVideoProcessor`

Occurrences: 1

Context: ...ideoProcessor"),             ("llava_onevision", "LlavaOnevisionVideoProcessor"),             ("perception_lm", "PerceptionLMVid...

[View in documentation](video_processing_auto.py_docs.md)

### `OrderedDict`

Occurrences: 4

Context: ...mport importlib import os from collections import OrderedDict from typing import TYPE_CHECKING, Optional, Union...

[View in documentation](video_processing_auto.py_docs.md)

### `PathLike`

Occurrences: 6

Context: ...     pretrained_model_name_or_path: Union[str, os.PathLike],     cache_dir: Optional[Union[str, os.PathLike]...

[View in documentation](video_processing_auto.py_docs.md)

### `PreTrainedConfig`

Occurrences: 3

Context: ...deo processors from ...configuration_utils import PreTrainedConfig from ...dynamic_module_utils import get_class_fro...

[View in documentation](video_processing_auto.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...collections import OrderedDict from typing import TYPE_CHECKING, Optional, Union  # Build the list of all video p...

[View in documentation](video_processing_auto.py_docs.md)

### `VIDEO_PROCESSOR_MAPPING`

Occurrences: 8

Context: ...G_NAMES[model_type] = fast_video_processor_class  VIDEO_PROCESSOR_MAPPING = _LazyAutoMapping(CONFIG_MAPPING_NAMES, VIDEO_PR...

[View in documentation](video_processing_auto.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...**kwargs)             else:                 raise ValueError(                     "This video processor cannot...

[View in documentation](video_processing_auto.py_docs.md)

### `VideoLlavaVideoProcessor`

Occurrences: 1

Context: ...ma3VideoProcessor"),             ("video_llava", "VideoLlavaVideoProcessor"),             ("videomae", "VideoMAEVideoProcess...

[View in documentation](video_processing_auto.py_docs.md)

### `VideoProcessor`

Occurrences: 2

Context: ... image_processor_class.replace("ImageProcessor", "VideoProcessor")                  # Some models have different i...

[View in documentation](video_processing_auto.py_docs.md)

### `_LazyAutoMapping`

Occurrences: 2

Context: ...port BaseVideoProcessor from .auto_factory import _LazyAutoMapping from .configuration_auto import (     CONFIG_MAPP...

[View in documentation](video_processing_auto.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...This class cannot be instantiated directly using `__init__()` (throws an error).     """      def __init__(s...

[View in documentation](video_processing_auto.py_docs.md)

### `auto_factory`

Occurrences: 1

Context: ..._processing_utils import BaseVideoProcessor from .auto_factory import _LazyAutoMapping from .configuration_auto ...

[View in documentation](video_processing_auto.py_docs.md)

### `auto_map`

Occurrences: 7

Context: ...      if "AutoVideoProcessor" in config_dict.get("auto_map", {}):             video_processor_auto_map = con...

[View in documentation](video_processing_auto.py_docs.md)

### `cache_dir`

Occurrences: 7

Context: ..._model_name_or_path: Union[str, os.PathLike],     cache_dir: Optional[Union[str, os.PathLike]] = None,     fo...

[View in documentation](video_processing_auto.py_docs.md)

### `cached_file`

Occurrences: 3

Context: ...    PROCESSOR_NAME,     VIDEO_PROCESSOR_NAME,     cached_file,     is_torchvision_available,     logging,     s...

[View in documentation](video_processing_auto.py_docs.md)

### `cannot`

Occurrences: 3

Context: ...r.from_pretrained`] class method.      This class cannot be instantiated directly using `__init__()` (thro...

[View in documentation](video_processing_auto.py_docs.md)

### `class_name`

Occurrences: 6

Context: ...PING_NAMES)   def video_processor_class_from_name(class_name: str):     for module_name, extractors in VIDEO_P...

[View in documentation](video_processing_auto.py_docs.md)

### `class_ref`

Occurrences: 2

Context: ...as_remote_code and trust_remote_code:             class_ref = video_processor_auto_map             video_proc...

[View in documentation](video_processing_auto.py_docs.md)

### `code_revision`

Occurrences: 1

Context: ...me_or_path, **kwargs)             _ = kwargs.pop("code_revision", None)             video_processor_class.registe...

[View in documentation](video_processing_auto.py_docs.md)

### `collections`

Occurrences: 1

Context: ...cessor class."""  import importlib import os from collections import OrderedDict from typing import TYPE_CHECKI...

[View in documentation](video_processing_auto.py_docs.md)

### `config`

Occurrences: 23

Context: ...     # This model does not have a video processor config so the result will be an empty dict.     video_pr...

[View in documentation](video_processing_auto.py_docs.md)

### `config_class`

Occurrences: 3

Context: ...   )      @staticmethod     def register(         config_class,         video_processor_class,         exist_ok=...

[View in documentation](video_processing_auto.py_docs.md)

### `config_dict`

Occurrences: 9

Context: ...one)         kwargs["_from_auto"] = True          config_dict, _ = BaseVideoProcessor.get_video_processor_dict(...

[View in documentation](video_processing_auto.py_docs.md)

### `configuration_auto`

Occurrences: 1

Context: ... from .auto_factory import _LazyAutoMapping from .configuration_auto import (     CONFIG_MAPPING_NAMES,     AutoConfig...

[View in documentation](video_processing_auto.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ... # Build the list of all video processors from ...configuration_utils import PreTrainedConfig from ...dynamic_module_ut...

[View in documentation](video_processing_auto.py_docs.md)

### `dynamic_module_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...dynamic_module_utils import get_class_from_dynamic_module, resolve_tru...

[View in documentation](video_processing_auto.py_docs.md)

### `exist_ok`

Occurrences: 3

Context: ...fig_class,         video_processor_class,         exist_ok=False,     ):         """         Register a new ...

[View in documentation](video_processing_auto.py_docs.md)

### `fast_video_processor_class`

Occurrences: 3

Context: ...ors in VIDEO_PROCESSOR_MAPPING_NAMES.items():     fast_video_processor_class = video_processors      # If the torchvision is n...

[View in documentation](video_processing_auto.py_docs.md)

### `force_download`

Occurrences: 7

Context: ...ir: Optional[Union[str, os.PathLike]] = None,     force_download: bool = False,     proxies: Optional[dict[str, st...

[View in documentation](video_processing_auto.py_docs.md)

### `from`

Occurrences: 20

Context: ...eoProcessor class."""  import importlib import os from collections import OrderedDict from typing import...

[View in documentation](video_processing_auto.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ..._class()             return video_processor_class.from_dict(config_dict, **kwargs)         elif video_process...

[View in documentation](video_processing_auto.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...ocessor      video_processor = AutoVideoProcessor.from_pretrained("llava-hf/llava-onevision-qwen2-0.5b-ov-hf")     ...

[View in documentation](video_processing_auto.py_docs.md)

### `get_class_from_dynamic_module`

Occurrences: 2

Context: ...TrainedConfig from ...dynamic_module_utils import get_class_from_dynamic_module, resolve_trust_remote_code from ...utils import (...

[View in documentation](video_processing_auto.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...e_list_option_in_docstrings, )   logger = logging.get_logger(__name__)   if TYPE_CHECKING:     # This signific...

[View in documentation](video_processing_auto.py_docs.md)

### `get_video_processor_config`

Occurrences: 4

Context: ...r(main_module, class_name)      return None   def get_video_processor_config(     pretrained_model_name_or_path: Union[str, os...

[View in documentation](video_processing_auto.py_docs.md)

### `get_video_processor_dict`

Occurrences: 1

Context: ...True          config_dict, _ = BaseVideoProcessor.get_video_processor_dict(pretrained_model_name_or_path, **kwargs)         ...

[View in documentation](video_processing_auto.py_docs.md)

### `has_local_code`

Occurrences: 2

Context: ...de = video_processor_auto_map is not None         has_local_code = video_processor_class is not None or type(confi...

[View in documentation](video_processing_auto.py_docs.md)

### `has_remote_code`

Occurrences: 4

Context: ...r_class_from_name(video_processor_class)          has_remote_code = video_processor_auto_map is not None         ha...

[View in documentation](video_processing_auto.py_docs.md)

### `huggingface.co`

Occurrences: 6

Context: ...ation hosted inside a model repo on               huggingface.co.             - a path to a *directory* containing...

[View in documentation](video_processing_auto.py_docs.md)

### `image_processor_auto_map`

Occurrences: 2

Context: ... config_dict.get("auto_map", {}):                 image_processor_auto_map = config_dict["auto_map"]["AutoImageProcessor"]  ...

[View in documentation](video_processing_auto.py_docs.md)

### `image_processor_class`

Occurrences: 3

Context: ...and video_processor_auto_map is None:             image_processor_class = config_dict.pop("image_processor_type", None)  ...

[View in documentation](video_processing_auto.py_docs.md)

### `image_processor_type`

Occurrences: 1

Context: ...         image_processor_class = config_dict.pop("image_processor_type", None)             if image_processor_class is n...

[View in documentation](video_processing_auto.py_docs.md)

### `import_module`

Occurrences: 2

Context: ...name(module_name)              module = importlib.import_module(f".{module_name}", "transformers.models")        ...

[View in documentation](video_processing_auto.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...logging,     safe_load_json_file, ) from ...utils.import_utils import requires from ...video_processing_utils im...

[View in documentation](video_processing_auto.py_docs.md)

### `importlib`

Occurrences: 3

Context: ... License. """AutoVideoProcessor class."""  import importlib import os from collections import OrderedDict fro...

[View in documentation](video_processing_auto.py_docs.md)

### `is_torchvision_available`

Occurrences: 2

Context: ...E,     VIDEO_PROCESSOR_NAME,     cached_file,     is_torchvision_available,     logging,     safe_load_json_file, ) from ......

[View in documentation](video_processing_auto.py_docs.md)

### `llava_next_video`

Occurrences: 1

Context: ...ternvl", "InternVLVideoProcessor"),             ("llava_next_video", "LlavaNextVideoVideoProcessor"),             ("...

[View in documentation](video_processing_auto.py_docs.md)

### `llava_onevision`

Occurrences: 1

Context: ...", "LlavaNextVideoVideoProcessor"),             ("llava_onevision", "LlavaOnevisionVideoProcessor"),             ("...

[View in documentation](video_processing_auto.py_docs.md)

### `local`

Occurrences: 2

Context: ...ry to load the video processor configuration from local files.      <Tip>      Passing `token=True` is re...

[View in documentation](video_processing_auto.py_docs.md)

### `local_files_only`

Occurrences: 6

Context: ...] = None,     revision: Optional[str] = None,     local_files_only: bool = False,     **kwargs, ):     """     Loads...

[View in documentation](video_processing_auto.py_docs.md)

### `main_module`

Occurrences: 3

Context: ...er dummy to get an appropriate error message.     main_module = importlib.import_module("transformers")     if ...

[View in documentation](video_processing_auto.py_docs.md)

### `method`

Occurrences: 4

Context: ...          [`~BaseVideoProcessor.save_pretrained`] method, e.g., `./my_model_directory/`.          cache_di...

[View in documentation](video_processing_auto.py_docs.md)

### `model_type`

Occurrences: 4

Context: ...2", "VJEPA2VideoProcessor"),         ]     )  for model_type, video_processors in VIDEO_PROCESSOR_MAPPING_NAME...

[View in documentation](video_processing_auto.py_docs.md)

### `model_type_to_module_name`

Occurrences: 2

Context: ...t (     CONFIG_MAPPING_NAMES,     AutoConfig,     model_type_to_module_name,     replace_list_option_in_docstrings, )   logge...

[View in documentation](video_processing_auto.py_docs.md)

### `module_name`

Occurrences: 4

Context: ...ocessor_class_from_name(class_name: str):     for module_name, extractors in VIDEO_PROCESSOR_MAPPING_NAMES.item...

[View in documentation](video_processing_auto.py_docs.md)

### `my_model_directory`

Occurrences: 3

Context: ...VideoProcessor.save_pretrained`] method, e.g., `./my_model_directory/`.          cache_dir (`str` or `os.PathLike`, *o...

[View in documentation](video_processing_auto.py_docs.md)

### `perception_lm`

Occurrences: 1

Context: ...", "LlavaOnevisionVideoProcessor"),             ("perception_lm", "PerceptionLMVideoProcessor"),             ("qw...

[View in documentation](video_processing_auto.py_docs.md)

### `preprocessor_config`

Occurrences: 1

Context: ...e*, e.g.,                   `./my_model_directory/preprocessor_config.json`.             cache_dir (`str` or `os.PathLi...

[View in documentation](video_processing_auto.py_docs.md)

### `pretrained_model_name_or_path`

Occurrences: 15

Context: ...return None   def get_video_processor_config(     pretrained_model_name_or_path: Union[str, os.PathLike],     cache_dir: Optional...

[View in documentation](video_processing_auto.py_docs.md)

### `processor_config`

Occurrences: 1

Context: ...ng both configs because almost all models have a `processor_config.json` but     # not all of these are nested. We n...

[View in documentation](video_processing_auto.py_docs.md)

### `processor_dict`

Occurrences: 3

Context: ...  if resolved_processor_file is not None:         processor_dict = safe_load_json_file(resolved_processor_file)   ...

[View in documentation](video_processing_auto.py_docs.md)

### `register`

Occurrences: 4

Context: ...ING_NAMES)}"         )      @staticmethod     def register(         config_class,         video_processor_cl...

[View in documentation](video_processing_auto.py_docs.md)

### `register_for_auto_class`

Occurrences: 1

Context: ...evision", None)             video_processor_class.register_for_auto_class()             return video_processor_class.from_d...

[View in documentation](video_processing_auto.py_docs.md)

### `replace_list_option_in_docstrings`

Occurrences: 2

Context: ...   AutoConfig,     model_type_to_module_name,     replace_list_option_in_docstrings, )   logger = logging.get_logger(__name__)   if T...

[View in documentation](video_processing_auto.py_docs.md)

### `requires`

Occurrences: 2

Context: ...ad_json_file, ) from ...utils.import_utils import requires from ...video_processing_utils import BaseVideoPr...

[View in documentation](video_processing_auto.py_docs.md)

### `resolve_trust_remote_code`

Occurrences: 2

Context: ...odule_utils import get_class_from_dynamic_module, resolve_trust_remote_code from ...utils import (     CONFIG_NAME,     IMAGE...

[View in documentation](video_processing_auto.py_docs.md)

### `resolved_file`

Occurrences: 2

Context: ... )     resolved_video_processor_files = [         resolved_file         for filename in [VIDEO_PROCESSOR_NAME, IM...

[View in documentation](video_processing_auto.py_docs.md)

### `resolved_processor_file`

Occurrences: 4

Context: ...nested processor config, if available in repo     resolved_processor_file = cached_file(         pretrained_model_name_or_p...

[View in documentation](video_processing_auto.py_docs.md)

### `resolved_video_processor_file`

Occurrences: 4

Context: ...        )         )         is not None     ]     resolved_video_processor_file = resolved_video_processor_files[0] if resolved_v...

[View in documentation](video_processing_auto.py_docs.md)

### `resolved_video_processor_files`

Occurrences: 3

Context: ...e_exceptions_for_missing_entries=False,     )     resolved_video_processor_files = [         resolved_file         for filename in...

[View in documentation](video_processing_auto.py_docs.md)

### `return_unused_kwargs`

Occurrences: 2

Context: ...           identifier allowed by git.             return_unused_kwargs (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](video_processing_auto.py_docs.md)

### `safe_load_json_file`

Occurrences: 3

Context: ...e,     is_torchvision_available,     logging,     safe_load_json_file, ) from ...utils.import_utils import requires fro...

[View in documentation](video_processing_auto.py_docs.md)

### `save_pretrained`

Occurrences: 4

Context: ...ved using the               [`~BaseVideoProcessor.save_pretrained`] method, e.g., `./my_model_directory/`.         ...

[View in documentation](video_processing_auto.py_docs.md)

### `saved_model`

Occurrences: 2

Context: ...rocessor was saved using *save_pretrained('./test/saved_model/')*)         >>> # video_processor = AutoVideoPro...

[View in documentation](video_processing_auto.py_docs.md)

### `that`

Occurrences: 2

Context: ...lass, but maybe it's because a dep is missing. In that case, the class will be in the main     # init an...

[View in documentation](video_processing_auto.py_docs.md)

### `transformers`

Occurrences: 5

Context: ... completion suggestion performance when     # the transformers package is used with Microsoft's Pylance language...

[View in documentation](video_processing_auto.py_docs.md)

### `trust_remote_code`

Occurrences: 8

Context: ..._processor` and is otherwise ignored.             trust_remote_code (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](video_processing_auto.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport os from collections import OrderedDict from typing import TYPE_CHECKING, Optional, Union  # Build th...

[View in documentation](video_processing_auto.py_docs.md)

### `unused_kwargs`

Occurrences: 2

Context: ...      functions returns a `Tuple(video_processor, unused_kwargs)` where *unused_kwargs* is a dictionary          ...

[View in documentation](video_processing_auto.py_docs.md)

### `upstream_repo`

Occurrences: 3

Context: ..."--" in video_processor_auto_map:                 upstream_repo = video_processor_auto_map.split("--")[0]        ...

[View in documentation](video_processing_auto.py_docs.md)

### `video_llava`

Occurrences: 1

Context: ...a_3", "VideoLlama3VideoProcessor"),             ("video_llava", "VideoLlavaVideoProcessor"),             ("vide...

[View in documentation](video_processing_auto.py_docs.md)

### `video_processing_utils`

Occurrences: 2

Context: ...rom ...utils.import_utils import requires from ...video_processing_utils import BaseVideoProcessor from .auto_factory impo...

[View in documentation](video_processing_auto.py_docs.md)

### `video_processor`

Occurrences: 11

Context: ... from transformers import AutoVideoProcessor      video_processor = AutoVideoProcessor.from_pretrained("llava-hf/ll...

[View in documentation](video_processing_auto.py_docs.md)

### `video_processor_auto_map`

Occurrences: 10

Context: ...ig_dict.get("video_processor_type", None)         video_processor_auto_map = None         if "AutoVideoProcessor" in config_...

[View in documentation](video_processing_auto.py_docs.md)

### `video_processor_class`

Occurrences: 20

Context: ...(pretrained_model_name_or_path, **kwargs)         video_processor_class = config_dict.get("video_processor_type", None)  ...

[View in documentation](video_processing_auto.py_docs.md)

### `video_processor_class_from_name`

Occurrences: 3

Context: ...PPING_NAMES, VIDEO_PROCESSOR_MAPPING_NAMES)   def video_processor_class_from_name(class_name: str):     for module_name, extractors...

[View in documentation](video_processing_auto.py_docs.md)

### `video_processor_class_inferred`

Occurrences: 3

Context: ...mage_processor_class is not None:                 video_processor_class_inferred = image_processor_class.replace("ImageProcessor",...

[View in documentation](video_processing_auto.py_docs.md)

### `video_processor_config`

Occurrences: 2

Context: ... configuration from huggingface.co and cache.     video_processor_config = get_video_processor_config("llava-hf/llava-onev...

[View in documentation](video_processing_auto.py_docs.md)

### `video_processor_dict`

Occurrences: 5

Context: ...d recebtly as nested or if it is legacy style     video_processor_dict = {}     if resolved_processor_file is not None: ...

[View in documentation](video_processing_auto.py_docs.md)

### `video_processor_type`

Occurrences: 4

Context: ...         video_processor_class = config_dict.get("video_processor_type", None)         video_processor_auto_map = None  ...

[View in documentation](video_processing_auto.py_docs.md)

### `video_processors`

Occurrences: 2

Context: ...ideoProcessor"),         ]     )  for model_type, video_processors in VIDEO_PROCESSOR_MAPPING_NAMES.items():     fas...

[View in documentation](video_processing_auto.py_docs.md)

### `will`

Occurrences: 8

Context: ...because a dep is missing. In that case, the class will be in the main     # init and we return the prope...

[View in documentation](video_processing_auto.py_docs.md)

