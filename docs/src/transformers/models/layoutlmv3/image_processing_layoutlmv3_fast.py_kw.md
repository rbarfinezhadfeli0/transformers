# Keywords: image_processing_layoutlmv3_fast.py

**File**: `src/transformers/models/layoutlmv3/image_processing_layoutlmv3_fast.py`
**Keywords extracted**: 66

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... as F  from ...image_processing_utils_fast import BaseImageProcessorFast, BatchFeature from ...image_transforms import Cha...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `BatchFeature`

Occurrences: 4

Context: ...cessing_utils_fast import BaseImageProcessorFast, BatchFeature from ...image_transforms import ChannelDimension,...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `ChannelDimension`

Occurrences: 2

Context: ...ast, BatchFeature from ...image_transforms import ChannelDimension, group_images_by_shape, reorder_images from ...im...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `IMAGENET_STANDARD_MEAN`

Occurrences: 2

Context: ..._shape, reorder_images from ...image_utils import IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_STD, ImageInput, PILImageResam...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...rt IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_STD, ImageInput, PILImageResampling, SizeDict from ...processing_...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 1

Context: ...ize: SizeDict,         interpolation: Optional["F.InterpolationMode"],         do_center_crop: bool,         crop_siz...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `LayoutLMv3ImageProcessorFast`

Occurrences: 2

Context: ...ging.get_logger(__name__)   @auto_docstring class LayoutLMv3ImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `LayoutLMv3ImageProcessorKwargs`

Occurrences: 4

