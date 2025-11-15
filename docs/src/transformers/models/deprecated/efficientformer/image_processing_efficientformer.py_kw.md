# Keywords: image_processing_efficientformer.py

**File**: `src/transformers/models/deprecated/efficientformer/image_processing_efficientformer.py`
**Keywords extracted**: 60

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...mpy as np  from ....image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ....image_trans...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ....image_transforms import (...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `ChannelDimension`

Occurrences: 18

Context: ...GENET_DEFAULT_MEAN,     IMAGENET_DEFAULT_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     infe...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `EfficientFormer`

Occurrences: 2

Context: ...s under the License. """Image processor class for EfficientFormer."""  from typing import Optional, Union  import n...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `EfficientFormerImageProcessor`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class EfficientFormerImageProcessor(BaseImageProcessor):     r"""     Constructs a Ef...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ...  IMAGENET_DEFAULT_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     infer_channel_dimens...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `Optional`

Occurrences: 19

Context: ...class for EfficientFormer."""  from typing import Optional, Union  import numpy as np  from ....image_proces...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ...ate_preprocess_arguments, ) from ....utils import TensorType, logging   logger = logging.get_logger(__name__) ...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...], size["width"])         else:             raise ValueError(f"Size must contain 'height' and 'width' keys or ...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...    model_input_names = ["pixel_values"]      def __init__(         self,         do_resize: bool = True,   ...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `captured_kwargs`

Occurrences: 1

Context: ...ct = get_size_dict(size)          validate_kwargs(captured_kwargs=kwargs.keys(), valid_processor_keys=self._valid_p...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `center_crop`

Occurrences: 2

Context: ...         Size of the output image after applying `center_crop`. Can be overridden by `crop_size` in the `prepro...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `channels_first`

Occurrences: 3

Context: ...image is used. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `channels_last`

Occurrences: 3

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `crop_size`

Occurrences: 26

Context: ...hether to center crop the image to the specified `crop_size`. Can be overridden by `do_center_crop` in the   ...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `data_format`

Occurrences: 8

Context: ..._std",             "return_tensors",             "data_format",             "input_data_format",         ]     ...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `default_to_square`

Occurrences: 3

Context: ...224}         crop_size = get_size_dict(crop_size, default_to_square=True, param_name="crop_size")          self.do_re...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `do_center_crop`

Occurrences: 17

Context: ...r in the             `preprocess` method.         do_center_crop (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `do_normalize`

Occurrences: 18

Context: ...r in the             `preprocess` method.         do_normalize:             Whether to normalize the image. Can ...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `do_rescale`

Occurrences: 20

Context: ...` in the `preprocess`             method.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `do_resize`

Occurrences: 17

Context: ...ficientFormer image processor.      Args:         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ils import TensorType, logging   logger = logging.get_logger(__name__)   class EfficientFormerImageProcessor(B...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 3

Context: ..._size_dict from ....image_transforms import (     get_resize_output_image_size,     resize,     to_channel_dimension_format, ) f...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `get_size_dict`

Occurrences: 6

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_size_dict from ....image_transforms import (     get_resize...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `image_mean`

Occurrences: 17

Context: ...r in the `preprocess`             method.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ort Optional, Union  import numpy as np  from ....image_processing_utils import BaseImageProcessor, BatchFeature, get_size...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `image_std`

Occurrences: 17

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...geProcessor, BatchFeature, get_size_dict from ....image_transforms import (     get_resize_output_image_size,     re...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...size,     to_channel_dimension_format, ) from ....image_utils import (     IMAGENET_DEFAULT_MEAN,     IMAGENET_...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 2

Context: ...sion,     ImageInput,     PILImageResampling,     infer_channel_dimension_format,     is_batched,     is_scaled_image,     to_nump...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...  to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format) for image in images         ] ...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `input_data_format`

Occurrences: 20

Context: ...tensors",             "data_format",             "input_data_format",         ]      def resize(         self,       ...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `is_batched`

Occurrences: 2

Context: ...sampling,     infer_channel_dimension_format,     is_batched,     is_scaled_image,     to_numpy_array,     val...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...fer_channel_dimension_format,     is_batched,     is_scaled_image,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `longest_edge`

Occurrences: 1

Context: ...ut_image_size(image, size["shortest_edge"], size["longest_edge"])         elif "height" in size and "width" in s...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...arameter in the `preprocess` method.     """      model_input_names = ["pixel_values"]      def __init__(         sel...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                 - `"chann...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...r."""  from typing import Optional, Union  import numpy as np  from ....image_processing_utils import Bas...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `param_name`

Occurrences: 2

Context: ... get_size_dict(crop_size, default_to_square=True, param_name="crop_size")          self.do_resize = do_resize ...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...ocess` method.     """      model_input_names = ["pixel_values"]      def __init__(         self,         do_res...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `preprocess`

Occurrences: 12

Context: ...e overridden by the `do_resize` parameter in the `preprocess` method.         size (`dict`, *optional*, defaul...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `rescale_factor`

Occurrences: 17

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by the `do_rescale`          ...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `resize`

Occurrences: 7

Context: ...ms import (     get_resize_output_image_size,     resize,     to_channel_dimension_format, ) from ....imag...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...mage_mean",             "image_std",             "return_tensors",             "data_format",             "input_d...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `shortest_edge`

Occurrences: 4

Context: ..."         size = get_size_dict(size)          if "shortest_edge" in size:             size = get_resize_output_im...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `size_dict`

Occurrences: 2

Context: ...= size if size is not None else self.size         size_dict = get_size_dict(size)          validate_kwargs(ca...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...": images}         return BatchFeature(data=data, tensor_type=return_tensors)   __all__ = ["EfficientFormerImag...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 2

Context: ...    get_resize_output_image_size,     resize,     to_channel_dimension_format, ) from ....image_utils import (     IMAGENET_DEF...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ..._format,     is_batched,     is_scaled_image,     to_numpy_array,     valid_images,     validate_kwargs,     valid...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `typing`

Occurrences: 1

Context: ...age processor class for EfficientFormer."""  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...hed,     is_scaled_image,     to_numpy_array,     valid_images,     validate_kwargs,     validate_preprocess_arg...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `valid_processor_keys`

Occurrences: 1

Context: ...   validate_kwargs(captured_kwargs=kwargs.keys(), valid_processor_keys=self._valid_processor_keys)          if not is_ba...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `validate_kwargs`

Occurrences: 2

Context: ..._image,     to_numpy_array,     valid_images,     validate_kwargs,     validate_preprocess_arguments, ) from ....ut...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...array,     valid_images,     validate_kwargs,     validate_preprocess_arguments, ) from ....utils import TensorType, logging   lo...

[View in documentation](image_processing_efficientformer.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...nd is_scaled_image(images[0]):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_efficientformer.py_docs.md)

