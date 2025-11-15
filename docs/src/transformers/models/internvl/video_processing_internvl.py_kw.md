# Keywords: video_processing_internvl.py

**File**: `src/transformers/models/internvl/video_processing_internvl.py`
**Keywords extracted**: 61

---

## Keyword Index

### `BaseVideoProcessor`

Occurrences: 2

Context: ... TensorType from ...video_processing_utils import BaseVideoProcessor from ...video_utils import VideoMetadata, group_v...

[View in documentation](video_processing_internvl.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...ional as F  from ...image_processing_utils import BatchFeature from ...image_utils import OPENAI_CLIP_MEAN, OPEN...

[View in documentation](video_processing_internvl.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](video_processing_internvl.py_docs.md)

### `InternVLVideoProcessor`

Occurrences: 2

Context: ...   initial_shift: Union[bool, float, int]   class InternVLVideoProcessor(BaseVideoProcessor):     resample = PILImageResam...

[View in documentation](video_processing_internvl.py_docs.md)

### `InternVLVideoProcessorInitKwargs`

Occurrences: 3

Context: ...ta, group_videos_by_shape, reorder_videos   class InternVLVideoProcessorInitKwargs(VideosKwargs, total=False):     initial_shift: Un...

[View in documentation](video_processing_internvl.py_docs.md)

### `InterpolationMode`

Occurrences: 1

Context: ...ize: SizeDict,         interpolation: Optional["F.InterpolationMode"],         do_center_crop: bool,         crop_siz...

[View in documentation](video_processing_internvl.py_docs.md)

### `OPENAI_CLIP_MEAN`

Occurrences: 2

Context: ...ls import BatchFeature from ...image_utils import OPENAI_CLIP_MEAN, OPENAI_CLIP_STD, PILImageResampling, SizeDict fr...

[View in documentation](video_processing_internvl.py_docs.md)

### `Optional`

Occurrences: 8

Context: ...cessor class for InternVL."""  from typing import Optional, Union  import torch from torchvision.transforms....

[View in documentation](video_processing_internvl.py_docs.md)

### `SizeDict`

Occurrences: 3

Context: ...I_CLIP_MEAN, OPENAI_CLIP_STD, PILImageResampling, SizeDict from ...processing_utils import Unpack, VideosKwa...

[View in documentation](video_processing_internvl.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ... import Unpack, VideosKwargs from ...utils import TensorType from ...video_processing_utils import BaseVideoPr...

[View in documentation](video_processing_internvl.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...ampling, SizeDict from ...processing_utils import Unpack, VideosKwargs from ...utils import TensorType fro...

[View in documentation](video_processing_internvl.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...ne or metadata.fps is None:                 raise ValueError(                     "Asked to sample `fps` frame...

[View in documentation](video_processing_internvl.py_docs.md)

### `VideoMetadata`

Occurrences: 4

Context: ...ort BaseVideoProcessor from ...video_utils import VideoMetadata, group_videos_by_shape, reorder_videos   class In...

[View in documentation](video_processing_internvl.py_docs.md)

### `VideosKwargs`

Occurrences: 2

Context: ... SizeDict from ...processing_utils import Unpack, VideosKwargs from ...utils import TensorType from ...video_pro...

[View in documentation](video_processing_internvl.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...wargs = InternVLVideoProcessorInitKwargs      def __init__(self, **kwargs: Unpack[InternVLVideoProcessorInit...

[View in documentation](video_processing_internvl.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...num_frames).int()         return indices      def _preprocess(         self,         videos: list["torch.Tensor...

[View in documentation](video_processing_internvl.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...enter_crop:                 stacked_videos = self.center_crop(stacked_videos, crop_size)             # Fused re...

[View in documentation](video_processing_internvl.py_docs.md)

### `convert_to_rgb`

Occurrences: 1

Context: ...onvert_rgb:                 stacked_videos = self.convert_to_rgb(stacked_videos)             if do_resize:        ...

[View in documentation](video_processing_internvl.py_docs.md)

### `crop_size`

Occurrences: 2

Context: ...tionMode"],         do_center_crop: bool,         crop_size: SizeDict,         do_rescale: bool,         resc...

[View in documentation](video_processing_internvl.py_docs.md)

### `do_center_crop`

Occurrences: 2

Context: ...olation: Optional["F.InterpolationMode"],         do_center_crop: bool,         crop_size: SizeDict,         do_re...

[View in documentation](video_processing_internvl.py_docs.md)

### `do_convert_rgb`

Occurrences: 3

Context: ...    do_rescale = True     do_normalize = True     do_convert_rgb = True     initial_shift = True     do_sample_fra...

[View in documentation](video_processing_internvl.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...4}     do_resize = True     do_rescale = True     do_normalize = True     do_convert_rgb = True     initial_shif...

[View in documentation](video_processing_internvl.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...ght": 384, "width": 384}     do_resize = True     do_rescale = True     do_normalize = True     do_convert_rgb...

[View in documentation](video_processing_internvl.py_docs.md)

### `do_resize`

Occurrences: 4

Context: ..._STD     size = {"height": 384, "width": 384}     do_resize = True     do_rescale = True     do_normalize = T...

[View in documentation](video_processing_internvl.py_docs.md)

### `do_sample_frames`

Occurrences: 1

Context: ...o_convert_rgb = True     initial_shift = True     do_sample_frames = False  # Set to False for BC, recommended to se...

[View in documentation](video_processing_internvl.py_docs.md)

### `functional`

Occurrences: 1

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils import Batch...

[View in documentation](video_processing_internvl.py_docs.md)

### `group_videos_by_shape`

Occurrences: 3

Context: ...ocessor from ...video_utils import VideoMetadata, group_videos_by_shape, reorder_videos   class InternVLVideoProcessorIni...

[View in documentation](video_processing_internvl.py_docs.md)

### `grouped_videos`

Occurrences: 4

Context: ...Group videos by size for batched resizing         grouped_videos, grouped_videos_index = group_videos_by_shape(vid...

[View in documentation](video_processing_internvl.py_docs.md)

### `grouped_videos_index`

Occurrences: 4

Context: ...size for batched resizing         grouped_videos, grouped_videos_index = group_videos_by_shape(videos)         resized_v...

[View in documentation](video_processing_internvl.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...r):     resample = PILImageResampling.BICUBIC     image_mean = OPENAI_CLIP_MEAN     image_std = OPENAI_CLIP_ST...

[View in documentation](video_processing_internvl.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils import BatchFeature from ...image_utils import OP...

[View in documentation](video_processing_internvl.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...ing.BICUBIC     image_mean = OPENAI_CLIP_MEAN     image_std = OPENAI_CLIP_STD     size = {"height": 384, "wid...

[View in documentation](video_processing_internvl.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_utils import OPENAI_CLIP_MEAN, OPENAI_CLIP_STD, PILImag...

[View in documentation](video_processing_internvl.py_docs.md)

### `initial_shift`

Occurrences: 12

Context: ...ocessorInitKwargs(VideosKwargs, total=False):     initial_shift: Union[bool, float, int]   class InternVLVideoPro...

[View in documentation](video_processing_internvl.py_docs.md)

### `num_frames`

Occurrences: 18

Context: ...   self,         metadata: VideoMetadata,         num_frames: Optional[int] = None,         fps: Optional[Unio...

[View in documentation](video_processing_internvl.py_docs.md)

### `pixel_values_videos`

Occurrences: 1

Context: ...cessed_videos          return BatchFeature(data={"pixel_values_videos": processed_videos}, tensor_type=return_tensors) ...

[View in documentation](video_processing_internvl.py_docs.md)

### `processed_videos`

Occurrences: 5

Context: ...d_videos_grouped[shape] = stacked_videos          processed_videos = reorder_videos(processed_videos_grouped, groupe...

[View in documentation](video_processing_internvl.py_docs.md)

### `processed_videos_grouped`

Occurrences: 3

Context: ...x = group_videos_by_shape(resized_videos)         processed_videos_grouped = {}         for shape, stacked_videos in grouped...

[View in documentation](video_processing_internvl.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...AI_CLIP_STD, PILImageResampling, SizeDict from ...processing_utils import Unpack, VideosKwargs from ...utils import ...

[View in documentation](video_processing_internvl.py_docs.md)

### `reorder_videos`

Occurrences: 3

Context: ...tils import VideoMetadata, group_videos_by_shape, reorder_videos   class InternVLVideoProcessorInitKwargs(VideosKw...

[View in documentation](video_processing_internvl.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...e and normalize             stacked_videos = self.rescale_and_normalize(                 stacked_videos, do_rescale, resc...

[View in documentation](video_processing_internvl.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...size: SizeDict,         do_rescale: bool,         rescale_factor: float,         do_normalize: bool,         image...

[View in documentation](video_processing_internvl.py_docs.md)

### `resized_videos`

Occurrences: 2

Context: ...ed_videos_grouped[shape] = stacked_videos         resized_videos = reorder_videos(resized_videos_grouped, grouped_...

[View in documentation](video_processing_internvl.py_docs.md)

### `resized_videos_grouped`

Occurrences: 3

Context: ...eos_index = group_videos_by_shape(videos)         resized_videos_grouped = {}         for shape, stacked_videos in grouped...

[View in documentation](video_processing_internvl.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...std: Optional[Union[float, list[float]]],         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](video_processing_internvl.py_docs.md)

### `sample_frames`

Occurrences: 1

Context: ...gs]):         super().__init__(**kwargs)      def sample_frames(         self,         metadata: VideoMetadata,  ...

[View in documentation](video_processing_internvl.py_docs.md)

### `stacked_videos`

Occurrences: 12

Context: ...   resized_videos_grouped = {}         for shape, stacked_videos in grouped_videos.items():             if do_conv...

[View in documentation](video_processing_internvl.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...e(data={"pixel_values_videos": processed_videos}, tensor_type=return_tensors)   __all__ = ["InternVLVideoProces...

[View in documentation](video_processing_internvl.py_docs.md)

### `torch`

Occurrences: 4

Context: ...L."""  from typing import Optional, Union  import torch from torchvision.transforms.v2 import functional ...

[View in documentation](video_processing_internvl.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ... typing import Optional, Union  import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](video_processing_internvl.py_docs.md)

### `total_num_frames`

Occurrences: 9

Context: ...shift is not None else self.initial_shift         total_num_frames = metadata.total_num_frames          # If num_fra...

[View in documentation](video_processing_internvl.py_docs.md)

### `typing`

Occurrences: 1

Context: ...Fast Video processor class for InternVL."""  from typing import Optional, Union  import torch from torchvi...

[View in documentation](video_processing_internvl.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...r BC, recommended to set `True` in new models     valid_kwargs = InternVLVideoProcessorInitKwargs      def __ini...

[View in documentation](video_processing_internvl.py_docs.md)

### `video_processing_utils`

Occurrences: 1

Context: ...eosKwargs from ...utils import TensorType from ...video_processing_utils import BaseVideoProcessor from ...video_utils imp...

[View in documentation](video_processing_internvl.py_docs.md)

### `video_utils`

Occurrences: 1

Context: ...rocessing_utils import BaseVideoProcessor from ...video_utils import VideoMetadata, group_videos_by_shape, reor...

[View in documentation](video_processing_internvl.py_docs.md)