Context: ...kends, ) from .image_processing_layoutlmv3 import LayoutLMv3ImageProcessorKwargs, apply_tesseract   logger = logging.get_logger(__...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `Optional`

Occurrences: 8

Context: ...ssor class for LayoutLMv3."""  from typing import Optional, Union  import torch from torchvision.transforms....

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `SizeDict`

Occurrences: 3

Context: ...NET_STANDARD_STD, ImageInput, PILImageResampling, SizeDict from ...processing_utils import Unpack from ...ut...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...ng_utils import Unpack from ...utils import (     TensorType,     auto_docstring,     logging,     requires_ba...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...ampling, SizeDict from ...processing_utils import Unpack from ...utils import (     TensorType,     auto_d...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._kwargs = LayoutLMv3ImageProcessorKwargs      def __init__(self, **kwargs: Unpack[LayoutLMv3ImageProcessorKw...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...urn super().preprocess(images, **kwargs)      def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `apply_ocr`

Occurrences: 5

Context: ...    do_rescale = True     do_normalize = True     apply_ocr = True     ocr_lang = None     tesseract_config =...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `apply_tesseract`

Occurrences: 2

Context: ...layoutlmv3 import LayoutLMv3ImageProcessorKwargs, apply_tesseract   logger = logging.get_logger(__name__)   @auto_d...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...Unpack from ...utils import (     TensorType,     auto_docstring,     logging,     requires_backends, ) from .imag...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `boxes_batch`

Occurrences: 3

Context: ...seract")             words_batch = []             boxes_batch = []             for image in images:            ...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...enter_crop:                 stacked_images = self.center_crop(stacked_images, crop_size)             # Fused re...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `crop_size`

Occurrences: 2

Context: ...tionMode"],         do_center_crop: bool,         crop_size: SizeDict,         do_rescale: bool,         resc...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `disable_grouping`

Occurrences: 5

Context: ...ensors: Optional[Union[str, TensorType]],         disable_grouping: Optional[bool],         **kwargs,     ) -> Batch...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `do_center_crop`

Occurrences: 2

Context: ...olation: Optional["F.InterpolationMode"],         do_center_crop: bool,         crop_size: SizeDict,         do_re...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...4}     do_resize = True     do_rescale = True     do_normalize = True     apply_ocr = True     ocr_lang = None  ...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...ght": 224, "width": 224}     do_resize = True     do_rescale = True     do_normalize = True     apply_ocr = Tr...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `do_resize`

Occurrences: 4

Context: ..._STD     size = {"height": 224, "width": 224}     do_resize = True     do_rescale = True     do_normalize = T...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `functional`

Occurrences: 1

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils_fast import ...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ocessorKwargs, apply_tesseract   logger = logging.get_logger(__name__)   @auto_docstring class LayoutLMv3Image...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 3

Context: ...from ...image_transforms import ChannelDimension, group_images_by_shape, reorder_images from ...image_utils import IMAGEN...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `grouped_images`

Occurrences: 4

Context: ...Group images by size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 4

Context: ...size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...):     resample = PILImageResampling.BILINEAR     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils_fast import BaseImageProcessorFast, BatchFeature from ...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...INEAR     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET_STANDARD_STD     size = {"height": 224...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...port BaseImageProcessorFast, BatchFeature from ...image_transforms import ChannelDimension, group_images_by_shape, r...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...on, group_images_by_shape, reorder_images from ...image_utils import IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `input_data_format`

Occurrences: 1

Context: ...         image.cpu(), ocr_lang, tesseract_config, input_data_format=ChannelDimension.FIRST                 )         ...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `is_cuda`

Occurrences: 1

Context: ...    for image in images:                 if image.is_cuda:                     logger.warning_once(        ...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `ocr_lang`

Occurrences: 3

Context: ...     do_normalize = True     apply_ocr = True     ocr_lang = None     tesseract_config = ""     valid_kwargs...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...cessed_images          data = BatchFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors) ...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `preprocess`

Occurrences: 2

Context: ...).__init__(**kwargs)      @auto_docstring     def preprocess(self, images: ImageInput, **kwargs: Unpack[Layout...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `processed_images`

Occurrences: 5

Context: ...d_images_grouped[shape] = stacked_images          processed_images = reorder_images(processed_images_grouped, groupe...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         processed_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ImageInput, PILImageResampling, SizeDict from ...processing_utils import Unpack from ...utils import (     TensorTy...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `reorder_images`

Occurrences: 3

Context: ...s import ChannelDimension, group_images_by_shape, reorder_images from ...image_utils import IMAGENET_STANDARD_MEAN...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ... TensorType,     auto_docstring,     logging,     requires_backends, ) from .image_processing_layoutlmv3 import Layou...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...e and normalize             stacked_images = self.rescale_and_normalize(                 stacked_images, do_rescale, resc...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...size: SizeDict,         do_rescale: bool,         rescale_factor: float,         do_normalize: bool,         image...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `resized_images`

Occurrences: 2

Context: ...ed_images_grouped[shape] = stacked_images         resized_images = reorder_images(resized_images_grouped, grouped_...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `resized_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         resized_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...         tesseract_config: Optional[str],         return_tensors: Optional[Union[str, TensorType]],         disabl...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `stacked_images`

Occurrences: 10

Context: ...   resized_images_grouped = {}         for shape, stacked_images in grouped_images.items():             if do_resi...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...hFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors)          if apply_ocr:           ...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `tesseract_config`

Occurrences: 3

Context: ...True     apply_ocr = True     ocr_lang = None     tesseract_config = ""     valid_kwargs = LayoutLMv3ImageProcessorK...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `torch`

Occurrences: 3

Context: ...3."""  from typing import Optional, Union  import torch from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ... typing import Optional, Union  import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...st Image processor class for LayoutLMv3."""  from typing import Optional, Union  import torch from torchvi...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...    ocr_lang = None     tesseract_config = ""     valid_kwargs = LayoutLMv3ImageProcessorKwargs      def __init_...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...     if image.is_cuda:                     logger.warning_once(                         "apply_ocr can only be p...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

### `words_batch`

Occurrences: 3

Context: ...equires_backends(self, "pytesseract")             words_batch = []             boxes_batch = []             for...

[View in documentation](image_processing_layoutlmv3_fast.py_docs.md)

