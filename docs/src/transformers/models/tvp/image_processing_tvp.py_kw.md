# Keywords: image_processing_tvp.py

**File**: `src/transformers/models/tvp/image_processing_tvp.py`
**Keywords extracted**: 85

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transf...

[View in documentation](image_processing_tvp.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import ( ...

[View in documentation](image_processing_tvp.py_docs.md)

### `ChannelDimension`

Occurrences: 24

Context: ...NET_STANDARD_MEAN,     IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     get_...

[View in documentation](image_processing_tvp.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... # Copyright 2023 The Intel AIA Team Authors, and HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_tvp.py_docs.md)

### `ImageInput`

Occurrences: 9

Context: ... IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     get_image_size,     ...

[View in documentation](image_processing_tvp.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...cess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorType, filter_out_non_s...

[View in documentation](image_processing_tvp.py_docs.md)

### `Iterable`

Occurrences: 8

Context: ...or class for TVP."""  from collections.abc import Iterable from typing import Optional, Union  import numpy ...

[View in documentation](image_processing_tvp.py_docs.md)

### `Optional`

Occurrences: 47

Context: ...ollections.abc import Iterable from typing import Optional, Union  import numpy as np  from ...image_process...

[View in documentation](image_processing_tvp.py_docs.md)

### `PaddingMode`

Occurrences: 13

Context: ...t_size_dict from ...image_transforms import (     PaddingMode,     flip_channel_order,     pad,     resize,    ...

[View in documentation](image_processing_tvp.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ...ng_utils import ImagesKwargs from ...utils import TensorType, filter_out_non_signature_kwargs, is_vision_avail...

[View in documentation](image_processing_tvp.py_docs.md)

### `TvpImageProcessor`

Occurrences: 2

Context: ...height), int(new_width))      return size   class TvpImageProcessor(BaseImageProcessor):     r"""     Constructs a Tv...

[View in documentation](image_processing_tvp.py_docs.md)

### `TvpImageProcessorKwargs`

Occurrences: 2

Context: ...L   logger = logging.get_logger(__name__)   class TvpImageProcessorKwargs(ImagesKwargs, total=False):     r"""     do_flip_...

[View in documentation](image_processing_tvp.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...age(videos):         return [[videos]]      raise ValueError(f"Could not make batched video from {videos}")   ...

[View in documentation](image_processing_tvp.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...  valid_kwargs = TvpImageProcessorKwargs      def __init__(         self,         do_resize: bool = True,   ...

[View in documentation](image_processing_tvp.py_docs.md)

### `_preprocess_image`

Occurrences: 2

Context: ...,         )          return padded_image      def _preprocess_image(         self,         image: ImageInput,        ...

[View in documentation](image_processing_tvp.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...      if do_center_crop:             image = self.center_crop(image, size=crop_size, input_data_format=input_da...

[View in documentation](image_processing_tvp.py_docs.md)

### `channel_dim`

Occurrences: 1

Context: ..."""         height, width = get_image_size(image, channel_dim=input_data_format)         max_height = pad_size....

[View in documentation](image_processing_tvp.py_docs.md)

### `channels_first`

Occurrences: 1

Context: ...e input image. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_tvp.py_docs.md)

### `channels_last`

Occurrences: 1

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_tvp.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...cense. """Image processor class for TVP."""  from collections.abc import Iterable from typing import Optional, Unio...

[View in documentation](image_processing_tvp.py_docs.md)

### `constant_values`

Occurrences: 21

Context: ...e channel order of the image from RGB to BGR.     constant_values (`float` or `List[float]`, *optional*):         V...

[View in documentation](image_processing_tvp.py_docs.md)

### `crop_size`

Occurrences: 25

Context: ...hether to center crop the image to the specified `crop_size`. Can be overridden by the `do_center_crop`      ...

[View in documentation](image_processing_tvp.py_docs.md)

### `data_format`

Occurrences: 14

Context: ...Resampling = PILImageResampling.BILINEAR,         data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_tvp.py_docs.md)

### `default_to_square`

Occurrences: 2

Context: ...d.         """         size = get_size_dict(size, default_to_square=False)         if "height" in size and "width" in...

[View in documentation](image_processing_tvp.py_docs.md)

### `do_center_crop`

Occurrences: 17

Context: ...r in the             `preprocess` method.         do_center_crop (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_tvp.py_docs.md)

### `do_centre_crop`

Occurrences: 1

Context: ...enter_crop (`bool`, *optional*, defaults to `self.do_centre_crop`):                 Whether to centre crop the ima...

[View in documentation](image_processing_tvp.py_docs.md)

### `do_flip_channel_order`

Occurrences: 18

Context: ...orKwargs(ImagesKwargs, total=False):     r"""     do_flip_channel_order (`bool`, *optional*):         Whether to flip the...

[View in documentation](image_processing_tvp.py_docs.md)

### `do_normalize`

Occurrences: 18

Context: ...        Use what kind of mode in padding.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_tvp.py_docs.md)

### `do_pad`

Occurrences: 16

Context: ...r             in the `preprocess` method.         do_pad (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_tvp.py_docs.md)

### `do_rescale`

Occurrences: 19

Context: ...r in the             `preprocess` method.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_tvp.py_docs.md)

