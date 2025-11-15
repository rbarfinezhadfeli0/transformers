# Keywords: image_processing_efficientnet_fast.py

**File**: `src/transformers/models/efficientnet/image_processing_efficientnet_fast.py`
**Keywords extracted**: 63

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... as F  from ...image_processing_utils_fast import BaseImageProcessorFast, BatchFeature from ...image_transforms import gro...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `BatchFeature`

Occurrences: 4

Context: ...cessing_utils_fast import BaseImageProcessorFast, BatchFeature from ...image_transforms import group_images_by_s...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `EfficientNet`

Occurrences: 1

Context: ...er the License. """Fast Image processor class for EfficientNet."""  from functools import lru_cache from typing ...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `EfficientNetImageProcessorFast`

Occurrences: 2

Context: ...ntNetImageProcessorKwargs   @auto_docstring class EfficientNetImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `EfficientNetImageProcessorKwargs`

Occurrences: 4

Context: ...ing, ) from .image_processing_efficientnet import EfficientNetImageProcessorKwargs   @auto_docstring class EfficientNetImageProcesso...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `IMAGENET_STANDARD_MEAN`

Occurrences: 2

Context: ..._shape, reorder_images from ...image_utils import IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_STD, ImageInput, PILImageResam...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...rt IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_STD, ImageInput, PILImageResampling, SizeDict from ...processing_...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 1

Context: ...ize: SizeDict,         interpolation: Optional["F.InterpolationMode"],         do_center_crop: bool,         crop_siz...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `Optional`

Occurrences: 14

Context: ...rom functools import lru_cache from typing import Optional, Union  import torch from torchvision.transforms....

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `SizeDict`

Occurrences: 3

Context: ...NET_STANDARD_STD, ImageInput, PILImageResampling, SizeDict from ...processing_utils import Unpack from ...ut...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...ng_utils import Unpack from ...utils import (     TensorType,     auto_docstring, ) from .image_processing_eff...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...ampling, SizeDict from ...processing_utils import Unpack from ...utils import (     TensorType,     auto_d...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...wargs = EfficientNetImageProcessorKwargs      def __init__(self, **kwargs: Unpack[EfficientNetImageProcessor...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `_fuse_mean_std_and_rescale_factor`

Occurrences: 2

Context: ...escaled_image      @lru_cache(maxsize=10)     def _fuse_mean_std_and_rescale_factor(         self,         do_normalize: Optional[boo...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ..._mean, image_std)          return images      def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...Unpack from ...utils import (     TensorType,     auto_docstring, ) from .image_processing_efficientnet import Eff...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...enter_crop:                 stacked_images = self.center_crop(stacked_images, crop_size)             # Fused re...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `crop_size`

Occurrences: 3

Context: ..._STD     size = {"height": 346, "width": 346}     crop_size = {"height": 289, "width": 289}     do_resize = T...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `disable_grouping`

Occurrences: 5

Context: ...std: Optional[Union[float, list[float]]],         disable_grouping: Optional[bool],         return_tensors: Optional...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `do_center_crop`

Occurrences: 3

Context: ...ght": 289, "width": 289}     do_resize = True     do_center_crop = False     do_rescale = True     rescale_factor ...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `do_normalize`

Occurrences: 9

Context: ...e_factor = 1 / 255     rescale_offset = False     do_normalize = True     include_top = True     valid_kwargs = ...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `do_rescale`

Occurrences: 12

Context: ...  do_resize = True     do_center_crop = False     do_rescale = True     rescale_factor = 1 / 255     rescale_o...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `do_resize`

Occurrences: 4

Context: ...    crop_size = {"height": 289, "width": 289}     do_resize = True     do_center_crop = False     do_rescale ...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `functional`

Occurrences: 1

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils_fast import ...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `functools`

Occurrences: 1

Context: ... Image processor class for EfficientNet."""  from functools import lru_cache from typing import Optional, Uni...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 3

Context: ...ast, BatchFeature from ...image_transforms import group_images_by_shape, reorder_images from ...image_utils import IMAGEN...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `grouped_images`

Occurrences: 4

Context: ...Group images by size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 4

Context: ...size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `image_mean`

Occurrences: 12

Context: ...t):     resample = PILImageResampling.NEAREST     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `image_processing_efficientnet`

Occurrences: 1

Context: ...ort (     TensorType,     auto_docstring, ) from .image_processing_efficientnet import EfficientNetImageProcessorKwargs   @auto_d...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils_fast import BaseImageProcessorFast, BatchFeature from ...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `image_std`

Occurrences: 13

Context: ...AREST     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET_STANDARD_STD     size = {"height": 346...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...port BaseImageProcessorFast, BatchFeature from ...image_transforms import group_images_by_shape, reorder_images from...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ort group_images_by_shape, reorder_images from ...image_utils import IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `include_top`

Occurrences: 3

Context: ...escale_offset = False     do_normalize = True     include_top = True     valid_kwargs = EfficientNetImageProces...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `lru_cache`

Occurrences: 2

Context: ...class for EfficientNet."""  from functools import lru_cache from typing import Optional, Union  import torch ...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...cessed_images          return BatchFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors) ...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `preprocess`

Occurrences: 2

Context: ...type=return_tensors)      @auto_docstring     def preprocess(self, images: ImageInput, **kwargs: Unpack[Effici...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `processed_images`

Occurrences: 5

Context: ...d_images_grouped[shape] = stacked_images          processed_images = reorder_images(processed_images_grouped, groupe...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         processed_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ImageInput, PILImageResampling, SizeDict from ...processing_utils import Unpack from ...utils import (     TensorTy...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `reorder_images`

Occurrences: 3

Context: ......image_transforms import group_images_by_shape, reorder_images from ...image_utils import IMAGENET_STANDARD_MEAN...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `rescale`

Occurrences: 7

Context: ...gs]):         super().__init__(**kwargs)      def rescale(         self,         image: "torch.Tensor",    ...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 2

Context: ...return image_mean, image_std, do_rescale      def rescale_and_normalize(         self,         images: "torch.Tensor",   ...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `rescale_factor`

Occurrences: 10

Context: ... do_center_crop = False     do_rescale = True     rescale_factor = 1 / 255     rescale_offset = False     do_norma...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `rescale_offset`

Occurrences: 9

Context: ...o_rescale = True     rescale_factor = 1 / 255     rescale_offset = False     do_normalize = True     include_top =...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `rescaled_image`

Occurrences: 3

Context: ...Tensor`: The rescaled image.         """          rescaled_image = image * scale          if offset:             r...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `resized_images`

Occurrences: 2

Context: ...ed_images_grouped[shape] = stacked_images         resized_images = reorder_images(resized_images_grouped, grouped_...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `resized_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         resized_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...        disable_grouping: Optional[bool],         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `stacked_images`

Occurrences: 12

Context: ...   resized_images_grouped = {}         for shape, stacked_images in grouped_images.items():             if do_resi...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...hFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors)      @auto_docstring     def prep...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `torch`

Occurrences: 13

Context: ..._cache from typing import Optional, Union  import torch from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ... typing import Optional, Union  import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ientNet."""  from functools import lru_cache from typing import Optional, Union  import torch from torchvi...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...   do_normalize = True     include_top = True     valid_kwargs = EfficientNetImageProcessorKwargs      def __ini...

[View in documentation](image_processing_efficientnet_fast.py_docs.md)

