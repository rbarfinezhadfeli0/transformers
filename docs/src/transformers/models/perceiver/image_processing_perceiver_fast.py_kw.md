# Keywords: image_processing_perceiver_fast.py

**File**: `src/transformers/models/perceiver/image_processing_perceiver_fast.py`
**Keywords extracted**: 49

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... as F  from ...image_processing_utils_fast import BaseImageProcessorFast, BatchFeature from ...image_transforms import gro...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...cessing_utils_fast import BaseImageProcessorFast, BatchFeature from ...image_transforms import group_images_by_s...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `IMAGENET_DEFAULT_MEAN`

Occurrences: 2

Context: ..._shape, reorder_images from ...image_utils import IMAGENET_DEFAULT_MEAN, IMAGENET_DEFAULT_STD, PILImageResampling, SizeDi...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 1

Context: ...ize: SizeDict,         interpolation: Optional["F.InterpolationMode"],         do_center_crop: bool,         crop_siz...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...essor class for Perceiver."""  from typing import Optional, Union  import torch from torchvision.transforms....

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `PerceiverImageProcessorFast`

Occurrences: 2

Context: ...pe,     auto_docstring, )   @auto_docstring class PerceiverImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `SizeDict`

Occurrences: 4

Context: ...T_MEAN, IMAGENET_DEFAULT_STD, PILImageResampling, SizeDict from ...utils import (     TensorType,     auto_d...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...geResampling, SizeDict from ...utils import (     TensorType,     auto_docstring, )   @auto_docstring class Pe...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... is None or size.width is None:             raise ValueError(f"The size dictionary must have keys 'height' and...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...ht=cropped_height, width=cropped_width))      def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...zeDict from ...utils import (     TensorType,     auto_docstring, )   @auto_docstring class PerceiverImageProcesso...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `center_crop`

Occurrences: 3

Context: ...o_rescale = True     do_normalize = True      def center_crop(         self,         image: "torch.Tensor",    ...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `crop_size`

Occurrences: 11

Context: ..._STD     size = {"height": 224, "width": 224}     crop_size = {"height": 256, "width": 256}     do_resize = T...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `cropped_height`

Occurrences: 2

Context: ...-2:]         min_dim = min(height, width)         cropped_height = int((size.height / crop_size.height) * min_dim)...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `cropped_width`

Occurrences: 2

Context: ...ize.height / crop_size.height) * min_dim)         cropped_width = int((size.width / crop_size.width) * min_dim)  ...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `disable_grouping`

Occurrences: 5

Context: ...std: Optional[Union[float, list[float]]],         disable_grouping: Optional[bool],         return_tensors: Optional...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `do_center_crop`

Occurrences: 3

Context: ...ght": 256, "width": 256}     do_resize = True     do_center_crop = True     do_rescale = True     do_normalize = T...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...  do_center_crop = True     do_rescale = True     do_normalize = True      def center_crop(         self,       ...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...   do_resize = True     do_center_crop = True     do_rescale = True     do_normalize = True      def center_cr...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `do_resize`

Occurrences: 4

Context: ...    crop_size = {"height": 256, "width": 256}     do_resize = True     do_center_crop = True     do_rescale =...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `functional`

Occurrences: 1

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils_fast import ...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 3

Context: ...ast, BatchFeature from ...image_transforms import group_images_by_shape, reorder_images from ...image_utils import IMAGEN...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `grouped_images`

Occurrences: 4

Context: ...Group images by size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 4

Context: ...size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...t):     resample = PILImageResampling.BICUBIC     image_mean = IMAGENET_DEFAULT_MEAN     image_std = IMAGENET_...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils_fast import BaseImageProcessorFast, BatchFeature from ...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...ICUBIC     image_mean = IMAGENET_DEFAULT_MEAN     image_std = IMAGENET_DEFAULT_STD     size = {"height": 224,...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...port BaseImageProcessorFast, BatchFeature from ...image_transforms import group_images_by_shape, reorder_images from...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ort group_images_by_shape, reorder_images from ...image_utils import IMAGENET_DEFAULT_MEAN, IMAGENET_DEFAULT_ST...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `min_dim`

Occurrences: 6

Context: ...image to `(size["height"] / crop_size["height"] * min_dim, size["width"] / crop_size["width"] *         min...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...cessed_images          return BatchFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors) ...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `processed_images`

Occurrences: 5

Context: ...d_images_grouped[shape] = stacked_images          processed_images = reorder_images(processed_images_grouped, groupe...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         processed_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `reorder_images`

Occurrences: 3

Context: ......image_transforms import group_images_by_shape, reorder_images from ...image_utils import IMAGENET_DEFAULT_MEAN,...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...e and normalize             stacked_images = self.rescale_and_normalize(                 stacked_images, do_rescale, resc...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...size: SizeDict,         do_rescale: bool,         rescale_factor: float,         do_normalize: bool,         image...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `resized_images`

Occurrences: 2

Context: ...ed_images_grouped[shape] = stacked_images         resized_images = reorder_images(resized_images_grouped, grouped_...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `resized_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         resized_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...        disable_grouping: Optional[bool],         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `stacked_images`

Occurrences: 10

Context: ...   resized_images_grouped = {}         for shape, stacked_images in grouped_images.items():             if do_cent...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...hFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors)   __all__ = ["PerceiverImageProce...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `torch`

Occurrences: 7

Context: ...r."""  from typing import Optional, Union  import torch from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ... typing import Optional, Union  import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ast Image processor class for Perceiver."""  from typing import Optional, Union  import torch from torchvi...

[View in documentation](image_processing_perceiver_fast.py_docs.md)

