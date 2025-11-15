# Keywords: video_processing_smolvlm.py

**File**: `src/transformers/models/smolvlm/video_processing_smolvlm.py`
**Keywords extracted**: 103

---

## Keyword Index

### `BaseVideoProcessor`

Occurrences: 2

Context: ...pe, logging from ...video_processing_utils import BaseVideoProcessor from ...video_utils import VideoMetadata, group_v...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...ional as F  from ...image_processing_utils import BatchFeature, get_size_dict from ...image_utils import IMAGENE...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `IMAGENET_STANDARD_MEAN`

Occurrences: 2

Context: ...Feature, get_size_dict from ...image_utils import IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_STD, PILImageResampling, SizeD...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `InterpolationMode`

Occurrences: 9

Context: ...ize: SizeDict,         interpolation: Optional["F.InterpolationMode"] = None,         antialias: bool = True,        ...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `Optional`

Occurrences: 9

Context: ...imitations under the License.  from typing import Optional, Union  import numpy as np import torch from torc...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `SizeDict`

Occurrences: 4

Context: ..._MEAN, IMAGENET_STANDARD_STD, PILImageResampling, SizeDict from ...processing_utils import Unpack, VideosKwa...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `SmolVLMVideoProcessor`

Occurrences: 2

Context: ...alse):     max_image_size: dict[str, int]   class SmolVLMVideoProcessor(BaseVideoProcessor):     resample = PILImageResam...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `SmolVLMVideoProcessorInitKwargs`

Occurrences: 3

