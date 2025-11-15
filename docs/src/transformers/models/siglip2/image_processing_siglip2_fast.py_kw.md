# Keywords: image_processing_siglip2_fast.py

**File**: `src/transformers/models/siglip2/image_processing_siglip2_fast.py`
**Keywords extracted**: 67

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ...eature from ...image_processing_utils_fast import BaseImageProcessorFast, SizeDict from ...image_utils import ImageInput, ...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `BatchFeature`

Occurrences: 4

Context: ...ional as F  from ...image_processing_utils import BatchFeature from ...image_processing_utils_fast import BaseIm...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...rocessorFast, SizeDict from ...image_utils import ImageInput, PILImageResampling from ...processing_utils impo...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 1

Context: ..._patches: int,         interpolation: Optional["F.InterpolationMode"],         do_rescale: bool,         rescale_fact...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `Optional`

Occurrences: 5

Context: ...ocessor class for SigLIP2."""  from typing import Optional, Union  import torch from torchvision.transforms....

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `Siglip2ImageProcessorFast`

Occurrences: 2

Context: ...0     return tensor, mask   @auto_docstring class Siglip2ImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `Siglip2ImageProcessorKwargs`

Occurrences: 4

Context: ... logging, ) from .image_processing_siglip2 import Siglip2ImageProcessorKwargs, get_image_size_for_max_num_patches   logger = lo...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `SizeDict`

Occurrences: 2

Context: ...cessing_utils_fast import BaseImageProcessorFast, SizeDict from ...image_utils import ImageInput, PILImageRe...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...ng_utils import Unpack from ...utils import (     TensorType,     auto_docstring,     logging, ) from .image_p...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...ILImageResampling from ...processing_utils import Unpack from ...utils import (     TensorType,     auto_d...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... ["size", "do_center_crop", "crop_size"]      def __init__(self, **kwargs: Unpack[Siglip2ImageProcessorKwarg...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...urn super().preprocess(images, **kwargs)      def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `_validate_preprocess_kwargs`

Occurrences: 2

Context: ...gs]):         super().__init__(**kwargs)      def _validate_preprocess_kwargs(self, **kwargs) -> tuple:         # Remove do_res...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...Unpack from ...utils import (     TensorType,     auto_docstring,     logging, ) from .image_processing_siglip2 im...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `batch_feature`

Occurrences: 2

Context: ...al_shapes = torch.tensor(spatial_shapes)          batch_feature = BatchFeature(             data={               ...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `convert_image_to_patches`

Occurrences: 2

Context: ...hes   logger = logging.get_logger(__name__)   def convert_image_to_patches(image: "torch.Tensor", patch_size: int) -> "torch...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...s     unused_kwargs = ["size", "do_center_crop", "crop_size"]      def __init__(self, **kwargs: Unpack[Siglip...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `current_length`

Occurrences: 2

Context: ...the tensor along the first dimension.     """     current_length = tensor.shape[0]     padding_length = target_len...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `do_center_crop`

Occurrences: 1

Context: ...mageProcessorKwargs     unused_kwargs = ["size", "do_center_crop", "crop_size"]      def __init__(self, **kwargs: ...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...5]     do_resize = True     do_rescale = True     do_normalize = True     patch_size = 16     max_num_patches = ...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...ge_std = [0.5, 0.5, 0.5]     do_resize = True     do_rescale = True     do_normalize = True     patch_size = 1...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `do_resize`

Occurrences: 5

Context: ....5, 0.5, 0.5]     image_std = [0.5, 0.5, 0.5]     do_resize = True     do_rescale = True     do_normalize = T...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `functional`

Occurrences: 2

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils import Batch...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `get_image_size_for_max_num_patches`

Occurrences: 2

Context: ...ssing_siglip2 import Siglip2ImageProcessorKwargs, get_image_size_for_max_num_patches   logger = logging.get_logger(__name__)   def con...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...image_size_for_max_num_patches   logger = logging.get_logger(__name__)   def convert_image_to_patches(image: "...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `image_height`

Occurrences: 4

Context: ...  Convert 3D tensor image of shape (num_channels, image_height, image_width) into 2D tensor of patches of shape ...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...):     resample = PILImageResampling.BILINEAR     image_mean = [0.5, 0.5, 0.5]     image_std = [0.5, 0.5, 0.5]...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils import BatchFeature from ...image_processing_util...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_processing_utils_fast import BaseImageProcessorFast, SizeDict from ...i...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...ing.BILINEAR     image_mean = [0.5, 0.5, 0.5]     image_std = [0.5, 0.5, 0.5]     do_resize = True     do_res...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...t import BaseImageProcessorFast, SizeDict from ...image_utils import ImageInput, PILImageResampling from ...pro...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `image_width`

