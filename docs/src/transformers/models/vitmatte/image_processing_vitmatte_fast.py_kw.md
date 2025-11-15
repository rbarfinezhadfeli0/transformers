# Keywords: image_processing_vitmatte_fast.py

**File**: `src/transformers/models/vitmatte/image_processing_vitmatte_fast.py`
**Keywords extracted**: 64

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... from ...image_processing_utils_fast import (     BaseImageProcessorFast,     group_images_by_shape,     reorder_images, )...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `BatchFeature`

Occurrences: 5

Context: ...ional as F  from ...image_processing_utils import BatchFeature from ...image_processing_utils_fast import (     ...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `ChannelDimension`

Occurrences: 3

Context: ...NET_STANDARD_MEAN,     IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     get_image_size, ) from ...pr...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ... IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     get_image_size, ) from ...processing_utils i...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `Optional`

Occurrences: 13

Context: ...cessor class for ViTMatte."""  from typing import Optional, Union  import torch from torchvision.transforms....

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...ng_utils import Unpack from ...utils import (     TensorType,     auto_docstring,     filter_out_non_signature...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ...get_image_size, ) from ...processing_utils import Unpack from ...utils import (     TensorType,     auto_d...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `VitMatteImageProcessorFast`

Occurrences: 2

Context: ...ging.get_logger(__name__)   @auto_docstring class VitMatteImageProcessorFast(BaseImageProcessorFast):     do_rescale: bool = T...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `VitMatteImageProcessorKwargs`

Occurrences: 5

Context: ...logging, ) from .image_processing_vitmatte import VitMatteImageProcessorKwargs   logger = logging.get_logger(__name__)   @auto_d...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...id_kwargs = VitMatteImageProcessorKwargs      def __init__(self, **kwargs: Unpack[VitMatteImageProcessorKwar...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `_pad_image`

Occurrences: 2

Context: ...lity)         super().__init__(**kwargs)      def _pad_image(         self,         images: torch.Tensor,     ...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `_preprocess`

Occurrences: 2

Context: ...cted_ndims=2, device=device)          return self._preprocess(images, trimaps, **kwargs)      @filter_out_non_s...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `_preprocess_image_like_inputs`

Occurrences: 1

Context: ...().preprocess(images, trimaps, **kwargs)      def _preprocess_image_like_inputs(         self,         images: ImageInput,       ...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...Unpack from ...utils import (     TensorType,     auto_docstring,     filter_out_non_signature_kwargs,     logging...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `channel_dim`

Occurrences: 1

Context: ...""         height, width = get_image_size(images, channel_dim=ChannelDimension.FIRST)          pad_height = 0 i...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `disable_grouping`

Occurrences: 5

Context: ...      size_divisor: Optional[int] = None,         disable_grouping: Optional[bool] = None,         return_tensors: O...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `do_convert_rgb`

Occurrences: 3

Context: ... ImageInput,         trimaps: ImageInput,         do_convert_rgb: bool,         input_data_format: ChannelDimensio...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...  rescale_factor: Union[int, float] = 1 / 255     do_normalize: bool = True     image_mean: Optional[Union[float...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `do_pad`

Occurrences: 3

Context: ...[float, list[float]]] = IMAGENET_STANDARD_STD     do_pad: bool = True     size_divisor: int = 32     valid...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `do_rescale`

Occurrences: 4

Context: ...teImageProcessorFast(BaseImageProcessorFast):     do_rescale: bool = True     rescale_factor: Union[int, float...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `expected_ndims`

Occurrences: 1

Context: ...= self._prepare_image_like_inputs(images=trimaps, expected_ndims=2, device=device)          return self._preproces...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 2

Context: ... import (     TensorType,     auto_docstring,     filter_out_non_signature_kwargs,     logging, ) from .image_processing_vitmatte i...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `functional`

Occurrences: 1

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils import Batch...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `get_image_size`

Occurrences: 2

Context: ...RD_STD,     ChannelDimension,     ImageInput,     get_image_size, ) from ...processing_utils import Unpack from .....

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...t VitMatteImageProcessorKwargs   logger = logging.get_logger(__name__)   @auto_docstring class VitMatteImagePr...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 3

Context: ...ils_fast import (     BaseImageProcessorFast,     group_images_by_shape,     reorder_images, ) from ...image_utils import...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `grouped_images`

Occurrences: 3

Context: ...nsorType]] = None,     ) -> BatchFeature:         grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 2

Context: ...e,     ) -> BatchFeature:         grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `grouped_trimaps`

Occurrences: 2

Context: ...mages, disable_grouping=disable_grouping)         grouped_trimaps, grouped_trimaps_index = group_images_by_shape(tr...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `grouped_trimaps_index`

Occurrences: 1

Context: ...ouping=disable_grouping)         grouped_trimaps, grouped_trimaps_index = group_images_by_shape(trimaps, disable_grouping...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `image_mean`

Occurrences: 4

Context: ...loat] = 1 / 255     do_normalize: bool = True     image_mean: Optional[Union[float, list[float]]] = IMAGENET_S...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils import BatchFeature from ...image_processing_util...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_processing_utils_fast import (     BaseImageProcessorFast,     group_im...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `image_processing_vitmatte`

Occurrences: 1

Context: ...er_out_non_signature_kwargs,     logging, ) from .image_processing_vitmatte import VitMatteImageProcessorKwargs   logger = lo...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `image_std`

Occurrences: 4

Context: ...float, list[float]]] = IMAGENET_STANDARD_MEAN     image_std: Optional[Union[float, list[float]]] = IMAGENET_S...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...up_images_by_shape,     reorder_images, ) from ...image_utils import (     IMAGENET_STANDARD_MEAN,     IMAGENET...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `input_data_format`

Occurrences: 3

Context: ...ImageInput,         do_convert_rgb: bool,         input_data_format: ChannelDimension,         device: Optional[Union...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `pad_height`

Occurrences: 3

Context: ...ges, channel_dim=ChannelDimension.FIRST)          pad_height = 0 if height % size_divisor == 0 else size_divis...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `pad_width`

Occurrences: 3

Context: ...else size_divisor - height % size_divisor         pad_width = 0 if width % size_divisor == 0 else size_diviso...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...cessed_images          return BatchFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors) ...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `preprocess`

Occurrences: 3

Context: ...       return images      @auto_docstring     def preprocess(         self,         images: list["torch.Tensor...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `processed_images`

Occurrences: 5

Context: ...d_images_grouped[shape] = stacked_images          processed_images = reorder_images(processed_images_grouped, groupe...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 3

Context: ...imaps, disable_grouping=disable_grouping)         processed_images_grouped = {}         for shape in grouped_images:        ...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...on,     ImageInput,     get_image_size, ) from ...processing_utils import Unpack from ...utils import (     TensorTy...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `reorder_images`

Occurrences: 2

Context: ...mageProcessorFast,     group_images_by_shape,     reorder_images, ) from ...image_utils import (     IMAGENET_STAN...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 2

Context: ...e and normalize             stacked_images = self.rescale_and_normalize(                 stacked_images, do_rescale, resc...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `rescale_factor`

Occurrences: 4

Context: ...geProcessorFast):     do_rescale: bool = True     rescale_factor: Union[int, float] = 1 / 255     do_normalize: bo...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ... disable_grouping: Optional[bool] = None,         return_tensors: Optional[Union[str, TensorType]] = None,     ) -...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `size_divisibility`

Occurrences: 3

Context: ...k[VitMatteImageProcessorKwargs]) -> None:         size_divisibility = kwargs.pop("size_divisibility", None)         k...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `size_divisor`

Occurrences: 13

Context: ...IMAGENET_STANDARD_STD     do_pad: bool = True     size_divisor: int = 32     valid_kwargs = VitMatteImageProcess...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `stacked_images`

Occurrences: 8

Context: ...         for shape in grouped_images:             stacked_images = grouped_images[shape]             stacked_trima...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `stacked_trimaps`

Occurrences: 4

Context: ...tacked_images = grouped_images[shape]             stacked_trimaps = grouped_trimaps[shape]             # Fused resc...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...hFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors)   __all__ = ["VitMatteImageProces...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `torch`

Occurrences: 12

Context: ...e."""  from typing import Optional, Union  import torch from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ... typing import Optional, Union  import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...Fast Image processor class for ViTMatte."""  from typing import Optional, Union  import torch from torchvi...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...o_pad: bool = True     size_divisor: int = 32     valid_kwargs = VitMatteImageProcessorKwargs      def __init__(...

[View in documentation](image_processing_vitmatte_fast.py_docs.md)

