# Keywords: video_processing_qwen3_vl.py

**File**: `src/transformers/models/qwen3_vl/video_processing_qwen3_vl.py`
**Keywords extracted**: 87

---

## Keyword Index

### `BASE_VIDEO_PROCESSOR_DOCSTRING`

Occurrences: 2

Context: ...gs, logging from ...video_processing_utils import BASE_VIDEO_PROCESSOR_DOCSTRING, BaseVideoProcessor from ...video_utils import Vi...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `BaseVideoProcessor`

Occurrences: 2

Context: ...sing_utils import BASE_VIDEO_PROCESSOR_DOCSTRING, BaseVideoProcessor from ...video_utils import VideoMetadata, group_v...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...rt torch  from ...feature_extraction_utils import BatchFeature from ...image_utils import ChannelDimension, PILI...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `ChannelDimension`

Occurrences: 2

Context: ...ls import BatchFeature from ...image_utils import ChannelDimension, PILImageResampling, SizeDict, get_image_size fro...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ding=utf-8 # Copyright 2025 The Qwen Team and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `Optional`

Occurrences: 11

Context: ... for Qwen3-VL."""  import math from typing import Optional, Union  import numpy as np import torch  from ......

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `Qwen3VLVideoProcessor`

Occurrences: 2

Context: ...e vision encoder to llm encoder.     """, ) class Qwen3VLVideoProcessor(BaseVideoProcessor):     resample = PILImageResam...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `Qwen3VLVideoProcessorInitKwargs`

Occurrences: 3

Context: ...factor) * factor      return h_bar, w_bar   class Qwen3VLVideoProcessorInitKwargs(VideosKwargs, total=False):     patch_size: int  ...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `SizeDict`

Occurrences: 4

Context: ...tils import ChannelDimension, PILImageResampling, SizeDict, get_image_size from ...processing_utils import U...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ... import Unpack, VideosKwargs from ...utils import TensorType, add_start_docstrings, logging from ...video_proc...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...t, get_image_size from ...processing_utils import Unpack, VideosKwargs from ...utils import TensorType, ad...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ... height < factor or width < factor:         raise ValueError(f"height:{height} or width:{width} must be larger...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `VideoMetadata`

Occurrences: 3

Context: ...NG, BaseVideoProcessor from ...video_utils import VideoMetadata, group_videos_by_shape, reorder_videos   logger =...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `VideosKwargs`

Occurrences: 2

Context: ...mage_size from ...processing_utils import Unpack, VideosKwargs from ...utils import TensorType, add_start_docstr...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..."pixel_values_videos", "video_grid_thw"]      def __init__(self, **kwargs: Unpack[Qwen3VLVideoProcessorInitK...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `_further_process_kwargs`

Occurrences: 2

Context: ...hortest_edge' and 'longest_edge' keys.")      def _further_process_kwargs(         self,         size: Optional[SizeDict] =...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...nd().astype(int)          return indices      def _preprocess(         self,         videos: list[torch.Tensor]...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `add_start_docstrings`

Occurrences: 2

Context: ...ck, VideosKwargs from ...utils import TensorType, add_start_docstrings, logging from ...video_processing_utils import BA...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ... torch.cat((patches, repeats), dim=1)             batch_size, grid_t, channel = patches.shape[:3]             ...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `channel_dim`

Occurrences: 1

Context: ...resized_width = get_image_size(stacked_videos[0], channel_dim=ChannelDimension.FIRST)              # Fused resc...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `do_convert_rgb`

Occurrences: 2

Context: ...    do_rescale = True     do_normalize = True     do_convert_rgb = True     patch_size = 16     temporal_patch_siz...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...5]     do_resize = True     do_rescale = True     do_normalize = True     do_convert_rgb = True     patch_size =...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...ge_std = [0.5, 0.5, 0.5]     do_resize = True     do_rescale = True     do_normalize = True     do_convert_rgb...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `do_resize`

Occurrences: 4

Context: ....5, 0.5, 0.5]     image_std = [0.5, 0.5, 0.5]     do_resize = True     do_rescale = True     do_normalize = T...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `do_sample_frames`

Occurrences: 1

Context: ...s = 2     min_frames = 4     max_frames = 768     do_sample_frames = True     valid_kwargs = Qwen3VLVideoProcessorIn...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ..., Union  import numpy as np import torch  from ...feature_extraction_utils import BatchFeature from ...image_utils import Ch...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `flatten_patches`

Occurrences: 2