Context: ...= max(width, 1)      return height, width   class SmolVLMVideoProcessorInitKwargs(VideosKwargs, total=False):     max_image_size: d...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ... import Unpack, VideosKwargs from ...utils import TensorType, logging from ...video_processing_utils import Ba...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...ampling, SizeDict from ...processing_utils import Unpack, VideosKwargs from ...utils import TensorType, lo...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...ight, size.width)         else:             raise ValueError(f"Size must contain 'height' and 'width' keys, or...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `VideoMetadata`

Occurrences: 4

Context: ...ort BaseVideoProcessor from ...video_utils import VideoMetadata, group_videos_by_shape, reorder_videos   logger =...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `VideosKwargs`

Occurrences: 2

Context: ... SizeDict from ...processing_utils import Unpack, VideosKwargs from ...utils import TensorType, logging from ......

[View in documentation](video_processing_smolvlm.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...["pixel_values", "pixel_attention_mask"]      def __init__(self, **kwargs: Unpack[SmolVLMVideoProcessorInitK...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ....unique(indices)          return indices      def _preprocess(         self,         videos: list["torch.Tensor...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `aspect_ratio`

Occurrences: 3

Context: ...ion_max_side is None else resolution_max_side     aspect_ratio = width / height      if width >= height:        ...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `both`

Occurrences: 1

Context: ...                optionally skips `skip_secs` from both the start and end.             - Uniformly sample...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `convert_to_rgb`

Occurrences: 1

Context: ...onvert_rgb:                 stacked_videos = self.convert_to_rgb(stacked_videos)             if do_resize:        ...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `default_to_square`

Occurrences: 2

Context: ...size_dict(kwargs["video_sampling"]["video_size"], default_to_square=self.default_to_square)      def resize(         ...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `desired_frames`

Occurrences: 5

Context: ...d(fps * metadata["duration"]))          # Step 2) desired_frames         desired_frames = min(estimated_frames, nu...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `do_convert_rgb`

Occurrences: 3

Context: ...    do_rescale = True     do_normalize = True     do_convert_rgb = True     do_pad = True     do_sample_frames = F...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `do_image_splitting`

Occurrences: 1

Context: ...    # Resize again to match image processor when `do_image_splitting=False`. Frames have to be squared to `max_image_s...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...TD     do_resize = True     do_rescale = True     do_normalize = True     do_convert_rgb = True     do_pad = Tru...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `do_pad`

Occurrences: 5

Context: ...do_normalize = True     do_convert_rgb = True     do_pad = True     do_sample_frames = False  # Set to Fal...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ... = IMAGENET_STANDARD_STD     do_resize = True     do_rescale = True     do_normalize = True     do_convert_rgb...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `do_resize`

Occurrences: 3

Context: ...RD_MEAN     image_std = IMAGENET_STANDARD_STD     do_resize = True     do_rescale = True     do_normalize = T...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `do_sample_frames`

Occurrences: 2

Context: ...e     do_convert_rgb = True     do_pad = True     do_sample_frames = False  # Set to False for BC, recommended to se...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `end_idx`

Occurrences: 7

Context: ...) center skip logic         start_idx = 0         end_idx = total_num_frames - 1          if skip_secs > 0 ...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `estimated_frames`

Occurrences: 2

Context: ...`target_fps`, fallback if target_fps <= 0         estimated_frames = int(round(fps * metadata["duration"]))         ...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `frame_count`

Occurrences: 1

Context: ... (     "You are provided the following series of {frame_count} frames from a {video_duration} [H:MM:SS] video.\...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `functional`

Occurrences: 1

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils import Batch...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ideos_by_shape, reorder_videos   logger = logging.get_logger(__name__)  DEFAULT_SYSTEM_MESSAGE = "You are a he...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `get_max_height_width`

Occurrences: 2

Context: ...= 4096  # 4k resolution as absolute maximum   def get_max_height_width(videos: list["torch.Tensor"]) -> list[int]:     "...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 2

Context: ...x_width)     return (max_height, max_width)   def get_resize_output_image_size(     video,     resolution_max_side: int, ) -> tu...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `get_size_dict`

Occurrences: 2

Context: ...om ...image_processing_utils import BatchFeature, get_size_dict from ...image_utils import IMAGENET_STANDARD_MEAN...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `group_videos_by_shape`

Occurrences: 4

Context: ...ocessor from ...video_utils import VideoMetadata, group_videos_by_shape, reorder_videos   logger = logging.get_logger(__n...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `grouped_videos`

Occurrences: 6

Context: ...orType]] = None,         **kwargs,     ):         grouped_videos, grouped_videos_index = group_videos_by_shape(vid...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `grouped_videos_index`

Occurrences: 7

Context: ...         **kwargs,     ):         grouped_videos, grouped_videos_index = group_videos_by_shape(videos)         resized_v...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...4}     max_image_size = {"longest_edge": 364}     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils import BatchFeature, get_size_dict from ...image_...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `image_std`

Occurrences: 3

Context: ... 364}     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET_STANDARD_STD     do_resize = True     ...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ..._utils import BatchFeature, get_size_dict from ...image_utils import IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `longest_edge`

Occurrences: 7

Context: ...esample = PILImageResampling.LANCZOS     size = {"longest_edge": 4 * 364}     max_image_size = {"longest_edge": ...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `max_frames`

Occurrences: 1

Context: ...      self.num_frames = kwargs["video_sampling"]["max_frames"]             self.fps = kwargs["video_sampling"]...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `max_height`

Occurrences: 4

Context: ...d width across all videos in a batch.     """     max_height = max_width = float("-inf")     for video in vide...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `max_image_size`

Occurrences: 5

Context: ...ocessorInitKwargs(VideosKwargs, total=False):     max_image_size: dict[str, int]   class SmolVLMVideoProcessor(Bas...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `max_len`

Occurrences: 1

Context: ...e output size, when rescaling the longest edge to max_len and preserving the aspect ratio     # The output ...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `max_num_frames`

Occurrences: 6

Context: ...r",         padded_size: tuple[int, int],         max_num_frames: int,         fill: int = 0,         return_pixel...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `max_size`

Occurrences: 2

Context: ...always processoed without image splitting         max_size = self.max_image_size["longest_edge"], self.max_i...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `max_width`

Occurrences: 4

Context: ...s all videos in a batch.     """     max_height = max_width = float("-inf")     for video in videos:         ...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...alid_kwargs = SmolVLMVideoProcessorInitKwargs     model_input_names = ["pixel_values", "pixel_attention_mask"]      d...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `new_size`

Occurrences: 3

Context: ...e aspect ratio of the original image.             new_size = get_resize_output_image_size(                 v...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `num_frames`

Occurrences: 12

Context: ...  if "video_sampling" in kwargs:             self.num_frames = kwargs["video_sampling"]["max_frames"]         ...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...ense.  from typing import Optional, Union  import numpy as np import torch from torchvision.transforms.v2...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `original_size`

Occurrences: 7

Context: ...ether to return a pixel mask.         """         original_size = video.size()[-2:]         padding_height = padd...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `pad_size`

Occurrences: 2

Context: ...ped_videos_index)          if do_pad:             pad_size = get_max_height_width(processed_videos)         ...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `padded_masks`

Occurrences: 2

Context: ...d_videos.items():                 stacked_videos, padded_masks = self.pad(                     stacked_videos, p...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `padded_size`

Occurrences: 8

Context: ...     self,         video: "torch.Tensor",         padded_size: tuple[int, int],         max_num_frames: int,   ...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `padding_frame`

Occurrences: 2

Context: ...width = padded_size[1] - original_size[1]         padding_frame = max_num_frames - video.shape[0]         if padd...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `padding_height`

Occurrences: 3

Context: ...        original_size = video.size()[-2:]         padding_height = padded_size[0] - original_size[0]         paddi...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `padding_width`

Occurrences: 3

Context: ...eight = padded_size[0] - original_size[0]         padding_width = padded_size[1] - original_size[1]         paddi...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `pixel_attention_mask`

Occurrences: 5

Context: ...tKwargs     model_input_names = ["pixel_values", "pixel_attention_mask"]      def __init__(self, **kwargs: Unpack[SmolVL...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `pixel_mask`

Occurrences: 4

Context: ...height, width) so we omit the channel dim         pixel_mask = None         if return_pixel_mask:             ...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...ideoProcessorInitKwargs     model_input_names = ["pixel_values", "pixel_attention_mask"]      def __init__(self,...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `processed_padded_mask_grouped`

Occurrences: 3

Context: ...oup_videos_by_shape(processed_videos)             processed_padded_mask_grouped = {}             processed_videos_grouped = {}   ...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `processed_videos`

Occurrences: 9

Context: ...d_videos_grouped[shape] = stacked_videos          processed_videos = reorder_videos(processed_videos_grouped, groupe...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `processed_videos_grouped`

Occurrences: 6

Context: ...x = group_videos_by_shape(resized_videos)         processed_videos_grouped = {}         for shape, stacked_videos in grouped...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...TANDARD_STD, PILImageResampling, SizeDict from ...processing_utils import Unpack, VideosKwargs from ...utils import ...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `reorder_videos`

Occurrences: 5

Context: ...tils import VideoMetadata, group_videos_by_shape, reorder_videos   logger = logging.get_logger(__name__)  DEFAULT_...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...videos.items():             stacked_videos = self.rescale_and_normalize(                 stacked_videos, do_rescale, resc...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...polationMode"],         do_rescale: bool,         rescale_factor: float,         do_normalize: bool,         do_pa...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `resize`

Occurrences: 6

Context: ...       video (`np.ndarray`):             Video to resize.         resolution_max_side (`int`):            ...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `resized_videos`

Occurrences: 2

Context: ...ed_videos_grouped[shape] = stacked_videos         resized_videos = reorder_videos(resized_videos_grouped, grouped_...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `resized_videos_grouped`

Occurrences: 3

Context: ...eos_index = group_videos_by_shape(videos)         resized_videos_grouped = {}         for shape, stacked_videos in grouped...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `resolution_max_side`

Occurrences: 10

Context: ... def get_resize_output_image_size(     video,     resolution_max_side: int, ) -> tuple[int, int]:     """     Get the o...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `return_pixel_mask`

Occurrences: 3

Context: ...x_num_frames: int,         fill: int = 0,         return_pixel_mask: bool = True,     ):         """Pads the sample w...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...std: Optional[Union[float, list[float]]],         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `sample_frames`

Occurrences: 1

Context: ...]] = 1          return video, pixel_mask      def sample_frames(         self,         metadata: VideoMetadata,  ...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `skip_secs`

Occurrences: 7

Context: ... fps: Optional[Union[int, float]] = None,         skip_secs: Optional[int] = 1,         **kwargs,     ):     ...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `stacked_videos`

Occurrences: 14

Context: ...   resized_videos_grouped = {}         for shape, stacked_videos in grouped_videos.items():             if do_conv...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `start_idx`

Occurrences: 7

Context: ... = 1          # Step 3) center skip logic         start_idx = 0         end_idx = total_num_frames - 1       ...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `target_fps`

Occurrences: 2

Context: ... Step 1) Estimate how many frames we'd sample at `target_fps`, fallback if target_fps <= 0         estimated_f...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...k             )         return BatchFeature(data, tensor_type=return_tensors)   __all__ = ["SmolVLMVideoProcess...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `test_init_without_params`

Occurrences: 1

Context: ...ck for `Noneness` only for certain tests such as `test_init_without_params`         if "size" in kwargs and "video_sampling"...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `torch`

Occurrences: 14

Context: ...import Optional, Union  import numpy as np import torch from torchvision.transforms.v2 import functional ...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ...onal, Union  import numpy as np import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `total_num_frames`

Occurrences: 6

Context: ...ps = fps if fps is not None else self.fps         total_num_frames = metadata.total_num_frames          # Step 1) Es...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional, Union  import numpy as np import...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...r BC, recommended to set `True` in new models     valid_kwargs = SmolVLMVideoProcessorInitKwargs     model_input...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `video_duration`

Occurrences: 1

Context: ... following series of {frame_count} frames from a {video_duration} [H:MM:SS] video.\n" ) DEFAULT_MEDIA_OUTTRO = "\n...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `video_processing_utils`

Occurrences: 1

Context: ... from ...utils import TensorType, logging from ...video_processing_utils import BaseVideoProcessor from ...video_utils imp...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `video_sampling`

Occurrences: 8

Context: ...*kwargs)         # For BC pop values from `config.video_sampling`. In official config `video_sampling` is guarante...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `video_size`

Occurrences: 2

Context: ... in kwargs:             kwargs["video_sampling"]["video_size"] = kwargs["size"]          if "video_sampling" i...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `video_utils`

Occurrences: 1

Context: ...rocessing_utils import BaseVideoProcessor from ...video_utils import VideoMetadata, group_videos_by_shape, reor...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...= F.InterpolationMode.LANCZOS:             logger.warning_once(                 "You have used fast image proces...

[View in documentation](video_processing_smolvlm.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...return_pixel_mask:             pixel_mask = torch.zeros_like(video[..., 0, :, :], dtype=torch.int64)          ...

[View in documentation](video_processing_smolvlm.py_docs.md)

