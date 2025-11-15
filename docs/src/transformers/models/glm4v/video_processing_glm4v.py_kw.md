# Keywords: video_processing_glm4v.py

**File**: `src/transformers/models/glm4v/video_processing_glm4v.py`
**Keywords extracted**: 88

---

## Keyword Index

### `BASE_VIDEO_PROCESSOR_DOCSTRING`

Occurrences: 2

Context: ..._docstrings from ...video_processing_utils import BASE_VIDEO_PROCESSOR_DOCSTRING, BaseVideoProcessor from ...video_utils import Vi...

[View in documentation](video_processing_glm4v.py_docs.md)

### `BaseVideoProcessor`

Occurrences: 2

Context: ...sing_utils import BASE_VIDEO_PROCESSOR_DOCSTRING, BaseVideoProcessor from ...video_utils import VideoMetadata, group_v...

[View in documentation](video_processing_glm4v.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...port torch  from ...image_processing_utils import BatchFeature from ...image_utils import (     OPENAI_CLIP_MEAN...

[View in documentation](video_processing_glm4v.py_docs.md)

### `ChannelDimension`

Occurrences: 2

Context: ... (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_STD,     ChannelDimension,     PILImageResampling,     SizeDict,     get_im...

[View in documentation](video_processing_glm4v.py_docs.md)

### `Glm4vVideoProcessor`

Occurrences: 2

Context: ...e vision encoder to llm encoder.     """, ) class Glm4vVideoProcessor(BaseVideoProcessor):     resample = PILImageResam...

[View in documentation](video_processing_glm4v.py_docs.md)

### `Glm4vVideoProcessorInitKwargs`

Occurrences: 3

Context: ...mage_processing_glm4v import smart_resize   class Glm4vVideoProcessorInitKwargs(VideosKwargs, total=False):     max_image_size: d...

[View in documentation](video_processing_glm4v.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...=utf-8 # Copyright 2025 The ZhipuAI Inc. team and HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](video_processing_glm4v.py_docs.md)

### `Optional`

Occurrences: 10

Context: ... for GLM-4.1V."""  import math from typing import Optional, Union  import numpy as np import torch  from ......

[View in documentation](video_processing_glm4v.py_docs.md)

### `SizeDict`

Occurrences: 4

Context: ...    ChannelDimension,     PILImageResampling,     SizeDict,     get_image_size, ) from ...processing_utils i...

[View in documentation](video_processing_glm4v.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ... import Unpack, VideosKwargs from ...utils import TensorType, add_start_docstrings from ...video_processing_ut...

[View in documentation](video_processing_glm4v.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...get_image_size, ) from ...processing_utils import Unpack, VideosKwargs from ...utils import TensorType, ad...

[View in documentation](video_processing_glm4v.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...edge", None) is None         ):             raise ValueError("size must contain 'shortest_edge' and 'longest_e...

[View in documentation](video_processing_glm4v.py_docs.md)

### `VideoMetadata`

Occurrences: 4

Context: ...NG, BaseVideoProcessor from ...video_utils import VideoMetadata, group_videos_by_shape, reorder_videos from .imag...

[View in documentation](video_processing_glm4v.py_docs.md)

### `VideosKwargs`

Occurrences: 2

Context: ...e_size, ) from ...processing_utils import Unpack, VideosKwargs from ...utils import TensorType, add_start_docstr...

[View in documentation](video_processing_glm4v.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..."pixel_values_videos", "video_grid_thw"]      def __init__(self, **kwargs: Unpack[Glm4vVideoProcessorInitKwa...

[View in documentation](video_processing_glm4v.py_docs.md)

### `_further_process_kwargs`

Occurrences: 2

Context: ...hortest_edge' and 'longest_edge' keys.")      def _further_process_kwargs(         self,         size: Optional[SizeDict] =...

[View in documentation](video_processing_glm4v.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...uniq[-1])          return np.array(uniq)      def _preprocess(         self,         videos: list[torch.Tensor]...

[View in documentation](video_processing_glm4v.py_docs.md)

### `add_start_docstrings`

Occurrences: 2

Context: ...ck, VideosKwargs from ...utils import TensorType, add_start_docstrings from ...video_processing_utils import BASE_VIDEO_...

[View in documentation](video_processing_glm4v.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ... torch.cat([patches, repeats], dim=1)             batch_size, grid_t, channel = patches.shape[:3]             ...

[View in documentation](video_processing_glm4v.py_docs.md)

### `channel_dim`

Occurrences: 1

Context: ...resized_width = get_image_size(stacked_videos[0], channel_dim=ChannelDimension.FIRST)              # Fused resc...

[View in documentation](video_processing_glm4v.py_docs.md)

### `do_convert_rgb`

Occurrences: 2

Context: ...    do_rescale = True     do_normalize = True     do_convert_rgb = True     do_sample_frames = True     patch_size...

[View in documentation](video_processing_glm4v.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...TD     do_resize = True     do_rescale = True     do_normalize = True     do_convert_rgb = True     do_sample_fr...

[View in documentation](video_processing_glm4v.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...ge_std = OPENAI_CLIP_STD     do_resize = True     do_rescale = True     do_normalize = True     do_convert_rgb...

[View in documentation](video_processing_glm4v.py_docs.md)

### `do_resize`

Occurrences: 4

Context: ...NAI_CLIP_MEAN     image_std = OPENAI_CLIP_STD     do_resize = True     do_rescale = True     do_normalize = T...

[View in documentation](video_processing_glm4v.py_docs.md)

### `do_sample_frames`

Occurrences: 2

Context: ...do_normalize = True     do_convert_rgb = True     do_sample_frames = True     patch_size = 14     temporal_patch_siz...

[View in documentation](video_processing_glm4v.py_docs.md)

### `flatten_patches`

Occurrences: 2

Context: ...permute(0, 1, 4, 7, 5, 8, 3, 2, 6, 9)             flatten_patches = patches.reshape(                 batch_size,   ...

[View in documentation](video_processing_glm4v.py_docs.md)

### `frame_indices`

Occurrences: 4

Context: ...math.floor(duration * requested_fps))             frame_indices = [min(max_frame_idx, int(math.ceil(i * metadata....

[View in documentation](video_processing_glm4v.py_docs.md)

### `get_image_size`

Occurrences: 2

Context: ...ension,     PILImageResampling,     SizeDict,     get_image_size, ) from ...processing_utils import Unpack, Videos...

[View in documentation](video_processing_glm4v.py_docs.md)

### `grid_h`

Occurrences: 4

Context: ...rid_t = grid_t // temporal_patch_size             grid_h, grid_w = resized_height // patch_size, resized_w...

[View in documentation](video_processing_glm4v.py_docs.md)

### `grid_t`

Occurrences: 6

Context: ...patches, repeats], dim=1)             batch_size, grid_t, channel = patches.shape[:3]             grid_t =...

[View in documentation](video_processing_glm4v.py_docs.md)

### `grid_w`

Occurrences: 4

Context: ...grid_t // temporal_patch_size             grid_h, grid_w = resized_height // patch_size, resized_width // ...

[View in documentation](video_processing_glm4v.py_docs.md)

### `group_videos_by_shape`

Occurrences: 3

Context: ...ocessor from ...video_utils import VideoMetadata, group_videos_by_shape, reorder_videos from .image_processing_glm4v impo...

[View in documentation](video_processing_glm4v.py_docs.md)

### `grouped_videos`

Occurrences: 4

Context: ...orType]] = None,         **kwargs,     ):         grouped_videos, grouped_videos_index = group_videos_by_shape(vid...

[View in documentation](video_processing_glm4v.py_docs.md)

### `grouped_videos_index`

Occurrences: 5

Context: ...         **kwargs,     ):         grouped_videos, grouped_videos_index = group_videos_by_shape(videos)         resized_v...

[View in documentation](video_processing_glm4v.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ..._size = {"longest_edge": 28 * 28 * 2 * 30000}     image_mean = OPENAI_CLIP_MEAN     image_std = OPENAI_CLIP_ST...

[View in documentation](video_processing_glm4v.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ..., Union  import numpy as np import torch  from ...image_processing_utils import BatchFeature from ...image_utils import ( ...

[View in documentation](video_processing_glm4v.py_docs.md)

### `image_std`

Occurrences: 3

Context: ... 2 * 30000}     image_mean = OPENAI_CLIP_MEAN     image_std = OPENAI_CLIP_STD     do_resize = True     do_res...

[View in documentation](video_processing_glm4v.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_utils import (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_ST...

[View in documentation](video_processing_glm4v.py_docs.md)

### `longest_edge`

Occurrences: 7

Context: ....BICUBIC     size = {"shortest_edge": 112 * 112, "longest_edge": 28 * 28 * 2 * 30000}     max_image_size = {"lon...

[View in documentation](video_processing_glm4v.py_docs.md)

### `math`

Occurrences: 4

Context: ..."""video processor class for GLM-4.1V."""  import math from typing import Optional, Union  import numpy ...

[View in documentation](video_processing_glm4v.py_docs.md)

### `max_duration`

Occurrences: 4

Context: ... temporal_patch_size: int     merge_size: int     max_duration: int   @add_start_docstrings(     "Constructs a f...

[View in documentation](video_processing_glm4v.py_docs.md)

### `max_frame_idx`

Occurrences: 4

Context: ...s = fps if fps is not None else self.fps          max_frame_idx = total_frames - 1         duration = metadata.du...

[View in documentation](video_processing_glm4v.py_docs.md)

### `max_image_size`

Occurrences: 2

Context: ...ocessorInitKwargs(VideosKwargs, total=False):     max_image_size: dict[str, int]     patch_size: int     temporal_...

[View in documentation](video_processing_glm4v.py_docs.md)

### `max_pixels`

Occurrences: 1

Context: ...in_pixels=size.shortest_edge,                     max_pixels=size.longest_edge,                 )             ...

[View in documentation](video_processing_glm4v.py_docs.md)

### `merge_size`

Occurrences: 9

Context: ... patch_size: int     temporal_patch_size: int     merge_size: int     max_duration: int   @add_start_docstring...

[View in documentation](video_processing_glm4v.py_docs.md)

### `min_pixels`

Occurrences: 1

Context: ...ctor=patch_size * merge_size,                     min_pixels=size.shortest_edge,                     max_pixel...

[View in documentation](video_processing_glm4v.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...orInitKwargs     num_frames = 16     fps = 2      model_input_names = ["pixel_values_videos", "video_grid_thw"]      ...

[View in documentation](video_processing_glm4v.py_docs.md)

### `num_frames`

Occurrences: 5

Context: ... valid_kwargs = Glm4vVideoProcessorInitKwargs     num_frames = 16     fps = 2      model_input_names = ["pixel...

[View in documentation](video_processing_glm4v.py_docs.md)

### `num_samples`

Occurrences: 3

Context: ...s))) for i in range(n)]         else:             num_samples = int(self.max_duration * requested_fps)         ...

[View in documentation](video_processing_glm4v.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...t math from typing import Optional, Union  import numpy as np import torch  from ...image_processing_util...

[View in documentation](video_processing_glm4v.py_docs.md)

### `patch_size`

Occurrences: 11

Context: ...al=False):     max_image_size: dict[str, int]     patch_size: int     temporal_patch_size: int     merge_size:...

[View in documentation](video_processing_glm4v.py_docs.md)

### `pixel_values_videos`

Occurrences: 4

Context: ...rames = 16     fps = 2      model_input_names = ["pixel_values_videos", "video_grid_thw"]      def __init__(self, **kwa...

[View in documentation](video_processing_glm4v.py_docs.md)

### `processed_grids`

Occurrences: 5

Context: ...os)         processed_videos_grouped = {}         processed_grids = {}         for shape, stacked_videos in grouped...

[View in documentation](video_processing_glm4v.py_docs.md)

### `processed_videos`

Occurrences: 2

Context: ... [[grid_t, grid_h, grid_w]] * batch_size          processed_videos = reorder_videos(processed_videos_grouped, groupe...

[View in documentation](video_processing_glm4v.py_docs.md)

### `processed_videos_grouped`

Occurrences: 3

Context: ...x = group_videos_by_shape(resized_videos)         processed_videos_grouped = {}         processed_grids = {}         for sha...

[View in documentation](video_processing_glm4v.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ling,     SizeDict,     get_image_size, ) from ...processing_utils import Unpack, VideosKwargs from ...utils import ...

[View in documentation](video_processing_glm4v.py_docs.md)

### `reorder_videos`

Occurrences: 4

Context: ...tils import VideoMetadata, group_videos_by_shape, reorder_videos from .image_processing_glm4v import smart_resize ...

[View in documentation](video_processing_glm4v.py_docs.md)

### `requested_fps`

Occurrences: 4

Context: ... total_frames = metadata.total_num_frames         requested_fps = fps if fps is not None else self.fps          m...

[View in documentation](video_processing_glm4v.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...e and normalize             stacked_videos = self.rescale_and_normalize(                 stacked_videos, do_rescale, resc...

[View in documentation](video_processing_glm4v.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...BICUBIC,         do_rescale: bool = True,         rescale_factor: float = 1 / 255.0,         do_normalize: bool = ...

[View in documentation](video_processing_glm4v.py_docs.md)

### `resized_height`

Occurrences: 5

Context: ...T, H, W             if do_resize:                 resized_height, resized_width = smart_resize(                   ...

[View in documentation](video_processing_glm4v.py_docs.md)

### `resized_videos`

Occurrences: 2

Context: ...ed_videos_grouped[shape] = stacked_videos         resized_videos = reorder_videos(resized_videos_grouped, grouped_...

[View in documentation](video_processing_glm4v.py_docs.md)

### `resized_videos_grouped`

Occurrences: 3

Context: ...eos_index = group_videos_by_shape(videos)         resized_videos_grouped = {}          for shape, stacked_videos in groupe...

[View in documentation](video_processing_glm4v.py_docs.md)

### `resized_width`

Occurrences: 5

Context: ...    if do_resize:                 resized_height, resized_width = smart_resize(                     num_frames=nu...

[View in documentation](video_processing_glm4v.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...        merge_size: Optional[int] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](video_processing_glm4v.py_docs.md)

### `sample_frames`

Occurrences: 1

Context: ...ther_process_kwargs(size=size, **kwargs)      def sample_frames(         self,         metadata: VideoMetadata,  ...

[View in documentation](video_processing_glm4v.py_docs.md)

### `shortest_edge`

Occurrences: 6

Context: ...esample = PILImageResampling.BICUBIC     size = {"shortest_edge": 112 * 112, "longest_edge": 28 * 28 * 2 * 30000}...

[View in documentation](video_processing_glm4v.py_docs.md)

### `smart_resize`

Occurrences: 2

Context: ...eorder_videos from .image_processing_glm4v import smart_resize   class Glm4vVideoProcessorInitKwargs(VideosKwarg...

[View in documentation](video_processing_glm4v.py_docs.md)

### `stacked_videos`

Occurrences: 14

Context: ...  resized_videos_grouped = {}          for shape, stacked_videos in grouped_videos.items():             B, T, C, H...

[View in documentation](video_processing_glm4v.py_docs.md)

### `target_seconds`

Occurrences: 2

Context: ...(total_frames))             else:                 target_seconds = np.linspace(0, duration, num_samples, endpoint=...

[View in documentation](video_processing_glm4v.py_docs.md)

### `temporal_factor`

Occurrences: 1

Context: ...                 width=width,                     temporal_factor=temporal_patch_size,                     factor=p...

[View in documentation](video_processing_glm4v.py_docs.md)

### `temporal_patch_size`

Occurrences: 11

Context: ...mage_size: dict[str, int]     patch_size: int     temporal_patch_size: int     merge_size: int     max_duration: int   ...

[View in documentation](video_processing_glm4v.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...        }          return BatchFeature(data=data, tensor_type=return_tensors)   __all__ = ["Glm4vVideoProcessor...

[View in documentation](video_processing_glm4v.py_docs.md)

### `torch`

Occurrences: 5

Context: ...import Optional, Union  import numpy as np import torch  from ...image_processing_utils import BatchFeatu...

[View in documentation](video_processing_glm4v.py_docs.md)

### `total_frames`

Occurrences: 4

Context: ... `do_sample_frames=False`"             )          total_frames = metadata.total_num_frames         requested_fps...

[View in documentation](video_processing_glm4v.py_docs.md)

### `total_num_frames`

Occurrences: 1

Context: ...`"             )          total_frames = metadata.total_num_frames         requested_fps = fps if fps is not None el...

[View in documentation](video_processing_glm4v.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rocessor class for GLM-4.1V."""  import math from typing import Optional, Union  import numpy as np import...

[View in documentation](video_processing_glm4v.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...= 2     max_duration = 300     merge_size = 2     valid_kwargs = Glm4vVideoProcessorInitKwargs     num_frames = ...

[View in documentation](video_processing_glm4v.py_docs.md)

### `video_grid_thw`

Occurrences: 4

Context: ...     model_input_names = ["pixel_values_videos", "video_grid_thw"]      def __init__(self, **kwargs: Unpack[Glm4vV...

[View in documentation](video_processing_glm4v.py_docs.md)

### `video_processing_utils`

Occurrences: 1

Context: ...s import TensorType, add_start_docstrings from ...video_processing_utils import BASE_VIDEO_PROCESSOR_DOCSTRING, BaseVideoP...

[View in documentation](video_processing_glm4v.py_docs.md)

### `video_utils`

Occurrences: 1

Context: ...O_PROCESSOR_DOCSTRING, BaseVideoProcessor from ...video_utils import VideoMetadata, group_videos_by_shape, reor...

[View in documentation](video_processing_glm4v.py_docs.md)

