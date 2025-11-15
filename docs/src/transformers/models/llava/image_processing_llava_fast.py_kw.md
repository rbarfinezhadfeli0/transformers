# Keywords: image_processing_llava_fast.py

**File**: `src/transformers/models/llava/image_processing_llava_fast.py`
**Keywords extracted**: 60

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... from ...image_processing_utils_fast import (     BaseImageProcessorFast,     group_images_by_shape,     reorder_images, )...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...ional as F  from ...image_processing_utils import BatchFeature from ...image_processing_utils_fast import (     ...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `ChannelDimension`

Occurrences: 2

Context: ... (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_STD,     ChannelDimension,     PILImageResampling,     SizeDict,     get_im...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 1

Context: ...ize: SizeDict,         interpolation: Optional["F.InterpolationMode"],         do_pad: bool,         do_center_crop: ...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `LlavaImageProcessorFast`

Occurrences: 2

Context: ...pe,     auto_docstring, )   @auto_docstring class LlavaImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...processor class for LLaVa."""  from typing import Optional, Union  import torch from torchvision.transforms....

[View in documentation](image_processing_llava_fast.py_docs.md)

### `SizeDict`

Occurrences: 3

Context: ...    ChannelDimension,     PILImageResampling,     SizeDict,     get_image_size, ) from ...utils import (    ...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...     get_image_size, ) from ...utils import (     TensorType,     auto_docstring, )   @auto_docstring class Ll...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...kground_color) != num_channels:             raise ValueError(                 f"background_color must have no ...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...         )          return padded_images      def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...ize, ) from ...utils import (     TensorType,     auto_docstring, )   @auto_docstring class LlavaImageProcessorFas...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `background_color`

Occurrences: 9

Context: ...    self,         images: "torch.Tensor",         background_color: Union[int, tuple[int, int, int]] = 0,     ) -> "...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...enter_crop:                 stacked_images = self.center_crop(stacked_images, crop_size)             # Fused re...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `crop_size`

Occurrences: 3

Context: ...est_edge": 224}     default_to_square = False     crop_size = {"height": 224, "width": 224}     do_pad = Fals...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `default_to_square`

Occurrences: 1

Context: ...AI_CLIP_STD     size = {"shortest_edge": 224}     default_to_square = False     crop_size = {"height": 224, "width": ...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `disable_grouping`

Occurrences: 7

Context: ...std: Optional[Union[float, list[float]]],         disable_grouping: Optional[bool],         return_tensors: Optional...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `do_center_crop`

Occurrences: 3

Context: ... 224}     do_pad = False     do_resize = True     do_center_crop = True     do_rescale = True     do_normalize = T...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `do_convert_rgb`

Occurrences: 1

Context: ...    do_rescale = True     do_normalize = True     do_convert_rgb = True      def pad_to_square(         self,     ...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...  do_center_crop = True     do_rescale = True     do_normalize = True     do_convert_rgb = True      def pad_to_...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `do_pad`

Occurrences: 4

Context: ...    crop_size = {"height": 224, "width": 224}     do_pad = False     do_resize = True     do_center_crop =...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...   do_resize = True     do_center_crop = True     do_rescale = True     do_normalize = True     do_convert_rgb...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `do_resize`

Occurrences: 4

Context: ...eight": 224, "width": 224}     do_pad = False     do_resize = True     do_center_crop = True     do_rescale =...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `functional`

Occurrences: 1

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils import Batch...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `get_image_size`

Occurrences: 2

Context: ...ension,     PILImageResampling,     SizeDict,     get_image_size, ) from ...utils import (     TensorType,     aut...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 4

Context: ...ils_fast import (     BaseImageProcessorFast,     group_images_by_shape,     reorder_images, ) from ...image_utils import...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `grouped_images`

Occurrences: 6

Context: ...Group images by size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 6

Context: ...size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `image_mean`

Occurrences: 4

Context: ...t):     resample = PILImageResampling.BICUBIC     image_mean = OPENAI_CLIP_MEAN     image_std = OPENAI_CLIP_ST...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils import BatchFeature from ...image_processing_util...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_processing_utils_fast import (     BaseImageProcessorFast,     group_im...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...ing.BICUBIC     image_mean = OPENAI_CLIP_MEAN     image_std = OPENAI_CLIP_STD     size = {"shortest_edge": 22...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...up_images_by_shape,     reorder_images, ) from ...image_utils import (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_ST...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `max_dim`

Occurrences: 5

Context: ...ch the number of channels"             )          max_dim = max(height, width)         paste_x_left = (max_...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...ight == width:             return images          num_channels = images.shape[1] if len(images.shape) == 4 else ...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `pad_to_square`

Occurrences: 2

Context: ...rmalize = True     do_convert_rgb = True      def pad_to_square(         self,         images: "torch.Tensor",   ...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `padded_images`

Occurrences: 4

Context: ...y_right = max_dim - height - paste_y_left         padded_images = F.pad(             images, padding=[paste_x_lef...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `paste_x_left`

Occurrences: 3

Context: ...  )          max_dim = max(height, width)         paste_x_left = (max_dim - width) // 2         paste_y_left = (...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `paste_x_right`

Occurrences: 2

Context: ...   paste_y_left = (max_dim - height) // 2         paste_x_right = max_dim - width - paste_x_left         paste_y_...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `paste_y_left`

Occurrences: 3

Context: ...    paste_x_left = (max_dim - width) // 2         paste_y_left = (max_dim - height) // 2         paste_x_right =...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `paste_y_right`

Occurrences: 2

Context: ..._x_right = max_dim - width - paste_x_left         paste_y_right = max_dim - height - paste_y_left         padded_...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...cessed_images          return BatchFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors) ...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `processed_images`

Occurrences: 5

Context: ...d_images_grouped[shape] = stacked_images          processed_images = reorder_images(processed_images_grouped, groupe...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         processed_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `reorder_images`

Occurrences: 4

Context: ...mageProcessorFast,     group_images_by_shape,     reorder_images, ) from ...image_utils import (     OPENAI_CLIP_M...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...e and normalize             stacked_images = self.rescale_and_normalize(                 stacked_images, do_rescale, resc...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...size: SizeDict,         do_rescale: bool,         rescale_factor: float,         do_normalize: bool,         image...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `resized_images`

Occurrences: 2

Context: ...ed_images_grouped[shape] = stacked_images         resized_images = reorder_images(resized_images_grouped, grouped_...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `resized_images_grouped`

Occurrences: 6

Context: ...mages, disable_grouping=disable_grouping)         resized_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...        disable_grouping: Optional[bool],         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `shortest_edge`

Occurrences: 1

Context: ...MEAN     image_std = OPENAI_CLIP_STD     size = {"shortest_edge": 224}     default_to_square = False     crop_siz...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `stacked_images`

Occurrences: 14

Context: ...   resized_images_grouped = {}         for shape, stacked_images in grouped_images.items():             if do_pad:...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...hFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors)   __all__ = ["LlavaImageProcessor...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `torch`

Occurrences: 6

Context: ...a."""  from typing import Optional, Union  import torch from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ... typing import Optional, Union  import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_llava_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ..."""Fast Image processor class for LLaVa."""  from typing import Optional, Union  import torch from torchvi...

[View in documentation](image_processing_llava_fast.py_docs.md)

