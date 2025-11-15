# Keywords: image_processing_donut.py

**File**: `src/transformers/models/donut/image_processing_donut.py`
**Keywords extracted**: 83

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transf...

[View in documentation](image_processing_donut.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import ( ...

[View in documentation](image_processing_donut.py_docs.md)

### `ChannelDimension`

Occurrences: 30

Context: ...NET_STANDARD_MEAN,     IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     get_...

[View in documentation](image_processing_donut.py_docs.md)

### `DonutImageProcessor`

Occurrences: 2

Context: ...xis: bool   @requires(backends=("vision",)) class DonutImageProcessor(BaseImageProcessor):     r"""     Constructs a Do...

[View in documentation](image_processing_donut.py_docs.md)

### `DonutImageProcessorKwargs`

Occurrences: 2

Context: ... if is_vision_available():     import PIL   class DonutImageProcessorKwargs(ImagesKwargs, total=False):     """     do_thumbn...

[View in documentation](image_processing_donut.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_donut.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ... IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     get_image_size,     ...

[View in documentation](image_processing_donut.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...cess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorType, filter_out_non_s...

[View in documentation](image_processing_donut.py_docs.md)

### `Optional`

Occurrences: 27

Context: ...processor class for Donut."""  from typing import Optional, Union  import numpy as np  from ...image_process...

[View in documentation](image_processing_donut.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ...ng_utils import ImagesKwargs from ...utils import TensorType, filter_out_non_signature_kwargs, logging from .....

[View in documentation](image_processing_donut.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...rot_axes = (1, 2)         else:             raise ValueError(f"Unsupported data format: {input_data_format}") ...

[View in documentation](image_processing_donut.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...valid_kwargs = DonutImageProcessorKwargs      def __init__(         self,         do_resize: bool = True,   ...

[View in documentation](image_processing_donut.py_docs.md)

### `align_long_axis`

Occurrences: 2

Context: ...d is not None else IMAGENET_STANDARD_STD      def align_long_axis(         self,         image: np.ndarray,        ...

[View in documentation](image_processing_donut.py_docs.md)

### `channel_dim`

Occurrences: 3

Context: ...input_height, input_width = get_image_size(image, channel_dim=input_data_format)         output_height, output_...

[View in documentation](image_processing_donut.py_docs.md)

### `channels_first`

Occurrences: 1

Context: ...e input image. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_donut.py_docs.md)

### `channels_last`

Occurrences: 1

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_donut.py_docs.md)

### `convert_to_rgb`

Occurrences: 2

Context: ...t_size_dict from ...image_transforms import (     convert_to_rgb,     get_resize_output_image_size,     pad,     r...

[View in documentation](image_processing_donut.py_docs.md)

### `data_format`

Occurrences: 19

Context: ...np.ndarray,         size: dict[str, int],         data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_donut.py_docs.md)

### `default_to_square`

Occurrences: 1

Context: ...mage_size(             image, size=shortest_edge, default_to_square=False, input_data_format=input_data_format       ...

[View in documentation](image_processing_donut.py_docs.md)

### `delta_height`

Occurrences: 4

Context: ... delta_width = output_width - input_width         delta_height = output_height - input_height          if random...

[View in documentation](image_processing_donut.py_docs.md)

### `delta_width`

Occurrences: 4

Context: ...ze(image, channel_dim=input_data_format)          delta_width = output_width - input_width         delta_height...

[View in documentation](image_processing_donut.py_docs.md)

### `do_align_long_axis`

Occurrences: 15

Context: ...r to resize the image using thumbnail method.     do_align_long_axis (`bool`, *optional*, defaults to `self.do_align_l...

[View in documentation](image_processing_donut.py_docs.md)

### `do_normalize`

Occurrences: 15

Context: ...` in the `preprocess`             method.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_donut.py_docs.md)

### `do_pad`

Occurrences: 12

Context: ...axis of `size` by rotating by 90 degrees.         do_pad (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_donut.py_docs.md)

### `do_rescale`

Occurrences: 19

Context: ...d to the largest image size in the batch.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_donut.py_docs.md)

### `do_resize`

Occurrences: 16

Context: ...ructs a Donut image processor.      Args:         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_donut.py_docs.md)

### `do_thumbnail`

Occurrences: 15

Context: ...sorKwargs(ImagesKwargs, total=False):     """     do_thumbnail (`bool`, *optional*, defaults to `self.do_thumbna...

[View in documentation](image_processing_donut.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 2

Context: ...ort ImagesKwargs from ...utils import TensorType, filter_out_non_signature_kwargs, logging from ...utils.import_utils import is_vis...

[View in documentation](image_processing_donut.py_docs.md)

### `get_image_size`

Occurrences: 4

Context: ...sion,     ImageInput,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scale...

[View in documentation](image_processing_donut.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ... is_vision_available, requires   logger = logging.get_logger(__name__)   if is_vision_available():     import ...

[View in documentation](image_processing_donut.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 2

Context: ...image_transforms import (     convert_to_rgb,     get_resize_output_image_size,     pad,     resize,     to_channel_dimension_fo...

[View in documentation](image_processing_donut.py_docs.md)

### `get_size_dict`

Occurrences: 4

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     convert_to_...

[View in documentation](image_processing_donut.py_docs.md)

### `image_mean`

Occurrences: 16

Context: ...do_normalize` in the `preprocess` method.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_donut.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size...

[View in documentation](image_processing_donut.py_docs.md)

### `image_std`

Occurrences: 15

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_donut.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     convert_to_rgb,     get_resize_outpu...

[View in documentation](image_processing_donut.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...esize,     to_channel_dimension_format, ) from ...image_utils import (     IMAGENET_STANDARD_MEAN,     IMAGENET...

[View in documentation](image_processing_donut.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...r_out_non_signature_kwargs, logging from ...utils.import_utils import is_vision_available, requires   logger = l...

[View in documentation](image_processing_donut.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 3

Context: ...,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](image_processing_donut.py_docs.md)

### `input_channel_dim`

Occurrences: 2

Context: ...= to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format)          return image      def...

[View in documentation](image_processing_donut.py_docs.md)

### `input_data_format`

Occurrences: 42

Context: ...nal[Union[str, ChannelDimension]] = None,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_donut.py_docs.md)

### `input_height`

Occurrences: 12

Context: ....ndarray`: The aligned image.         """         input_height, input_width = get_image_size(image, channel_dim=...

[View in documentation](image_processing_donut.py_docs.md)

### `input_width`

Occurrences: 12

Context: ... aligned image.         """         input_height, input_width = get_image_size(image, channel_dim=input_data_fo...

[View in documentation](image_processing_donut.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...age_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_donut.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...kwargs, logging from ...utils.import_utils import is_vision_available, requires   logger = logging.get_logger(__name__)...

[View in documentation](image_processing_donut.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_donut.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...           Image standard deviation.     """      model_input_names = ["pixel_values"]     valid_kwargs = DonutImageP...

[View in documentation](image_processing_donut.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...            - `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                 - `Channe...

[View in documentation](image_processing_donut.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...t."""  from typing import Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_donut.py_docs.md)

### `output_height`

Occurrences: 7

Context: ...ize(image, channel_dim=input_data_format)         output_height, output_width = size["height"], size["width"]    ...

[View in documentation](image_processing_donut.py_docs.md)

### `output_size`

Occurrences: 2

Context: ...edge = min(size["height"], size["width"])         output_size = get_resize_output_image_size(             image...

[View in documentation](image_processing_donut.py_docs.md)

### `output_width`

Occurrences: 7

Context: ...nel_dim=input_data_format)         output_height, output_width = size["height"], size["width"]          if input...

[View in documentation](image_processing_donut.py_docs.md)

### `pad_bottom`

Occurrences: 2

Context: ...             pad_left = delta_width // 2          pad_bottom = delta_height - pad_top         pad_right = delt...

[View in documentation](image_processing_donut.py_docs.md)

### `pad_image`

Occurrences: 2

Context: ...input_data_format)          return image      def pad_image(         self,         image: np.ndarray,        ...

[View in documentation](image_processing_donut.py_docs.md)

### `pad_left`

Occurrences: 4

Context: ...randint(low=0, high=delta_height + 1)             pad_left = np.random.randint(low=0, high=delta_width + 1) ...

[View in documentation](image_processing_donut.py_docs.md)

### `pad_right`

Occurrences: 2

Context: ...      pad_bottom = delta_height - pad_top         pad_right = delta_width - pad_left          padding = ((pad...

[View in documentation](image_processing_donut.py_docs.md)

### `pad_top`

Occurrences: 4

Context: ...ut_height          if random_padding:             pad_top = np.random.randint(low=0, high=delta_height + 1)...

[View in documentation](image_processing_donut.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...ard deviation.     """      model_input_names = ["pixel_values"]     valid_kwargs = DonutImageProcessorKwargs   ...

[View in documentation](image_processing_donut.py_docs.md)

### `preprocess`

Occurrences: 10

Context: ... be overridden by             `do_resize` in the `preprocess` method.         size (`dict[str, int]` *optional...

[View in documentation](image_processing_donut.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ges,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorTy...

[View in documentation](image_processing_donut.py_docs.md)

### `random_padding`

Occurrences: 10

Context: ...True`):             Whether to pad the image. If `random_padding` is set to `True` in `preprocess`, each image is ...

[View in documentation](image_processing_donut.py_docs.md)

### `reducing_gap`

Occurrences: 1

Context: ...idth),             resample=resample,             reducing_gap=2.0,             data_format=data_format,        ...

[View in documentation](image_processing_donut.py_docs.md)

### `rescale_factor`

Occurrences: 16

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by `do_rescale` in           ...

[View in documentation](image_processing_donut.py_docs.md)

### `resize`

Occurrences: 13

Context: ...b,     get_resize_output_image_size,     pad,     resize,     to_channel_dimension_format, ) from ...image...

[View in documentation](image_processing_donut.py_docs.md)

### `resized_image`

Occurrences: 2

Context: ...t_data_format=input_data_format         )         resized_image = resize(             image,             size=out...

[View in documentation](image_processing_donut.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...tional[Union[float, list[float]]] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_donut.py_docs.md)

### `rot_axes`

Occurrences: 3

Context: ...data_format == ChannelDimension.LAST:             rot_axes = (0, 1)         elif input_data_format == Channe...

[View in documentation](image_processing_donut.py_docs.md)

### `shortest_edge`

Occurrences: 4

Context: ...size (`dict[str, int]` *optional*, defaults to `{"shortest_edge": 224}`):             Size of the image after res...

[View in documentation](image_processing_donut.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...": images}         return BatchFeature(data=data, tensor_type=return_tensors)   __all__ = ["DonutImageProcessor...

[View in documentation](image_processing_donut.py_docs.md)

### `thumbnail`

Occurrences: 6

Context: ...nail`):         Whether to resize the image using thumbnail method.     do_align_long_axis (`bool`, *optional...

[View in documentation](image_processing_donut.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 3

Context: ...esize_output_image_size,     pad,     resize,     to_channel_dimension_format, ) from ...image_utils import (     IMAGENET_STAN...

[View in documentation](image_processing_donut.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...s_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_donut.py_docs.md)

### `typing`

Occurrences: 1

Context: ...nse. """Image processor class for Donut."""  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](image_processing_donut.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...pro...

[View in documentation](image_processing_donut.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ..."""      model_input_names = ["pixel_values"]     valid_kwargs = DonutImageProcessorKwargs      def __init__(   ...

[View in documentation](image_processing_donut.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_donut.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...nd is_scaled_image(images[0]):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_donut.py_docs.md)

