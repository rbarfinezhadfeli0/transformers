# Keywords: image_processing_vilt_fast.py

**File**: `src/transformers/models/vilt/image_processing_vilt_fast.py`
**Keywords extracted**: 67

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... from ...image_processing_utils_fast import (     BaseImageProcessorFast,     get_max_height_width,     group_images_by_sh...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...ional as F  from ...image_processing_utils import BatchFeature from ...image_processing_utils_fast import (     ...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `IMAGENET_STANDARD_MEAN`

Occurrences: 2

Context: ...     reorder_images, ) from ...image_utils import IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_STD, PILImageResampling, SizeD...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 3

Context: ...ize: SizeDict,         interpolation: Optional["F.InterpolationMode"],         size_divisor: Optional[int],         d...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `Optional`

Occurrences: 11

Context: ... processor class for Vilt."""  from typing import Optional, Union  import torch from torchvision.transforms....

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `SizeDict`

Occurrences: 3

Context: ..._MEAN, IMAGENET_STANDARD_STD, PILImageResampling, SizeDict from ...utils import (     TensorType,     auto_d...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `TensorType`

Occurrences: 4

Context: ...geResampling, SizeDict from ...utils import (     TensorType,     auto_docstring, ) from .image_processing_vil...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `ViltImageProcessorFast`

Occurrences: 2

Context: ...33 MAX_SHORTER_EDGE = 800   @auto_docstring class ViltImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `ViltImageProcessorKwargs`

Occurrences: 2

Context: ...o_docstring, ) from .image_processing_vilt import ViltImageProcessorKwargs   # Set maximum size based on the typical aspect ...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `_pad_batch`

Occurrences: 2

Context: ..._pad:             pixel_values, pixel_mask = self._pad_batch(                 processed_images, return_tensors...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ... valid_kwargs = ViltImageProcessorKwargs      def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...zeDict from ...utils import (     TensorType,     auto_docstring, ) from .image_processing_vilt import ViltImagePr...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `default_to_square`

Occurrences: 1

Context: ... True     size_divisor = 32     do_pad = True     default_to_square = False     model_input_names = ["pixel_values", ...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `disable_grouping`

Occurrences: 10

Context: ...std: Optional[Union[float, list[float]]],         disable_grouping: Optional[bool],         return_tensors: Optional...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...4}     do_resize = True     do_rescale = True     do_normalize = True     size_divisor = 32     do_pad = True   ...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `do_pad`

Occurrences: 3

Context: ...    do_normalize = True     size_divisor = 32     do_pad = True     default_to_square = False     model_in...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...= {"shortest_edge": 384}     do_resize = True     do_rescale = True     do_normalize = True     size_divisor =...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `do_resize`

Occurrences: 3

Context: ...TANDARD_STD     size = {"shortest_edge": 384}     do_resize = True     do_rescale = True     do_normalize = T...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `functional`

Occurrences: 1

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils import Batch...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `get_max_height_width`

Occurrences: 2

Context: ...ils_fast import (     BaseImageProcessorFast,     get_max_height_width,     group_images_by_shape,     reorder_images, )...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 4

Context: ...ImageProcessorFast,     get_max_height_width,     group_images_by_shape,     reorder_images, ) from ...image_utils import...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `grouped_images`

Occurrences: 6

Context: ...Group images by size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 7

Context: ...size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...t):     resample = PILImageResampling.BICUBIC     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils import BatchFeature from ...image_processing_util...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_processing_utils_fast import (     BaseImageProcessorFast,     get_max_...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `image_processing_vilt`

Occurrences: 1

Context: ...ort (     TensorType,     auto_docstring, ) from .image_processing_vilt import ViltImageProcessorKwargs   # Set maximum s...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...CUBIC     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET_STANDARD_STD     size = {"shortest_edg...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...up_images_by_shape,     reorder_images, ) from ...image_utils import IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `mask_template`

Occurrences: 2

Context: ...   device = stacked_images.device                 mask_template = torch.zeros(max_size, dtype=torch.int64, device...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `max_size`

Occurrences: 8

Context: ...obal maximum dimensions across all images         max_size = get_max_height_width(images)          # Group i...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `method`

Occurrences: 3

Context: ...rocess an image or batch of images.          This method overrides the base class method to include paddin...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...  do_pad = True     default_to_square = False     model_input_names = ["pixel_values", "pixel_mask"]     valid_kwargs...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `needs_padding`

Occurrences: 2

Context: ...inal_size = stacked_images.shape[-2:]             needs_padding = original_size[0] != max_size[0] or original_siz...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `new_heights`

Occurrences: 11

Context: ...mensions         if heights < widths:             new_heights = shorter             new_widths = widths * (shor...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `new_widths`

Occurrences: 11

Context: ...hs:             new_heights = shorter             new_widths = widths * (shorter / heights)         else:     ...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `original_size`

Occurrences: 7

Context: ...e, dtype=torch.int64, device=device)              original_size = stacked_images.shape[-2:]             needs_pad...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `padded_images`

Occurrences: 8

Context: ..., padding_right, padding_bottom]                  padded_images = F.pad(stacked_images, padding, fill=0)         ...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `padding_bottom`

Occurrences: 2

Context: ...1]              if needs_padding:                 padding_bottom = max_size[0] - original_size[0]                 ...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `padding_right`

Occurrences: 2

Context: ... = max_size[0] - original_size[0]                 padding_right = max_size[1] - original_size[1]                 ...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `pixel_mask`

Occurrences: 7

Context: ...= False     model_input_names = ["pixel_values", "pixel_mask"]     valid_kwargs = ViltImageProcessorKwargs    ...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `pixel_masks`

Occurrences: 7

Context: ...[0], : original_size[1]].fill_(1)                 pixel_masks = pixel_mask.unsqueeze(0).repeat(stacked_images.s...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `pixel_values`

Occurrences: 5

Context: ...fault_to_square = False     model_input_names = ["pixel_values", "pixel_mask"]     valid_kwargs = ViltImageProce...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `processed_images`

Occurrences: 8

Context: ...d_images_grouped[shape] = stacked_images          processed_images = reorder_images(processed_images_grouped, groupe...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         processed_images_grouped = {}          for shape, stacked_images in groupe...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `processed_masks`

Occurrences: 3

Context: ...e_grouping)         processed_images = {}         processed_masks = {}          for shape, stacked_images in groupe...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `reorder_images`

Occurrences: 5

Context: ..._max_height_width,     group_images_by_shape,     reorder_images, ) from ...image_utils import IMAGENET_STANDARD_M...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...e and normalize             stacked_images = self.rescale_and_normalize(                 stacked_images, do_rescale, resc...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...  do_pad: bool,         do_rescale: bool,         rescale_factor: float,         do_normalize: bool,         image...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `resize`

Occurrences: 4

Context: ... do_resize:                 stacked_images = self.resize(stacked_images, size, interpolation, size_divisor...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `resized_images`

Occurrences: 2

Context: ...ed_images_grouped[shape] = stacked_images         resized_images = reorder_images(resized_images_grouped, grouped_...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `resized_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         resized_images_grouped = {}          for shape, stacked_images in groupe...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `return_tensors`

Occurrences: 8

Context: ...        disable_grouping: Optional[bool],         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `shortest_edge`

Occurrences: 3

Context: ...   image_std = IMAGENET_STANDARD_STD     size = {"shortest_edge": 384}     do_resize = True     do_rescale = True...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `size_divisor`

Occurrences: 11

Context: ...    do_rescale = True     do_normalize = True     size_divisor = 32     do_pad = True     default_to_square = Fa...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `stacked_images`

Occurrences: 17

Context: ...  resized_images_grouped = {}          for shape, stacked_images in grouped_images.items():             if do_resi...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...d_images}          return BatchFeature(data=data, tensor_type=return_tensors)      def resize(         self,   ...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `torch`

Occurrences: 15

Context: ...t."""  from typing import Optional, Union  import torch from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ... typing import Optional, Union  import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ... """Fast Image processor class for Vilt."""  from typing import Optional, Union  import torch from torchvi...

[View in documentation](image_processing_vilt_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ..._input_names = ["pixel_values", "pixel_mask"]     valid_kwargs = ViltImageProcessorKwargs      def _preprocess( ...

[View in documentation](image_processing_vilt_fast.py_docs.md)