Context: ...permute(0, 1, 4, 7, 5, 8, 3, 2, 6, 9)             flatten_patches = patches.reshape(                 batch_size,   ...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `get_image_size`

Occurrences: 2

Context: ...t ChannelDimension, PILImageResampling, SizeDict, get_image_size from ...processing_utils import Unpack, VideosKwa...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ideos_by_shape, reorder_videos   logger = logging.get_logger(__name__)   def smart_resize(     num_frames: int...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `grid_h`

Occurrences: 4

Context: ...rid_t = grid_t // temporal_patch_size             grid_h, grid_w = resized_height // patch_size, resized_w...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `grid_t`

Occurrences: 6

Context: ...patches, repeats), dim=1)             batch_size, grid_t, channel = patches.shape[:3]             grid_t =...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `grid_w`

Occurrences: 4

Context: ...grid_t // temporal_patch_size             grid_h, grid_w = resized_height // patch_size, resized_width // ...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `group_videos_by_shape`

Occurrences: 3

Context: ...ocessor from ...video_utils import VideoMetadata, group_videos_by_shape, reorder_videos   logger = logging.get_logger(__n...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `grouped_videos`

Occurrences: 4

Context: ...orType]] = None,         **kwargs,     ):         grouped_videos, grouped_videos_index = group_videos_by_shape(vid...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `grouped_videos_index`

Occurrences: 5

Context: ...         **kwargs,     ):         grouped_videos, grouped_videos_index = group_videos_by_shape(videos)         resized_v...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `h_bar`

Occurrences: 6

Context: ...ight, width) / min(height, width)}"         )     h_bar = round(height / factor) * factor     w_bar = rou...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...128 * 32 * 32, "longest_edge": 32 * 32 * 768}     image_mean = [0.5, 0.5, 0.5]     image_std = [0.5, 0.5, 0.5]...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `image_std`

Occurrences: 3

Context: ... * 32 * 768}     image_mean = [0.5, 0.5, 0.5]     image_std = [0.5, 0.5, 0.5]     do_resize = True     do_res...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...image_utils import ChannelDimension, PILImageResampling, Size...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `longest_edge`

Occurrences: 6

Context: ...UBIC     size = {"shortest_edge": 128 * 32 * 32, "longest_edge": 32 * 32 * 768}     image_mean = [0.5, 0.5, 0.5]...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `math`

Occurrences: 8

Context: ..."""video processor class for Qwen3-VL."""  import math from typing import Optional, Union  import numpy ...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `max_frames`

Occurrences: 4

Context: ...: int     merge_size: int     min_frames: int     max_frames: int   @add_start_docstrings(     "Constructs a f...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `max_pixels`

Occurrences: 4

Context: ...r: int = 32,     min_pixels: int = 128 * 128,     max_pixels: int = 16 * 16 * 2 * 2 * 2 * 6144, ):     if heig...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `merge_size`

Occurrences: 9

Context: ... patch_size: int     temporal_patch_size: int     merge_size: int     min_frames: int     max_frames: int   @a...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `min_frames`

Occurrences: 4

