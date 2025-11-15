# Keywords: video_processing_video_llama_3.py

**File**: `src/transformers/models/video_llama_3/video_processing_video_llama_3.py`
**Keywords extracted**: 102

---

## Keyword Index

### `BASE_VIDEO_PROCESSOR_DOCSTRING`

Occurrences: 2

Context: ..._docstrings from ...video_processing_utils import BASE_VIDEO_PROCESSOR_DOCSTRING, BaseVideoProcessor from ...video_utils import Vi...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `BaseVideoProcessor`

Occurrences: 2

Context: ...sing_utils import BASE_VIDEO_PROCESSOR_DOCSTRING, BaseVideoProcessor from ...video_utils import VideoMetadata, group_v...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...nal as F  from ...feature_extraction_utils import BatchFeature from ...image_utils import (     IMAGENET_STANDAR...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `BoolTensor`

Occurrences: 1

Context: ...    min_tokens: Optional[int] = 1,     ) -> torch.BoolTensor:         """         Get the compression mask for...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `ChannelDimension`

Occurrences: 3

Context: ...NET_STANDARD_MEAN,     IMAGENET_STANDARD_STD,     ChannelDimension,     PILImageResampling,     SizeDict,     get_im...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `FloatTensor`

Occurrences: 2

Context: ...         self,         pixel_values_videos: torch.FloatTensor,         video_grid_thw: torch.LongTensor,       ...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `InterpolationMode`

Occurrences: 1

Context: ...ize: SizeDict,         interpolation: Optional["F.InterpolationMode"],         do_rescale: bool,         rescale_fact...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `LongTensor`

Occurrences: 3

Context: ... torch.FloatTensor,         video_grid_thw: torch.LongTensor,         video_merge_sizes: torch.LongTensor,    ...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `Optional`

Occurrences: 20

Context: ...under the License. import math from typing import Optional, Union  import torch import torch.nn.functional a...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `SizeDict`

Occurrences: 3

Context: ...    ChannelDimension,     PILImageResampling,     SizeDict,     get_image_size, ) from ...processing_utils i...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ... import Unpack, VideosKwargs from ...utils import TensorType, add_start_docstrings from ...video_processing_ut...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...get_image_size, ) from ...processing_utils import Unpack, VideosKwargs from ...utils import TensorType, ad...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ... or "longest_edge" not in size:             raise ValueError("size must contain 'shortest_edge' and 'longest_e...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `VideoLlama3VideoProcessor`

Occurrences: 2

Context: ...r of frames that can be sampled.     """, ) class VideoLlama3VideoProcessor(BaseVideoProcessor):     resample = PILImageResam...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `VideoLlama3VideoProcessorInitKwargs`

Occurrences: 3

Context: ...cessing_video_llama_3 import smart_resize   class VideoLlama3VideoProcessorInitKwargs(VideosKwargs, total=False):     min_pixels: int  ...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `VideoMetadata`

Occurrences: 4

Context: ...NG, BaseVideoProcessor from ...video_utils import VideoMetadata, group_videos_by_shape, reorder_videos from .imag...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `VideosKwargs`

Occurrences: 2

