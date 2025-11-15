# Keywords: video_processing_utils.py

**File**: `src/transformers/video_processing_utils.py`
**Keywords extracted**: 200

---

## Keyword Index

### `AssertionError`

Occurrences: 1

Context: ...os.path.isfile(save_directory):             raise AssertionError(f"Provided path ({save_directory}) should be a di...

[View in documentation](video_processing_utils.py_docs.md)

### `AttributeError`

Occurrences: 1

Context: ...     setattr(self, key, value)             except AttributeError as err:                 logger.error(f"Can't set ...

[View in documentation](video_processing_utils.py_docs.md)

### `AutoVideoProcessor`

Occurrences: 4

Context: ...     def register_for_auto_class(cls, auto_class="AutoVideoProcessor"):         """         Register this class with a...

[View in documentation](video_processing_utils.py_docs.md)

### `BaseImageProcessorFast`

Occurrences: 2

Context: ..._dict, ) from .image_processing_utils_fast import BaseImageProcessorFast from .image_utils import (     ChannelDimension, ...

[View in documentation](video_processing_utils.py_docs.md)

### `BaseVideoProcessor`

Occurrences: 6

Context: ...equires(backends=("vision", "torchvision")) class BaseVideoProcessor(BaseImageProcessorFast):     _auto_class = None  ...

[View in documentation](video_processing_utils.py_docs.md)

### `BatchFeature`

Occurrences: 5

Context: ...ct_save from .image_processing_utils import (     BatchFeature,     get_size_dict, ) from .image_processing_util...

[View in documentation](video_processing_utils.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...rt os import warnings from collections.abc import Callable from copy import deepcopy from functools import p...

[View in documentation](video_processing_utils.py_docs.md)

### `ChannelDimension`

Occurrences: 11

Context: ...ImageProcessorFast from .image_utils import (     ChannelDimension,     SizeDict,     validate_kwargs, ) from .proce...

[View in documentation](video_processing_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](video_processing_utils.py_docs.md)

### `ImagVideoProcessorBase`

Occurrences: 1

Context: ...video processor of type [`~video_processing_utils.ImagVideoProcessorBase`].          Examples:          ```python         ...

[View in documentation](video_processing_utils.py_docs.md)

### `InterpolationMode`

Occurrences: 1

Context: ...ize: SizeDict,         interpolation: Optional["F.InterpolationMode"],         do_center_crop: bool,         crop_siz...

[View in documentation](video_processing_utils.py_docs.md)

### `LlavaOnevisionVideoProcessor`

Occurrences: 6

Context: ... show the examples on a         # derived class: *LlavaOnevisionVideoProcessor*         video_processor = LlavaOnevisionVideoPro...

[View in documentation](video_processing_utils.py_docs.md)

### `PathLike`

Occurrences: 12

Context: ...     pretrained_model_name_or_path: Union[str, os.PathLike],         cache_dir: Optional[Union[str, os.PathL...

[View in documentation](video_processing_utils.py_docs.md)

### `PushToHubMixin`

Occurrences: 1

Context: ...l key word arguments passed along to the [`~utils.PushToHubMixin.push_to_hub`] method.         """         if os.p...

[View in documentation](video_processing_utils.py_docs.md)

### `SizeDict`

Occurrences: 4

Context: ...m .image_utils import (     ChannelDimension,     SizeDict,     validate_kwargs, ) from .processing_utils im...

[View in documentation](video_processing_utils.py_docs.md)

### `TensorType`

Occurrences: 3

Context: ...    PROCESSOR_NAME,     VIDEO_PROCESSOR_NAME,     TensorType,     add_start_docstrings,     copy_func,     dow...

[View in documentation](video_processing_utils.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ... validate_kwargs, ) from .processing_utils import Unpack, VideosKwargs from .utils import (     IMAGE_PROC...

[View in documentation](video_processing_utils.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...one and num_frames is not None:             raise ValueError(                 "`num_frames`, `fps`, and `sampl...

[View in documentation](video_processing_utils.py_docs.md)

### `VideoInput`

Occurrences: 5

Context: ...ls import requires from .video_utils import (     VideoInput,     VideoMetadata,     group_videos_by_shape,   ...

[View in documentation](video_processing_utils.py_docs.md)

### `VideoMetadata`

Occurrences: 6

Context: ...es from .video_utils import (     VideoInput,     VideoMetadata,     group_videos_by_shape,     infer_channel_dim...

[View in documentation](video_processing_utils.py_docs.md)

### `VideoProcessor`

Occurrences: 1

Context: ..."   @add_start_docstrings(     "Constructs a base VideoProcessor.",     BASE_VIDEO_PROCESSOR_DOCSTRING, ) @require...

[View in documentation](video_processing_utils.py_docs.md)

### `VideoProcessorBase`

Occurrences: 10

Context: ...  Instantiate a type of [`~video_processing_utils.VideoProcessorBase`] from an video processor.          Args:        ...

[View in documentation](video_processing_utils.py_docs.md)

### `VideosKwargs`

Occurrences: 4

Context: ...e_kwargs, ) from .processing_utils import Unpack, VideosKwargs from .utils import (     IMAGE_PROCESSOR_NAME,   ...

[View in documentation](video_processing_utils.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...key, deepcopy(getattr(self, key, None)))      def __call__(self, videos, **kwargs) -> BatchFeature:         ...

[View in documentation](video_processing_utils.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...el_input_names = ["pixel_values_videos"]      def __init__(self, **kwargs: Unpack[VideosKwargs]) -> None:   ...

[View in documentation](video_processing_utils.py_docs.md)

### `__repr__`

Occurrences: 1

Context: ...     writer.write(self.to_json_string())      def __repr__(self):         return f"{self.__class__.__name__}...

[View in documentation](video_processing_utils.py_docs.md)

### `_decode_and_sample_videos`

Occurrences: 2

Context: ...num_frames).int()         return indices      def _decode_and_sample_videos(         self,         videos: VideoInput,       ...

[View in documentation](video_processing_utils.py_docs.md)

### `_prepare_input_videos`

Occurrences: 2

Context: ...)          return videos, video_metadata      def _prepare_input_videos(         self,         videos: VideoInput,       ...

[View in documentation](video_processing_utils.py_docs.md)

### `_preprocess`

Occurrences: 3

Context: ...rgs)          # Pop kwargs that are not needed in _preprocess         kwargs.pop("data_format")         return_...

[View in documentation](video_processing_utils.py_docs.md)

### `add_start_docstrings`

Occurrences: 3

Context: ...ME,     VIDEO_PROCESSOR_NAME,     TensorType,     add_start_docstrings,     copy_func,     download_url,     is_offline_...

[View in documentation](video_processing_utils.py_docs.md)

### `auto_class`

Occurrences: 8

Context: ...@classmethod     def register_for_auto_class(cls, auto_class="AutoVideoProcessor"):         """         Regist...

[View in documentation](video_processing_utils.py_docs.md)

### `auto_module`

Occurrences: 2

Context: ...ame__          import transformers.models.auto as auto_module          if not hasattr(auto_module, auto_class):...

[View in documentation](video_processing_utils.py_docs.md)

### `cache`

Occurrences: 3

Context: ... should be cached if the                 standard cache should not be used.             force_download (`...

[View in documentation](video_processing_utils.py_docs.md)

### `cache_dir`

Occurrences: 10

Context: ...el_name_or_path: Union[str, os.PathLike],         cache_dir: Optional[Union[str, os.PathLike]] = None,       ...

[View in documentation](video_processing_utils.py_docs.md)

### `cached_file`

Occurrences: 4

Context: ...    safe_load_json_file, ) from .utils.hub import cached_file from .utils.import_utils import requires from .vi...

[View in documentation](video_processing_utils.py_docs.md)

### `captured_kwargs`

Occurrences: 1

Context: ...atchFeature:         validate_kwargs(             captured_kwargs=kwargs.keys(),             valid_processor_keys=l...

[View in documentation](video_processing_utils.py_docs.md)

### `center_crop`

Occurrences: 2

Context: ...         Size of the output video after applying `center_crop`. Can be overridden by `crop_size` in the `prepro...

[View in documentation](video_processing_utils.py_docs.md)

### `channels_first`

Occurrences: 2

Context: ... the output video. Can be one of:             - `"channels_first"` or `ChannelDimension.FIRST`: video in (num_chan...

[View in documentation](video_processing_utils.py_docs.md)

### `channels_last`

Occurrences: 2

Context: ..._channels, height, width) format.             - `"channels_last"` or `ChannelDimension.LAST`: video in (height, w...

[View in documentation](video_processing_utils.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ense.  import json import os import warnings from collections.abc import Callable from copy import deepcopy from fu...

[View in documentation](video_processing_utils.py_docs.md)

### `commit_message`

Occurrences: 4

Context: ...ist_ok=True)          if push_to_hub:             commit_message = kwargs.pop("commit_message", None)             ...

[View in documentation](video_processing_utils.py_docs.md)

### `convert_to_rgb`

Occurrences: 2

Context: ...return self.preprocess(videos, **kwargs)      def convert_to_rgb(         self,         video: "torch.Tensor",    ...

[View in documentation](video_processing_utils.py_docs.md)

### `copy`

Occurrences: 4

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](video_processing_utils.py_docs.md)

### `copy_func`

Occurrences: 2

Context: ...ME,     TensorType,     add_start_docstrings,     copy_func,     download_url,     is_offline_mode,     is_re...

[View in documentation](video_processing_utils.py_docs.md)

### `crop_size`

Occurrences: 18

Context: ...hether to center crop the video to the specified `crop_size`. Can be overridden by `do_center_crop` in the   ...

[View in documentation](video_processing_utils.py_docs.md)

### `custom_object_save`

Occurrences: 2

Context: ...ate_typed_dict  from .dynamic_module_utils import custom_object_save from .image_processing_utils import (     BatchFe...

[View in documentation](video_processing_utils.py_docs.md)

### `data_format`

Occurrences: 2

Context: ...`pt, otherwise returns a list of tensors.         data_format (`ChannelDimension` or `str`, *optional*, default...

[View in documentation](video_processing_utils.py_docs.md)

### `deepcopy`

Occurrences: 3

Context: ... collections.abc import Callable from copy import deepcopy from functools import partial from typing import ...

[View in documentation](video_processing_utils.py_docs.md)

### `default_to_square`

Occurrences: 6

Context: ...both the height and width can be divided.         default_to_square (`bool`, *optional*, defaults to `self.default_to...

[View in documentation](video_processing_utils.py_docs.md)

### `do_center_crop`

Occurrences: 6

Context: ...le` parameter in the `preprocess` method.         do_center_crop (`bool`, *optional*, defaults to `self.do_center_...

[View in documentation](video_processing_utils.py_docs.md)

### `do_convert_rgb`

Occurrences: 4

Context: ...td` parameter in the `preprocess` method.         do_convert_rgb (`bool`, *optional*, defaults to `self.image_std`...

[View in documentation](video_processing_utils.py_docs.md)

### `do_normalize`

Occurrences: 11

Context: ...or` parameter in the `preprocess` method.         do_normalize (`bool`, *optional*, defaults to `self.do_normali...

[View in documentation](video_processing_utils.py_docs.md)

### `do_rescale`

Occurrences: 7

Context: ...` in the `preprocess`             method.         do_rescale (`bool`, *optional*, defaults to `self.do_rescale...

[View in documentation](video_processing_utils.py_docs.md)

### `do_resize`

Occurrences: 8

Context: ...IDEO_PROCESSOR_DOCSTRING = r"""     Args:         do_resize (`bool`, *optional*, defaults to `self.do_resize`...

[View in documentation](video_processing_utils.py_docs.md)

### `do_sample_frames`

Occurrences: 14

Context: ...duration, fps and total number of frames.         do_sample_frames (`int`, *optional*, defaults to `self.do_sample_f...

[View in documentation](video_processing_utils.py_docs.md)

### `download_url`

Occurrences: 2

Context: ...ype,     add_start_docstrings,     copy_func,     download_url,     is_offline_mode,     is_remote_url,     is_t...

[View in documentation](video_processing_utils.py_docs.md)

### `dynamic_module_utils`

Occurrences: 1

Context: ...hub.dataclasses import validate_typed_dict  from .dynamic_module_utils import custom_object_save from .image_processing_...

[View in documentation](video_processing_utils.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...not a file")          os.makedirs(save_directory, exist_ok=True)          if push_to_hub:             commit...

[View in documentation](video_processing_utils.py_docs.md)

### `feature_extractor`

Occurrences: 1

Context: ...g containing all the attributes that make up this feature_extractor instance in JSON format.         """         dict...

[View in documentation](video_processing_utils.py_docs.md)

### `fetch_images`

Occurrences: 1

Context: ...s], dim=0)                     for images in self.fetch_images(videos)                 ]                 if do_s...

[View in documentation](video_processing_utils.py_docs.md)

### `fetch_videos`

Occurrences: 3

Context: ...se:                 videos, video_metadata = self.fetch_videos(videos, sample_indices_fn=sample_indices_fn)     ...

[View in documentation](video_processing_utils.py_docs.md)

### `file_type`

Occurrences: 1

Context: ....pop("_from_auto", False)          user_agent = {"file_type": "video processor", "from_auto_class": from_auto...

[View in documentation](video_processing_utils.py_docs.md)

### `files_timestamps`

Occurrences: 2

Context: ... self._create_repo(repo_id, **kwargs)             files_timestamps = self._get_files_timestamps(save_directory)     ...

[View in documentation](video_processing_utils.py_docs.md)

### `force_download`

Occurrences: 10

Context: ...Optional[Union[str, os.PathLike]] = None,         force_download: bool = False,         local_files_only: bool = F...

[View in documentation](video_processing_utils.py_docs.md)

### `frames_indices`

Occurrences: 1

Context: ...es_fn(metadata=metadata)                 metadata.frames_indices = indices                 sampled_videos.append(v...

[View in documentation](video_processing_utils.py_docs.md)

### `from_auto_class`

Occurrences: 3

Context: ...line = kwargs.pop("_from_pipeline", None)         from_auto_class = kwargs.pop("_from_auto", False)          user_a...

[View in documentation](video_processing_utils.py_docs.md)

### `from_dict`

Occurrences: 3

Context: ...model_name_or_path, **kwargs)          return cls.from_dict(video_processor_dict, **kwargs)      def save_pre...

[View in documentation](video_processing_utils.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...self.to_json_string()}"      @classmethod     def from_json_file(cls, json_file: Union[str, os.PathLike]):        ...

[View in documentation](video_processing_utils.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ... H, W) numpy arrays                 video = torch.from_numpy(video).contiguous()              # Infer the chan...

[View in documentation](video_processing_utils.py_docs.md)

### `from_pipeline`

Occurrences: 3

Context: ... subfolder = kwargs.pop("subfolder", "")          from_pipeline = kwargs.pop("_from_pipeline", None)         from...

[View in documentation](video_processing_utils.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...or_type=return_tensors)      @classmethod     def from_pretrained(         cls,         pretrained_model_name_or_pa...

[View in documentation](video_processing_utils.py_docs.md)

### `functional`

Occurrences: 1

Context: ...able():     from torchvision.transforms.v2 import functional as F   logger = logging.get_logger(__name__)   BA...

[View in documentation](video_processing_utils.py_docs.md)

### `functools`

Occurrences: 1

Context: ...bc import Callable from copy import deepcopy from functools import partial from typing import Any, Optional, ...

[View in documentation](video_processing_utils.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...orms.v2 import functional as F   logger = logging.get_logger(__name__)   BASE_VIDEO_PROCESSOR_DOCSTRING = r"""...

[View in documentation](video_processing_utils.py_docs.md)

### `get_size_dict`

Occurrences: 3

Context: ...e_processing_utils import (     BatchFeature,     get_size_dict, ) from .image_processing_utils_fast import BaseI...

[View in documentation](video_processing_utils.py_docs.md)

### `get_video_processor_dict`

Occurrences: 2

Context: ...token          video_processor_dict, kwargs = cls.get_video_processor_dict(pretrained_model_name_or_path, **kwargs)         ...

[View in documentation](video_processing_utils.py_docs.md)

### `grayscale_to_rgb`

Occurrences: 1

Context: ...e converted video.         """          video = F.grayscale_to_rgb(video)         if video.shape[-3] == 3 or not (vi...

[View in documentation](video_processing_utils.py_docs.md)

### `group_videos_by_shape`

Occurrences: 3

Context: ...s import (     VideoInput,     VideoMetadata,     group_videos_by_shape,     infer_channel_dimension_format,     is_valid...

[View in documentation](video_processing_utils.py_docs.md)

### `grouped_videos`

Occurrences: 4

Context: ...Group videos by size for batched resizing         grouped_videos, grouped_videos_index = group_videos_by_shape(vid...

[View in documentation](video_processing_utils.py_docs.md)

### `grouped_videos_index`

Occurrences: 4

Context: ...size for batched resizing         grouped_videos, grouped_videos_index = group_videos_by_shape(videos)         resized_v...

[View in documentation](video_processing_utils.py_docs.md)

### `huggingface.co`

Occurrences: 7

Context: ...o hosted inside a model repo on                   huggingface.co.                 - a path to a *directory* contai...

[View in documentation](video_processing_utils.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ort Any, Optional, Union  import numpy as np from huggingface_hub.dataclasses import validate_typed_dict  from .dyn...

[View in documentation](video_processing_utils.py_docs.md)

### `huggingface_hub.dataclasses`

Occurrences: 1

Context: ...ort Any, Optional, Union  import numpy as np from huggingface_hub.dataclasses import validate_typed_dict  from .dynamic_module_...

[View in documentation](video_processing_utils.py_docs.md)

### `image_mean`

Occurrences: 7

Context: ...ze` parameter in the `preprocess` method.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](video_processing_utils.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...amic_module_utils import custom_object_save from .image_processing_utils import (     BatchFeature,     get_size_dict, ) f...

[View in documentation](video_processing_utils.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...rt (     BatchFeature,     get_size_dict, ) from .image_processing_utils_fast import BaseImageProcessorFast from .image_utils i...

[View in documentation](video_processing_utils.py_docs.md)

### `image_processor`

Occurrences: 1

Context: ...              Path to the JSON file in which this image_processor instance's parameters will be saved.         """ ...

[View in documentation](video_processing_utils.py_docs.md)

### `image_std`

Occurrences: 8

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](video_processing_utils.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ng_utils_fast import BaseImageProcessorFast from .image_utils import (     ChannelDimension,     SizeDict,     ...

[View in documentation](video_processing_utils.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ... ) from .utils.hub import cached_file from .utils.import_utils import requires from .video_utils import (     Vi...

[View in documentation](video_processing_utils.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 2

Context: ...    VideoMetadata,     group_videos_by_shape,     infer_channel_dimension_format,     is_valid_video,     load_video,     make_bat...

[View in documentation](video_processing_utils.py_docs.md)

### `input_data_format`

Occurrences: 9

Context: ...nnel dimension format of the input video.         input_data_format (`ChannelDimension` or `str`, *optional*):       ...

[View in documentation](video_processing_utils.py_docs.md)

### `is_local`

Occurrences: 3

Context: ...path = str(pretrained_model_name_or_path)         is_local = os.path.isdir(pretrained_model_name_or_path)   ...

[View in documentation](video_processing_utils.py_docs.md)

### `is_offline_mode`

Occurrences: 2

Context: ..._docstrings,     copy_func,     download_url,     is_offline_mode,     is_remote_url,     is_torch_available,     i...

[View in documentation](video_processing_utils.py_docs.md)

### `is_remote_url`

Occurrences: 2

Context: ..._func,     download_url,     is_offline_mode,     is_remote_url,     is_torch_available,     is_torchcodec_availa...

[View in documentation](video_processing_utils.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ..._url,     is_offline_mode,     is_remote_url,     is_torch_available,     is_torchcodec_available,     is_torchvision_...

[View in documentation](video_processing_utils.py_docs.md)

### `is_torchcodec_available`

Occurrences: 2

Context: ...e,     is_remote_url,     is_torch_available,     is_torchcodec_available,     is_torchvision_v2_available,     logging,   ...

[View in documentation](video_processing_utils.py_docs.md)

### `is_valid_video`

Occurrences: 3

Context: ...by_shape,     infer_channel_dimension_format,     is_valid_video,     load_video,     make_batched_metadata,     m...

[View in documentation](video_processing_utils.py_docs.md)

### `json`

Occurrences: 6

Context: ...ions and # limitations under the License.  import json import os import warnings from collections.abc im...

[View in documentation](video_processing_utils.py_docs.md)

### `json_file`

Occurrences: 3

Context: ...)}"      @classmethod     def from_json_file(cls, json_file: Union[str, os.PathLike]):         """         In...

[View in documentation](video_processing_utils.py_docs.md)

### `json_file_path`

Occurrences: 3

Context: ...ort_keys=True) + "\n"      def to_json_file(self, json_file_path: Union[str, os.PathLike]):         """         Sa...

[View in documentation](video_processing_utils.py_docs.md)

### `kwarg_name`

Occurrences: 3

Context: ...from the instance, or is set to None.         for kwarg_name in self.valid_kwargs.__annotations__:            ...

[View in documentation](video_processing_utils.py_docs.md)

### `load_video`

Occurrences: 2

Context: ...channel_dimension_format,     is_valid_video,     load_video,     make_batched_metadata,     make_batched_vide...

[View in documentation](video_processing_utils.py_docs.md)

### `local_files_only`

Occurrences: 12

Context: ...ne,         force_download: bool = False,         local_files_only: bool = False,         token: Optional[Union[str,...

[View in documentation](video_processing_utils.py_docs.md)

### `make_batched_metadata`

Occurrences: 2

Context: ...n_format,     is_valid_video,     load_video,     make_batched_metadata,     make_batched_videos,     reorder_videos, )  ...

[View in documentation](video_processing_utils.py_docs.md)

### `make_batched_videos`

Occurrences: 3

Context: ...o,     load_video,     make_batched_metadata,     make_batched_videos,     reorder_videos, )   if is_torch_available():...

[View in documentation](video_processing_utils.py_docs.md)

### `method`

Occurrences: 17

Context: ...        `do_resize` parameter in the `preprocess` method.         size (`dict`, *optional*, defaults to `s...

[View in documentation](video_processing_utils.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...adata = False     valid_kwargs = VideosKwargs     model_input_names = ["pixel_values_videos"]      def __init__(self,...

[View in documentation](video_processing_utils.py_docs.md)

### `model_valid_processing_keys`

Occurrences: 3

Context: ...rgs in a list for further processing         self.model_valid_processing_keys = list(self.valid_kwargs.__annotations__.keys()) ...

[View in documentation](video_processing_utils.py_docs.md)

### `my_model_directory`

Occurrences: 2

Context: ...e_pretrained`] method, e.g.,                   `./my_model_directory/`.                 - a path or url to a saved vid...

[View in documentation](video_processing_utils.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...ls_first"` or `ChannelDimension.FIRST`: video in (num_channels, height, width) format.             - `"channels_...

[View in documentation](video_processing_utils.py_docs.md)

### `num_frames`

Occurrences: 23

Context: ...processing or to process the whole video.         num_frames (`int`, *optional*, defaults to `self.num_frames`...

[View in documentation](video_processing_utils.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...l from typing import Any, Optional, Union  import numpy as np from huggingface_hub.dataclasses import val...

[View in documentation](video_processing_utils.py_docs.md)

### `object_class`

Occurrences: 1

Context: ...__doc__.format(         object="video processor", object_class="AutoVideoProcessor", object_files="video process...

[View in documentation](video_processing_utils.py_docs.md)

### `object_files`

Occurrences: 1

Context: ...eo processor", object_class="AutoVideoProcessor", object_files="video processor file"     ) ...

[View in documentation](video_processing_utils.py_docs.md)

### `output_video_processor_file`

Occurrences: 4

Context: ...ames, we can load using `from_pretrained`         output_video_processor_file = os.path.join(save_directory, VIDEO_PROCESSOR_NA...

[View in documentation](video_processing_utils.py_docs.md)

### `param_name`

Occurrences: 1

Context: ...        self.crop_size = get_size_dict(crop_size, param_name="crop_size") if crop_size is not None else None  ...

[View in documentation](video_processing_utils.py_docs.md)

### `partial`

Occurrences: 2

Context: ...e from copy import deepcopy from functools import partial from typing import Any, Optional, Union  import n...

[View in documentation](video_processing_utils.py_docs.md)

### `pil_to_tensor`

Occurrences: 1

Context: ...    videos = [                     torch.stack([F.pil_to_tensor(image) for image in images], dim=0)              ...

[View in documentation](video_processing_utils.py_docs.md)

### `pixel_values_videos`

Occurrences: 2

Context: ...d_kwargs = VideosKwargs     model_input_names = ["pixel_values_videos"]      def __init__(self, **kwargs: Unpack[Videos...

[View in documentation](video_processing_utils.py_docs.md)

### `pr_number`

Occurrences: 1

Context: ...made on the Hub, you can pass `revision="refs/pr/<pr_number>"`.                  </Tip>              return_u...

[View in documentation](video_processing_utils.py_docs.md)

### `preprocess`

Occurrences: 15

Context: ... by the             `do_resize` parameter in the `preprocess` method.         size (`dict`, *optional*, defaul...

[View in documentation](video_processing_utils.py_docs.md)

### `preprocessed_videos`

Occurrences: 3

Context: ...metadata = kwargs.pop("return_metadata")          preprocessed_videos = self._preprocess(videos=videos, **kwargs)      ...

[View in documentation](video_processing_utils.py_docs.md)

### `pretrained_model_name_or_path`

Occurrences: 20

Context: ...hod     def from_pretrained(         cls,         pretrained_model_name_or_path: Union[str, os.PathLike],         cache_dir: Opti...

[View in documentation](video_processing_utils.py_docs.md)

### `processed_videos`

Occurrences: 8

Context: ... input videos for processing.         """         processed_videos = []         for video in videos:             # `...

[View in documentation](video_processing_utils.py_docs.md)

### `processed_videos_grouped`

Occurrences: 3

Context: ...x = group_videos_by_shape(resized_videos)         processed_videos_grouped = {}         for shape, stacked_videos in grouped...

[View in documentation](video_processing_utils.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...nsion,     SizeDict,     validate_kwargs, ) from .processing_utils import Unpack, VideosKwargs from .utils import ( ...

[View in documentation](video_processing_utils.py_docs.md)

### `processor_class`

Occurrences: 3

Context: ...__()          self._processor_class = kwargs.pop("processor_class", None)          # Additional attributes without ...

[View in documentation](video_processing_utils.py_docs.md)

### `processor_config`

Occurrences: 1

Context: ...ng both configs because almost all models have a `processor_config.json` but         # not all of these are nested. ...

[View in documentation](video_processing_utils.py_docs.md)

### `processor_dict`

Occurrences: 3

Context: ... resolved_processor_file is not None:             processor_dict = safe_load_json_file(resolved_processor_file)   ...

[View in documentation](video_processing_utils.py_docs.md)

### `push_to_hub`

Occurrences: 10

Context: ...ed(self, save_directory: Union[str, os.PathLike], push_to_hub: bool = False, **kwargs):         """         Sav...

[View in documentation](video_processing_utils.py_docs.md)

### `register_for_auto_class`

Occurrences: 1

Context: ...**video_processor_dict)      @classmethod     def register_for_auto_class(cls, auto_class="AutoVideoProcessor"):         ""...

[View in documentation](video_processing_utils.py_docs.md)

### `reorder_videos`

Occurrences: 3

Context: ...ke_batched_metadata,     make_batched_videos,     reorder_videos, )   if is_torch_available():     import torch  i...

[View in documentation](video_processing_utils.py_docs.md)

### `repo_id`

Occurrences: 6

Context: ...             repository you want to push to with `repo_id` (will default to the name of `save_directory` in...

[View in documentation](video_processing_utils.py_docs.md)

### `requires`

Occurrences: 2

Context: ...mport cached_file from .utils.import_utils import requires from .video_utils import (     VideoInput,     Vi...

[View in documentation](video_processing_utils.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...e and normalize             stacked_videos = self.rescale_and_normalize(                 stacked_videos, do_rescale, resc...

[View in documentation](video_processing_utils.py_docs.md)

### `rescale_factor`

Occurrences: 7

Context: ...ther to rescale the video by the specified scale `rescale_factor`. Can be overridden by the             `do_rescal...

[View in documentation](video_processing_utils.py_docs.md)

### `resized_videos`

Occurrences: 2

Context: ...ed_videos_grouped[shape] = stacked_videos         resized_videos = reorder_videos(resized_videos_grouped, grouped_...

[View in documentation](video_processing_utils.py_docs.md)

### `resized_videos_grouped`

Occurrences: 3

Context: ...eos_index = group_videos_by_shape(videos)         resized_videos_grouped = {}         for shape, stacked_videos in grouped...

[View in documentation](video_processing_utils.py_docs.md)

### `resolved_file`

Occurrences: 2

Context: ...ved_video_processor_files = [                     resolved_file                     for filename in [video_proces...

[View in documentation](video_processing_utils.py_docs.md)

### `resolved_processor_file`

Occurrences: 5

Context: ..._file = pretrained_model_name_or_path             resolved_processor_file = None             is_local = True         elif i...

[View in documentation](video_processing_utils.py_docs.md)

### `resolved_video_processor_file`

Occurrences: 7

Context: ...sfile(pretrained_model_name_or_path):             resolved_video_processor_file = pretrained_model_name_or_path             resol...

[View in documentation](video_processing_utils.py_docs.md)

### `resolved_video_processor_files`

Occurrences: 3

Context: ..._entries=False,                 )                 resolved_video_processor_files = [                     resolved_file            ...

[View in documentation](video_processing_utils.py_docs.md)

### `return_metadata`

Occurrences: 5

Context: ...device is inferred from the input videos.         return_metadata (`bool`, *optional*):             Whether to retu...

[View in documentation](video_processing_utils.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ... per second when `do_sample_frames=True`.         return_tensors (`str` or `TensorType`, *optional*):             ...

[View in documentation](video_processing_utils.py_docs.md)

### `return_unused_kwargs`

Occurrences: 6

Context: ...r_number>"`.                  </Tip>              return_unused_kwargs (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](video_processing_utils.py_docs.md)

### `safe_load_json_file`

Occurrences: 3

Context: ...    is_torchvision_v2_available,     logging,     safe_load_json_file, ) from .utils.hub import cached_file from .utils...

[View in documentation](video_processing_utils.py_docs.md)

### `sample_frames`

Occurrences: 2

Context: ...ideo[..., :3, :, :]         return video      def sample_frames(         self,         metadata: VideoMetadata,  ...

[View in documentation](video_processing_utils.py_docs.md)

### `sample_indices_fn`

Occurrences: 13

Context: ...Error(                 "`num_frames`, `fps`, and `sample_indices_fn` are mutually exclusive arguments, please use onl...

[View in documentation](video_processing_utils.py_docs.md)

### `sampled_metadata`

Occurrences: 3

Context: ...ames:             sampled_videos = []             sampled_metadata = []             for video, metadata in zip(video...

[View in documentation](video_processing_utils.py_docs.md)

### `sampled_videos`

Occurrences: 3

Context: ...ideo(videos[0]) and do_sample_frames:             sampled_videos = []             sampled_metadata = []           ...

[View in documentation](video_processing_utils.py_docs.md)

### `save_directory`

Occurrences: 12

Context: ...or_dict, **kwargs)      def save_pretrained(self, save_directory: Union[str, os.PathLike], push_to_hub: bool = Fal...

[View in documentation](video_processing_utils.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...     [`~video_processing_utils.VideoProcessorBase.save_pretrained`] method, e.g.,                   `./my_model_dir...

[View in documentation](video_processing_utils.py_docs.md)

### `saved_model`

Occurrences: 3

Context: ...deoProcessor.from_pretrained(             "./test/saved_model/"         )  # E.g. video processor (or model) wa...

[View in documentation](video_processing_utils.py_docs.md)

### `self.`

Occurrences: 57

Context: ...      do_resize (`bool`, *optional*, defaults to `self.do_resize`):             Whether to resize the vid...

[View in documentation](video_processing_utils.py_docs.md)

### `size_divisor`

Occurrences: 3

Context: ...r in the `preprocess`             method.         size_divisor (`int`, *optional*, defaults to `self.size_diviso...

[View in documentation](video_processing_utils.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ...          return json.dumps(dictionary, indent=2, sort_keys=True) + "\n"      def to_json_file(self, json_fil...

[View in documentation](video_processing_utils.py_docs.md)

### `stacked_videos`

Occurrences: 12

Context: ...   resized_videos_grouped = {}         for shape, stacked_videos in grouped_videos.items():             if do_conv...

[View in documentation](video_processing_utils.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...e(data={"pixel_values_videos": processed_videos}, tensor_type=return_tensors)      @classmethod     def from_pr...

[View in documentation](video_processing_utils.py_docs.md)

### `that`

Occurrences: 10

Context: ...     # Set default kwargs from self. This ensures that if a kwarg is not provided         # by the user,...

[View in documentation](video_processing_utils.py_docs.md)

### `those`

Occurrences: 1

Context: ...e`]: The video processor object instantiated from those             parameters.         """         video...

[View in documentation](video_processing_utils.py_docs.md)

### `to_dict`

Occurrences: 3

Context: ...     [`~video_processing_utils.VideoProcessorBase.to_dict`] method.             kwargs (`dict[str, Any]`): ...

[View in documentation](video_processing_utils.py_docs.md)

### `to_json_file`

Occurrences: 2

Context: ...ve_directory, VIDEO_PROCESSOR_NAME)          self.to_json_file(output_video_processor_file)         logger.info(...

[View in documentation](video_processing_utils.py_docs.md)

### `to_json_string`

Occurrences: 3

Context: ..._class__.__name__          return output      def to_json_string(self) -> str:         """         Serializes this...

[View in documentation](video_processing_utils.py_docs.md)

### `to_remove`

Occurrences: 3

Context: ...ate video_processor with kwargs if needed         to_remove = []         for key, value in kwargs.items():   ...

[View in documentation](video_processing_utils.py_docs.md)

### `to_tensor`

Occurrences: 1

Context: ...video, np.ndarray):                 # not using F.to_tensor as it doesn't handle (C, H, W) numpy arrays      ...

[View in documentation](video_processing_utils.py_docs.md)

### `torch`

Occurrences: 13

Context: ...r_videos, )   if is_torch_available():     import torch  if is_torchvision_v2_available():     from torch...

[View in documentation](video_processing_utils.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ...torch  if is_torchvision_v2_available():     from torchvision.transforms.v2 import functional as F   logger = logging.get_log...

[View in documentation](video_processing_utils.py_docs.md)

### `total_num_frames`

Occurrences: 9

Context: ...ps = fps if fps is not None else self.fps         total_num_frames = metadata.total_num_frames          # If num_fra...

[View in documentation](video_processing_utils.py_docs.md)

### `transformers.models.auto`

Occurrences: 1

Context: ... auto_class = auto_class.__name__          import transformers.models.auto as auto_module          if not hasattr(auto_modul...

[View in documentation](video_processing_utils.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport deepcopy from functools import partial from typing import Any, Optional, Union  import numpy as np f...

[View in documentation](video_processing_utils.py_docs.md)

### `unused_kwargs`

Occurrences: 4

Context: ...      functions returns a `Tuple(video_processor, unused_kwargs)` where *unused_kwargs* is a dictionary          ...

[View in documentation](video_processing_utils.py_docs.md)

### `user_agent`

Occurrences: 6

Context: ..._class = kwargs.pop("_from_auto", False)          user_agent = {"file_type": "video processor", "from_auto_cla...

[View in documentation](video_processing_utils.py_docs.md)

### `using_pipeline`

Occurrences: 1

Context: ...rom_pipeline is not None:             user_agent["using_pipeline"] = from_pipeline          if is_offline_mode() a...

[View in documentation](video_processing_utils.py_docs.md)

### `valid_kwargs`

Occurrences: 5

Context: ...o_metadata = None     return_metadata = False     valid_kwargs = VideosKwargs     model_input_names = ["pixel_va...

[View in documentation](video_processing_utils.py_docs.md)

### `valid_processor_keys`

Occurrences: 1

Context: ...       captured_kwargs=kwargs.keys(),             valid_processor_keys=list(self.valid_kwargs.__annotations__.keys()) + ...

[View in documentation](video_processing_utils.py_docs.md)

### `validate_kwargs`

Occurrences: 2

Context: ... import (     ChannelDimension,     SizeDict,     validate_kwargs, ) from .processing_utils import Unpack, VideosKw...

[View in documentation](video_processing_utils.py_docs.md)

### `validate_typed_dict`

Occurrences: 2

Context: ...mpy as np from huggingface_hub.dataclasses import validate_typed_dict  from .dynamic_module_utils import custom_object_...

[View in documentation](video_processing_utils.py_docs.md)

### `video_metadata`

Occurrences: 17

Context: ...     Whether to convert the video to RGB.         video_metadata (`VideoMetadata`, *optional*):             Metada...

[View in documentation](video_processing_utils.py_docs.md)

### `video_preprocessor_config`

Occurrences: 2

Context: ...e*, e.g.,                   `./my_model_directory/video_preprocessor_config.json`.             cache_dir (`str` or `os.PathLi...

[View in documentation](video_processing_utils.py_docs.md)

### `video_processing_config`

Occurrences: 1

Context: ...onevision-qwen2-0.5b-ov-hf"         )  # Download video_processing_config from huggingface.co and cache.         video_proc...

[View in documentation](video_processing_utils.py_docs.md)

### `video_processing_utils`

Occurrences: 10

Context: ... ):         r"""         Instantiate a type of [`~video_processing_utils.VideoProcessorBase`] from an video processor.    ...

[View in documentation](video_processing_utils.py_docs.md)

### `video_processor`

Occurrences: 20

Context: ...n this                 functions returns a `Tuple(video_processor, unused_kwargs)` where *unused_kwargs* is a dicti...

[View in documentation](video_processing_utils.py_docs.md)

### `video_processor_dict`

Occurrences: 20

Context: ...one:             kwargs["token"] = token          video_processor_dict, kwargs = cls.get_video_processor_dict(pretrained...

[View in documentation](video_processing_utils.py_docs.md)

### `video_processor_file`

Occurrences: 6

Context: ...e_url(pretrained_model_name_or_path):             video_processor_file = pretrained_model_name_or_path             resol...

[View in documentation](video_processing_utils.py_docs.md)

### `video_processor_type`

Occurrences: 1

Context: ....pop("_valid_kwargs_names", None)         output["video_processor_type"] = self.__class__.__name__          return outpu...

[View in documentation](video_processing_utils.py_docs.md)

### `video_url_or_urls`

Occurrences: 4

Context: ...to_class = auto_class      def fetch_videos(self, video_url_or_urls: Union[str, list[str], list[list[str]]], sample_i...

[View in documentation](video_processing_utils.py_docs.md)

### `video_utils`

Occurrences: 1

Context: ...le from .utils.import_utils import requires from .video_utils import (     VideoInput,     VideoMetadata,     g...

[View in documentation](video_processing_utils.py_docs.md)

### `warnings`

Occurrences: 2

Context: ... under the License.  import json import os import warnings from collections.abc import Callable from copy im...

[View in documentation](video_processing_utils.py_docs.md)

### `which`

Occurrences: 10

Context: ... to `self.size_divisor`):             The size by which to make sure both the height and width can be div...

[View in documentation](video_processing_utils.py_docs.md)

### `with`

Occurrences: 17

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](video_processing_utils.py_docs.md)

