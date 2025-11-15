# Keywords: image_processing_textnet_fast.py

**File**: `src/transformers/models/textnet/image_processing_textnet_fast.py`
**Keywords extracted**: 67

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ...eature from ...image_processing_utils_fast import BaseImageProcessorFast from ...image_transforms import (     get_resize_...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `BatchFeature`

Occurrences: 4

Context: ...ional as F  from ...image_processing_utils import BatchFeature from ...image_processing_utils_fast import BaseIm...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `ChannelDimension`

Occurrences: 2

Context: ...GENET_DEFAULT_MEAN,     IMAGENET_DEFAULT_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     Size...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...g=utf-8 # Copyright 2025 the Fast authors and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...  IMAGENET_DEFAULT_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     SizeDict, ) from ......

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 2

Context: ...ize: SizeDict,         interpolation: Optional["F.InterpolationMode"] = None,         antialias: bool = True,        ...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `Optional`

Occurrences: 7

Context: ...ocessor class for TextNet."""  from typing import Optional, Union  import torch from torchvision.transforms....

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `SizeDict`

Occurrences: 5

Context: ...sion,     ImageInput,     PILImageResampling,     SizeDict, ) from ...processing_utils import Unpack from .....

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...ng_utils import Unpack from ...utils import (     TensorType,     auto_docstring, ) from .image_processing_tex...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `TextNet`

Occurrences: 1

Context: ...er the License. """Fast Image processor class for TextNet."""  from typing import Optional, Union  import t...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `TextNetImageProcessorFast`

Occurrences: 2

Context: ...xtNetImageProcessorKwargs   @auto_docstring class TextNetImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `TextNetImageProcessorKwargs`

Occurrences: 4

Context: ...ocstring, ) from .image_processing_textnet import TextNetImageProcessorKwargs   @auto_docstring class TextNetImageProcessorFast...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...,     SizeDict, ) from ...processing_utils import Unpack from ...utils import (     TensorType,     auto_d...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ST,             )         else:             raise ValueError(f"Size must contain 'shortest_edge' key. Got {siz...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...lid_kwargs = TextNetImageProcessorKwargs      def __init__(self, **kwargs: Unpack[TextNetImageProcessorKwarg...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...rpolation, antialias=antialias         )      def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...Unpack from ...utils import (     TensorType,     auto_docstring, ) from .image_processing_textnet import TextNetI...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...enter_crop:                 stacked_images = self.center_crop(stacked_images, crop_size)             # Fused re...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `crop_size`

Occurrences: 3

Context: ...est_edge": 640}     default_to_square = False     crop_size = {"height": 224, "width": 224}     do_resize = T...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `default_to_square`

Occurrences: 2

Context: ...DEFAULT_STD     size = {"shortest_edge": 640}     default_to_square = False     crop_size = {"height": 224, "width": ...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `disable_grouping`

Occurrences: 5

Context: ...std: Optional[Union[float, list[float]]],         disable_grouping: Optional[bool],         return_tensors: Optional...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `do_center_crop`

Occurrences: 3

Context: ...ght": 224, "width": 224}     do_resize = True     do_center_crop = False     do_rescale = True     do_normalize = ...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `do_convert_rgb`

Occurrences: 1

Context: ...    do_rescale = True     do_normalize = True     do_convert_rgb = True     size_divisor = 32     valid_kwargs = T...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ... do_center_crop = False     do_rescale = True     do_normalize = True     do_convert_rgb = True     size_divisor...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...  do_resize = True     do_center_crop = False     do_rescale = True     do_normalize = True     do_convert_rgb...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `do_resize`

Occurrences: 4

Context: ...    crop_size = {"height": 224, "width": 224}     do_resize = True     do_center_crop = False     do_rescale ...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `functional`

Occurrences: 1

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils import Batch...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 2

Context: ...ocessorFast from ...image_transforms import (     get_resize_output_image_size,     group_images_by_shape,     reorder_images, )...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 3

Context: ...ms import (     get_resize_output_image_size,     group_images_by_shape,     reorder_images, ) from ...image_utils import...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `grouped_images`

Occurrences: 4

Context: ...Group images by size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 4

Context: ...size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...):     resample = PILImageResampling.BILINEAR     image_mean = IMAGENET_DEFAULT_MEAN     image_std = IMAGENET_...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `image_processing_textnet`

Occurrences: 1

Context: ...ort (     TensorType,     auto_docstring, ) from .image_processing_textnet import TextNetImageProcessorKwargs   @auto_docstr...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils import BatchFeature from ...image_processing_util...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_processing_utils_fast import BaseImageProcessorFast from ...image_trans...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...LINEAR     image_mean = IMAGENET_DEFAULT_MEAN     image_std = IMAGENET_DEFAULT_STD     size = {"shortest_edge...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ..._utils_fast import BaseImageProcessorFast from ...image_transforms import (     get_resize_output_image_size,     gr...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...up_images_by_shape,     reorder_images, ) from ...image_utils import (     IMAGENET_DEFAULT_MEAN,     IMAGENET_...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `input_data_format`

Occurrences: 1

Context: ...         default_to_square=False,                 input_data_format=ChannelDimension.FIRST,             )         els...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `new_size`

Occurrences: 2

Context: ...nsor":         if size.shortest_edge:             new_size = get_resize_output_image_size(                 i...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...cessed_images          return BatchFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors) ...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `preprocess`

Occurrences: 2

Context: ...).__init__(**kwargs)      @auto_docstring     def preprocess(self, images: ImageInput, **kwargs: Unpack[TextNe...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `processed_images`

Occurrences: 5

Context: ...d_images_grouped[shape] = stacked_images          processed_images = reorder_images(processed_images_grouped, groupe...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         processed_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...,     PILImageResampling,     SizeDict, ) from ...processing_utils import Unpack from ...utils import (     TensorTy...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `reorder_images`

Occurrences: 3

Context: ...output_image_size,     group_images_by_shape,     reorder_images, ) from ...image_utils import (     IMAGENET_DEFA...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...e and normalize             stacked_images = self.rescale_and_normalize(                 stacked_images, do_rescale, resc...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...size: SizeDict,         do_rescale: bool,         rescale_factor: float,         do_normalize: bool,         image...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `resize`

Occurrences: 4

Context: ...urn super().preprocess(images, **kwargs)      def resize(         self,         image: "torch.Tensor",    ...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `resized_images`

Occurrences: 2

Context: ...ed_images_grouped[shape] = stacked_images         resized_images = reorder_images(resized_images_grouped, grouped_...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `resized_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         resized_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...        disable_grouping: Optional[bool],         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `shortest_edge`

Occurrences: 4

Context: ...    image_std = IMAGENET_DEFAULT_STD     size = {"shortest_edge": 640}     default_to_square = False     crop_siz...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `size_divisor`

Occurrences: 12

Context: ...do_normalize = True     do_convert_rgb = True     size_divisor = 32     valid_kwargs = TextNetImageProcessorKwar...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `stacked_images`

Occurrences: 10

Context: ...   resized_images_grouped = {}         for shape, stacked_images in grouped_images.items():             if do_resi...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...hFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors)   __all__ = ["TextNetImageProcess...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `torch`

Occurrences: 5

Context: ...t."""  from typing import Optional, Union  import torch from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ... typing import Optional, Union  import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ..."Fast Image processor class for TextNet."""  from typing import Optional, Union  import torch from torchvi...

[View in documentation](image_processing_textnet_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...  do_convert_rgb = True     size_divisor = 32     valid_kwargs = TextNetImageProcessorKwargs      def __init__(s...

[View in documentation](image_processing_textnet_fast.py_docs.md)

