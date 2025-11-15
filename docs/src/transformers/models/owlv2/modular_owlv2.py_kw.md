# Keywords: modular_owlv2.py

**File**: `src/transformers/models/owlv2/modular_owlv2.py`
**Keywords extracted**: 65

---

## Keyword Index

### `BatchFeature`

Occurrences: 3

Context: ... from ...image_processing_utils_fast import (     BatchFeature, ) from ...image_transforms import group_images_b...

[View in documentation](modular_owlv2.py_docs.md)

### `ChannelDimension`

Occurrences: 2

Context: ... (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_STD,     ChannelDimension,     PILImageResampling,     SizeDict, ) from ......

[View in documentation](modular_owlv2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_owlv2.py_docs.md)

### `InterpolationMode`

Occurrences: 1

Context: ...ize: SizeDict,         interpolation: Optional["F.InterpolationMode"],         do_pad: bool,         do_rescale: bool...

[View in documentation](modular_owlv2.py_docs.md)

### `Optional`

Occurrences: 7

Context: ...for OWLv2."""  import warnings from typing import Optional, Union  import torch from torchvision.transforms....

[View in documentation](modular_owlv2.py_docs.md)

### `OwlViTImageProcessorFast`

Occurrences: 2

Context: ...from ..owlvit.image_processing_owlvit_fast import OwlViTImageProcessorFast   @auto_docstring class Owlv2ImageProcessorFast(O...

[View in documentation](modular_owlv2.py_docs.md)

### `Owlv2ImageProcessorFast`

Occurrences: 2

Context: ... OwlViTImageProcessorFast   @auto_docstring class Owlv2ImageProcessorFast(OwlViTImageProcessorFast):     resample = PILImag...

[View in documentation](modular_owlv2.py_docs.md)

### `SizeDict`

Occurrences: 3

Context: ...    ChannelDimension,     PILImageResampling,     SizeDict, ) from ...utils import (     TensorType,     aut...

[View in documentation](modular_owlv2.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...pling,     SizeDict, ) from ...utils import (     TensorType,     auto_docstring, ) from ..owlvit.image_proces...

[View in documentation](modular_owlv2.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ti_aliasing_sigma < 0):                     raise ValueError("Anti-aliasing standard deviation must be greater...

[View in documentation](modular_owlv2.py_docs.md)

### `_pad_images`

Occurrences: 2

Context: ...op_size = None     do_center_crop = None      def _pad_images(self, images: "torch.Tensor", constant_value: flo...

[View in documentation](modular_owlv2.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...h), antialias=False)          return out      def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](modular_owlv2.py_docs.md)

### `anti_aliasing`

Occurrences: 3

Context: ...: "torch.Tensor",         size: SizeDict,         anti_aliasing: bool = True,         anti_aliasing_sigma=None,  ...

[View in documentation](modular_owlv2.py_docs.md)

### `anti_aliasing_sigma`

Occurrences: 11

Context: ...Dict,         anti_aliasing: bool = True,         anti_aliasing_sigma=None,         **kwargs,     ) -> "torch.Tensor": ...

[View in documentation](modular_owlv2.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...ict, ) from ...utils import (     TensorType,     auto_docstring, ) from ..owlvit.image_processing_owlvit_fast imp...

[View in documentation](modular_owlv2.py_docs.md)

### `constant_value`

Occurrences: 6

Context: ...    def _pad_images(self, images: "torch.Tensor", constant_value: float = 0.0) -> "torch.Tensor":         """     ...

