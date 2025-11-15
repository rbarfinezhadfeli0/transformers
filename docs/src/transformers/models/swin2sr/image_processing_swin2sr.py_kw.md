# Keywords: image_processing_swin2sr.py

**File**: `src/transformers/models/swin2sr/image_processing_swin2sr.py`
**Keywords extracted**: 56

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature from ...image_transforms import get...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature from ...image_transforms import get_image_size, p...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `ChannelDimension`

Occurrences: 20

Context: ...dimension_format from ...image_utils import (     ChannelDimension,     ImageInput,     infer_channel_dimension_form...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ......image_utils import (     ChannelDimension,     ImageInput,     infer_channel_dimension_format,     is_scale...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...cess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorType, filter_out_non_s...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `Optional`

Occurrences: 9

Context: ...ocessor class for Swin2SR."""  from typing import Optional, Union  import numpy as np  from ...image_process...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `Swin2SRImageProcessor`

Occurrences: 2

Context: ...args, total=False):     size_divisor: int   class Swin2SRImageProcessor(BaseImageProcessor):     r"""     Constructs a Sw...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `Swin2SRImageProcessorKwargs`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class Swin2SRImageProcessorKwargs(ImagesKwargs, total=False):     size_divisor: int...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ...ng_utils import ImagesKwargs from ...utils import TensorType, filter_out_non_signature_kwargs, logging   logge...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...   if not valid_images(images):             raise ValueError("Invalid image type. Must be of type PIL.Image.Im...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...lid_kwargs = Swin2SRImageProcessorKwargs      def __init__(         self,         do_rescale: bool = True,  ...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `channels_first`

Occurrences: 4

Context: ...image is used. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `channels_last`

Occurrences: 4

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `data_format`

Occurrences: 7

Context: ...    image: np.ndarray,         size: int,         data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `do_pad`

Occurrences: 10

Context: ...cale_factor: Union[int, float] = 1 / 255,         do_pad: bool = True,         size_divisor: int = 8,     ...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `do_rescale`

Occurrences: 19

Context: ...cts a Swin2SR image processor.      Args:         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 2

Context: ...ort ImagesKwargs from ...utils import TensorType, filter_out_non_signature_kwargs, logging   logger = logging.get_logger(__name__) ...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `get_image_size`

Occurrences: 2

Context: ...sor, BatchFeature from ...image_transforms import get_image_size, pad, to_channel_dimension_format from ...image_u...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._non_signature_kwargs, logging   logger = logging.get_logger(__name__)   class Swin2SRImageProcessorKwargs(Ima...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature from ...i...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...s import BaseImageProcessor, BatchFeature from ...image_transforms import get_image_size, pad, to_channel_dimension_...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ge_size, pad, to_channel_dimension_format from ...image_utils import (     ChannelDimension,     ImageInput,   ...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 2

Context: ...mport (     ChannelDimension,     ImageInput,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...  to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format) for image in images         ] ...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `input_data_format`

Occurrences: 14

Context: ...nal[Union[str, ChannelDimension]] = None,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...ageInput,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...the             `preprocess` method.     """      model_input_names = ["pixel_values"]     valid_kwargs = Swin2SRImag...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `num_channels`

Occurrences: 8

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                 - `"chann...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...R."""  from typing import Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `old_height`

Occurrences: 3

Context: ...p.ndarray`: The padded image.         """         old_height, old_width = get_image_size(image, input_data_for...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `old_width`

Occurrences: 3

Context: ...The padded image.         """         old_height, old_width = get_image_size(image, input_data_format)       ...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `pad_height`

Occurrences: 2

Context: ... get_image_size(image, input_data_format)         pad_height = (old_height // size + 1) * size - old_height   ...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `pad_size`

Occurrences: 3

Context: ...scale_factor         self.do_pad = do_pad         pad_size = kwargs.get("pad_size")         self.size_diviso...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `pad_width`

Occurrences: 2

Context: ...d_height // size + 1) * size - old_height         pad_width = (old_width // size + 1) * size - old_width     ...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...ocess` method.     """      model_input_names = ["pixel_values"]     valid_kwargs = Swin2SRImageProcessorKwargs ...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `preprocess`

Occurrences: 4

Context: ...by the `do_rescale`             parameter in the `preprocess` method.         rescale_factor (`int` or `float`...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ges,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorTy...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `rescale_factor`

Occurrences: 16

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by the `do_rescale`          ...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...      size_divisor: Optional[int] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `size_divisor`

Occurrences: 12

Context: ...geProcessorKwargs(ImagesKwargs, total=False):     size_divisor: int   class Swin2SRImageProcessor(BaseImageProce...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...": images}         return BatchFeature(data=data, tensor_type=return_tensors)   __all__ = ["Swin2SRImageProcess...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 2

Context: ...m ...image_transforms import get_image_size, pad, to_channel_dimension_format from ...image_utils import (     ChannelDimension...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...s_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `typing`

Occurrences: 1

Context: ...e. """Image processor class for Swin2SR."""  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...pro...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ..."""      model_input_names = ["pixel_values"]     valid_kwargs = Swin2SRImageProcessorKwargs      def __init__( ...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...nd is_scaled_image(images[0]):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_swin2sr.py_docs.md)

### `window_size`

Occurrences: 1

Context: ... image to make the height and width divisible by `window_size`.             size_divisor (`int`, *optional*, de...

[View in documentation](image_processing_swin2sr.py_docs.md)

