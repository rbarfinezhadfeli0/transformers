# Keywords: image_processing_layoutlmv2.py

**File**: `src/transformers/models/layoutlmv2/image_processing_layoutlmv2.py`
**Keywords extracted**: 74

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transf...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import fl...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `ChannelDimension`

Occurrences: 19

Context: ...at, to_pil_image from ...image_utils import (     ChannelDimension,     ImageInput,     PILImageResampling,     infe...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ......image_utils import (     ChannelDimension,     ImageInput,     PILImageResampling,     infer_channel_dimens...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...cess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import (     TensorType,     filter...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `LayoutLMv2ImageProcessor`

Occurrences: 2

Context: ...zed_boxes   @requires(backends=("vision",)) class LayoutLMv2ImageProcessor(BaseImageProcessor):     r"""     Constructs a La...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `LayoutLMv2ImageProcessorKwargs`

Occurrences: 2

Context: ...ct  logger = logging.get_logger(__name__)   class LayoutLMv2ImageProcessorKwargs(ImagesKwargs, total=False):     r"""     apply_oc...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `Optional`

Occurrences: 19

Context: ...ssor class for LayoutLMv2."""  from typing import Optional, Union  import numpy as np  from ...image_process...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ...ls import ImagesKwargs from ...utils import (     TensorType,     filter_out_non_signature_kwargs,     is_pyte...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...in size or "width" not in size:             raise ValueError(f"The `size` dictionary must contain the keys `he...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._kwargs = LayoutLMv2ImageProcessorKwargs      def __init__(         self,         do_resize: bool = True,   ...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `actual_box`

Occurrences: 2

Context: ...y, w, h in zip(left, top, width, height):         actual_box = [x, y, x + w, y + h]         actual_boxes.appen...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `actual_boxes`

Occurrences: 3

Context: ...to (left, top, left+width, top+height) format     actual_boxes = []     for x, y, w, h in zip(left, top, width, ...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `apply_ocr`

Occurrences: 17

Context: ...orKwargs(ImagesKwargs, total=False):     r"""     apply_ocr (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `apply_tesseract`

Occurrences: 2

Context: ...       int(1000 * (box[3] / height)),     ]   def apply_tesseract(     image: np.ndarray,     lang: Optional[str], ...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `boxes_batch`

Occurrences: 3

Context: ...seract")             words_batch = []             boxes_batch = []             for image in images:            ...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `channels_first`

Occurrences: 2

Context: ...image is used. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `channels_last`

Occurrences: 2

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `data_format`

Occurrences: 7

Context: ...Resampling = PILImageResampling.BILINEAR,         data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `do_resize`

Occurrences: 16

Context: ... a LayoutLMv2 image processor.      Args:         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 2

Context: ...Kwargs from ...utils import (     TensorType,     filter_out_non_signature_kwargs,     is_pytesseract_available,     is_vision_avai...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `flip_channel_order`

Occurrences: 2

Context: ...re, get_size_dict from ...image_transforms import flip_channel_order, resize, to_channel_dimension_format, to_pil_imag...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...lable():     import pytesseract  logger = logging.get_logger(__name__)   class LayoutLMv2ImageProcessorKwargs(...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `get_size_dict`

Occurrences: 4

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import flip_channel_orde...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `image_height`

Occurrences: 2

Context: ...t_data_format=input_data_format)     image_width, image_height = pil_image.size     data = pytesseract.image_to_...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `image_processing_vit`

Occurrences: 1

Context: ...config      # Copied from transformers.models.vit.image_processing_vit.ViTImageProcessor.resize     def resize(         ...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `image_to_data`

Occurrences: 1

Context: ...ge_height = pil_image.size     data = pytesseract.image_to_data(pil_image, lang=lang, output_type="dict", config=...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ageProcessor, BatchFeature, get_size_dict from ...image_transforms import flip_channel_order, resize, to_channel_dim...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...to_channel_dimension_format, to_pil_image from ...image_utils import (     ChannelDimension,     ImageInput,   ...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `image_width`

Occurrences: 2

Context: ...e(image, input_data_format=input_data_format)     image_width, image_height = pil_image.size     data = pytesse...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...  logging,     requires_backends, ) from ...utils.import_utils import requires   if is_vision_available():     i...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 2

Context: ...sion,     ImageInput,     PILImageResampling,     infer_channel_dimension_format,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...  to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format) for image in images         ] ...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `input_data_format`

Occurrences: 17

Context: ...,     tesseract_config: Optional[str] = None,     input_data_format: Optional[Union[str, ChannelDimension]] = None, )...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `irrelevant_indices`

Occurrences: 6

Context: ...ter empty words and corresponding coordinates     irrelevant_indices = [idx for idx, word in enumerate(words) if not w...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `is_pytesseract_available`

Occurrences: 2

Context: ...sorType,     filter_out_non_signature_kwargs,     is_pytesseract_available,     is_vision_available,     logging,     requir...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...gnature_kwargs,     is_pytesseract_available,     is_vision_available,     logging,     requires_backends, ) from ...ut...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...sampling,     infer_channel_dimension_format,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ... `tesseract_config` in `preprocess`.     """      model_input_names = ["pixel_values"]     valid_kwargs = LayoutLMv2I...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `normalize_box`

Occurrences: 2

Context: ...al[str]     tesseract_config: Optional[str]   def normalize_box(box, width, height):     return [         int(100...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `normalized_boxes`

Occurrences: 4

Context: ...      # finally, normalize the bounding boxes     normalized_boxes = []     for box in actual_boxes:         normali...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                 - `"chann...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...2."""  from typing import Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `ocr_lang`

Occurrences: 16

Context: ...ly_ocr` parameter in the `preprocess` method.     ocr_lang (`str`, *optional*):         The language, specif...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `output_size`

Occurrences: 2

Context: ...`height` and `width`. Got {size.keys()}")         output_size = (size["height"], size["width"])         return ...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `output_type`

Occurrences: 1

Context: ...= pytesseract.image_to_data(pil_image, lang=lang, output_type="dict", config=tesseract_config)     words, left,...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `pil_image`

Occurrences: 3

Context: ...t_config is not None else ""      # apply OCR     pil_image = to_pil_image(image, input_data_format=input_dat...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ... `preprocess`.     """      model_input_names = ["pixel_values"]     valid_kwargs = LayoutLMv2ImageProcessorKwar...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `preprocess`

Occurrences: 11

Context: ...dden by         the `apply_ocr` parameter in the `preprocess` method.     ocr_lang (`str`, *optional*):       ...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ges,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import (     Te...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `pytesseract`

Occurrences: 3

Context: ...endency if is_pytesseract_available():     import pytesseract  logger = logging.get_logger(__name__)   class La...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `requires`

Occurrences: 3

Context: ...res_backends, ) from ...utils.import_utils import requires   if is_vision_available():     import PIL  # sof...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...ilable,     is_vision_available,     logging,     requires_backends, ) from ...utils.import_utils import requires   i...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `resize`

Occurrences: 8

Context: ...om ...image_transforms import flip_channel_order, resize, to_channel_dimension_format, to_pil_image from ....

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...  tesseract_config: Optional[str] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...ata = BatchFeature(data={"pixel_values": images}, tensor_type=return_tensors)          if apply_ocr:           ...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `tesseract_config`

Occurrences: 21

Context: ...r_lang` parameter in the `preprocess` method.     tesseract_config (`str`, *optional*):         Any additional custo...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 2

Context: ...age_transforms import flip_channel_order, resize, to_channel_dimension_format, to_pil_image from ...image_utils import (     Ch...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...mension_format,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `to_pil_image`

Occurrences: 2

Context: ...annel_order, resize, to_channel_dimension_format, to_pil_image from ...image_utils import (     ChannelDimension...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `transformers.models.vit.image_processing_vit.ViTImageProcessor.resize`

Occurrences: 1

Context: ...ract_config = tesseract_config      # Copied from transformers.models.vit.image_processing_vit.ViTImageProcessor.resize     def resize(         self,         image: np.n...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `typing`

Occurrences: 1

Context: ..."""Image processor class for LayoutLMv2."""  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...pro...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ..."""      model_input_names = ["pixel_values"]     valid_kwargs = LayoutLMv2ImageProcessorKwargs      def __init_...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

### `words_batch`

Occurrences: 3

Context: ...equires_backends(self, "pytesseract")             words_batch = []             boxes_batch = []             for...

[View in documentation](image_processing_layoutlmv2.py_docs.md)

