# Keywords: image_processing_poolformer_fast.py

**File**: `src/transformers/models/poolformer/image_processing_poolformer_fast.py`
**Keywords extracted**: 77

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... as F  from ...image_processing_utils_fast import BaseImageProcessorFast, BatchFeature from ...image_transforms import (  ...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `BatchFeature`

Occurrences: 4

Context: ...cessing_utils_fast import BaseImageProcessorFast, BatchFeature from ...image_transforms import (     ChannelDime...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `ChannelDimension`

Occurrences: 3

Context: ...atchFeature from ...image_transforms import (     ChannelDimension,     get_resize_output_image_size,     get_size_w...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...GENET_DEFAULT_MEAN,     IMAGENET_DEFAULT_STD,     ImageInput,     PILImageResampling,     SizeDict,     get_im...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 7

Context: ...float] = None,         interpolation: Optional["F.InterpolationMode"] = None,         antialias: bool = True,        ...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `Optional`

Occurrences: 8

Context: ...ssor class for PoolFormer."""  from typing import Optional, Union  import torch from torchvision.transforms....

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `PoolFormer`

Occurrences: 1

Context: ...er the License. """Fast Image processor class for PoolFormer."""  from typing import Optional, Union  import t...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `PoolFormerImageProcessorFast`

Occurrences: 2

Context: ...ormerImageProcessorKwargs   @auto_docstring class PoolFormerImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `PoolFormerImageProcessorKwargs`

Occurrences: 4

Context: ...tring, ) from .image_processing_poolformer import PoolFormerImageProcessorKwargs   @auto_docstring class PoolFormerImageProcessorF...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `SizeDict`

Occurrences: 6

Context: ..._STD,     ImageInput,     PILImageResampling,     SizeDict,     get_image_size_for_max_height_width, ) from ...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...ng_utils import Unpack from ...utils import (     TensorType,     auto_docstring, ) from .image_processing_poo...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...x_height_width, ) from ...processing_utils import Unpack from ...utils import (     TensorType,     auto_d...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...rop_pct))             else:                 raise ValueError(f"Invalid size for resize: {size}")              ...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._kwargs = PoolFormerImageProcessorKwargs      def __init__(self, **kwargs: Unpack[PoolFormerImageProcessorKw...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...top, crop_left, crop_height, crop_width)      def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...Unpack from ...utils import (     TensorType,     auto_docstring, ) from .image_processing_poolformer import PoolF...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `center_crop`

Occurrences: 2

Context: ...tion=interpolation, antialias=antialias)      def center_crop(         self,         image: "torch.Tensor",    ...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `crop_height`

Occurrences: 9

Context: ...ge_height, image_width = image.shape[-2:]         crop_height, crop_width = size.height, size.width          if...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `crop_left`

Occurrences: 2

Context: ...= int((image_height - crop_height) / 2.0)         crop_left = int((image_width - crop_width) / 2.0)         r...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `crop_pct`

Occurrences: 17

Context: ...    crop_size = {"height": 224, "width": 224}     crop_pct = 0.9     do_resize = True     do_center_crop = T...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `crop_size`

Occurrences: 4

Context: ...est_edge": 224}     default_to_square = False     crop_size = {"height": 224, "width": 224}     crop_pct = 0....

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `crop_top`

Occurrences: 2

Context: ...age_height:                 return image          crop_top = int((image_height - crop_height) / 2.0)        ...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `crop_width`

Occurrences: 9

Context: ...age_width = image.shape[-2:]         crop_height, crop_width = size.height, size.width          if crop_width ...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `default_to_square`

Occurrences: 3

Context: ...DEFAULT_STD     size = {"shortest_edge": 224}     default_to_square = False     crop_size = {"height": 224, "width": ...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `disable_grouping`

Occurrences: 5

Context: ...std: Optional[Union[float, list[float]]],         disable_grouping: Optional[bool],         return_tensors: Optional...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `do_center_crop`

Occurrences: 3

Context: ... 224}     crop_pct = 0.9     do_resize = True     do_center_crop = True     do_rescale = True     do_normalize = T...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...  do_center_crop = True     do_rescale = True     do_normalize = True     valid_kwargs = PoolFormerImageProcesso...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...   do_resize = True     do_center_crop = True     do_rescale = True     do_normalize = True     valid_kwargs =...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `do_resize`

Occurrences: 4

Context: ...eight": 224, "width": 224}     crop_pct = 0.9     do_resize = True     do_center_crop = True     do_rescale =...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `functional`

Occurrences: 1

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils_fast import ...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `get_image_size_for_max_height_width`

Occurrences: 2

Context: ...eInput,     PILImageResampling,     SizeDict,     get_image_size_for_max_height_width, ) from ...processing_utils import Unpack from .....

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 3

Context: ...age_transforms import (     ChannelDimension,     get_resize_output_image_size,     get_size_with_aspect_ratio,     group_images...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `get_size_with_aspect_ratio`

Occurrences: 2

Context: ...lDimension,     get_resize_output_image_size,     get_size_with_aspect_ratio,     group_images_by_shape,     reorder_images, )...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 3

Context: ...t_image_size,     get_size_with_aspect_ratio,     group_images_by_shape,     reorder_images, ) from ...image_utils import...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `grouped_images`

Occurrences: 4

Context: ...Group images by size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 4

Context: ...size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `image_height`

Occurrences: 9

Context: ...'height' and 'width'. Got {size.keys()}")         image_height, image_width = image.shape[-2:]         crop_heig...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...t):     resample = PILImageResampling.BICUBIC     image_mean = IMAGENET_DEFAULT_MEAN     image_std = IMAGENET_...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `image_processing_poolformer`

Occurrences: 1

Context: ...ort (     TensorType,     auto_docstring, ) from .image_processing_poolformer import PoolFormerImageProcessorKwargs   @auto_doc...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils_fast import BaseImageProcessorFast, BatchFeature from ...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...ICUBIC     image_mean = IMAGENET_DEFAULT_MEAN     image_std = IMAGENET_DEFAULT_STD     size = {"shortest_edge...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...port BaseImageProcessorFast, BatchFeature from ...image_transforms import (     ChannelDimension,     get_resize_out...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...up_images_by_shape,     reorder_images, ) from ...image_utils import (     IMAGENET_DEFAULT_MEAN,     IMAGENET_...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `image_width`

Occurrences: 9

Context: ...width'. Got {size.keys()}")         image_height, image_width = image.shape[-2:]         crop_height, crop_widt...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `input_data_format`

Occurrences: 2

Context: ...         default_to_square=False,                 input_data_format=ChannelDimension.FIRST,             )         els...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `longest_edge`

Occurrences: 2

Context: ... else:             if size.shortest_edge and size.longest_edge:                 # Resize the image so that the s...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `max_height`

Occurrences: 3

Context: ...on.FIRST,                 )             elif size.max_height and size.max_width:                 new_size = ge...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `max_width`

Occurrences: 3

Context: ...      )             elif size.max_height and size.max_width:                 new_size = get_image_size_for_ma...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `new_size`

Occurrences: 6

Context: ...(f"Invalid size for resize: {size}")              new_size = get_resize_output_image_size(                 i...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `padding_ltrb`

Occurrences: 2

Context: ..._width or crop_height > image_height:             padding_ltrb = [                 (crop_width - image_width) //...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...cessed_images          return BatchFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors) ...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `preprocess`

Occurrences: 2

Context: ...).__init__(**kwargs)      @auto_docstring     def preprocess(self, images: ImageInput, **kwargs: Unpack[PoolFo...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `processed_images`

Occurrences: 5

Context: ...d_images_grouped[shape] = stacked_images          processed_images = reorder_images(processed_images_grouped, groupe...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         processed_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...   get_image_size_for_max_height_width, ) from ...processing_utils import Unpack from ...utils import (     TensorTy...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `reorder_images`

Occurrences: 3

Context: ...with_aspect_ratio,     group_images_by_shape,     reorder_images, ) from ...image_utils import (     IMAGENET_DEFA...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...e and normalize             stacked_images = self.rescale_and_normalize(                 stacked_images, do_rescale, resc...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...size: SizeDict,         do_rescale: bool,         rescale_factor: float,         do_normalize: bool,         image...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `resize`

Occurrences: 6

Context: ...urn super().preprocess(images, **kwargs)      def resize(         self,         image: "torch.Tensor",    ...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `resized_images`

Occurrences: 2

Context: ...ed_images_grouped[shape] = stacked_images         resized_images = reorder_images(resized_images_grouped, grouped_...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `resized_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         resized_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...        disable_grouping: Optional[bool],         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `scale_size`

Occurrences: 4

Context: ...           if size.shortest_edge:                 scale_size = int(size.shortest_edge / crop_pct)             ...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `shortest_edge`

Occurrences: 10

Context: ...    image_std = IMAGENET_DEFAULT_STD     size = {"shortest_edge": 224}     default_to_square = False     crop_siz...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `stacked_images`

Occurrences: 10

Context: ...   resized_images_grouped = {}         for shape, stacked_images in grouped_images.items():             if do_resi...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...hFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors)   __all__ = ["PoolFormerImageProc...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `torch`

Occurrences: 11

Context: ...r."""  from typing import Optional, Union  import torch from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ... typing import Optional, Union  import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...st Image processor class for PoolFormer."""  from typing import Optional, Union  import torch from torchvi...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...    do_rescale = True     do_normalize = True     valid_kwargs = PoolFormerImageProcessorKwargs      def __init_...

[View in documentation](image_processing_poolformer_fast.py_docs.md)

