# Keywords: image_processing_layoutlmv2_fast.py

**File**: `src/transformers/models/layoutlmv2/image_processing_layoutlmv2_fast.py`
**Keywords extracted**: 57

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... as F  from ...image_processing_utils_fast import BaseImageProcessorFast, BatchFeature from ...image_transforms import Cha...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `BatchFeature`

Occurrences: 4

Context: ...cessing_utils_fast import BaseImageProcessorFast, BatchFeature from ...image_transforms import ChannelDimension,...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `ChannelDimension`

Occurrences: 2

Context: ...ast, BatchFeature from ...image_transforms import ChannelDimension, group_images_by_shape, reorder_images from ...im...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ..._shape, reorder_images from ...image_utils import ImageInput, PILImageResampling, SizeDict from ...processing_...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 1

Context: ...ize: SizeDict,         interpolation: Optional["F.InterpolationMode"],         apply_ocr: bool,         ocr_lang: Opt...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `LayoutLMv2ImageProcessorFast`

Occurrences: 2

Context: ...ging.get_logger(__name__)   @auto_docstring class LayoutLMv2ImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `LayoutLMv2ImageProcessorKwargs`

Occurrences: 4

Context: ...kends, ) from .image_processing_layoutlmv2 import LayoutLMv2ImageProcessorKwargs, apply_tesseract   logger = logging.get_logger(__...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...ssor class for LayoutLMv2."""  from typing import Optional, Union  import torch from torchvision.transforms....

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `SizeDict`

Occurrences: 2

Context: ...mage_utils import ImageInput, PILImageResampling, SizeDict from ...processing_utils import Unpack from ...ut...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...ng_utils import Unpack from ...utils import (     TensorType,     auto_docstring,     logging,     requires_ba...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...ampling, SizeDict from ...processing_utils import Unpack from ...utils import (     TensorType,     auto_d...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._kwargs = LayoutLMv2ImageProcessorKwargs      def __init__(self, **kwargs: Unpack[LayoutLMv2ImageProcessorKw...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...urn super().preprocess(images, **kwargs)      def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `apply_ocr`

Occurrences: 5

Context: ...   rescale_factor = None     do_resize = True     apply_ocr = True     ocr_lang = None     tesseract_config =...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `apply_tesseract`

Occurrences: 2

Context: ...layoutlmv2 import LayoutLMv2ImageProcessorKwargs, apply_tesseract   logger = logging.get_logger(__name__)   @auto_d...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...Unpack from ...utils import (     TensorType,     auto_docstring,     logging,     requires_backends, ) from .imag...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `boxes_batch`

Occurrences: 3

Context: ...seract")             words_batch = []             boxes_batch = []             for image in images:            ...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `disable_grouping`

Occurrences: 5

Context: ...         tesseract_config: Optional[str],         disable_grouping: Optional[bool],         return_tensors: Optional...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `do_resize`

Occurrences: 4

Context: ... 224, "width": 224}     rescale_factor = None     do_resize = True     apply_ocr = True     ocr_lang = None  ...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `functional`

Occurrences: 1

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils_fast import ...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ocessorKwargs, apply_tesseract   logger = logging.get_logger(__name__)   @auto_docstring class LayoutLMv2Image...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 3

Context: ...from ...image_transforms import ChannelDimension, group_images_by_shape, reorder_images from ...image_utils import ImageI...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `grouped_images`

Occurrences: 4

Context: ...Group images by size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 4

Context: ...size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils_fast import BaseImageProcessorFast, BatchFeature from ...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...port BaseImageProcessorFast, BatchFeature from ...image_transforms import ChannelDimension, group_images_by_shape, r...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...on, group_images_by_shape, reorder_images from ...image_utils import ImageInput, PILImageResampling, SizeDict f...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `input_data_format`

Occurrences: 1

Context: ...         image.cpu(), ocr_lang, tesseract_config, input_data_format=ChannelDimension.FIRST                 )         ...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `is_cuda`

Occurrences: 1

Context: ...    for image in images:                 if image.is_cuda:                     logger.warning_once(        ...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `ocr_lang`

Occurrences: 3

Context: ...one     do_resize = True     apply_ocr = True     ocr_lang = None     tesseract_config = ""     valid_kwargs...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...cessed_images          data = BatchFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors) ...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `preprocess`

Occurrences: 2

Context: ...).__init__(**kwargs)      @auto_docstring     def preprocess(self, images: ImageInput, **kwargs: Unpack[Layout...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `processed_images`

Occurrences: 5

Context: ...d_images_grouped[shape] = stacked_images          processed_images = reorder_images(processed_images_grouped, groupe...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         processed_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ImageInput, PILImageResampling, SizeDict from ...processing_utils import Unpack from ...utils import (     TensorTy...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `reorder_images`

Occurrences: 3

Context: ...s import ChannelDimension, group_images_by_shape, reorder_images from ...image_utils import ImageInput, PILImageRe...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ... TensorType,     auto_docstring,     logging,     requires_backends, ) from .image_processing_layoutlmv2 import Layou...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `rescale_factor`

Occurrences: 1

Context: ...NEAR     size = {"height": 224, "width": 224}     rescale_factor = None     do_resize = True     apply_ocr = True ...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `resized_images`

Occurrences: 2

Context: ...ed_images_grouped[shape] = stacked_images         resized_images = reorder_images(resized_images_grouped, grouped_...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `resized_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         resized_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...        disable_grouping: Optional[bool],         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `stacked_images`

Occurrences: 8

Context: ...   resized_images_grouped = {}         for shape, stacked_images in grouped_images.items():             if do_resi...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...hFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors)          if apply_ocr:           ...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `tesseract_config`

Occurrences: 3

Context: ...True     apply_ocr = True     ocr_lang = None     tesseract_config = ""     valid_kwargs = LayoutLMv2ImageProcessorK...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `torch`

Occurrences: 3

Context: ...2."""  from typing import Optional, Union  import torch from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ... typing import Optional, Union  import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...st Image processor class for LayoutLMv2."""  from typing import Optional, Union  import torch from torchvi...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...    ocr_lang = None     tesseract_config = ""     valid_kwargs = LayoutLMv2ImageProcessorKwargs      def __init_...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...     if image.is_cuda:                     logger.warning_once(                         "apply_ocr can only be p...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

### `words_batch`

Occurrences: 3

Context: ...equires_backends(self, "pytesseract")             words_batch = []             boxes_batch = []             for...

[View in documentation](image_processing_layoutlmv2_fast.py_docs.md)

