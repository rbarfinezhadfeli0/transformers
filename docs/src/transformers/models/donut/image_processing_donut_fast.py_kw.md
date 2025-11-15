# Keywords: image_processing_donut_fast.py

**File**: `src/transformers/models/donut/image_processing_donut_fast.py`
**Keywords extracted**: 79

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... as F  from ...image_processing_utils_fast import BaseImageProcessorFast, BatchFeature from ...image_transforms import gro...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `BatchFeature`

Occurrences: 4

Context: ...cessing_utils_fast import BaseImageProcessorFast, BatchFeature from ...image_transforms import group_images_by_s...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `ChannelDimension`

Occurrences: 4

Context: ...adding or not.             data_format (`str` or `ChannelDimension`, *optional*):                 The data format of...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `DonutImageProcessorFast`

Occurrences: 2

Context: ...ging.get_logger(__name__)   @auto_docstring class DonutImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `DonutImageProcessorKwargs`

Occurrences: 4

Context: ...   logging, ) from .image_processing_donut import DonutImageProcessorKwargs   logger = logging.get_logger(__name__)   @auto_d...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `IMAGENET_STANDARD_MEAN`

Occurrences: 2

Context: ..._shape, reorder_images from ...image_utils import IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_STD, ImageInput, PILImageResam...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...rt IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_STD, ImageInput, PILImageResampling, SizeDict from ...processing_...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 2

