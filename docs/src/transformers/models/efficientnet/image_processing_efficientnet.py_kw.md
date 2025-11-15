# Keywords: image_processing_efficientnet.py

**File**: `src/transformers/models/efficientnet/image_processing_efficientnet.py`
**Keywords extracted**: 68

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transf...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import re...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `ChannelDimension`

Occurrences: 26

Context: ...NET_STANDARD_MEAN,     IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     infe...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `EfficientNet`

Occurrences: 2

Context: ...s under the License. """Image processor class for EfficientNet."""  from typing import Optional, Union  import n...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `EfficientNetImageProcessor`

Occurrences: 2

Context: ...escale_offset: bool     include_top: bool   class EfficientNetImageProcessor(BaseImageProcessor):     r"""     Constructs a Ef...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `EfficientNetImageProcessorKwargs`

Occurrences: 2

Context: ...L   logger = logging.get_logger(__name__)   class EfficientNetImageProcessorKwargs(ImagesKwargs, total=False):     """     rescale_o...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ... IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     infer_channel_dimens...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...cess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorType, filter_out_non_s...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `Optional`

Occurrences: 22

Context: ...or class for EfficientNet."""  from typing import Optional, Union  import numpy as np  from ...image_process...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ...ng_utils import ImagesKwargs from ...utils import TensorType, filter_out_non_signature_kwargs, is_vision_avail...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...in size or "width" not in size:             raise ValueError(f"The `size` dictionary must contain the keys `he...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...wargs = EfficientNetImageProcessorKwargs      def __init__(         self,         do_resize: bool = True,   ...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...crop:             images = [                 self.center_crop(image=image, size=crop_size, input_data_format=in...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `channels_first`

Occurrences: 3

Context: ...image is used. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `channels_last`

Occurrences: 3

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `crop_size`

Occurrences: 26

Context: ...rop the image. If the input size is smaller than `crop_size` along any edge, the image             is padded ...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `data_format`

Occurrences: 11

Context: ...eResampling = PILImageResampling.NEAREST,         data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `do_center_crop`

Occurrences: 15

Context: ...overridden by `resample` in `preprocess`.         do_center_crop (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `do_normalize`

Occurrences: 15

Context: ...    parameter in the `preprocess` method.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `do_rescale`

Occurrences: 19

Context: ...or` parameter in the `preprocess` method.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `do_resize`

Occurrences: 16

Context: ... EfficientNet image processor.      Args:         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 2

Context: ...ort ImagesKwargs from ...utils import TensorType, filter_out_non_signature_kwargs, is_vision_available, logging   if is_vision_avai...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...on_available():     import PIL   logger = logging.get_logger(__name__)   class EfficientNetImageProcessorKwarg...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `get_size_dict`

Occurrences: 6

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import rescale, resize, ...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `image_mean`

Occurrences: 16

Context: ...r in the `preprocess`             method.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `image_processing_vit`

Occurrences: 1

Context: ...de_top      # Copied from transformers.models.vit.image_processing_vit.ViTImageProcessor.resize with PILImageResampling....

[View in documentation](image_processing_efficientnet.py_docs.md)

### `image_std`

Occurrences: 17

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ageProcessor, BatchFeature, get_size_dict from ...image_transforms import rescale, resize, to_channel_dimension_form...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...cale, resize, to_channel_dimension_format from ...image_utils import (     IMAGENET_STANDARD_MEAN,     IMAGENET...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `include_top`

Occurrences: 15

Context: ..., scale_range/2] instead of [0, scale_range].     include_top (`bool`, *optional*, defaults to `self.include_to...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 2

Context: ...sion,     ImageInput,     PILImageResampling,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...  to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format) for image in images         ] ...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `input_data_format`

Occurrences: 23

Context: ...nal[Union[str, ChannelDimension]] = None,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...sampling,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...port TensorType, filter_out_non_signature_kwargs, is_vision_available, logging   if is_vision_available():     import P...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `max_range`

Occurrences: 1

Context: ...):         Whether to rescale the image between [-max_range/2, scale_range/2] instead of [0, scale_range].   ...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...s are used for image classification.     """      model_input_names = ["pixel_values"]     valid_kwargs = EfficientNe...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `num_channels`

Occurrences: 8

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                 - `"chann...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...t."""  from typing import Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `output_size`

Occurrences: 2

Context: ...`height` and `width`. Got {size.keys()}")         output_size = (size["height"], size["width"])         return ...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `param_name`

Occurrences: 2

Context: ...289}         crop_size = get_size_dict(crop_size, param_name="crop_size")          self.do_resize = do_resize ...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...lassification.     """      model_input_names = ["pixel_values"]     valid_kwargs = EfficientNetImageProcessorKw...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `preprocess`

Occurrences: 13

Context: ... Can be overridden by             `do_resize` in `preprocess`.         size (`dict[str, int]` *optional*, defa...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ges,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorTy...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `rescale`

Occurrences: 13

Context: ...re, get_size_dict from ...image_transforms import rescale, resize, to_channel_dimension_format from ...imag...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `rescale_factor`

Occurrences: 17

Context: ...verridden by `crop_size` in `preprocess`.         rescale_factor (`int` or `float`, *optional*, defaults to `1/255...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `rescale_offset`

Occurrences: 15

Context: ...sorKwargs(ImagesKwargs, total=False):     """     rescale_offset (`bool`, *optional*, defaults to `self.rescale_of...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `rescaled_image`

Occurrences: 4

Context: ...rovided, it will be inferred.         """         rescaled_image = rescale(             image, scale=scale, data_f...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `resize`

Occurrences: 10

Context: ...ize_dict from ...image_transforms import rescale, resize, to_channel_dimension_format from ...image_utils ...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...      include_top: Optional[bool] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `scale_range`

Occurrences: 8

Context: ...ether to rescale the image between [-max_range/2, scale_range/2] instead of [0, scale_range].     include_top (...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...": images}         return BatchFeature(data=data, tensor_type=return_tensors)   __all__ = ["EfficientNetImagePr...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 2

Context: ... from ...image_transforms import rescale, resize, to_channel_dimension_format from ...image_utils import (     IMAGENET_STANDAR...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...s_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `transformers.models.vit.image_processing_vit.ViTImageProcessor.resize`

Occurrences: 1

Context: ...self.include_top = include_top      # Copied from transformers.models.vit.image_processing_vit.ViTImageProcessor.resize with PILImageResampling.BILINEAR->PILImageResampl...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `typing`

Occurrences: 1

Context: ..."Image processor class for EfficientNet."""  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...pro...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ..."""      model_input_names = ["pixel_values"]     valid_kwargs = EfficientNetImageProcessorKwargs      def __ini...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_efficientnet.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...nd is_scaled_image(images[0]):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_efficientnet.py_docs.md)

