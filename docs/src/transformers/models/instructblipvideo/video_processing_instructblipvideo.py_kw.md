# Keywords: video_processing_instructblipvideo.py

**File**: `src/transformers/models/instructblipvideo/video_processing_instructblipvideo.py`
**Keywords extracted**: 50

---

## Keyword Index

### `BaseVideoProcessor`

Occurrences: 2

Context: ... TensorType from ...video_processing_utils import BaseVideoProcessor from ...video_utils import group_videos_by_shape,...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...ional as F  from ...image_processing_utils import BatchFeature from ...image_utils import OPENAI_CLIP_MEAN, OPEN...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `InstructBlipVideoVideoProcessor`

Occurrences: 2

Context: ...ort group_videos_by_shape, reorder_videos   class InstructBlipVideoVideoProcessor(BaseVideoProcessor):     resample = PILImageResam...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `InterpolationMode`

Occurrences: 1

Context: ...ize: SizeDict,         interpolation: Optional["F.InterpolationMode"],         do_center_crop: bool,         crop_siz...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `OPENAI_CLIP_MEAN`

Occurrences: 2

Context: ...ls import BatchFeature from ...image_utils import OPENAI_CLIP_MEAN, OPENAI_CLIP_STD, PILImageResampling, SizeDict fr...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `Optional`

Occurrences: 5

Context: ...ass for InstructBLIPVideo """  from typing import Optional, Union  import torch from torchvision.transforms....

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `SizeDict`

Occurrences: 3

Context: ...I_CLIP_MEAN, OPENAI_CLIP_STD, PILImageResampling, SizeDict from ...utils import TensorType from ...video_pro...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...PILImageResampling, SizeDict from ...utils import TensorType from ...video_processing_utils import BaseVideoPr...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...    model_input_names = ["pixel_values"]      def _preprocess(         self,         videos: list["torch.Tensor...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...enter_crop:                 stacked_videos = self.center_crop(stacked_videos, crop_size)             # Fused re...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `convert_to_rgb`

Occurrences: 1

Context: ...onvert_rgb:                 stacked_videos = self.convert_to_rgb(stacked_videos)             if do_resize:        ...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `crop_size`

Occurrences: 2

Context: ...tionMode"],         do_center_crop: bool,         crop_size: SizeDict,         do_rescale: bool,         resc...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `default_to_square`

Occurrences: 1

Context: ..._STD     size = {"height": 384, "width": 384}     default_to_square = True     do_resize = True     do_rescale = True...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `do_center_crop`

Occurrences: 2

Context: ...olation: Optional["F.InterpolationMode"],         do_center_crop: bool,         crop_size: SizeDict,         do_re...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `do_convert_rgb`

Occurrences: 3

Context: ...    do_rescale = True     do_normalize = True     do_convert_rgb = True     do_sample_frames = False  # Set to Fal...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...ue     do_resize = True     do_rescale = True     do_normalize = True     do_convert_rgb = True     do_sample_fr...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...default_to_square = True     do_resize = True     do_rescale = True     do_normalize = True     do_convert_rgb...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `do_resize`

Occurrences: 4

Context: ...4, "width": 384}     default_to_square = True     do_resize = True     do_rescale = True     do_normalize = T...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `do_sample_frames`

Occurrences: 1

Context: ...do_normalize = True     do_convert_rgb = True     do_sample_frames = False  # Set to False for BC, recommended to se...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `functional`

Occurrences: 1

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils import Batch...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `group_videos_by_shape`

Occurrences: 3

Context: ...ort BaseVideoProcessor from ...video_utils import group_videos_by_shape, reorder_videos   class InstructBlipVideoVideoPro...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `grouped_videos`

Occurrences: 4

Context: ...Group videos by size for batched resizing         grouped_videos, grouped_videos_index = group_videos_by_shape(vid...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `grouped_videos_index`

Occurrences: 4

Context: ...size for batched resizing         grouped_videos, grouped_videos_index = group_videos_by_shape(videos)         resized_v...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...r):     resample = PILImageResampling.BICUBIC     image_mean = OPENAI_CLIP_MEAN     image_std = OPENAI_CLIP_ST...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils import BatchFeature from ...image_utils import OP...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...ing.BICUBIC     image_mean = OPENAI_CLIP_MEAN     image_std = OPENAI_CLIP_STD     size = {"height": 384, "wid...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_utils import OPENAI_CLIP_MEAN, OPENAI_CLIP_STD, PILImag...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...r BC, recommended to set `True` in new models     model_input_names = ["pixel_values"]      def _preprocess(         ...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...et `True` in new models     model_input_names = ["pixel_values"]      def _preprocess(         self,         vid...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `processed_videos`

Occurrences: 5

Context: ...d_videos_grouped[shape] = stacked_videos          processed_videos = reorder_videos(processed_videos_grouped, groupe...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `processed_videos_grouped`

Occurrences: 3

Context: ...x = group_videos_by_shape(resized_videos)         processed_videos_grouped = {}         for shape, stacked_videos in grouped...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `reorder_videos`

Occurrences: 3

Context: ...from ...video_utils import group_videos_by_shape, reorder_videos   class InstructBlipVideoVideoProcessor(BaseVideo...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...e and normalize             stacked_videos = self.rescale_and_normalize(                 stacked_videos, do_rescale, resc...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...size: SizeDict,         do_rescale: bool,         rescale_factor: float,         do_normalize: bool,         image...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `resized_videos`

Occurrences: 2

Context: ...ed_videos_grouped[shape] = stacked_videos         resized_videos = reorder_videos(resized_videos_grouped, grouped_...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `resized_videos_grouped`

Occurrences: 3

Context: ...eos_index = group_videos_by_shape(videos)         resized_videos_grouped = {}         for shape, stacked_videos in grouped...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...std: Optional[Union[float, list[float]]],         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `stacked_videos`

Occurrences: 12

Context: ...   resized_videos_grouped = {}         for shape, stacked_videos in grouped_videos.items():             if do_conv...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...hFeature(data={"pixel_values": processed_videos}, tensor_type=return_tensors)   __all__ = ["InstructBlipVideoVi...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `torch`

Occurrences: 3

Context: ...o """  from typing import Optional, Union  import torch from torchvision.transforms.v2 import functional ...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ... typing import Optional, Union  import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `typing`

Occurrences: 1

Context: ...o processor class for InstructBLIPVideo """  from typing import Optional, Union  import torch from torchvi...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `video_processing_utils`

Occurrences: 1

Context: ... SizeDict from ...utils import TensorType from ...video_processing_utils import BaseVideoProcessor from ...video_utils imp...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

### `video_utils`

Occurrences: 1

Context: ...rocessing_utils import BaseVideoProcessor from ...video_utils import group_videos_by_shape, reorder_videos   cl...

[View in documentation](video_processing_instructblipvideo.py_docs.md)

