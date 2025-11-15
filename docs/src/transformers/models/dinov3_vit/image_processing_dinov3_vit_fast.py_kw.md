# Keywords: image_processing_dinov3_vit_fast.py

**File**: `src/transformers/models/dinov3_vit/image_processing_dinov3_vit_fast.py`
**Keywords extracted**: 48

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ...m transformers.image_processing_utils_fast import BaseImageProcessorFast, group_images_by_shape, reorder_images from trans...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...F  from transformers.image_processing_base import BatchFeature from transformers.image_processing_utils_fast imp...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `DINOv3ViTImageProcessorFast`

Occurrences: 2

Context: ...requires(backends=("torchvision", "torch")) class DINOv3ViTImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `IMAGENET_DEFAULT_MEAN`

Occurrences: 2

Context: ...order_images from transformers.image_utils import IMAGENET_DEFAULT_MEAN, IMAGENET_DEFAULT_STD, PILImageResampling, SizeDi...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 1

Context: ...ize: SizeDict,         interpolation: Optional["F.InterpolationMode"],         do_center_crop: bool,         crop_siz...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...rocessor class for DINOv3."""  from typing import Optional, Union  import torch from torchvision.transforms....

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `SizeDict`

Occurrences: 3

Context: ...T_MEAN, IMAGENET_DEFAULT_STD, PILImageResampling, SizeDict from transformers.utils import (     TensorType, ...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...ng, SizeDict from transformers.utils import (     TensorType,     auto_docstring,     logging, ) from transfor...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...orms     # rescale -> resize -> normalize     def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...m transformers.utils import (     TensorType,     auto_docstring,     logging, ) from transformers.utils.import_ut...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...enter_crop:                 stacked_images = self.center_crop(stacked_images, crop_size)             if do_norm...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `crop_size`

Occurrences: 2

Context: ...tionMode"],         do_center_crop: bool,         crop_size: SizeDict,         do_rescale: bool,         resc...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `disable_grouping`

Occurrences: 5

Context: ...std: Optional[Union[float, list[float]]],         disable_grouping: Optional[bool],         return_tensors: Optional...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `do_center_crop`

Occurrences: 2

Context: ...olation: Optional["F.InterpolationMode"],         do_center_crop: bool,         crop_size: SizeDict,         do_re...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...4}     do_resize = True     do_rescale = True     do_normalize = True      # Overridden for DINOv3 to preserve o...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...ght": 224, "width": 224}     do_resize = True     do_rescale = True     do_normalize = True      # Overridden ...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `do_resize`

Occurrences: 4

Context: ..._STD     size = {"height": 224, "width": 224}     do_resize = True     do_rescale = True     do_normalize = T...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `functional`

Occurrences: 1

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from transformers.image_processing_base imp...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s.import_utils import requires   logger = logging.get_logger(__name__)   @auto_docstring @requires(backends=("...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 3

Context: ...cessing_utils_fast import BaseImageProcessorFast, group_images_by_shape, reorder_images from transformers.image_utils imp...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `grouped_images`

Occurrences: 4

Context: ...Group images by size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 4

Context: ...size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...):     resample = PILImageResampling.BILINEAR     image_mean = IMAGENET_DEFAULT_MEAN     image_std = IMAGENET_...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `image_processing_base`

Occurrences: 1

Context: ...orms.v2 import functional as F  from transformers.image_processing_base import BatchFeature from transformers.image_proce...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...essing_base import BatchFeature from transformers.image_processing_utils_fast import BaseImageProcessorFast, group_images_by_sh...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...LINEAR     image_mean = IMAGENET_DEFAULT_MEAN     image_std = IMAGENET_DEFAULT_STD     size = {"height": 224,...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...images_by_shape, reorder_images from transformers.image_utils import IMAGENET_DEFAULT_MEAN, IMAGENET_DEFAULT_ST...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...docstring,     logging, ) from transformers.utils.import_utils import requires   logger = logging.get_logger(__n...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...cessed_images          return BatchFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors) ...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `processed_images`

Occurrences: 5

Context: ...d_images_grouped[shape] = stacked_images          processed_images = reorder_images(processed_images_grouped, groupe...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         processed_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `reorder_images`

Occurrences: 3

Context: ...rt BaseImageProcessorFast, group_images_by_shape, reorder_images from transformers.image_utils import IMAGENET_DEF...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `requires`

Occurrences: 2

Context: ...ng, ) from transformers.utils.import_utils import requires   logger = logging.get_logger(__name__)   @auto_d...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...size: SizeDict,         do_rescale: bool,         rescale_factor: float,         do_normalize: bool,         image...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `resized_images`

Occurrences: 2

Context: ...ed_images_grouped[shape] = stacked_images         resized_images = reorder_images(resized_images_grouped, grouped_...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `resized_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         resized_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...        disable_grouping: Optional[bool],         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `stacked_images`

Occurrences: 12

Context: ...   resized_images_grouped = {}         for shape, stacked_images in grouped_images.items():             if do_resc...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...hFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors)   __all__ = ["DINOv3ViTImageProce...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `torch`

Occurrences: 4

Context: ...3."""  from typing import Optional, Union  import torch from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ... typing import Optional, Union  import torch from torchvision.transforms.v2 import functional as F  from transformers.image_p...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `transformers.image_processing_base`

Occurrences: 1

Context: ...vision.transforms.v2 import functional as F  from transformers.image_processing_base import BatchFeature from transformers.image_proce...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `transformers.image_processing_utils_fast`

Occurrences: 1

Context: ...rs.image_processing_base import BatchFeature from transformers.image_processing_utils_fast import BaseImageProcessorFast, group_images_by_sh...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...rFast, group_images_by_shape, reorder_images from transformers.image_utils import IMAGENET_DEFAULT_MEAN, IMAGENET_DEFAULT_ST...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `transformers.utils`

Occurrences: 2

Context: ...ET_DEFAULT_STD, PILImageResampling, SizeDict from transformers.utils import (     TensorType,     auto_docstring,     ...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...nsorType,     auto_docstring,     logging, ) from transformers.utils.import_utils import requires   logger = logging.get_logger(__n...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...""Fast Image processor class for DINOv3."""  from typing import Optional, Union  import torch from torchvi...

[View in documentation](image_processing_dinov3_vit_fast.py_docs.md)

