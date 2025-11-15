# Keywords: image_processing_nougat.py

**File**: `src/transformers/models/nougat/image_processing_nougat.py`
**Keywords extracted**: 101

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transf...

[View in documentation](image_processing_nougat.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import ( ...

[View in documentation](image_processing_nougat.py_docs.md)

### `BoundingRect`

Occurrences: 1

Context: ...ates):         """This is a reimplementation of a BoundingRect function equivalent to cv2."""         min_values...

[View in documentation](image_processing_nougat.py_docs.md)

### `ChannelDimension`

Occurrences: 36

Context: ...GENET_DEFAULT_MEAN,     IMAGENET_DEFAULT_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     get_...

[View in documentation](image_processing_nougat.py_docs.md)

### `DonutImageProcessor`

Occurrences: 3

Context: ... transformers.models.donut.image_processing_donut.DonutImageProcessor.align_long_axis     def align_long_axis(         ...

[View in documentation](image_processing_nougat.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_nougat.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ...  IMAGENET_DEFAULT_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     get_image_size,     ...

[View in documentation](image_processing_nougat.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...cess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorType, filter_out_non_s...

[View in documentation](image_processing_nougat.py_docs.md)

### `NougatImageProcessor`

Occurrences: 2

Context: ...mbnail: bool     do_align_long_axis: bool   class NougatImageProcessor(BaseImageProcessor):     r"""     Constructs a No...

[View in documentation](image_processing_nougat.py_docs.md)

### `NougatImageProcessorKwargs`

Occurrences: 2

Context: ... if is_vision_available():     import PIL   class NougatImageProcessorKwargs(ImagesKwargs, total=False):     r"""     do_crop_...

[View in documentation](image_processing_nougat.py_docs.md)

### `Optional`

Occurrences: 30

Context: ...rocessor class for Nougat."""  from typing import Optional, Union  import numpy as np  from ...image_process...

[View in documentation](image_processing_nougat.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ...ng_utils import ImagesKwargs from ...utils import TensorType, filter_out_non_signature_kwargs, logging from .....

[View in documentation](image_processing_nougat.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...rot_axes = (1, 2)         else:             raise ValueError(f"Unsupported data format: {input_data_format}") ...

[View in documentation](image_processing_nougat.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...alid_kwargs = NougatImageProcessorKwargs      def __init__(         self,         do_crop_margin: bool = Tru...

[View in documentation](image_processing_nougat.py_docs.md)

### `align_long_axis`

Occurrences: 3

Context: ....donut.image_processing_donut.DonutImageProcessor.align_long_axis     def align_long_axis(         self,         im...

[View in documentation](image_processing_nougat.py_docs.md)

### `channel_dim`

Occurrences: 3

Context: ...input_height, input_width = get_image_size(image, channel_dim=input_data_format)         output_height, output_...

[View in documentation](image_processing_nougat.py_docs.md)

### `channels_first`

Occurrences: 1

Context: ...e input image. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_nougat.py_docs.md)

### `channels_last`

Occurrences: 1

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_nougat.py_docs.md)

### `column_stack`

Occurrences: 1

Context: ...uivalent to cv2."""         non_zero_indices = np.column_stack(np.nonzero(image))         idxvec = non_zero_indi...

[View in documentation](image_processing_nougat.py_docs.md)

### `crop_margin`

Occurrences: 2

Context: ...      return x_min, y_min, width, height      def crop_margin(         self,         image: np.ndarray,        ...

[View in documentation](image_processing_nougat.py_docs.md)

### `data_format`

Occurrences: 25

Context: ...array,         gray_threshold: int = 200,         data_format: Optional[ChannelDimension] = None,         input...

[View in documentation](image_processing_nougat.py_docs.md)

### `default_to_square`

Occurrences: 1

Context: ...mage_size(             image, size=shortest_edge, default_to_square=False, input_data_format=input_data_format       ...

[View in documentation](image_processing_nougat.py_docs.md)

### `delta_height`

Occurrences: 3

Context: ... delta_width = output_width - input_width         delta_height = output_height - input_height          pad_top =...

[View in documentation](image_processing_nougat.py_docs.md)

### `delta_width`

Occurrences: 3

Context: ...ze(image, channel_dim=input_data_format)          delta_width = output_width - input_width         delta_height...

[View in documentation](image_processing_nougat.py_docs.md)

### `do_align_long_axis`

Occurrences: 14

Context: ...r to resize the image using thumbnail method.     do_align_long_axis (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](image_processing_nougat.py_docs.md)

### `do_crop_margin`

Occurrences: 14

Context: ...orKwargs(ImagesKwargs, total=False):     r"""     do_crop_margin (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_nougat.py_docs.md)

### `do_normalize`

Occurrences: 15

Context: ...r in the             `preprocess` method.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_nougat.py_docs.md)

### `do_pad`

Occurrences: 12

Context: ...axis of `size` by rotating by 90 degrees.         do_pad (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_nougat.py_docs.md)

### `do_rescale`

Occurrences: 17

Context: ...s to the largest image size in the batch.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_nougat.py_docs.md)

### `do_resize`

Occurrences: 16

Context: ...       Whether to crop the image margins.         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_nougat.py_docs.md)

### `do_thumbnail`

Occurrences: 14

Context: ...):         Whether to crop the image margins.     do_thumbnail (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_nougat.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 2

Context: ...ort ImagesKwargs from ...utils import TensorType, filter_out_non_signature_kwargs, logging from ...utils.import_utils import is_vis...

[View in documentation](image_processing_nougat.py_docs.md)

### `get_image_size`

Occurrences: 4

Context: ...sion,     ImageInput,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scale...

[View in documentation](image_processing_nougat.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ils import is_vision_available   logger = logging.get_logger(__name__)   if is_vision_available():     import ...

[View in documentation](image_processing_nougat.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 2

Context: ...t_size_dict from ...image_transforms import (     get_resize_output_image_size,     pad,     resize,     to_channel_dimension_fo...

[View in documentation](image_processing_nougat.py_docs.md)

### `get_size_dict`

Occurrences: 3

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     get_resize_...

[View in documentation](image_processing_nougat.py_docs.md)

### `gray_threshold`

Occurrences: 3

Context: ...         self,         image: np.ndarray,         gray_threshold: int = 200,         data_format: Optional[Channel...

[View in documentation](image_processing_nougat.py_docs.md)

### `image_mean`

Occurrences: 16

Context: ...do_normalize` in the `preprocess` method.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_nougat.py_docs.md)

### `image_processing_donut`

Occurrences: 3

Context: ...mage      # Copied from transformers.models.donut.image_processing_donut.DonutImageProcessor.align_long_axis     def align...

[View in documentation](image_processing_nougat.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size...

[View in documentation](image_processing_nougat.py_docs.md)

### `image_std`

Occurrences: 15

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_nougat.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     get_resize_output_image_size,     pa...

[View in documentation](image_processing_nougat.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...nel_dimension_format,     to_pil_image, ) from ...image_utils import (     IMAGENET_DEFAULT_MEAN,     IMAGENET_...

[View in documentation](image_processing_nougat.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...r_out_non_signature_kwargs, logging from ...utils.import_utils import is_vision_available   logger = logging.get...

[View in documentation](image_processing_nougat.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 4

Context: ...,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](image_processing_nougat.py_docs.md)

### `input_channel_dim`

Occurrences: 2

Context: ...= to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format)          return image      def...

[View in documentation](image_processing_nougat.py_docs.md)

### `input_data_format`

Occurrences: 54

Context: ...ormat: Optional[ChannelDimension] = None,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_nougat.py_docs.md)

### `input_height`

Occurrences: 12

Context: ....ndarray`: The aligned image.         """         input_height, input_width = get_image_size(image, channel_dim=...

[View in documentation](image_processing_nougat.py_docs.md)

### `input_width`

Occurrences: 12

Context: ... aligned image.         """         input_height, input_width = get_image_size(image, channel_dim=input_data_fo...

[View in documentation](image_processing_nougat.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...age_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_nougat.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...kwargs, logging from ...utils.import_utils import is_vision_available   logger = logging.get_logger(__name__)   if is_v...

[View in documentation](image_processing_nougat.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_nougat.py_docs.md)

### `max_val`

Occurrences: 3

Context: ...rray(image.convert("L")).astype(np.uint8)         max_val = data.max()         min_val = data.min()        ...

[View in documentation](image_processing_nougat.py_docs.md)

### `max_values`

Occurrences: 3

Context: ...min(coordinates, axis=(0, 1)).astype(int)         max_values = np.max(coordinates, axis=(0, 1)).astype(int)   ...

[View in documentation](image_processing_nougat.py_docs.md)

### `min_val`

Occurrences: 4

Context: ...pe(np.uint8)         max_val = data.max()         min_val = data.min()         if max_val == min_val:      ...

[View in documentation](image_processing_nougat.py_docs.md)

### `min_values`

Occurrences: 3

Context: ...undingRect function equivalent to cv2."""         min_values = np.min(coordinates, axis=(0, 1)).astype(int)   ...

[View in documentation](image_processing_nougat.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...           Image standard deviation.     """      model_input_names = ["pixel_values"]     valid_kwargs = NougatImage...

[View in documentation](image_processing_nougat.py_docs.md)

### `non_zero_indices`

Occurrences: 2

Context: ...indNonZero function equivalent to cv2."""         non_zero_indices = np.column_stack(np.nonzero(image))         idxv...

[View in documentation](image_processing_nougat.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...            - `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                 - `Channe...

[View in documentation](image_processing_nougat.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...t."""  from typing import Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_nougat.py_docs.md)

### `output_height`

Occurrences: 7

Context: ...ize(image, channel_dim=input_data_format)         output_height, output_width = size["height"], size["width"]    ...

[View in documentation](image_processing_nougat.py_docs.md)

### `output_size`

Occurrences: 2

Context: ...edge = min(size["height"], size["width"])         output_size = get_resize_output_image_size(             image...

[View in documentation](image_processing_nougat.py_docs.md)

### `output_width`

Occurrences: 7

Context: ...nel_dim=input_data_format)         output_height, output_width = size["height"], size["width"]          if input...

[View in documentation](image_processing_nougat.py_docs.md)

### `pad_bottom`

Occurrences: 2

Context: ...// 2         pad_left = delta_width // 2          pad_bottom = delta_height - pad_top         pad_right = delt...

[View in documentation](image_processing_nougat.py_docs.md)

### `pad_image`

Occurrences: 2

Context: ...input_data_format)          return image      def pad_image(         self,         image: np.ndarray,        ...

[View in documentation](image_processing_nougat.py_docs.md)

### `pad_left`

Occurrences: 3

Context: ...ight          pad_top = delta_height // 2         pad_left = delta_width // 2          pad_bottom = delta_he...

[View in documentation](image_processing_nougat.py_docs.md)

### `pad_right`

Occurrences: 2

Context: ...      pad_bottom = delta_height - pad_top         pad_right = delta_width - pad_left          padding = ((pad...

[View in documentation](image_processing_nougat.py_docs.md)

### `pad_top`

Occurrences: 3

Context: ...ta_height = output_height - input_height          pad_top = delta_height // 2         pad_left = delta_widt...

[View in documentation](image_processing_nougat.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...ard deviation.     """      model_input_names = ["pixel_values"]     valid_kwargs = NougatImageProcessorKwargs  ...

[View in documentation](image_processing_nougat.py_docs.md)

### `preprocess`

Occurrences: 9

Context: ... be overridden by             `do_resize` in the `preprocess` method.         size (`dict[str, int]` *optional...

[View in documentation](image_processing_nougat.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ges,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorTy...

[View in documentation](image_processing_nougat.py_docs.md)

### `python_bounding_rect`

Occurrences: 2

Context: ....reshape(-1, 1, 2)         return idxvec      def python_bounding_rect(self, coordinates):         """This is a reimplem...

[View in documentation](image_processing_nougat.py_docs.md)

### `python_find_non_zero`

Occurrences: 2

Context: ...td is not None else IMAGENET_DEFAULT_STD      def python_find_non_zero(self, image: np.ndarray):         """This is a re...

[View in documentation](image_processing_nougat.py_docs.md)

### `reducing_gap`

Occurrences: 1

Context: ...idth),             resample=resample,             reducing_gap=2.0,             data_format=data_format,        ...

[View in documentation](image_processing_nougat.py_docs.md)

### `rescale_factor`

Occurrences: 17

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by the `do_rescale`          ...

[View in documentation](image_processing_nougat.py_docs.md)

### `resize`

Occurrences: 14

Context: ... (     get_resize_output_image_size,     pad,     resize,     to_channel_dimension_format,     to_pil_imag...

[View in documentation](image_processing_nougat.py_docs.md)

### `resized_image`

Occurrences: 2

Context: ...t_data_format=input_data_format         )         resized_image = resize(             image,             size=out...

[View in documentation](image_processing_nougat.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...tional[Union[float, list[float]]] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_nougat.py_docs.md)

### `rot_axes`

Occurrences: 3

Context: ...data_format == ChannelDimension.LAST:             rot_axes = (0, 1)         elif input_data_format == Channe...

[View in documentation](image_processing_nougat.py_docs.md)

### `shortest_edge`

Occurrences: 2

Context: ...   """         size = get_size_dict(size)         shortest_edge = min(size["height"], size["width"])         outp...

[View in documentation](image_processing_nougat.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...": images}         return BatchFeature(data=data, tensor_type=return_tensors)   __all__ = ["NougatImageProcesso...

[View in documentation](image_processing_nougat.py_docs.md)

### `thumbnail`

Occurrences: 7

Context: ...True`):         Whether to resize the image using thumbnail method.     do_align_long_axis (`bool`, *optional...

[View in documentation](image_processing_nougat.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 7

Context: ...esize_output_image_size,     pad,     resize,     to_channel_dimension_format,     to_pil_image, ) from ...image_utils import (...

[View in documentation](image_processing_nougat.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...s_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_nougat.py_docs.md)

### `to_pil_image`

Occurrences: 2

Context: ...     resize,     to_channel_dimension_format,     to_pil_image, ) from ...image_utils import (     IMAGENET_DEFA...

[View in documentation](image_processing_nougat.py_docs.md)

### `transformers.models.donut.image_processing_donut.DonutImageProcessor.align_long_axis`

Occurrences: 1

Context: ...       )          return image      # Copied from transformers.models.donut.image_processing_donut.DonutImageProcessor.align_long_axis     def align_long_axis(         self,         im...

[View in documentation](image_processing_nougat.py_docs.md)

### `transformers.models.donut.image_processing_donut.DonutImageProcessor.resize`

Occurrences: 1

Context: ...           **kwargs,         )      # Copied from transformers.models.donut.image_processing_donut.DonutImageProcessor.resize     def resize(         self,         image: np.n...

[View in documentation](image_processing_nougat.py_docs.md)

### `transformers.models.donut.image_processing_donut.DonutImageProcessor.thumbnail`

Occurrences: 1

Context: ...data_format=input_data_format)      # Copied from transformers.models.donut.image_processing_donut.DonutImageProcessor.thumbnail     def thumbnail(         self,         image: n...

[View in documentation](image_processing_nougat.py_docs.md)

### `typing`

Occurrences: 1

Context: ...se. """Image processor class for Nougat."""  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](image_processing_nougat.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...pro...

[View in documentation](image_processing_nougat.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ..."""      model_input_names = ["pixel_values"]     valid_kwargs = NougatImageProcessorKwargs      def __init__(  ...

[View in documentation](image_processing_nougat.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_nougat.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...nd is_scaled_image(images[0]):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_nougat.py_docs.md)

### `x_min`

Occurrences: 6

Context: ...max(coordinates, axis=(0, 1)).astype(int)         x_min, y_min = min_values[0], min_values[1]         wid...

[View in documentation](image_processing_nougat.py_docs.md)

### `y_min`

Occurrences: 6

Context: ...rdinates, axis=(0, 1)).astype(int)         x_min, y_min = min_values[0], min_values[1]         width = ma...

[View in documentation](image_processing_nougat.py_docs.md)

