# Keywords: image_processing_vilt.py

**File**: `src/transformers/models/vilt/image_processing_vilt.py`
**Keywords extracted**: 93

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transf...

[View in documentation](image_processing_vilt.py_docs.md)

### `BatchFeature`

Occurrences: 4

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import Pa...

[View in documentation](image_processing_vilt.py_docs.md)

### `ChannelDimension`

Occurrences: 27

Context: ...NET_STANDARD_MEAN,     IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     get_...

[View in documentation](image_processing_vilt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_vilt.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ... IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     get_image_size,     ...

[View in documentation](image_processing_vilt.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...cess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorType, filter_out_non_s...

[View in documentation](image_processing_vilt.py_docs.md)

### `Iterable`

Occurrences: 5

Context: ...r class for Vilt."""  from collections.abc import Iterable from typing import Any, Optional, Union  import n...

[View in documentation](image_processing_vilt.py_docs.md)

### `PaddingMode`

Occurrences: 2

Context: ...re, get_size_dict from ...image_transforms import PaddingMode, pad, resize, to_channel_dimension_format from .....

[View in documentation](image_processing_vilt.py_docs.md)

### `TensorType`

Occurrences: 9

Context: ...ng_utils import ImagesKwargs from ...utils import TensorType, filter_out_non_signature_kwargs, is_vision_avail...

[View in documentation](image_processing_vilt.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...shape for img in images])     else:         raise ValueError(f"Invalid channel dimension format: {input_data_f...

[View in documentation](image_processing_vilt.py_docs.md)

### `ViltImageProcessor`

Occurrences: 2

Context: ...new_width   @requires(backends=("vision",)) class ViltImageProcessor(BaseImageProcessor):     r"""     Constructs a Vi...

[View in documentation](image_processing_vilt.py_docs.md)

### `ViltImageProcessorKwargs`

Occurrences: 2

Context: ...L   logger = logging.get_logger(__name__)   class ViltImageProcessorKwargs(ImagesKwargs, total=False):     size_divisor: int...

[View in documentation](image_processing_vilt.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... valid_kwargs = ViltImageProcessorKwargs      def __init__(         self,         do_resize: bool = True,   ...

[View in documentation](image_processing_vilt.py_docs.md)

### `_pad_image`

Occurrences: 2

Context: ..._format,             **kwargs,         )      def _pad_image(         self,         image: np.ndarray,        ...

[View in documentation](image_processing_vilt.py_docs.md)

### `channel_dim`

Occurrences: 2

Context: ...input_height, input_width = get_image_size(image, channel_dim=input_data_format)     mask = np.zeros(output_siz...

[View in documentation](image_processing_vilt.py_docs.md)

### `channels_first`

Occurrences: 1

Context: ...e input image. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_vilt.py_docs.md)

### `channels_last`

Occurrences: 1

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_vilt.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ense. """Image processor class for Vilt."""  from collections.abc import Iterable from typing import Any, Optional,...

[View in documentation](image_processing_vilt.py_docs.md)

### `constant_values`

Occurrences: 7

Context: ...ay,         output_size: tuple[int, int],         constant_values: Union[float, Iterable[float]] = 0,         data_...

[View in documentation](image_processing_vilt.py_docs.md)

### `data_format`

Occurrences: 15

Context: ...eResampling = PILImageResampling.BICUBIC,         data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_vilt.py_docs.md)

### `default_to_square`

Occurrences: 3

Context: ...st_edge": 384}         size = get_size_dict(size, default_to_square=False)          self.do_resize = do_resize       ...

[View in documentation](image_processing_vilt.py_docs.md)

### `do_normalize`

Occurrences: 18

Context: ...or` parameter in the `preprocess` method.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_vilt.py_docs.md)

### `do_pad`

Occurrences: 13

Context: ...td` parameter in the `preprocess` method.         do_pad (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_vilt.py_docs.md)

### `do_rescale`

Occurrences: 20

Context: ...le` parameter in the `preprocess` method.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_vilt.py_docs.md)

### `do_resize`

Occurrences: 19

Context: ...tructs a ViLT image processor.      Args:         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_vilt.py_docs.md)

### `encoded_outputs`

Occurrences: 3

Context: ... images         ]          if do_pad:             encoded_outputs = self.pad(                 images, return_pixel_...

[View in documentation](image_processing_vilt.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 2

Context: ...ort ImagesKwargs from ...utils import TensorType, filter_out_non_signature_kwargs, is_vision_available, logging from ...utils.impor...

[View in documentation](image_processing_vilt.py_docs.md)

### `get_image_size`

Occurrences: 4

Context: ...sion,     ImageInput,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scale...

[View in documentation](image_processing_vilt.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...on_available():     import PIL   logger = logging.get_logger(__name__)   class ViltImageProcessorKwargs(Images...

[View in documentation](image_processing_vilt.py_docs.md)

### `get_max_height_width`

Occurrences: 2

Context: ...t_height, :input_width] = 1     return mask   def get_max_height_width(     images: list[np.ndarray], input_data_format:...

[View in documentation](image_processing_vilt.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 2

Context: ...ormat}")     return (max_height, max_width)   def get_resize_output_image_size(     input_image: np.ndarray,     shorter: int = ...

[View in documentation](image_processing_vilt.py_docs.md)

### `get_size_dict`

Occurrences: 4

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import PaddingMode, pad,...

[View in documentation](image_processing_vilt.py_docs.md)

### `image_mean`

Occurrences: 17

Context: ...ze` parameter in the `preprocess` method.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_vilt.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...Any, Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size...

[View in documentation](image_processing_vilt.py_docs.md)

### `image_std`

Occurrences: 17

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_vilt.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ageProcessor, BatchFeature, get_size_dict from ...image_transforms import PaddingMode, pad, resize, to_channel_dimen...

[View in documentation](image_processing_vilt.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ... pad, resize, to_channel_dimension_format from ...image_utils import (     IMAGENET_STANDARD_MEAN,     IMAGENET...

[View in documentation](image_processing_vilt.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...wargs, is_vision_available, logging from ...utils.import_utils import requires   if is_vision_available():     i...

[View in documentation](image_processing_vilt.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 3

Context: ...,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](image_processing_vilt.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...  to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format) for image in images         ] ...

[View in documentation](image_processing_vilt.py_docs.md)

### `input_data_format`

Occurrences: 40

Context: ... image: np.ndarray, output_size: tuple[int, int], input_data_format: Optional[Union[str, ChannelDimension]] = None ) ...

[View in documentation](image_processing_vilt.py_docs.md)

### `input_height`

Occurrences: 8

Context: ...             Output size of the mask.     """     input_height, input_width = get_image_size(image, channel_dim=...

[View in documentation](image_processing_vilt.py_docs.md)

### `input_image`

Occurrences: 2

Context: ...ax_width)   def get_resize_output_image_size(     input_image: np.ndarray,     shorter: int = 800,     longer: ...

[View in documentation](image_processing_vilt.py_docs.md)

### `input_width`

Occurrences: 8

Context: ...utput size of the mask.     """     input_height, input_width = get_image_size(image, channel_dim=input_data_fo...

[View in documentation](image_processing_vilt.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...age_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_vilt.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...port TensorType, filter_out_non_signature_kwargs, is_vision_available, logging from ...utils.import_utils import requir...

[View in documentation](image_processing_vilt.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_vilt.py_docs.md)

### `make_pixel_mask`

Occurrences: 2

Context: ...max(values_i) for values_i in zip(*values)]   def make_pixel_mask(     image: np.ndarray, output_size: tuple[int, i...

[View in documentation](image_processing_vilt.py_docs.md)

### `max_across_indices`

Occurrences: 3

Context: ...Kwargs, total=False):     size_divisor: int   def max_across_indices(values: Iterable[Any]) -> list[Any]:     """     ...

[View in documentation](image_processing_vilt.py_docs.md)

### `max_height`

Occurrences: 5

Context: ...data_format == ChannelDimension.FIRST:         _, max_height, max_width = max_across_indices([img.shape for im...

[View in documentation](image_processing_vilt.py_docs.md)

### `max_size`

Occurrences: 3

Context: ...ize(input_image, input_data_format)     min_size, max_size = shorter, longer      scale = min_size / min(inp...

[View in documentation](image_processing_vilt.py_docs.md)

### `max_width`

Occurrences: 5

Context: ...== ChannelDimension.FIRST:         _, max_height, max_width = max_across_indices([img.shape for img in images...

[View in documentation](image_processing_vilt.py_docs.md)

### `min_size`

Occurrences: 4

Context: ...et_image_size(input_image, input_data_format)     min_size, max_size = shorter, longer      scale = min_size...

[View in documentation](image_processing_vilt.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...arameter in the `preprocess` method.     """      model_input_names = ["pixel_values"]     valid_kwargs = ViltImagePr...

[View in documentation](image_processing_vilt.py_docs.md)

### `new_height`

Occurrences: 11

Context: ...idth)      if input_height < input_width:         new_height = min_size         new_width = scale * input_widt...

[View in documentation](image_processing_vilt.py_docs.md)

### `new_width`

Occurrences: 11

Context: ...nput_width:         new_height = min_size         new_width = scale * input_width     else:         new_heigh...

[View in documentation](image_processing_vilt.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...            - `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                     - `Ch...

[View in documentation](image_processing_vilt.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...e from typing import Any, Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_vilt.py_docs.md)

### `output_height`

Occurrences: 2

Context: ...ize(image, channel_dim=input_data_format)         output_height, output_width = output_size          pad_bottom =...

[View in documentation](image_processing_vilt.py_docs.md)

### `output_size`

Occurrences: 8

Context: ...s)]   def make_pixel_mask(     image: np.ndarray, output_size: tuple[int, int], input_data_format: Optional[Uni...

[View in documentation](image_processing_vilt.py_docs.md)

### `output_width`

Occurrences: 2

Context: ...nel_dim=input_data_format)         output_height, output_width = output_size          pad_bottom = output_height...

[View in documentation](image_processing_vilt.py_docs.md)

### `pad_and_return_pixel_mask`

Occurrences: 1

Context: ...ET_STANDARD_STD         self.do_pad = kwargs.pop("pad_and_return_pixel_mask", do_pad)      def resize(         self,         ...

[View in documentation](image_processing_vilt.py_docs.md)

### `pad_bottom`

Occurrences: 2

Context: ...utput_height, output_width = output_size          pad_bottom = output_height - input_height         pad_right ...

[View in documentation](image_processing_vilt.py_docs.md)

### `pad_right`

Occurrences: 2

Context: ...pad_bottom = output_height - input_height         pad_right = output_width - input_width         padding = ((...

[View in documentation](image_processing_vilt.py_docs.md)

### `pad_size`

Occurrences: 3

Context: ...rovided, it will be inferred.         """         pad_size = get_max_height_width(images, input_data_format=...

[View in documentation](image_processing_vilt.py_docs.md)

### `padded_image`

Occurrences: 2

Context: ...dding = ((0, pad_bottom), (0, pad_right))         padded_image = pad(             image,             padding,   ...

[View in documentation](image_processing_vilt.py_docs.md)

### `padded_images`

Occurrences: 2

Context: ...es, input_data_format=input_data_format)          padded_images = [             self._pad_image(                 ...

[View in documentation](image_processing_vilt.py_docs.md)

### `pixel_mask`

Occurrences: 1

Context: ...r image in images             ]             data["pixel_mask"] = masks          return BatchFeature(data=data,...

[View in documentation](image_processing_vilt.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ...ocess` method.     """      model_input_names = ["pixel_values"]     valid_kwargs = ViltImageProcessorKwargs    ...

[View in documentation](image_processing_vilt.py_docs.md)

### `preprocess`

Occurrences: 15

Context: ... by the             `do_resize` parameter in the `preprocess` method.         size (`dict[str, int]` *optional...

[View in documentation](image_processing_vilt.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ges,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorTy...

[View in documentation](image_processing_vilt.py_docs.md)

### `requires`

Occurrences: 2

Context: ...ilable, logging from ...utils.import_utils import requires   if is_vision_available():     import PIL   logg...

[View in documentation](image_processing_vilt.py_docs.md)

### `rescale_factor`

Occurrences: 16

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by the             `do_rescal...

[View in documentation](image_processing_vilt.py_docs.md)

### `resize`

Occurrences: 8

Context: ...from ...image_transforms import PaddingMode, pad, resize, to_channel_dimension_format from ...image_utils ...

[View in documentation](image_processing_vilt.py_docs.md)

### `return_pixel_mask`

Occurrences: 4

Context: ...alues: Union[float, Iterable[float]] = 0,         return_pixel_mask: bool = True,         return_tensors: Optional[Un...

[View in documentation](image_processing_vilt.py_docs.md)

### `return_tensors`

Occurrences: 8

Context: ...,         return_pixel_mask: bool = True,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_vilt.py_docs.md)

### `shortest_edge`

Occurrences: 13

Context: ...size (`dict[str, int]` *optional*, defaults to `{"shortest_edge": 384}`):             Resize the shorter side of ...

[View in documentation](image_processing_vilt.py_docs.md)

### `size_divisor`

Occurrences: 24

Context: ...geProcessorKwargs(ImagesKwargs, total=False):     size_divisor: int   def max_across_indices(values: Iterable[An...

[View in documentation](image_processing_vilt.py_docs.md)

### `tensor_type`

Occurrences: 2

Context: ...] = masks          return BatchFeature(data=data, tensor_type=return_tensors)      @filter_out_non_signature_kw...

[View in documentation](image_processing_vilt.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 2

Context: ...image_transforms import PaddingMode, pad, resize, to_channel_dimension_format from ...image_utils import (     IMAGENET_STANDAR...

[View in documentation](image_processing_vilt.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...s_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_vilt.py_docs.md)

### `typing`

Occurrences: 1

Context: ...lt."""  from collections.abc import Iterable from typing import Any, Optional, Union  import numpy as np  ...

[View in documentation](image_processing_vilt.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...pro...

[View in documentation](image_processing_vilt.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ..."""      model_input_names = ["pixel_values"]     valid_kwargs = ViltImageProcessorKwargs      def __init__(    ...

[View in documentation](image_processing_vilt.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 3

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_vilt.py_docs.md)

### `values_i`

Occurrences: 2

Context: ...of an iterable of values.     """     return [max(values_i) for values_i in zip(*values)]   def make_pixel_m...

[View in documentation](image_processing_vilt.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...nd is_scaled_image(images[0]):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_vilt.py_docs.md)

