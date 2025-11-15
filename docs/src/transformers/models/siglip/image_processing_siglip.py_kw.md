# Keywords: image_processing_siglip.py

**File**: `src/transformers/models/siglip/image_processing_siglip.py`
**Keywords extracted**: 52

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...nal, Union  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transf...

[View in documentation](image_processing_siglip.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import ( ...

[View in documentation](image_processing_siglip.py_docs.md)

### `ChannelDimension`

Occurrences: 12

Context: ...NET_STANDARD_MEAN,     IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     infe...

[View in documentation](image_processing_siglip.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_siglip.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ... IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     infer_channel_dimens...

[View in documentation](image_processing_siglip.py_docs.md)

### `Optional`

Occurrences: 17

Context: ...rocessor class for SigLIP."""  from typing import Optional, Union  from ...image_processing_utils import Bas...

[View in documentation](image_processing_siglip.py_docs.md)

### `SiglipImageProcessor`

Occurrences: 2

Context: ... if is_vision_available():     import PIL   class SiglipImageProcessor(BaseImageProcessor):     r"""     Constructs a Si...

[View in documentation](image_processing_siglip.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ...date_preprocess_arguments, ) from ...utils import TensorType, filter_out_non_signature_kwargs, is_vision_avail...

[View in documentation](image_processing_siglip.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...   if not valid_images(images):             raise ValueError("Invalid image type. Must be of type PIL.Image.Im...

[View in documentation](image_processing_siglip.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...    model_input_names = ["pixel_values"]      def __init__(         self,         do_resize: bool = True,   ...

[View in documentation](image_processing_siglip.py_docs.md)

### `channels_first`

Occurrences: 2

Context: ... output image. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_siglip.py_docs.md)

### `channels_last`

Occurrences: 2

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_siglip.py_docs.md)

### `convert_to_rgb`

Occurrences: 2

Context: ...t_size_dict from ...image_transforms import (     convert_to_rgb,     resize,     to_channel_dimension_format, ) f...

[View in documentation](image_processing_siglip.py_docs.md)

### `data_format`

Occurrences: 3

Context: ... Optional[Union[str, TensorType]] = None,         data_format: Optional[ChannelDimension] = ChannelDimension.FI...

[View in documentation](image_processing_siglip.py_docs.md)

### `default_to_square`

Occurrences: 1

Context: ...    size = get_size_dict(size, param_name="size", default_to_square=False)         resample = resample if resample is...

[View in documentation](image_processing_siglip.py_docs.md)

### `do_convert_rgb`

Occurrences: 12

Context: ...td` parameter in the `preprocess` method.         do_convert_rgb (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_siglip.py_docs.md)

### `do_normalize`

Occurrences: 17

Context: ...` in the `preprocess`             method.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_siglip.py_docs.md)

### `do_rescale`

Occurrences: 19

Context: ...by `resample` in the `preprocess` method.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_siglip.py_docs.md)

### `do_resize`

Occurrences: 16

Context: ...ucts a SigLIP image processor.      Args:         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_siglip.py_docs.md)

### `fetch_images`

Occurrences: 1

Context: ...e else self.do_convert_rgb          images = self.fetch_images(images)         images = make_flat_list_of_images...

[View in documentation](image_processing_siglip.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 2

Context: ...ess_arguments, ) from ...utils import TensorType, filter_out_non_signature_kwargs, is_vision_available, logging   logger = logging....

[View in documentation](image_processing_siglip.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..., is_vision_available, logging   logger = logging.get_logger(__name__)   if is_vision_available():     import ...

[View in documentation](image_processing_siglip.py_docs.md)

### `get_size_dict`

Occurrences: 2

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     convert_to_...

[View in documentation](image_processing_siglip.py_docs.md)

### `image_mean`

Occurrences: 18

Context: ...do_normalize` in the `preprocess` method.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_siglip.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...."""  from typing import Optional, Union  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size...

[View in documentation](image_processing_siglip.py_docs.md)

### `image_std`

Occurrences: 19

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_siglip.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     convert_to_rgb,     resize,     to_c...

[View in documentation](image_processing_siglip.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...esize,     to_channel_dimension_format, ) from ...image_utils import (     IMAGENET_STANDARD_MEAN,     IMAGENET...

[View in documentation](image_processing_siglip.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 2

Context: ...sion,     ImageInput,     PILImageResampling,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](image_processing_siglip.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...  to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format) for image in images         ] ...

[View in documentation](image_processing_siglip.py_docs.md)

### `input_data_format`

Occurrences: 11

Context: ...annelDimension] = ChannelDimension.FIRST,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_siglip.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...sampling,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_siglip.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...port TensorType, filter_out_non_signature_kwargs, is_vision_available, logging   logger = logging.get_logger(__name__) ...

[View in documentation](image_processing_siglip.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_siglip.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...Whether to convert the image to RGB.     """      model_input_names = ["pixel_values"]      def __init__(         sel...

[View in documentation](image_processing_siglip.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                 - `"chann...

[View in documentation](image_processing_siglip.py_docs.md)

### `param_name`

Occurrences: 1

Context: ...else self.size         size = get_size_dict(size, param_name="size", default_to_square=False)         resample...

[View in documentation](image_processing_siglip.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ... image to RGB.     """      model_input_names = ["pixel_values"]      def __init__(         self,         do_res...

[View in documentation](image_processing_siglip.py_docs.md)

### `preprocess`

Occurrences: 11

Context: ... be overridden by             `do_resize` in the `preprocess` method.         size (`dict[str, int]` *optional...

[View in documentation](image_processing_siglip.py_docs.md)

### `rescale_factor`

Occurrences: 16

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by `do_rescale` in           ...

[View in documentation](image_processing_siglip.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...tional[Union[float, list[float]]] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_siglip.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...": images}         return BatchFeature(data=data, tensor_type=return_tensors)   __all__ = ["SiglipImageProcesso...

[View in documentation](image_processing_siglip.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 2

Context: ...orms import (     convert_to_rgb,     resize,     to_channel_dimension_format, ) from ...image_utils import (     IMAGENET_STAN...

[View in documentation](image_processing_siglip.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...s_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_siglip.py_docs.md)

### `typing`

Occurrences: 1

Context: ...se. """Image processor class for SigLIP."""  from typing import Optional, Union  from ...image_processing_...

[View in documentation](image_processing_siglip.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...uti...

[View in documentation](image_processing_siglip.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...utils import TensorType, filter_out_no...

[View in documentation](image_processing_siglip.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...nd is_scaled_image(images[0]):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_siglip.py_docs.md)

