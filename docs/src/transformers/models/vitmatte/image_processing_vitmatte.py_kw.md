# Keywords: image_processing_vitmatte.py

**File**: `src/transformers/models/vitmatte/image_processing_vitmatte.py`
**Keywords extracted**: 60

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature from ...image_transforms import pad...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature from ...image_transforms import pad, to_channel_d...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `ChannelDimension`

Occurrences: 23

Context: ...NET_STANDARD_MEAN,     IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     get_image_size,     infer_ch...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `ImageInput`

Occurrences: 5

Context: ... IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     get_image_size,     infer_channel_dimension_...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...cess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorType, filter_out_non_s...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `Optional`

Occurrences: 14

Context: ...cessor class for ViTMatte."""  from typing import Optional, Union  import numpy as np  from ...image_process...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ...ng_utils import ImagesKwargs from ...utils import TensorType, filter_out_non_signature_kwargs, logging   logge...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...  if not valid_images(trimaps):             raise ValueError("Invalid trimap type. Must be of type PIL.Image.I...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `VitMatteImageProcessor`

Occurrences: 2

Context: ...args, total=False):     size_divisor: int   class VitMatteImageProcessor(BaseImageProcessor):     r"""     Constructs a Vi...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `VitMatteImageProcessorKwargs`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class VitMatteImageProcessorKwargs(ImagesKwargs, total=False):     size_divisor: int...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...id_kwargs = VitMatteImageProcessorKwargs      def __init__(         self,         do_rescale: bool = True,  ...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `channel_dim`

Occurrences: 1

Context: ...         to_channel_dimension_format(image=image, channel_dim=data_format, input_channel_dim=input_data_format)...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `channels_first`

Occurrences: 4

Context: ... output image. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `channels_last`

Occurrences: 4

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `data_format`

Occurrences: 9

Context: ....ndarray,         size_divisor: int = 32,         data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `do_normalize`

Occurrences: 17

Context: ...r in the             `preprocess` method.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `do_pad`

Occurrences: 14

Context: ...td` parameter in the `preprocess` method.         do_pad (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `do_rescale`

Occurrences: 19

Context: ...ts a ViTMatte image processor.      Args:         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `expand_dims`

Occurrences: 1

Context: ... images = [             np.concatenate([image, np.expand_dims(trimap, axis=axis)], axis=axis)             for i...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `expected_ndims`

Occurrences: 1

Context: ...      trimaps = make_flat_list_of_images(trimaps, expected_ndims=2)          if not valid_images(trimaps):        ...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 2

Context: ...ort ImagesKwargs from ...utils import TensorType, filter_out_non_signature_kwargs, logging   logger = logging.get_logger(__name__) ...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `get_image_size`

Occurrences: 2

Context: ...RD_STD,     ChannelDimension,     ImageInput,     get_image_size,     infer_channel_dimension_format,     is_scale...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._non_signature_kwargs, logging   logger = logging.get_logger(__name__)   class VitMatteImageProcessorKwargs(Im...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `image_mean`

Occurrences: 16

Context: ...r in the `preprocess`             method.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature from ...i...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `image_std`

Occurrences: 16

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...s import BaseImageProcessor, BatchFeature from ...image_transforms import pad, to_channel_dimension_format from ...i...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...s import pad, to_channel_dimension_format from ...image_utils import (     IMAGENET_STANDARD_MEAN,     IMAGENET...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 3

Context: ...imension,     ImageInput,     get_image_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...sion_format(image=image, channel_dim=data_format, input_channel_dim=input_data_format)             for image in image...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `input_data_format`

Occurrences: 22

Context: ...nal[Union[str, ChannelDimension]] = None,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...age_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 3

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...dded to be divisible by this number.     """      model_input_names = ["pixel_values"]     valid_kwargs = VitMatteIma...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `num_channels`

Occurrences: 8

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                 - `"chann...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `numpy`

Occurrences: 4

Context: ...e."""  from typing import Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `pad_height`

Occurrences: 3

Context: ...get_image_size(image, input_data_format)          pad_height = 0 if height % size_divisor == 0 else size_divis...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `pad_image`

Occurrences: 2

Context: ...visibility is not None else size_divisor      def pad_image(         self,         image: np.ndarray,        ...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `pad_width`

Occurrences: 3

Context: ...else size_divisor - height % size_divisor         pad_width = 0 if width % size_divisor == 0 else size_diviso...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...y this number.     """      model_input_names = ["pixel_values"]     valid_kwargs = VitMatteImageProcessorKwargs...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `preprocess`

Occurrences: 9

Context: ...by the `do_rescale`             parameter in the `preprocess` method.         rescale_factor (`int` or `float`...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ges,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorTy...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `rescale_factor`

Occurrences: 17

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by the `do_rescale`          ...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...      size_divisor: Optional[int] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `size_divisibility`

Occurrences: 4

Context: ...td is not None else IMAGENET_STANDARD_STD         size_divisibility = kwargs.get("size_divisibility")         self.si...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `size_divisor`

Occurrences: 23

Context: ...geProcessorKwargs(ImagesKwargs, total=False):     size_divisor: int   class VitMatteImageProcessor(BaseImageProc...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...": images}         return BatchFeature(data=data, tensor_type=return_tensors)   __all__ = ["VitMatteImageProces...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 3

Context: ...BatchFeature from ...image_transforms import pad, to_channel_dimension_format from ...image_utils import (     IMAGENET_STANDAR...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `to_numpy_array`

Occurrences: 3

Context: ...s_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `typing`

Occurrences: 1

Context: .... """Image processor class for ViTMatte."""  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `valid_images`

Occurrences: 3

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...pro...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ..."""      model_input_names = ["pixel_values"]     valid_kwargs = VitMatteImageProcessorKwargs      def __init__(...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_vitmatte.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...nd is_scaled_image(images[0]):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_vitmatte.py_docs.md)

