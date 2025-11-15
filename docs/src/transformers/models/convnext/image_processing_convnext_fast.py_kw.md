# Keywords: image_processing_convnext_fast.py

**File**: `src/transformers/models/convnext/image_processing_convnext_fast.py`
**Keywords extracted**: 65

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... from ...image_processing_utils_fast import (     BaseImageProcessorFast,     group_images_by_shape,     reorder_images, )...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `BatchFeature`

Occurrences: 4

Context: ...ional as F  from ...image_processing_utils import BatchFeature from ...image_processing_utils_fast import (     ...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `ChannelDimension`

Occurrences: 2

Context: ...NET_STANDARD_MEAN,     IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling, ) from ....

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `ConvNextImageProcessorFast`

Occurrences: 2

Context: ...vNextImageProcessorKwargs   @auto_docstring class ConvNextImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `ConvNextImageProcessorKwargs`

Occurrences: 4

Context: ...cstring, ) from .image_processing_convnext import ConvNextImageProcessorKwargs   @auto_docstring class ConvNextImageProcessorFas...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ... IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling, ) from ...processing_uti...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 1

Context: ...op_pct: float,         interpolation: Optional["F.InterpolationMode"],         do_center_crop: bool,         crop_siz...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...cessor class for ConvNeXT."""  from typing import Optional, Union  import torch from torchvision.transforms....

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...ng_utils import Unpack from ...utils import (     TensorType,     auto_docstring, ) from .image_processing_con...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...mageResampling, ) from ...processing_utils import Unpack from ...utils import (     TensorType,     auto_d...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...     if not size.shortest_edge:             raise ValueError(f"Size dictionary must contain 'shortest_edge' ke...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...id_kwargs = ConvNextImageProcessorKwargs      def __init__(self, **kwargs: Unpack[ConvNextImageProcessorKwar...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...                 **kwargs,             )      def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...Unpack from ...utils import (     TensorType,     auto_docstring, ) from .image_processing_convnext import ConvNex...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `center_crop`

Occurrences: 2

Context: ...hortest_edge, shortest_edge)             return F.center_crop(                 image,                 (shortest...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `crop_pct`

Occurrences: 9

Context: ...    do_rescale = True     do_normalize = True     crop_pct = 224 / 256     valid_kwargs = ConvNextImageProce...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `crop_size`

Occurrences: 2

Context: ...tionMode"],         do_center_crop: bool,         crop_size: int,         do_rescale: bool,         rescale_f...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `default_to_square`

Occurrences: 2

Context: ...TANDARD_STD     size = {"shortest_edge": 384}     default_to_square = False     do_resize = True     do_rescale = Tru...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `disable_grouping`

Occurrences: 5

Context: ...std: Optional[Union[float, list[float]]],         disable_grouping: Optional[bool],         return_tensors: Optional...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `do_center_crop`

Occurrences: 2

Context: ...olation: Optional["F.InterpolationMode"],         do_center_crop: bool,         crop_size: int,         do_rescale...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...se     do_resize = True     do_rescale = True     do_normalize = True     crop_pct = 224 / 256     valid_kwargs ...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...efault_to_square = False     do_resize = True     do_rescale = True     do_normalize = True     crop_pct = 224...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `do_resize`

Occurrences: 4

Context: ...est_edge": 384}     default_to_square = False     do_resize = True     do_rescale = True     do_normalize = T...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `functional`

Occurrences: 1

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils import Batch...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 2

Context: ...reorder_images, ) from ...image_transforms import get_resize_output_image_size from ...image_utils import (     IMAGENET_STANDAR...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 3

Context: ...ils_fast import (     BaseImageProcessorFast,     group_images_by_shape,     reorder_images, ) from ...image_transforms i...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `grouped_images`

Occurrences: 4

Context: ...Group images by size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 4

Context: ...size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...):     resample = PILImageResampling.BILINEAR     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `image_processing_convnext`

Occurrences: 1

Context: ...ort (     TensorType,     auto_docstring, ) from .image_processing_convnext import ConvNextImageProcessorKwargs   @auto_docst...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils import BatchFeature from ...image_processing_util...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_processing_utils_fast import (     BaseImageProcessorFast,     group_im...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...INEAR     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET_STANDARD_STD     size = {"shortest_edg...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...up_images_by_shape,     reorder_images, ) from ...image_transforms import get_resize_output_image_size from ...image...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...forms import get_resize_output_image_size from ...image_utils import (     IMAGENET_STANDARD_MEAN,     IMAGENET...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `input_data_format`

Occurrences: 1

Context: ...ze=resize_shortest_edge, default_to_square=False, input_data_format=ChannelDimension.FIRST             )             ...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...cessed_images          return BatchFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors) ...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `preprocess`

Occurrences: 2

Context: ...).__init__(**kwargs)      @auto_docstring     def preprocess(self, images: ImageInput, **kwargs: Unpack[ConvNe...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `processed_images`

Occurrences: 5

Context: ...d_images_grouped[shape] = stacked_images          processed_images = reorder_images(processed_images_grouped, groupe...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         processed_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...    ImageInput,     PILImageResampling, ) from ...processing_utils import Unpack from ...utils import (     TensorTy...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `reorder_images`

Occurrences: 3

Context: ...mageProcessorFast,     group_images_by_shape,     reorder_images, ) from ...image_transforms import get_resize_out...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...e and normalize             stacked_images = self.rescale_and_normalize(                 stacked_images, do_rescale, resc...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...crop_size: int,         do_rescale: bool,         rescale_factor: float,         do_normalize: bool,         image...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `resize`

Occurrences: 6

Context: ...urn super().preprocess(images, **kwargs)      def resize(         self,         image: "torch.Tensor",    ...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `resize_shortest_edge`

Occurrences: 2

Context: ...ortest edge to shortest_edge/crop_pct             resize_shortest_edge = int(shortest_edge / crop_pct)             resiz...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `resize_size`

Occurrences: 2

Context: ..._edge = int(shortest_edge / crop_pct)             resize_size = get_resize_output_image_size(                 i...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `resized_images`

Occurrences: 2

Context: ...ed_images_grouped[shape] = stacked_images         resized_images = reorder_images(resized_images_grouped, grouped_...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `resized_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         resized_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...        disable_grouping: Optional[bool],         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `shortest_edge`

Occurrences: 21

Context: ...   image_std = IMAGENET_STANDARD_STD     size = {"shortest_edge": 384}     default_to_square = False     do_resiz...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `stacked_images`

Occurrences: 10

Context: ...   resized_images_grouped = {}         for shape, stacked_images in grouped_images.items():             if do_resi...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...hFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors)   __all__ = ["ConvNextImageProces...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `torch`

Occurrences: 7

Context: ...T."""  from typing import Optional, Union  import torch from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ... typing import Optional, Union  import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...Fast Image processor class for ConvNeXT."""  from typing import Optional, Union  import torch from torchvi...

[View in documentation](image_processing_convnext_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ... do_normalize = True     crop_pct = 224 / 256     valid_kwargs = ConvNextImageProcessorKwargs      def __init__(...

[View in documentation](image_processing_convnext_fast.py_docs.md)

