# Keywords: image_processing_textnet.py

**File**: `src/transformers/models/textnet/image_processing_textnet.py`
**Keywords extracted**: 68

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transf...

[View in documentation](image_processing_textnet.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import ( ...

[View in documentation](image_processing_textnet.py_docs.md)

### `ChannelDimension`

Occurrences: 16

Context: ...GENET_DEFAULT_MEAN,     IMAGENET_DEFAULT_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     infe...

[View in documentation](image_processing_textnet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...g=utf-8 # Copyright 2024 the Fast authors and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_textnet.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ...  IMAGENET_DEFAULT_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     infer_channel_dimens...

[View in documentation](image_processing_textnet.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...cess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorType, is_vision_availa...

[View in documentation](image_processing_textnet.py_docs.md)

### `Optional`

Occurrences: 22

Context: ...ocessor class for TextNet."""  from typing import Optional, Union  import numpy as np  from ...image_process...

[View in documentation](image_processing_textnet.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ...ng_utils import ImagesKwargs from ...utils import TensorType, is_vision_available, logging   logger = logging....

[View in documentation](image_processing_textnet.py_docs.md)

### `TextNet`

Occurrences: 2

Context: ...s under the License. """Image processor class for TextNet."""  from typing import Optional, Union  import n...

[View in documentation](image_processing_textnet.py_docs.md)

### `TextNetImageProcessor`

Occurrences: 2

Context: ...args, total=False):     size_divisor: int   class TextNetImageProcessor(BaseImageProcessor):     r"""     Constructs a Te...

[View in documentation](image_processing_textnet.py_docs.md)

### `TextNetImageProcessorKwargs`

Occurrences: 2

Context: ... if is_vision_available():     import PIL   class TextNetImageProcessorKwargs(ImagesKwargs, total=False):     size_divisor: int...

[View in documentation](image_processing_textnet.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...], size["width"])         else:             raise ValueError("Size must contain either 'shortest_edge' or 'hei...

[View in documentation](image_processing_textnet.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...lid_kwargs = TextNetImageProcessorKwargs      def __init__(         self,         do_resize: bool = True,   ...

[View in documentation](image_processing_textnet.py_docs.md)

### `all_images`

Occurrences: 3

Context: ...nfer_channel_dimension_format(images[0])          all_images = []         for image in images:             if ...

[View in documentation](image_processing_textnet.py_docs.md)

### `captured_kwargs`

Occurrences: 1

Context: ...else self.do_convert_rgb          validate_kwargs(captured_kwargs=kwargs.keys(), valid_processor_keys=self._valid_p...

[View in documentation](image_processing_textnet.py_docs.md)

### `center_crop`

Occurrences: 2

Context: ...         Size of the output image after applying `center_crop`. Can be overridden by `crop_size` in the `prepro...

[View in documentation](image_processing_textnet.py_docs.md)

### `channels_first`

Occurrences: 2

Context: ... output image. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_textnet.py_docs.md)

### `channels_last`

Occurrences: 2

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_textnet.py_docs.md)

### `convert_to_rgb`

Occurrences: 2

Context: ...t_size_dict from ...image_transforms import (     convert_to_rgb,     get_resize_output_image_size,     resize,   ...

[View in documentation](image_processing_textnet.py_docs.md)

### `crop_size`

Occurrences: 27

Context: ...hether to center crop the image to the specified `crop_size`. Can be overridden by `do_center_crop` in the   ...

[View in documentation](image_processing_textnet.py_docs.md)

### `data_format`

Occurrences: 8

Context: ..._rgb",             "return_tensors",             "data_format",             "input_data_format",         ]     ...

[View in documentation](image_processing_textnet.py_docs.md)

### `default_to_square`

Occurrences: 6

Context: ...st_edge": 640}         size = get_size_dict(size, default_to_square=False)         crop_size = crop_size if crop_size...

[View in documentation](image_processing_textnet.py_docs.md)

### `do_center_crop`

Occurrences: 17

Context: ...by `resample` in the `preprocess` method.         do_center_crop (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](image_processing_textnet.py_docs.md)

### `do_convert_rgb`

Occurrences: 13

Context: ...td` parameter in the `preprocess` method.         do_convert_rgb (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_textnet.py_docs.md)

### `do_normalize`

Occurrences: 18

Context: ...` in the `preprocess`             method.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_textnet.py_docs.md)

### `do_rescale`

Occurrences: 20

Context: ...` in the `preprocess`             method.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_textnet.py_docs.md)

### `do_resize`

Occurrences: 17

Context: ...cts a TextNet image processor.      Args:         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_textnet.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..., is_vision_available, logging   logger = logging.get_logger(__name__)  if is_vision_available():     import P...

[View in documentation](image_processing_textnet.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 2

Context: ...image_transforms import (     convert_to_rgb,     get_resize_output_image_size,     resize,     to_channel_dimension_format, ) f...

[View in documentation](image_processing_textnet.py_docs.md)

### `get_size_dict`

Occurrences: 8

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     convert_to_...

[View in documentation](image_processing_textnet.py_docs.md)

### `image_mean`

Occurrences: 17

Context: ...do_normalize` in the `preprocess` method.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_textnet.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size...

[View in documentation](image_processing_textnet.py_docs.md)

### `image_std`

Occurrences: 18

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_textnet.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     convert_to_rgb,     get_resize_outpu...

[View in documentation](image_processing_textnet.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...esize,     to_channel_dimension_format, ) from ...image_utils import (     IMAGENET_DEFAULT_MEAN,     IMAGENET_...

[View in documentation](image_processing_textnet.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 2

Context: ...sion,     ImageInput,     PILImageResampling,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](image_processing_textnet.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...  to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format)             for image in all_i...

[View in documentation](image_processing_textnet.py_docs.md)

### `input_data_format`

Occurrences: 20

Context: ...tensors",             "data_format",             "input_data_format",         ]      def resize(         self,       ...

[View in documentation](image_processing_textnet.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...sampling,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_textnet.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ort ImagesKwargs from ...utils import TensorType, is_vision_available, logging   logger = logging.get_logger(__name__) ...

[View in documentation](image_processing_textnet.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_textnet.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...Whether to convert the image to RGB.     """      model_input_names = ["pixel_values"]     valid_kwargs = TextNetImag...

[View in documentation](image_processing_textnet.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                 - `"chann...

[View in documentation](image_processing_textnet.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...t."""  from typing import Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_textnet.py_docs.md)

### `param_name`

Occurrences: 3

Context: ...224}         crop_size = get_size_dict(crop_size, param_name="crop_size")          self.do_resize = do_resize ...

[View in documentation](image_processing_textnet.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ... image to RGB.     """      model_input_names = ["pixel_values"]     valid_kwargs = TextNetImageProcessorKwargs ...

[View in documentation](image_processing_textnet.py_docs.md)

### `preprocess`

Occurrences: 13

Context: ... be overridden by             `do_resize` in the `preprocess` method.         size (`dict[str, int]` *optional...

[View in documentation](image_processing_textnet.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...rgs,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorTy...

[View in documentation](image_processing_textnet.py_docs.md)

### `rescale_factor`

Occurrences: 17

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by `do_rescale` in           ...

[View in documentation](image_processing_textnet.py_docs.md)

### `resize`

Occurrences: 7

Context: ...ert_to_rgb,     get_resize_output_image_size,     resize,     to_channel_dimension_format, ) from ...image...

[View in documentation](image_processing_textnet.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ..._std",             "do_convert_rgb",             "return_tensors",             "data_format",             "input_d...

[View in documentation](image_processing_textnet.py_docs.md)

### `shortest_edge`

Occurrences: 8

Context: ...size (`dict[str, int]` *optional*, defaults to `{"shortest_edge": 640}`):             Size of the image after res...

[View in documentation](image_processing_textnet.py_docs.md)

### `size_divisor`

Occurrences: 19

Context: ...geProcessorKwargs(ImagesKwargs, total=False):     size_divisor: int   class TextNetImageProcessor(BaseImageProce...

[View in documentation](image_processing_textnet.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...": images}         return BatchFeature(data=data, tensor_type=return_tensors)   __all__ = ["TextNetImageProcess...

[View in documentation](image_processing_textnet.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 2

Context: ...    get_resize_output_image_size,     resize,     to_channel_dimension_format, ) from ...image_utils import (     IMAGENET_DEFA...

[View in documentation](image_processing_textnet.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...s_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_kwargs,     valid...

[View in documentation](image_processing_textnet.py_docs.md)

### `typing`

Occurrences: 1

Context: ...e. """Image processor class for TextNet."""  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](image_processing_textnet.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_kwargs,     validate_preprocess_arg...

[View in documentation](image_processing_textnet.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ..."""      model_input_names = ["pixel_values"]     valid_kwargs = TextNetImageProcessorKwargs      def __init__( ...

[View in documentation](image_processing_textnet.py_docs.md)

### `valid_processor_keys`

Occurrences: 1

Context: ...   validate_kwargs(captured_kwargs=kwargs.keys(), valid_processor_keys=self._valid_processor_keys)          images = mak...

[View in documentation](image_processing_textnet.py_docs.md)

### `validate_kwargs`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_kwargs,     validate_preprocess_arguments, ) from ...pro...

[View in documentation](image_processing_textnet.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...array,     valid_images,     validate_kwargs,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_textnet.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...age(images[0]) and do_rescale:             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_textnet.py_docs.md)