Context: ...e_size, ) from ...processing_utils import Unpack, VideosKwargs from ...utils import TensorType, add_start_docstr...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ession = True     return_metadata = True      def __init__(self, **kwargs: Unpack[VideoLlama3VideoProcessorI...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `_get_compression_mask`

Occurrences: 2

Context: ...ession:             video_compression_mask = self._get_compression_mask(                 pixel_values_videos=pixel_values...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...um_frames).int()          return indices      def _preprocess(         self,         videos: list["torch.Tensor...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `add_start_docstrings`

Occurrences: 2

Context: ...ck, VideosKwargs from ...utils import TensorType, add_start_docstrings from ...video_processing_utils import BASE_VIDEO_...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...torch.cat([patches, repeats], dim=1)              batch_size, grid_t, channel = patches.shape[:3]             ...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `channel_dim`

Occurrences: 2

Context: ...height, width = get_image_size(stacked_videos[0], channel_dim=ChannelDimension.FIRST)             resized_heigh...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `compression_masks`

Occurrences: 4

Context: ...deo_grid_thw.prod(dim=1).tolist(), dim=0)         compression_masks = []          for images, grid_size, merge_size i...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `do_convert_rgb`

Occurrences: 2

Context: ...    do_rescale = True     do_normalize = True     do_convert_rgb = True     min_pixels = 128 * 28 * 28     max_pix...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...TD     do_resize = True     do_rescale = True     do_normalize = True     do_convert_rgb = True     min_pixels =...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ... = IMAGENET_STANDARD_STD     do_resize = True     do_rescale = True     do_normalize = True     do_convert_rgb...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `do_resize`

Occurrences: 4

Context: ...RD_MEAN     image_std = IMAGENET_STANDARD_STD     do_resize = True     do_rescale = True     do_normalize = T...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `do_sample_frames`

Occurrences: 1

Context: ...e = 2     min_frames = 4     max_frames = 180     do_sample_frames = False  # Set to False for BC, recommended to se...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...rt torch import torch.nn.functional as F  from ...feature_extraction_utils import BatchFeature from ...image_utils import ( ...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `flatten_patches`

Occurrences: 2

Context: ...permute(0, 1, 4, 7, 5, 8, 3, 2, 6, 9)             flatten_patches = patches.reshape(                 batch_size,   ...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `full_like`

Occurrences: 1

Context: ...255                 pixel_diff = torch.cat([torch.full_like(pixel_diff[0:1], threshold + 1), pixel_diff], dim...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `get_image_size`

Occurrences: 3

Context: ...ension,     PILImageResampling,     SizeDict,     get_image_size, ) from ...processing_utils import Unpack, Videos...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `get_num_of_video_patches`

Occurrences: 1

Context: ...   tensor_type=return_tensors,         )      def get_num_of_video_patches(self, num_frames: int, height: int, width: int, v...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `grid_h`

Occurrences: 6

Context: ...rid_t = grid_t // temporal_patch_size             grid_h, grid_w = resized_height // patch_size, resized_w...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `grid_size`

Occurrences: 2

Context: ...      compression_masks = []          for images, grid_size, merge_size in zip(videos, video_grid_thw, video_...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `grid_t`

Occurrences: 8

Context: ...atches, repeats], dim=1)              batch_size, grid_t, channel = patches.shape[:3]             grid_t =...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `grid_w`

Occurrences: 6

Context: ...grid_t // temporal_patch_size             grid_h, grid_w = resized_height // patch_size, resized_width // ...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `group_videos_by_shape`

Occurrences: 3

Context: ...ocessor from ...video_utils import VideoMetadata, group_videos_by_shape, reorder_videos from .image_processing_video_llam...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `grouped_videos`

Occurrences: 4

Context: ...Group videos by size for batched resizing         grouped_videos, grouped_videos_index = group_videos_by_shape(vid...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `grouped_videos_index`

Occurrences: 5

Context: ...size for batched resizing         grouped_videos, grouped_videos_index = group_videos_by_shape(videos)         resized_v...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...128 * 28 * 28, "longest_edge": 28 * 28 * 768}     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `image_size`

Occurrences: 2

Context: ...FloatTensor` of shape `(batch_size, num_channels, image_size, image_size)`):                 The tensors corre...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `image_std`

Occurrences: 3

Context: ... 768}     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET_STANDARD_STD     do_resize = True     ...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...image_utils import (     IMAGENET_STANDARD_MEAN,     IMAGENET...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `longest_edge`

Occurrences: 5

Context: ...UBIC     size = {"shortest_edge": 128 * 28 * 28, "longest_edge": 28 * 28 * 768}     image_mean = IMAGENET_STANDA...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `math`

Occurrences: 3

Context: ...sions and # limitations under the License. import math from typing import Optional, Union  import torch ...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `max_frames`

Occurrences: 12

Context: ...: int     merge_size: int     min_frames: int     max_frames: int     use_token_compression: Optional[bool]   ...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `max_pixels`

Occurrences: 18

Context: ...deosKwargs, total=False):     min_pixels: int     max_pixels: int     patch_size: int     temporal_patch_size:...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `merge_size`

Occurrences: 19

Context: ... patch_size: int     temporal_patch_size: int     merge_size: int     min_frames: int     max_frames: int     ...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `min_frames`

Occurrences: 10

Context: ... temporal_patch_size: int     merge_size: int     min_frames: int     max_frames: int     use_token_compressio...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `min_pixels`

Occurrences: 18

Context: ...ocessorInitKwargs(VideosKwargs, total=False):     min_pixels: int     max_pixels: int     patch_size: int     ...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `min_tokens`

Occurrences: 4

Context: ...        threshold: Optional[float] = 0.1,         min_tokens: Optional[int] = 1,     ) -> torch.BoolTensor:   ...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ..._kwargs = VideoLlama3VideoProcessorInitKwargs     model_input_names = ["pixel_values_videos", "video_grid_thw", "vide...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...ideos (`torch.FloatTensor` of shape `(batch_size, num_channels, image_size, image_size)`):                 The t...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `num_frames`

Occurrences: 31

Context: ...        max_frames: Optional[int] = None,         num_frames: Optional[int] = None,         fps: Optional[Unio...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `num_tokens`

Occurrences: 2

Context: ... grid_size             if t == 1:                 num_tokens = images.size(0) // (merge_size**2)              ...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `num_video_tokens`

Occurrences: 2

Context: ...ge_sizes,             )         else:             num_video_tokens = video_grid_thw.prod(-1).sum() // (merge_size**2...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `num_videos`

Occurrences: 2

Context: ...    video_grid_thw (`torch.LongTensor` of shape `(num_videos, 3)`, *optional*):                 The temporal, ...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `padding_ids`

Occurrences: 2

Context: ...    mask = pixel_diff > threshold                 padding_ids = torch.nonzero(mask.sum(dim=1) < min_tokens)[:, ...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `patch_size`

Occurrences: 17

Context: ...lse):     min_pixels: int     max_pixels: int     patch_size: int     temporal_patch_size: int     merge_size:...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `pixel_diff`

Occurrences: 7

Context: ...e_size) * (w // merge_size), -1)                  pixel_diff = images[1:] - images[:-1]                 pixel_...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `pixel_values_videos`

Occurrences: 10

Context: ...ideoProcessorInitKwargs     model_input_names = ["pixel_values_videos", "video_grid_thw", "video_merge_sizes", "video_c...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `processed_grids`

Occurrences: 5

Context: ...os)         processed_videos_grouped = {}         processed_grids = {}         for shape, stacked_videos in grouped...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `processed_videos`

Occurrences: 2

Context: ... [[grid_t, grid_h, grid_w]] * batch_size          processed_videos = reorder_videos(processed_videos_grouped, groupe...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `processed_videos_grouped`

Occurrences: 3

Context: ...x = group_videos_by_shape(resized_videos)         processed_videos_grouped = {}         processed_grids = {}         for sha...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ling,     SizeDict,     get_image_size, ) from ...processing_utils import Unpack, VideosKwargs from ...utils import ...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `reorder_videos`

Occurrences: 4

Context: ...tils import VideoMetadata, group_videos_by_shape, reorder_videos from .image_processing_video_llama_3 import smart...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...e and normalize             stacked_videos = self.rescale_and_normalize(                 stacked_videos, do_rescale, resc...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...polationMode"],         do_rescale: bool,         rescale_factor: float,         do_normalize: bool,         image...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `resized_height`

Occurrences: 7

Context: ..., channel_dim=ChannelDimension.FIRST)             resized_height, resized_width = height, width             if do_...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `resized_videos`

Occurrences: 2

Context: ...ed_videos_grouped[shape] = stacked_videos         resized_videos = reorder_videos(resized_videos_grouped, grouped_...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `resized_videos_grouped`

Occurrences: 3

Context: ...eos_index = group_videos_by_shape(videos)         resized_videos_grouped = {}         for shape, stacked_videos in grouped...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `resized_width`

Occurrences: 7

Context: ...annelDimension.FIRST)             resized_height, resized_width = height, width             if do_resize:        ...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `return_metadata`

Occurrences: 1

Context: ...ssion_mask"]     use_token_compression = True     return_metadata = True      def __init__(self, **kwargs: Unpack[V...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...token_compression: Optional[bool] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `sample_frames`

Occurrences: 1

Context: ...pixels, max_pixels=max_pixels, **kwargs)      def sample_frames(         self,         metadata: VideoMetadata,  ...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `shortest_edge`

Occurrences: 5

Context: ...esample = PILImageResampling.BICUBIC     size = {"shortest_edge": 128 * 28 * 28, "longest_edge": 28 * 28 * 768}  ...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `smart_resize`

Occurrences: 3

Context: ...ideos from .image_processing_video_llama_3 import smart_resize   class VideoLlama3VideoProcessorInitKwargs(Video...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `stacked_videos`

Occurrences: 10

Context: ...   resized_videos_grouped = {}         for shape, stacked_videos in grouped_videos.items():             height, wi...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `temporal_patch_size`

Occurrences: 26

Context: ...: int     max_pixels: int     patch_size: int     temporal_patch_size: int     merge_size: int     min_frames: int     ...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...ideo_compression_mask,             },             tensor_type=return_tensors,         )      def get_num_of_vid...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `torch`

Occurrences: 26

Context: ...t math from typing import Optional, Union  import torch import torch.nn.functional as F  from ...feature_...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...yping import Optional, Union  import torch import torch.nn.functional as F  from ...feature_extraction_utils import Bat...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `total_num_frames`

Occurrences: 11

Context: ...x_frames is not None else self.max_frames         total_num_frames = metadata.total_num_frames          # If num_fra...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `typing`

Occurrences: 1

Context: ...# limitations under the License. import math from typing import Optional, Union  import torch import torch...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `use_token_compression`

Occurrences: 4

Context: ...: int     min_frames: int     max_frames: int     use_token_compression: Optional[bool]   @add_start_docstrings(     "Con...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...r BC, recommended to set `True` in new models     valid_kwargs = VideoLlama3VideoProcessorInitKwargs     model_i...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `video_compression_mask`

Occurrences: 5

Context: ..._videos", "video_grid_thw", "video_merge_sizes", "video_compression_mask"]     use_token_compression = True     return_met...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `video_grid_thw`

Occurrences: 13

Context: ...     model_input_names = ["pixel_values_videos", "video_grid_thw", "video_merge_sizes", "video_compression_mask"] ...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `video_merge_sizes`

Occurrences: 9

Context: ...ames = ["pixel_values_videos", "video_grid_thw", "video_merge_sizes", "video_compression_mask"]     use_token_compres...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `video_processing_utils`

Occurrences: 1

Context: ...s import TensorType, add_start_docstrings from ...video_processing_utils import BASE_VIDEO_PROCESSOR_DOCSTRING, BaseVideoP...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `video_utils`

Occurrences: 1

Context: ...O_PROCESSOR_DOCSTRING, BaseVideoProcessor from ...video_utils import VideoMetadata, group_videos_by_shape, reor...

[View in documentation](video_processing_video_llama_3.py_docs.md)

### `videos_kwargs`

Occurrences: 7

Context: ...s(self, num_frames: int, height: int, width: int, videos_kwargs=None):         """         A utility that returns...

[View in documentation](video_processing_video_llama_3.py_docs.md)

