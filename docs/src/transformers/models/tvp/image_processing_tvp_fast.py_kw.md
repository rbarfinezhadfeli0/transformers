# Keywords: image_processing_tvp_fast.py

**File**: `src/transformers/models/tvp/image_processing_tvp_fast.py`
**Keywords extracted**: 70

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... from ...image_processing_utils_fast import (     BaseImageProcessorFast,     group_images_by_shape,     reorder_images, )...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `BatchFeature`

Occurrences: 4

Context: ...ional as F  from ...image_processing_utils import BatchFeature from ...image_processing_utils_fast import (     ...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `ImageInput`

Occurrences: 8

Context: ...NET_STANDARD_MEAN,     IMAGENET_STANDARD_STD,     ImageInput,     PILImageResampling,     SizeDict,     make_n...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 4

Context: ...ize: SizeDict,         interpolation: Optional["F.InterpolationMode"] = None,         antialias: bool = True,        ...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `Optional`

Occurrences: 7

Context: ...e processor class for TVP."""  from typing import Optional, Union  import torch from torchvision.transforms....

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `SizeDict`

Occurrences: 7

Context: ..._STD,     ImageInput,     PILImageResampling,     SizeDict,     make_nested_list_of_images, ) from ...proces...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TensorType, auto_docstring from .image_processing_tvp import...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `TvpImageProcessorFast`

Occurrences: 2

Context: ...t TvpImageProcessorKwargs   @auto_docstring class TvpImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `TvpImageProcessorKwargs`

Occurrences: 4

Context: ... auto_docstring from .image_processing_tvp import TvpImageProcessorKwargs   @auto_docstring class TvpImageProcessorFast(Bas...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...list_of_images, ) from ...processing_utils import Unpack from ...utils import TensorType, auto_docstring f...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...  valid_kwargs = TvpImageProcessorKwargs      def __init__(self, **kwargs: Unpack[TvpImageProcessorKwargs]):...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `_flip_channel_order`

Occurrences: 2

Context: ...ize, interpolation, antialias, **kwargs)      def _flip_channel_order(self, frames: "torch.Tensor") -> "torch.Tensor": ...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `_prepare_images_structure`

Occurrences: 1

Context: ...urn super().preprocess(videos, **kwargs)      def _prepare_images_structure(         self,         images: ImageInput,       ...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...= frames.flip(-3)          return frames      def _preprocess(         self,         images: list[list["torch.T...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...ls import Unpack from ...utils import TensorType, auto_docstring from .image_processing_tvp import TvpImageProcess...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...enter_crop:                 stacked_frames = self.center_crop(stacked_frames, crop_size)              # Rescale...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `channels_first`

Occurrences: 1

Context: ...lue)         """         # Assuming frames are in channels_first format (..., C, H, W)         frames = frames.fli...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `constant_values`

Occurrences: 3

Context: ...     pad_size = {"height": 448, "width": 448}     constant_values = 0     pad_mode = "constant"     do_normalize = ...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `crop_size`

Occurrences: 3

Context: ...est_edge": 448}     default_to_square = False     crop_size = {"height": 448, "width": 448}     do_resize = T...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `current_height`

Occurrences: 4

Context: ...             # Get current dimensions             current_height, current_width = image.shape[-2:]              # ...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `current_width`

Occurrences: 4

Context: ...et current dimensions             current_height, current_width = image.shape[-2:]              # Calculate new d...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `default_to_square`

Occurrences: 1

Context: ...STANDARD_STD     size = {"longest_edge": 448}     default_to_square = False     crop_size = {"height": 448, "width": ...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `disable_grouping`

Occurrences: 3

Context: ...ensors: Optional[Union[str, TensorType]],         disable_grouping: Optional[bool],         **kwargs,     ) -> Batch...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `do_center_crop`

Occurrences: 3

Context: ...ght": 448, "width": 448}     do_resize = True     do_center_crop = True     do_rescale = True     rescale_factor =...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `do_flip_channel_order`

Occurrences: 3

Context: ...pad_mode = "constant"     do_normalize = True     do_flip_channel_order = True     valid_kwargs = TvpImageProcessorKwargs...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...constant_values = 0     pad_mode = "constant"     do_normalize = True     do_flip_channel_order = True     valid...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `do_pad`

Occurrences: 3

Context: ...o_rescale = True     rescale_factor = 1 / 255     do_pad = True     pad_size = {"height": 448, "width": 44...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...   do_resize = True     do_center_crop = True     do_rescale = True     rescale_factor = 1 / 255     do_pad = ...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `do_resize`

Occurrences: 3

Context: ...    crop_size = {"height": 448, "width": 448}     do_resize = True     do_center_crop = True     do_rescale =...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...acked_frames = self.pad(stacked_frames, pad_size, fill_value=constant_values, pad_mode=pad_mode)              ...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `functional`

Occurrences: 1

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils import Batch...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 2

Context: ...ils_fast import (     BaseImageProcessorFast,     group_images_by_shape,     reorder_images, ) from ...image_utils import...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `grouped_images`

Occurrences: 2

Context: ...tions for better performance.         """         grouped_images, grouped_images_index = group_images_by_shape(   ...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 2

Context: ... performance.         """         grouped_images, grouped_images_index = group_images_by_shape(             images, disa...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...):     resample = PILImageResampling.BILINEAR     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `image_processing_tvp`

Occurrences: 1

Context: ... ...utils import TensorType, auto_docstring from .image_processing_tvp import TvpImageProcessorKwargs   @auto_docstring ...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils import BatchFeature from ...image_processing_util...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_processing_utils_fast import (     BaseImageProcessorFast,     group_im...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...INEAR     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET_STANDARD_STD     size = {"longest_edge...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...up_images_by_shape,     reorder_images, ) from ...image_utils import (     IMAGENET_STANDARD_MEAN,     IMAGENET...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `is_nested`

Occurrences: 2

Context: ...       images, disable_grouping=disable_grouping, is_nested=True         )         processed_images_grouped =...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `longest_edge`

Occurrences: 6

Context: ...   image_std = IMAGENET_STANDARD_STD     size = {"longest_edge": 448}     default_to_square = False     crop_siz...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `make_nested_list_of_images`

Occurrences: 2

Context: ...eInput,     PILImageResampling,     SizeDict,     make_nested_list_of_images, ) from ...processing_utils import Unpack from .....

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `new_height`

Occurrences: 4

Context: ...rent_width * 1.0 / current_height                 new_height = size.longest_edge                 new_width = i...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `new_width`

Occurrences: 4

Context: ...   new_height = size.longest_edge                 new_width = int(new_height * ratio)             else:      ...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `pad_mode`

Occurrences: 4

Context: ...": 448, "width": 448}     constant_values = 0     pad_mode = "constant"     do_normalize = True     do_flip_...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `pad_size`

Occurrences: 3

Context: ...   rescale_factor = 1 / 255     do_pad = True     pad_size = {"height": 448, "width": 448}     constant_valu...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...mages, dim=0)          return BatchFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors) ...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `preprocess`