Occurrences: 4

Context: ...ensor image of shape (num_channels, image_height, image_width) into 2D tensor of patches of shape     (num_patc...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `kwargs`

Occurrences: 9

Context: ...ter_crop", "crop_size"]      def __init__(self, **kwargs: Unpack[Siglip2ImageProcessorKwargs]):         su...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `max_num_patches`

Occurrences: 5

Context: ...e     do_normalize = True     patch_size = 16     max_num_patches = 256     valid_kwargs = Siglip2ImageProcessorKwa...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...r":     """     Convert 3D tensor image of shape (num_channels, image_height, image_width) into 2D tensor of pat...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `num_patches`

Occurrences: 1

Context: ...              # (num_channels, height, width) -> (num_patches, patch_size * patch_size * num_channels)         ...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `num_patches_height`

Occurrences: 6

Context: ...ge_width) into 2D tensor of patches of shape     (num_patches_height * num_patches_width, patch_size * patch_size * nu...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `num_patches_width`

Occurrences: 6

Context: ...sor of patches of shape     (num_patches_height * num_patches_width, patch_size * patch_size * num_channels).     """...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `pad_along_first_dim`

Occurrences: 2

Context: ...patches_width, -1)     return patched_image   def pad_along_first_dim(     tensor: "torch.Tensor", target_length: int, ...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `pad_value`

Occurrences: 2

Context: ...(     tensor: "torch.Tensor", target_length: int, pad_value: int = 0 ) -> tuple["torch.Tensor", "torch.Tensor...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `padding_length`

Occurrences: 4

Context: ...     """     current_length = tensor.shape[0]     padding_length = target_length - current_length     mask = torch...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `patch_size`

Occurrences: 16

Context: ...f convert_image_to_patches(image: "torch.Tensor", patch_size: int) -> "torch.Tensor":     """     Convert 3D t...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `patched_image`

Occurrences: 6

Context: ...num_patches_width = image_width // patch_size     patched_image = image.reshape(num_channels, num_patches_height,...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `pixel_attention_mask`

Occurrences: 1

Context: ...   "pixel_values": pixel_values,                 "pixel_attention_mask": pixel_masks,                 "spatial_shapes": ...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `pixel_masks`

Occurrences: 5

Context: ...         **kwargs,     ) -> BatchFeature:         pixel_masks = []         pixel_values = []         spatial_sh...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `pixel_values`

Occurrences: 6

Context: ...-> BatchFeature:         pixel_masks = []         pixel_values = []         spatial_shapes = []          for ima...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `preprocess`

Occurrences: 2

Context: ...ess_kwargs(**kwargs)      @auto_docstring     def preprocess(self, images: ImageInput, **kwargs: Unpack[Siglip...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ils import ImageInput, PILImageResampling from ...processing_utils import Unpack from ...utils import (     TensorTy...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...polation=interpolation)              image = self.rescale_and_normalize(image, do_rescale, rescale_factor, do_normalize, ...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...polationMode"],         do_rescale: bool,         rescale_factor: float,         do_normalize: bool,         image...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...std: Optional[Union[float, list[float]]],         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `side_dict`

Occurrences: 2

Context: ...ax_num_patches,                 )                 side_dict = SizeDict(height=height, width=width)           ...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `spatial_shapes`

Occurrences: 6

Context: ...ixel_masks = []         pixel_values = []         spatial_shapes = []          for image in images:             if...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `target_length`

Occurrences: 3

Context: ... pad_along_first_dim(     tensor: "torch.Tensor", target_length: int, pad_value: int = 0 ) -> tuple["torch.Tensor...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...apes": spatial_shapes,             },             tensor_type=return_tensors,         )         return batch_fe...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `torch`

Occurrences: 13

Context: ...2."""  from typing import Optional, Union  import torch from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ... typing import Optional, Union  import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ..."Fast Image processor class for SigLIP2."""  from typing import Optional, Union  import torch from torchvi...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `unused_kwargs`

Occurrences: 1

Context: ...   valid_kwargs = Siglip2ImageProcessorKwargs     unused_kwargs = ["size", "do_center_crop", "crop_size"]      de...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...    patch_size = 16     max_num_patches = 256     valid_kwargs = Siglip2ImageProcessorKwargs     unused_kwargs =...

[View in documentation](image_processing_siglip2_fast.py_docs.md)