### `do_resize`

Occurrences: 19

Context: ...structs a Tvp image processor.      Args:         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_tvp.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 2

Context: ...ort ImagesKwargs from ...utils import TensorType, filter_out_non_signature_kwargs, is_vision_available, logging   if is_vision_avai...

[View in documentation](image_processing_tvp.py_docs.md)

### `flip_channel_order`

Occurrences: 2

Context: ......image_transforms import (     PaddingMode,     flip_channel_order,     pad,     resize,     to_channel_dimension_fo...

[View in documentation](image_processing_tvp.py_docs.md)

### `get_image_size`

Occurrences: 3

Context: ...sion,     ImageInput,     PILImageResampling,     get_image_size,     is_valid_image,     to_numpy_array,     vali...

[View in documentation](image_processing_tvp.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...on_available():     import PIL   logger = logging.get_logger(__name__)   class TvpImageProcessorKwargs(ImagesK...

[View in documentation](image_processing_tvp.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 2

Context: ...ould not make batched video from {videos}")   def get_resize_output_image_size(     input_image: np.ndarray,     max_size: int =...

[View in documentation](image_processing_tvp.py_docs.md)

### `get_size_dict`

Occurrences: 4

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     PaddingMode...

[View in documentation](image_processing_tvp.py_docs.md)

### `image_mean`

Occurrences: 19

Context: ...    parameter in the `preprocess` method.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_tvp.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size...

[View in documentation](image_processing_tvp.py_docs.md)

### `image_processing_vivit`

Occurrences: 1

Context: ...al[str]   # Copied from transformers.models.vivit.image_processing_vivit.make_batched def make_batched(videos) -> list[lis...

[View in documentation](image_processing_tvp.py_docs.md)

### `image_std`

Occurrences: 19

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_tvp.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     PaddingMode,     flip_channel_order,...

[View in documentation](image_processing_tvp.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...esize,     to_channel_dimension_format, ) from ...image_utils import (     IMAGENET_STANDARD_MEAN,     IMAGENET...

[View in documentation](image_processing_tvp.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...= to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format)          return image      @fi...

[View in documentation](image_processing_tvp.py_docs.md)

### `input_data_format`

Occurrences: 30

Context: ...t_image: np.ndarray,     max_size: int = 448,     input_data_format: Optional[Union[str, ChannelDimension]] = None, )...

[View in documentation](image_processing_tvp.py_docs.md)

### `input_image`

Occurrences: 2

Context: ...videos}")   def get_resize_output_image_size(     input_image: np.ndarray,     max_size: int = 448,     input_d...

[View in documentation](image_processing_tvp.py_docs.md)

### `is_valid_image`

Occurrences: 4

Context: ...,     PILImageResampling,     get_image_size,     is_valid_image,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_tvp.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...port TensorType, filter_out_non_signature_kwargs, is_vision_available, logging   if is_vision_available():     import P...

[View in documentation](image_processing_tvp.py_docs.md)

### `longest_edge`

Occurrences: 7

Context: ...size (`dict[str, int]` *optional*, defaults to `{"longest_edge": 448}`):             Size of the output image af...

[View in documentation](image_processing_tvp.py_docs.md)

### `make_batched`

Occurrences: 3

Context: ... transformers.models.vivit.image_processing_vivit.make_batched def make_batched(videos) -> list[list[ImageInput]...

[View in documentation](image_processing_tvp.py_docs.md)

### `max_height`

Occurrences: 2

Context: ...ize(image, channel_dim=input_data_format)         max_height = pad_size.get("height", height)         max_widt...

[View in documentation](image_processing_tvp.py_docs.md)

### `max_size`

Occurrences: 3

Context: ...tput_image_size(     input_image: np.ndarray,     max_size: int = 448,     input_data_format: Optional[Union...

[View in documentation](image_processing_tvp.py_docs.md)

### `max_width`

Occurrences: 2

Context: ...x_height = pad_size.get("height", height)         max_width = pad_size.get("width", width)          pad_right...

[View in documentation](image_processing_tvp.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...arameter in the `preprocess` method.     """      model_input_names = ["pixel_values"]     valid_kwargs = TvpImagePro...

[View in documentation](image_processing_tvp.py_docs.md)

### `new_height`

Occurrences: 4

Context: ...dth:         ratio = width * 1.0 / height         new_height = max_size         new_width = new_height * ratio...

[View in documentation](image_processing_tvp.py_docs.md)

### `new_width`

Occurrences: 4

Context: ....0 / height         new_height = max_size         new_width = new_height * ratio     else:         ratio = he...

[View in documentation](image_processing_tvp.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...            - `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                     - `Ch...

[View in documentation](image_processing_tvp.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...erable from typing import Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_tvp.py_docs.md)

### `output_size`

Occurrences: 3

Context: ..."height" in size and "width" in size:             output_size = (size["height"], size["width"])         elif "l...

[View in documentation](image_processing_tvp.py_docs.md)

### `pad_bottom`

Occurrences: 3

Context: ... pad_size.get("width", width)          pad_right, pad_bottom = max_width - width, max_height - height         ...

[View in documentation](image_processing_tvp.py_docs.md)

### `pad_image`

Occurrences: 2

Context: ..._format,             **kwargs,         )      def pad_image(         self,         image: np.ndarray,        ...

[View in documentation](image_processing_tvp.py_docs.md)

### `pad_mode`

Occurrences: 21

Context: ...        Value used to fill the padding area when `pad_mode` is `'constant'`.     pad_mode (`str`, *optional*...

[View in documentation](image_processing_tvp.py_docs.md)

### `pad_right`

Occurrences: 3

Context: ...max_width = pad_size.get("width", width)          pad_right, pad_bottom = max_width - width, max_height - hei...

[View in documentation](image_processing_tvp.py_docs.md)

### `pad_size`

Occurrences: 24

Context: ...ad` parameter in the `preprocess` method.         pad_size (`dict[str, int]`, *optional*, defaults to `{"hei...

[View in documentation](image_processing_tvp.py_docs.md)

### `padded_image`

Occurrences: 2

Context: ...dding = ((0, pad_bottom), (0, pad_right))         padded_image = pad(             image,             padding,   ...

[View in documentation](image_processing_tvp.py_docs.md)

### `param_name`

Occurrences: 1

Context: ...size         crop_size = get_size_dict(crop_size, param_name="crop_size")          if not valid_images(videos)...

[View in documentation](image_processing_tvp.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...ocess` method.     """      model_input_names = ["pixel_values"]     valid_kwargs = TvpImageProcessorKwargs     ...

[View in documentation](image_processing_tvp.py_docs.md)

### `preprocess`

Occurrences: 17

Context: ... by the             `do_resize` parameter in the `preprocess` method.         size (`dict[str, int]` *optional...

[View in documentation](image_processing_tvp.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ges,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorTy...

[View in documentation](image_processing_tvp.py_docs.md)

### `rescale_factor`

Occurrences: 19

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by the `do_rescale`          ...

[View in documentation](image_processing_tvp.py_docs.md)

### `resize`

Occurrences: 8

Context: ...PaddingMode,     flip_channel_order,     pad,     resize,     to_channel_dimension_format, ) from ...image...

[View in documentation](image_processing_tvp.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...tional[Union[float, list[float]]] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_tvp.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...": videos}         return BatchFeature(data=data, tensor_type=return_tensors)   __all__ = ["TvpImageProcessor"]...

[View in documentation](image_processing_tvp.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 2

Context: ...     flip_channel_order,     pad,     resize,     to_channel_dimension_format, ) from ...image_utils import (     IMAGENET_STAN...

[View in documentation](image_processing_tvp.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...ling,     get_image_size,     is_valid_image,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_tvp.py_docs.md)

### `transformers.models.vivit.image_processing_vivit.make_batched`

Occurrences: 1

Context: ...at]]]     pad_mode: Optional[str]   # Copied from transformers.models.vivit.image_processing_vivit.make_batched def make_batched(videos) -> list[list[ImageInput]...

[View in documentation](image_processing_tvp.py_docs.md)

### `typing`

Occurrences: 1

Context: ...VP."""  from collections.abc import Iterable from typing import Optional, Union  import numpy as np  from ...

[View in documentation](image_processing_tvp.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...size,     is_valid_image,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...pro...

[View in documentation](image_processing_tvp.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ..."""      model_input_names = ["pixel_values"]     valid_kwargs = TvpImageProcessorKwargs      def __init__(     ...

[View in documentation](image_processing_tvp.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ..._image,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_tvp.py_docs.md)

