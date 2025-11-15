# Keywords: image_processing_swin2sr_fast.py

**File**: `src/transformers/models/swin2sr/image_processing_swin2sr_fast.py`
**Keywords extracted**: 50

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... from ...image_processing_utils_fast import (     BaseImageProcessorFast,     group_images_by_shape,     reorder_images, )...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `BatchFeature`

Occurrences: 4

Context: ...ional as F  from ...image_processing_utils import BatchFeature, ChannelDimension, get_image_size from ...image_p...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `ChannelDimension`

Occurrences: 2

Context: ...om ...image_processing_utils import BatchFeature, ChannelDimension, get_image_size from ...image_processing_utils_fa...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...     reorder_images, ) from ...image_utils import ImageInput from ...processing_utils import Unpack from ...ut...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...ocessor class for Swin2SR."""  from typing import Optional, Union  import torch from torchvision.transforms....

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `Swin2SRImageProcessorFast`

Occurrences: 2

Context: ...ging.get_logger(__name__)   @auto_docstring class Swin2SRImageProcessorFast(BaseImageProcessorFast):     do_rescale = True   ...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `Swin2SRImageProcessorKwargs`

Occurrences: 4

Context: ... logging, ) from .image_processing_swin2sr import Swin2SRImageProcessorKwargs   logger = logging.get_logger(__name__)   @auto_d...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...ng_utils import Unpack from ...utils import (     TensorType,     auto_docstring,     logging, ) from .image_p...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...import ImageInput from ...processing_utils import Unpack from ...utils import (     TensorType,     auto_d...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...lid_kwargs = Swin2SRImageProcessorKwargs      def __init__(self, **kwargs: Unpack[Swin2SRImageProcessorKwarg...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...     padding_mode="symmetric",         )      def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...Unpack from ...utils import (     TensorType,     auto_docstring,     logging, ) from .image_processing_swin2sr im...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `disable_grouping`

Occurrences: 3

Context: ... do_pad: bool,         size_divisor: int,         disable_grouping: Optional[bool],         return_tensors: Optional...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `do_pad`

Occurrences: 3

Context: ...o_rescale = True     rescale_factor = 1 / 255     do_pad = True     size_divisor = 8     valid_kwargs = Sw...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...SRImageProcessorFast(BaseImageProcessorFast):     do_rescale = True     rescale_factor = 1 / 255     do_pad = ...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `functional`

Occurrences: 1

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils import Batch...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `get_image_size`

Occurrences: 2

Context: ...sing_utils import BatchFeature, ChannelDimension, get_image_size from ...image_processing_utils_fast import (     ...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...rt Swin2SRImageProcessorKwargs   logger = logging.get_logger(__name__)   @auto_docstring class Swin2SRImagePro...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 2

Context: ...ils_fast import (     BaseImageProcessorFast,     group_images_by_shape,     reorder_images, ) from ...image_utils import...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `grouped_images`

Occurrences: 2

Context: ...         **kwargs,     ) -> BatchFeature:         grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 2

Context: ...s,     ) -> BatchFeature:         grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils import BatchFeature, ChannelDimension, get_image_...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...Feature, ChannelDimension, get_image_size from ...image_processing_utils_fast import (     BaseImageProcessorFast,     group_im...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...up_images_by_shape,     reorder_images, ) from ...image_utils import ImageInput from ...processing_utils import...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `pad_height`

Occurrences: 2

Context: ...mage_size(images, ChannelDimension.FIRST)         pad_height = (height // size_divisor + 1) * size_divisor - h...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `pad_size`

Occurrences: 3

Context: ...gs: Unpack[Swin2SRImageProcessorKwargs]):         pad_size = kwargs.pop("pad_size", None)         kwargs.set...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `pad_width`

Occurrences: 2

Context: ...size_divisor + 1) * size_divisor - height         pad_width = (width // size_divisor + 1) * size_divisor - wi...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `padding_mode`

Occurrences: 1

Context: ...       (0, 0, pad_width, pad_height),             padding_mode="symmetric",         )      def _preprocess(     ...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...cessed_images          return BatchFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors) ...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `preprocess`

Occurrences: 2

Context: ...size)         super().__init__(**kwargs)      def preprocess(self, images: ImageInput, **kwargs: Unpack[Swin2S...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `processed_image_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         processed_image_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `processed_images`

Occurrences: 5

Context: ...sed_image_grouped[shape] = stacked_images         processed_images = reorder_images(processed_image_grouped, grouped...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ..., ) from ...image_utils import ImageInput from ...processing_utils import Unpack from ...utils import (     TensorTy...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `reorder_images`

Occurrences: 2

Context: ...mageProcessorFast,     group_images_by_shape,     reorder_images, ) from ...image_utils import ImageInput from ......

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `rescale_factor`

Occurrences: 3

Context: ...aseImageProcessorFast):     do_rescale = True     rescale_factor = 1 / 255     do_pad = True     size_divisor = 8 ...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...        disable_grouping: Optional[bool],         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `size_divisor`

Occurrences: 12

Context: ...   rescale_factor = 1 / 255     do_pad = True     size_divisor = 8     valid_kwargs = Swin2SRImageProcessorKwarg...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `stacked_images`

Occurrences: 6

Context: ...  processed_image_grouped = {}         for shape, stacked_images in grouped_images.items():             if do_resc...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...hFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors)   __all__ = ["Swin2SRImageProcess...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `torch`

Occurrences: 7

Context: ...R."""  from typing import Optional, Union  import torch from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ... typing import Optional, Union  import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ..."Fast Image processor class for Swin2SR."""  from typing import Optional, Union  import torch from torchvi...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ... / 255     do_pad = True     size_divisor = 8     valid_kwargs = Swin2SRImageProcessorKwargs      def __init__(s...

[View in documentation](image_processing_swin2sr_fast.py_docs.md)

