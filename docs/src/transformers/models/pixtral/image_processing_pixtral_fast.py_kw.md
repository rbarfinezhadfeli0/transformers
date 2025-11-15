# Keywords: image_processing_pixtral_fast.py

**File**: `src/transformers/models/pixtral/image_processing_pixtral_fast.py`
**Keywords extracted**: 75

---

## Keyword Index

### `.image_processing_pixtral`

Occurrences: 1

Context: ...s)      # Adapted from transformers.models.pixtral.image_processing_pixtral.PixtralImageProcessor._pad_for_batching     def _...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... from ...image_processing_utils_fast import (     BaseImageProcessorFast,     group_images_by_shape,     reorder_images, )...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `BatchFeature`

Occurrences: 4

Context: ...ional as F  from ...image_processing_utils import BatchFeature, get_size_dict from ...image_processing_utils_fas...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...     reorder_images, ) from ...image_utils import ImageInput, PILImageResampling, SizeDict from ...processing_...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 5

Context: ...ize: SizeDict,         interpolation: Optional["F.InterpolationMode"] = None,         **kwargs,     ) -> torch.Tensor...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `Optional`

Occurrences: 7

Context: ...ocessor class for Pixtral."""  from typing import Optional, Union  import torch from torchvision.transforms....

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `PixtralImageProcessor`

Occurrences: 1

Context: ...nsformers.models.pixtral.image_processing_pixtral.PixtralImageProcessor._pad_for_batching     def _pad_for_batching(     ...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `PixtralImageProcessorFast`

Occurrences: 2

Context: ...ging.get_logger(__name__)   @auto_docstring class PixtralImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `PixtralImageProcessorKwargs`

Occurrences: 4

Context: ... logging, ) from .image_processing_pixtral import PixtralImageProcessorKwargs, get_resize_output_image_size   logger = logging....

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `SizeDict`

Occurrences: 7

Context: ...mage_utils import ImageInput, PILImageResampling, SizeDict from ...processing_utils import Unpack from ...ut...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...ng_utils import Unpack from ...utils import (     TensorType,     auto_docstring,     logging, ) from .image_p...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...ampling, SizeDict from ...processing_utils import Unpack from ...utils import (     TensorType,     auto_d...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...ight, size.width)         else:             raise ValueError("size must contain either 'longest_edge' or 'heig...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._names = ["pixel_values", "image_sizes"]      def __init__(self, **kwargs: Unpack[PixtralImageProcessorKwarg...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `_pad_for_batching`

Occurrences: 3

Context: ...al.image_processing_pixtral.PixtralImageProcessor._pad_for_batching     def _pad_for_batching(         self,         ...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...        return torch.stack(pixel_values)      def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...Unpack from ...utils import (     TensorType,     auto_docstring,     logging, ) from .image_processing_pixtral im...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `batch_image_sizes`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         batch_image_sizes = [grouped_images_index[i][0] for i in range(len(...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ...n array of pixel values of each images of shape (`batch_size`, `channels`, `height`, `width`)             imag...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...enter_crop:                 stacked_images = self.center_crop(stacked_images, crop_size)             # Fused re...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `crop_size`

Occurrences: 2

Context: ...tionMode"],         do_center_crop: bool,         crop_size: dict[str, int],         do_rescale: bool,       ...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `default_to_square`

Occurrences: 2

Context: ...width": 16}     size = {"longest_edge": 1024}     default_to_square = True     do_resize = True     do_rescale = True...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `disable_grouping`

Occurrences: 5

Context: ...std: Optional[Union[float, list[float]]],         disable_grouping: Optional[bool],         return_tensors: Optional...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `do_center_crop`

Occurrences: 2

Context: ...olation: Optional["F.InterpolationMode"],         do_center_crop: bool,         crop_size: dict[str, int],        ...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `do_convert_rgb`

Occurrences: 1

Context: ...    do_rescale = True     do_normalize = True     do_convert_rgb = True     valid_kwargs = PixtralImageProcessorKw...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...ue     do_resize = True     do_rescale = True     do_normalize = True     do_convert_rgb = True     valid_kwargs...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...default_to_square = True     do_resize = True     do_rescale = True     do_normalize = True     do_convert_rgb...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `do_resize`

Occurrences: 4

Context: ...est_edge": 1024}     default_to_square = True     do_resize = True     do_rescale = True     do_normalize = T...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `functional`

Occurrences: 2

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils import Batch...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..., get_resize_output_image_size   logger = logging.get_logger(__name__)   @auto_docstring class PixtralImagePro...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 2

Context: ...ssing_pixtral import PixtralImageProcessorKwargs, get_resize_output_image_size   logger = logging.get_logger(__name__)   @auto_d...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `get_size_dict`

Occurrences: 2

Context: ...om ...image_processing_utils import BatchFeature, get_size_dict from ...image_processing_utils_fast import (     ...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 3

Context: ...ils_fast import (     BaseImageProcessorFast,     group_images_by_shape,     reorder_images, ) from ...image_utils import...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `grouped_images`

Occurrences: 4

Context: ...Group images by size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 6

Context: ...size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...t):     resample = PILImageResampling.BICUBIC     image_mean = [0.48145466, 0.4578275, 0.40821073]     image_s...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `image_processing_pixtral`

Occurrences: 2

Context: ...sorType,     auto_docstring,     logging, ) from .image_processing_pixtral import PixtralImageProcessorKwargs, get_resize_ou...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils import BatchFeature, get_size_dict from ...image_...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ..._utils import BatchFeature, get_size_dict from ...image_processing_utils_fast import (     BaseImageProcessorFast,     group_im...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `image_sizes`

Occurrences: 8

Context: ...Kwargs      model_input_names = ["pixel_values", "image_sizes"]      def __init__(self, **kwargs: Unpack[Pixtra...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...ge_mean = [0.48145466, 0.4578275, 0.40821073]     image_std = [0.26862954, 0.26130258, 0.27577711]     patch_...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...up_images_by_shape,     reorder_images, ) from ...image_utils import ImageInput, PILImageResampling, SizeDict f...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `longest_edge`

Occurrences: 5

Context: ...h_size = {"height": 16, "width": 16}     size = {"longest_edge": 1024}     default_to_square = True     do_resiz...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `max_shape`

Occurrences: 3

Context: ...Tensor`]: The padded images.         """          max_shape = (max(size[0] for size in image_sizes), max(size...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...  valid_kwargs = PixtralImageProcessorKwargs      model_input_names = ["pixel_values", "image_sizes"]      def __init...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `num_of_patches`

Occurrences: 1

Context: ...],     ):         """         Pads images on the `num_of_patches` dimension with zeros to form a batch of same num...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `output_size`

Occurrences: 2

Context: ...hortest_edge' or 'height' and 'width'.")          output_size = get_resize_output_image_size(image, size=size, ...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `padded_images`

Occurrences: 2

Context: ...sed_images_grouped, grouped_images_index)         padded_images = self._pad_for_batching(             pixel_value...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `patch_size`

Occurrences: 18

Context: ...ge_std = [0.26862954, 0.26130258, 0.27577711]     patch_size = {"height": 16, "width": 16}     size = {"longes...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `pixel_values`

Occurrences: 9

Context: ...alImageProcessorKwargs      model_input_names = ["pixel_values", "image_sizes"]      def __init__(self, **kwargs...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `preprocess`

Occurrences: 2

Context: ...).__init__(**kwargs)      @auto_docstring     def preprocess(self, images: ImageInput, **kwargs: Unpack[Pixtra...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `processed_images`

Occurrences: 2

Context: ...d_images_grouped[shape] = stacked_images          processed_images = reorder_images(processed_images_grouped, groupe...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 3

Context: ...or i in range(len(grouped_images_index))]         processed_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ImageInput, PILImageResampling, SizeDict from ...processing_utils import Unpack from ...utils import (     TensorTy...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `reorder_images`

Occurrences: 3

Context: ...mageProcessorFast,     group_images_by_shape,     reorder_images, ) from ...image_utils import ImageInput, PILImag...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...e and normalize             stacked_images = self.rescale_and_normalize(                 stacked_images, do_rescale, resc...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...dict[str, int],         do_rescale: bool,         rescale_factor: float,         do_normalize: bool,         image...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `resize`

Occurrences: 5

Context: ...urn super().preprocess(images, **kwargs)      def resize(         self,         image: torch.Tensor,      ...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `resized_images`

Occurrences: 2

Context: ...ed_images_grouped[shape] = stacked_images         resized_images = reorder_images(resized_images_grouped, grouped_...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `resized_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         resized_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...        disable_grouping: Optional[bool],         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `shortest_edge`

Occurrences: 2

Context: ...he shortest edge of the image is resized to size["shortest_edge"], with the longest edge         resized to keep ...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `stacked_images`

Occurrences: 10

Context: ...   resized_images_grouped = {}         for shape, stacked_images in grouped_images.items():             if do_resi...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...padded_images, "image_sizes": batch_image_sizes}, tensor_type=return_tensors         )   __all__ = ["PixtralIma...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `torch`

Occurrences: 10

Context: ...l."""  from typing import Optional, Union  import torch from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ... typing import Optional, Union  import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `transformers.models.pixtral.image_processing_pixtral.PixtralImageProcessor._pad_for_batching`

Occurrences: 1

Context: ...tion=interpolation, **kwargs)      # Adapted from transformers.models.pixtral.image_processing_pixtral.PixtralImageProcessor._pad_for_batching     def _pad_for_batching(         self,         ...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...e. """Image processor class for Pixtral."""  from typing import Optional, Union  import torch from torchvi...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...do_normalize = True     do_convert_rgb = True     valid_kwargs = PixtralImageProcessorKwargs      model_input_na...

[View in documentation](image_processing_pixtral_fast.py_docs.md)