Context: ... temporal_patch_size: int     merge_size: int     min_frames: int     max_frames: int   @add_start_docstrings(...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `min_pixels`

Occurrences: 4

Context: ...mporal_factor: int = 2,     factor: int = 32,     min_pixels: int = 128 * 128,     max_pixels: int = 16 * 16 *...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...alid_kwargs = Qwen3VLVideoProcessorInitKwargs     model_input_names = ["pixel_values_videos", "video_grid_thw"]      ...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `num_frames`

Occurrences: 23

Context: ...ging.get_logger(__name__)   def smart_resize(     num_frames: int,     height: int,     width: int,     tempor...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...t math from typing import Optional, Union  import numpy as np import torch  from ...feature_extraction_ut...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `patch_size`

Occurrences: 11

Context: ...ocessorInitKwargs(VideosKwargs, total=False):     patch_size: int     temporal_patch_size: int     merge_size:...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `pixel_values_videos`

Occurrences: 4

Context: ...ideoProcessorInitKwargs     model_input_names = ["pixel_values_videos", "video_grid_thw"]      def __init__(self, **kwa...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `processed_grids`

Occurrences: 5

Context: ...os)         processed_videos_grouped = {}         processed_grids = {}         for shape, stacked_videos in grouped...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `processed_videos`

Occurrences: 2

Context: ... [[grid_t, grid_h, grid_w]] * batch_size          processed_videos = reorder_videos(processed_videos_grouped, groupe...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `processed_videos_grouped`

Occurrences: 3

Context: ...x = group_videos_by_shape(resized_videos)         processed_videos_grouped = {}         processed_grids = {}         for sha...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ImageResampling, SizeDict, get_image_size from ...processing_utils import Unpack, VideosKwargs from ...utils import ...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `reorder_videos`

Occurrences: 4

Context: ...tils import VideoMetadata, group_videos_by_shape, reorder_videos   logger = logging.get_logger(__name__)   def sma...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...e and normalize             stacked_videos = self.rescale_and_normalize(                 stacked_videos, do_rescale, resc...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...BICUBIC,         do_rescale: bool = True,         rescale_factor: float = 1 / 255.0,         do_normalize: bool = ...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `resized_height`

Occurrences: 5

Context: ...T, H, W             if do_resize:                 resized_height, resized_width = smart_resize(                   ...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `resized_videos`

Occurrences: 2

Context: ...ed_videos_grouped[shape] = stacked_videos         resized_videos = reorder_videos(resized_videos_grouped, grouped_...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `resized_videos_grouped`

Occurrences: 3

Context: ...eos_index = group_videos_by_shape(videos)         resized_videos_grouped = {}          for shape, stacked_videos in groupe...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `resized_width`

Occurrences: 5

Context: ...    if do_resize:                 resized_height, resized_width = smart_resize(                     num_frames=nu...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...        merge_size: Optional[int] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `sample_frames`

Occurrences: 1

Context: ...ther_process_kwargs(size=size, **kwargs)      def sample_frames(         self,         metadata: VideoMetadata,  ...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `shortest_edge`

Occurrences: 6

Context: ...esample = PILImageResampling.BICUBIC     size = {"shortest_edge": 128 * 32 * 32, "longest_edge": 32 * 32 * 768}  ...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `smart_resize`

Occurrences: 2

Context: ...eos   logger = logging.get_logger(__name__)   def smart_resize(     num_frames: int,     height: int,     width:...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `stacked_videos`

Occurrences: 14

Context: ...  resized_videos_grouped = {}          for shape, stacked_videos in grouped_videos.items():             B, T, C, H...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `t_bar`

Occurrences: 3

Context: ...or     w_bar = round(width / factor) * factor     t_bar = math.ceil(num_frames / temporal_factor) * tempo...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `temporal_factor`

Occurrences: 4

Context: ...frames: int,     height: int,     width: int,     temporal_factor: int = 2,     factor: int = 32,     min_pixels: i...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `temporal_patch_size`

Occurrences: 10

Context: ...deosKwargs, total=False):     patch_size: int     temporal_patch_size: int     merge_size: int     min_frames: int     ...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...        }          return BatchFeature(data=data, tensor_type=return_tensors)   __all__ = ["Qwen3VLVideoProcess...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `torch`

Occurrences: 7

Context: ...import Optional, Union  import numpy as np import torch  from ...feature_extraction_utils import BatchFea...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `total_num_frames`

Occurrences: 6

Context: ...lusive arguments, please use only one!")          total_num_frames = metadata.total_num_frames         fps = fps if ...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rocessor class for Qwen3-VL."""  import math from typing import Optional, Union  import numpy as np import...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ... max_frames = 768     do_sample_frames = True     valid_kwargs = Qwen3VLVideoProcessorInitKwargs     model_input...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `video_grid_thw`

Occurrences: 4

Context: ...     model_input_names = ["pixel_values_videos", "video_grid_thw"]      def __init__(self, **kwargs: Unpack[Qwen3V...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `video_metadata`

Occurrences: 1

Context: ...         "Defaulting to `fps=24`. Please provide `video_metadata` for more accurate results."                 )   ...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `video_processing_utils`

Occurrences: 1

Context: ...TensorType, add_start_docstrings, logging from ...video_processing_utils import BASE_VIDEO_PROCESSOR_DOCSTRING, BaseVideoP...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `video_utils`

Occurrences: 1

Context: ...O_PROCESSOR_DOCSTRING, BaseVideoProcessor from ...video_utils import VideoMetadata, group_videos_by_shape, reor...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `w_bar`

Occurrences: 6

Context: ...)     h_bar = round(height / factor) * factor     w_bar = round(width / factor) * factor     t_bar = math...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...         metadata.fps = 24                 logger.warning_once(                     "Asked to sample `fps` frame...

[View in documentation](video_processing_qwen3_vl.py_docs.md)