Context: ...idth, height=height),             interpolation=F.InterpolationMode.BICUBIC,         )      def _preprocess(         ...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `Optional`

Occurrences: 7

Context: ...processor class for Donut."""  from typing import Optional, Union  import torch from torchvision.transforms....

[View in documentation](image_processing_donut_fast.py_docs.md)

### `SizeDict`

Occurrences: 8

Context: ...NET_STANDARD_STD, ImageInput, PILImageResampling, SizeDict from ...processing_utils import Unpack from ...ut...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...ng_utils import Unpack from ...utils import (     TensorType,     auto_docstring,     logging, ) from .image_p...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...ampling, SizeDict from ...processing_utils import Unpack from ...utils import (     TensorType,     auto_d...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...valid_kwargs = DonutImageProcessorKwargs      def __init__(self, **kwargs: Unpack[DonutImageProcessorKwargs]...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...n=F.InterpolationMode.BICUBIC,         )      def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `align_long_axis`

Occurrences: 2

Context: ...urn super().preprocess(images, **kwargs)      def align_long_axis(         self,         image: "torch.Tensor",    ...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...Unpack from ...utils import (     TensorType,     auto_docstring,     logging, ) from .image_processing_donut impo...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...enter_crop:                 stacked_images = self.center_crop(stacked_images, crop_size)             # Fused re...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `crop_size`

Occurrences: 2

Context: ...tionMode"],         do_center_crop: bool,         crop_size: SizeDict,         do_rescale: bool,         resc...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `data_format`

Occurrences: 2

Context: ...Whether to use random padding or not.             data_format (`str` or `ChannelDimension`, *optional*):       ...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `delta_height`

Occurrences: 4

Context: ... delta_width = output_width - input_width         delta_height = output_height - input_height          if random...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `delta_width`

Occurrences: 4

Context: ...t_height, input_width = image.shape[-2:]          delta_width = output_width - input_width         delta_height...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `disable_grouping`

Occurrences: 5

Context: ...std: Optional[Union[float, list[float]]],         disable_grouping: Optional[bool],         return_tensors: Optional...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `do_align_long_axis`

Occurrences: 3

Context: ...  do_normalize = True     do_thumbnail = True     do_align_long_axis = False     do_pad = True     valid_kwargs = Donu...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `do_center_crop`

Occurrences: 2

Context: ...olation: Optional["F.InterpolationMode"],         do_center_crop: bool,         crop_size: SizeDict,         do_re...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...0}     do_resize = True     do_rescale = True     do_normalize = True     do_thumbnail = True     do_align_long_...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `do_pad`

Occurrences: 3

Context: ...umbnail = True     do_align_long_axis = False     do_pad = True     valid_kwargs = DonutImageProcessorKwar...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...t": 2560, "width": 1920}     do_resize = True     do_rescale = True     do_normalize = True     do_thumbnail =...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `do_resize`

Occurrences: 4

Context: ...TD     size = {"height": 2560, "width": 1920}     do_resize = True     do_rescale = True     do_normalize = T...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `do_thumbnail`

Occurrences: 3

Context: ...    do_rescale = True     do_normalize = True     do_thumbnail = True     do_align_long_axis = False     do_pad ...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `functional`

Occurrences: 1

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils_fast import ...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...port DonutImageProcessorKwargs   logger = logging.get_logger(__name__)   @auto_docstring class DonutImageProce...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 3

Context: ...ast, BatchFeature from ...image_transforms import group_images_by_shape, reorder_images from ...image_utils import IMAGEN...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `grouped_images`

Occurrences: 4

Context: ...Group images by size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 4

Context: ...size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `height_dim`

Occurrences: 2

Context: ...input_width < input_height         ):             height_dim, width_dim = image.dim() - 2, image.dim() - 1    ...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...):     resample = PILImageResampling.BILINEAR     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `image_processing_donut`

Occurrences: 1

Context: ...sorType,     auto_docstring,     logging, ) from .image_processing_donut import DonutImageProcessorKwargs   logger = loggi...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils_fast import BaseImageProcessorFast, BatchFeature from ...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...INEAR     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET_STANDARD_STD     size = {"height": 256...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...port BaseImageProcessorFast, BatchFeature from ...image_transforms import group_images_by_shape, reorder_images from...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ort group_images_by_shape, reorder_images from ...image_utils import IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `input_data_format`

Occurrences: 2

Context: ...me format as the input image is used.             input_data_format (`ChannelDimension` or `str`, *optional*):       ...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `input_height`

Occurrences: 12

Context: ...h.Tensor`: The aligned image.         """         input_height, input_width = image.shape[-2:]         output_he...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `input_width`

Occurrences: 12

Context: ... aligned image.         """         input_height, input_width = image.shape[-2:]         output_height, output_...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `output_height`

Occurrences: 7

Context: ...ut_height, input_width = image.shape[-2:]         output_height, output_width = size.height, size.width          ...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `output_width`

Occurrences: 7

Context: ...t_width = image.shape[-2:]         output_height, output_width = size.height, size.width          if (output_wid...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `pad_bottom`

Occurrences: 2

Context: ...             pad_left = delta_width // 2          pad_bottom = delta_height - pad_top         pad_right = delt...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `pad_image`

Occurrences: 4

Context: ...t_dim, width_dim])          return image      def pad_image(         self,         image: "torch.Tensor",    ...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `pad_left`

Occurrences: 4

Context: ...randint(low=0, high=delta_height + 1)             pad_left = torch.random.randint(low=0, high=delta_width + ...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `pad_right`

Occurrences: 2

Context: ...      pad_bottom = delta_height - pad_top         pad_right = delta_width - pad_left          padding = (pad_...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `pad_top`

Occurrences: 4

Context: ...ut_height          if random_padding:             pad_top = torch.random.randint(low=0, high=delta_height +...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...cessed_images          return BatchFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors) ...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `preprocess`

Occurrences: 2

Context: ...).__init__(**kwargs)      @auto_docstring     def preprocess(self, images: ImageInput, **kwargs: Unpack[DonutI...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `processed_images`

Occurrences: 5

Context: ...d_images_grouped[shape] = stacked_images          processed_images = reorder_images(processed_images_grouped, groupe...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         processed_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ImageInput, PILImageResampling, SizeDict from ...processing_utils import Unpack from ...utils import (     TensorTy...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `random_padding`

Occurrences: 4

Context: ...: "torch.Tensor",         size: SizeDict,         random_padding: bool = False,     ) -> "torch.Tensor":         "...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `reorder_images`

Occurrences: 3

Context: ......image_transforms import group_images_by_shape, reorder_images from ...image_utils import IMAGENET_STANDARD_MEAN...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...e and normalize             stacked_images = self.rescale_and_normalize(                 stacked_images, do_rescale, resc...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...size: SizeDict,         do_rescale: bool,         rescale_factor: float,         do_normalize: bool,         image...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `resized_images`

Occurrences: 2

Context: ...ed_images_grouped[shape] = stacked_images         resized_images = reorder_images(resized_images_grouped, grouped_...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `resized_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         resized_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...        disable_grouping: Optional[bool],         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `shortest_edge`

Occurrences: 3

Context: ...e=size)             if do_resize:                 shortest_edge = min(size.height, size.width)                 st...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `stacked_images`

Occurrences: 16

Context: ...   resized_images_grouped = {}         for shape, stacked_images in grouped_images.items():             if do_alig...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...hFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors)   __all__ = ["DonutImageProcessor...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `thumbnail`

Occurrences: 3

Context: ...  return self.pad_image(*args, **kwargs)      def thumbnail(         self,         image: "torch.Tensor",    ...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `torch`

Occurrences: 16

Context: ...t."""  from typing import Optional, Union  import torch from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ... typing import Optional, Union  import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ..."""Fast Image processor class for Donut."""  from typing import Optional, Union  import torch from torchvi...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ... do_align_long_axis = False     do_pad = True     valid_kwargs = DonutImageProcessorKwargs      def __init__(sel...

[View in documentation](image_processing_donut_fast.py_docs.md)

### `width_dim`

Occurrences: 2

Context: ...< input_height         ):             height_dim, width_dim = image.dim() - 2, image.dim() - 1             im...

[View in documentation](image_processing_donut_fast.py_docs.md)