[View in documentation](modular_owlv2.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...rue     do_normalize = True     do_pad = True     crop_size = None     do_center_crop = None      def _pad_im...

[View in documentation](modular_owlv2.py_docs.md)

### `disable_grouping`

Occurrences: 12

Context: ...lf,         images: list["torch.Tensor"],         disable_grouping: Optional[bool],         constant_value: float = ...

[View in documentation](modular_owlv2.py_docs.md)

### `do_center_crop`

Occurrences: 1

Context: ...= True     do_pad = True     crop_size = None     do_center_crop = None      def _pad_images(self, images: "torch....

[View in documentation](modular_owlv2.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...55     do_resize = True     do_rescale = True     do_normalize = True     do_pad = True     crop_size = None    ...

[View in documentation](modular_owlv2.py_docs.md)

### `do_pad`

Occurrences: 3

Context: ...    do_rescale = True     do_normalize = True     do_pad = True     crop_size = None     do_center_crop = ...

[View in documentation](modular_owlv2.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...rescale_factor = 1 / 255     do_resize = True     do_rescale = True     do_normalize = True     do_pad = True ...

[View in documentation](modular_owlv2.py_docs.md)

### `do_resize`

Occurrences: 4

Context: ...0, "width": 960}     rescale_factor = 1 / 255     do_resize = True     do_rescale = True     do_normalize = T...

[View in documentation](modular_owlv2.py_docs.md)

### `functional`

Occurrences: 1

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils_fast import ...

[View in documentation](modular_owlv2.py_docs.md)

### `gaussian_blur`

Occurrences: 1

Context: ...ng_sigma).int() + 1                  filtered = F.gaussian_blur(                     image, (kernel_sizes[0], ker...

[View in documentation](modular_owlv2.py_docs.md)

### `group_images_by_shape`

Occurrences: 5

Context: ...  BatchFeature, ) from ...image_transforms import group_images_by_shape, reorder_images from ...image_utils import (     ...

[View in documentation](modular_owlv2.py_docs.md)

### `grouped_images`

Occurrences: 8

Context: ...wlv2 pads an image to square.         """         grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](modular_owlv2.py_docs.md)

### `grouped_images_index`

Occurrences: 8

Context: ...ge to square.         """         grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](modular_owlv2.py_docs.md)

### `image_mean`

Occurrences: 4

Context: ...):     resample = PILImageResampling.BILINEAR     image_mean = OPENAI_CLIP_MEAN     image_std = OPENAI_CLIP_ST...

[View in documentation](modular_owlv2.py_docs.md)

### `image_processing_owlvit_fast`

Occurrences: 1

Context: ...  TensorType,     auto_docstring, ) from ..owlvit.image_processing_owlvit_fast import OwlViTImageProcessorFast   @auto_docstring...

[View in documentation](modular_owlv2.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils_fast import (     BatchFeature, ) from ...image_transf...

[View in documentation](modular_owlv2.py_docs.md)

### `image_std`

Occurrences: 4

Context: ...ng.BILINEAR     image_mean = OPENAI_CLIP_MEAN     image_std = OPENAI_CLIP_STD     size = {"height": 960, "wid...

[View in documentation](modular_owlv2.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...g_utils_fast import (     BatchFeature, ) from ...image_transforms import group_images_by_shape, reorder_images from...

[View in documentation](modular_owlv2.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ort group_images_by_shape, reorder_images from ...image_utils import (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_ST...

[View in documentation](modular_owlv2.py_docs.md)

### `input`

Occurrences: 1

Context: ...age.shape          # select height and width from input tensor         factors = torch.tensor(input_shape...

[View in documentation](modular_owlv2.py_docs.md)

### `input_data_format`

Occurrences: 1

Context: ... interpolation=interpolation,                     input_data_format=ChannelDimension.FIRST,                 )        ...

[View in documentation](modular_owlv2.py_docs.md)

### `input_shape`

Occurrences: 2

Context: ...output_shape = (size.height, size.width)          input_shape = image.shape          # select height and width ...

[View in documentation](modular_owlv2.py_docs.md)

### `kernel_sizes`

Occurrences: 3

Context: ...iltered = image             else:                 kernel_sizes = 2 * torch.ceil(3 * anti_aliasing_sigma).int() +...

[View in documentation](modular_owlv2.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...a = torch.atleast_1d(anti_aliasing_sigma) * torch.ones_like(factors)                 if torch.any(anti_aliasi...

[View in documentation](modular_owlv2.py_docs.md)

### `output_shape`

Occurrences: 2

Context: ...               automatically.         """         output_shape = (size.height, size.width)          input_shape ...

[View in documentation](modular_owlv2.py_docs.md)

### `pad_bottom`

Occurrences: 2

Context: ...pe[-2:]         size = max(height, width)         pad_bottom = size - height         pad_right = size - width ...

[View in documentation](modular_owlv2.py_docs.md)

### `pad_right`

Occurrences: 2

Context: ...width)         pad_bottom = size - height         pad_right = size - width          padding = (0, 0, pad_righ...

[View in documentation](modular_owlv2.py_docs.md)

### `padded_image`

Occurrences: 2

Context: ...  padding = (0, 0, pad_right, pad_bottom)         padded_image = F.pad(images, padding, fill=constant_value)    ...

[View in documentation](modular_owlv2.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...cessed_images          return BatchFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors) ...

[View in documentation](modular_owlv2.py_docs.md)

### `processed_images`

Occurrences: 11

Context: ...d_images_grouped[shape] = stacked_images          processed_images = reorder_images(processed_images_grouped, groupe...

[View in documentation](modular_owlv2.py_docs.md)

### `processed_images_grouped`

Occurrences: 9

Context: ...mages, disable_grouping=disable_grouping)         processed_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](modular_owlv2.py_docs.md)

### `reorder_images`

Occurrences: 5

Context: ......image_transforms import group_images_by_shape, reorder_images from ...image_utils import (     OPENAI_CLIP_MEAN...

[View in documentation](modular_owlv2.py_docs.md)

### `rescale_and_normalize`

Occurrences: 2

Context: ... implementation             stacked_images = self.rescale_and_normalize(                 stacked_images, do_rescale, resc...

[View in documentation](modular_owlv2.py_docs.md)

### `rescale_factor`

Occurrences: 4

Context: ..._STD     size = {"height": 960, "width": 960}     rescale_factor = 1 / 255     do_resize = True     do_rescale = T...

[View in documentation](modular_owlv2.py_docs.md)

### `resize`

Occurrences: 6

Context: ..._index)          return processed_images      def resize(         self,         image: "torch.Tensor",    ...

[View in documentation](modular_owlv2.py_docs.md)

### `resized_images`

Occurrences: 2

Context: ...zed_images_grouped[shape] = resized_stack         resized_images = reorder_images(resized_images_grouped, grouped_...

[View in documentation](modular_owlv2.py_docs.md)

### `resized_images_grouped`

Occurrences: 3

Context: ...sable_grouping=disable_grouping         )         resized_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](modular_owlv2.py_docs.md)

### `resized_stack`

Occurrences: 2

Context: ...tems():             if do_resize:                 resized_stack = self.resize(                     image=stacked_...

[View in documentation](modular_owlv2.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...        disable_grouping: Optional[bool],         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](modular_owlv2.py_docs.md)

### `stacked_images`

Occurrences: 14

Context: ... processed_images_grouped = {}         for shape, stacked_images in grouped_images.items():             stacked_im...

[View in documentation](modular_owlv2.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...hFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors)   __all__ = ["Owlv2ImageProcessor...

[View in documentation](modular_owlv2.py_docs.md)

### `torch`

Occurrences: 17

Context: ...rnings from typing import Optional, Union  import torch from torchvision.transforms.v2 import functional ...

[View in documentation](modular_owlv2.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ... typing import Optional, Union  import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](modular_owlv2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ocessor class for OWLv2."""  import warnings from typing import Optional, Union  import torch from torchvi...

[View in documentation](modular_owlv2.py_docs.md)

### `warnings`

Occurrences: 2

Context: ..."Fast Image processor class for OWLv2."""  import warnings from typing import Optional, Union  import torch ...

[View in documentation](modular_owlv2.py_docs.md)