Occurrences: 2

Context: ...).__init__(**kwargs)      @auto_docstring     def preprocess(         self,         videos: Union[ImageInput, ...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `processed_images`

Occurrences: 6

Context: ...d_images_grouped[shape] = stacked_frames          processed_images = reorder_images(processed_images_grouped, groupe...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 3

Context: ...isable_grouping, is_nested=True         )         processed_images_grouped = {}         for shape, stacked_frames in grouped...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...zeDict,     make_nested_list_of_images, ) from ...processing_utils import Unpack from ...utils import TensorType, au...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `reorder_images`

Occurrences: 2

Context: ...mageProcessorFast,     group_images_by_shape,     reorder_images, ) from ...image_utils import (     IMAGENET_STAN...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...for consistency             stacked_frames = self.rescale_and_normalize(                 stacked_frames, do_rescale, resc...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `rescale_factor`

Occurrences: 3

Context: ...  do_center_crop = True     do_rescale = True     rescale_factor = 1 / 255     do_pad = True     pad_size = {"heig...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `resize`

Occurrences: 8

Context: ..._nested_list_of_images(images, **kwargs)      def resize(         self,         image: "torch.Tensor",    ...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...]]],         do_flip_channel_order: bool,         return_tensors: Optional[Union[str, TensorType]],         disabl...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `stacked_frames`

Occurrences: 14

Context: ... processed_images_grouped = {}         for shape, stacked_frames in grouped_images.items():             # Resize i...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...hFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors)   __all__ = ["TvpImageProcessorFa...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `torch`

Occurrences: 11

Context: ...P."""  from typing import Optional, Union  import torch from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ... typing import Optional, Union  import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: .... """Fast Image processor class for TVP."""  from typing import Optional, Union  import torch from torchvi...

[View in documentation](image_processing_tvp_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...alize = True     do_flip_channel_order = True     valid_kwargs = TvpImageProcessorKwargs      def __init__(self,...

[View in documentation](image_processing_tvp_fast.py_docs.md)

