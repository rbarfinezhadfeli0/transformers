# Keywords: image_processing_pixtral.py

**File**: `src/transformers/models/pixtral/image_processing_pixtral.py`
**Keywords extracted**: 88

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transf...

[View in documentation](image_processing_pixtral.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import ( ...

[View in documentation](image_processing_pixtral.py_docs.md)

### `ChannelDimension`

Occurrences: 26

Context: ...ension_format, ) from ...image_utils import (     ChannelDimension,     ImageInput,     PILImageResampling,     get_...

[View in documentation](image_processing_pixtral.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_pixtral.py_docs.md)

### `ImageInput`

Occurrences: 7

Context: ......image_utils import (     ChannelDimension,     ImageInput,     PILImageResampling,     get_image_size,     ...

[View in documentation](image_processing_pixtral.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...cess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorType, is_vision_availa...

[View in documentation](image_processing_pixtral.py_docs.md)

### `Optional`

Occurrences: 23

Context: ...s for Pixtral."""  import math from typing import Optional, Union  import numpy as np  from ...image_process...

[View in documentation](image_processing_pixtral.py_docs.md)

### `PixtralImageProcessor`

Occurrences: 2

Context: ...ch_height, num_width_tokens * patch_width   class PixtralImageProcessor(BaseImageProcessor):     r"""     Constructs a Pi...

[View in documentation](image_processing_pixtral.py_docs.md)

### `PixtralImageProcessorKwargs`

Occurrences: 2

Context: ... if is_vision_available():     import PIL   class PixtralImageProcessorKwargs(ImagesKwargs, total=False):     """     patch_siz...

[View in documentation](image_processing_pixtral.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ...ng_utils import ImagesKwargs from ...utils import TensorType, is_vision_available, logging from ...utils.impor...

[View in documentation](image_processing_pixtral.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...], size["width"])         else:             raise ValueError("size must contain either 'longest_edge' or 'heig...

[View in documentation](image_processing_pixtral.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...lid_kwargs = PixtralImageProcessorKwargs      def __init__(         self,         do_resize: bool = True,   ...

[View in documentation](image_processing_pixtral.py_docs.md)

### `_num_image_tokens`

Occurrences: 2

Context: ...w_image.convert("RGB")     return new_image   def _num_image_tokens(image_size: tuple[int, int], patch_size: tuple[in...

[View in documentation](image_processing_pixtral.py_docs.md)

### `_pad_for_batching`

Occurrences: 2

Context: ..._format,             **kwargs,         )      def _pad_for_batching(         self,         pixel_values: list[np.ndar...

[View in documentation](image_processing_pixtral.py_docs.md)

### `batch_image_sizes`

Occurrences: 4

Context: ...mat(images[0])          batch_images = []         batch_image_sizes = []         for image in images:             if ...

[View in documentation](image_processing_pixtral.py_docs.md)

### `batch_images`

Occurrences: 3

Context: ...nfer_channel_dimension_format(images[0])          batch_images = []         batch_image_sizes = []         for i...

[View in documentation](image_processing_pixtral.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ...n array of pixel values of each images of shape (`batch_size`, `height`, `width`, `channels`)             imag...

[View in documentation](image_processing_pixtral.py_docs.md)

### `captured_kwargs`

Occurrences: 1

Context: ...else self.do_convert_rgb          validate_kwargs(captured_kwargs=kwargs.keys(), valid_processor_keys=self._valid_p...

[View in documentation](image_processing_pixtral.py_docs.md)

### `channels_first`

Occurrences: 4

Context: ...put image. Can be one of:                     - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_pixtral.py_docs.md)

### `channels_last`

Occurrences: 4

Context: ...s, height, width) format.                     - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_pixtral.py_docs.md)

### `convert_to_rgb`

Occurrences: 3

Context: ...ny transparent pixels are converted to white. def convert_to_rgb(image: ImageInput) -> ImageInput:     """     Con...

[View in documentation](image_processing_pixtral.py_docs.md)

### `data_format`

Occurrences: 16

Context: ..._rgb",             "return_tensors",             "data_format",             "input_data_format",         ]     ...

[View in documentation](image_processing_pixtral.py_docs.md)

### `default_to_square`

Occurrences: 2

Context: ...6}         patch_size = get_size_dict(patch_size, default_to_square=True)          self.do_resize = do_resize        ...

[View in documentation](image_processing_pixtral.py_docs.md)

### `do_convert_rgb`

Occurrences: 13

Context: ...td` parameter in the `preprocess` method.         do_convert_rgb (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_pixtral.py_docs.md)

### `do_normalize`

Occurrences: 18

Context: ...` in the `preprocess`             method.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_pixtral.py_docs.md)

### `do_rescale`

Occurrences: 20

Context: ...by `resample` in the `preprocess` method.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_pixtral.py_docs.md)

### `do_resize`

Occurrences: 17

Context: ...cts a Pixtral image processor.      Args:         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_pixtral.py_docs.md)

### `fetch_images`

Occurrences: 1

Context: ...elf._valid_processor_keys)          images = self.fetch_images(images)         images = make_flat_list_of_images...

[View in documentation](image_processing_pixtral.py_docs.md)

### `function`

Occurrences: 1

Context: ...size: Union[dict[str, int], int]   # Adapted from function in image_transforms.py to ensure any transparent ...

[View in documentation](image_processing_pixtral.py_docs.md)

### `get_image_size`

Occurrences: 3

Context: ...sion,     ImageInput,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scale...

[View in documentation](image_processing_pixtral.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...utils import requires_backends   logger = logging.get_logger(__name__)   if is_vision_available():     import ...

[View in documentation](image_processing_pixtral.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 2

Context: ... return num_height_tokens, num_width_tokens   def get_resize_output_image_size(     input_image: ImageInput,     size: Union[int...

[View in documentation](image_processing_pixtral.py_docs.md)

### `get_size_dict`

Occurrences: 3

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     pad,     re...

[View in documentation](image_processing_pixtral.py_docs.md)

### `image_mean`

Occurrences: 17

Context: ...do_normalize` in the `preprocess` method.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_pixtral.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size...

[View in documentation](image_processing_pixtral.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...GB")     return new_image   def _num_image_tokens(image_size: tuple[int, int], patch_size: tuple[int, int]) ->...

[View in documentation](image_processing_pixtral.py_docs.md)

### `image_sizes`

Occurrences: 8

Context: ...   """      model_input_names = ["pixel_values", "image_sizes"]     valid_kwargs = PixtralImageProcessorKwargs ...

[View in documentation](image_processing_pixtral.py_docs.md)

### `image_std`

Occurrences: 18

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_pixtral.py_docs.md)

### `image_transforms`

Occurrences: 2

Context: ...ageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     pad,     resize,     to_channel_dime...

[View in documentation](image_processing_pixtral.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...esize,     to_channel_dimension_format, ) from ...image_utils import (     ChannelDimension,     ImageInput,   ...

[View in documentation](image_processing_pixtral.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...rType, is_vision_available, logging from ...utils.import_utils import requires_backends   logger = logging.get_l...

[View in documentation](image_processing_pixtral.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 2

Context: ...,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](image_processing_pixtral.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...= to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format)              batch_images.appe...

[View in documentation](image_processing_pixtral.py_docs.md)

### `input_data_format`

Occurrences: 26

Context: ...int, tuple[int, int], list[int], tuple[int]],     input_data_format: Optional[Union[str, ChannelDimension]] = None, )...

[View in documentation](image_processing_pixtral.py_docs.md)

### `input_image`

Occurrences: 3

Context: ...th_tokens   def get_resize_output_image_size(     input_image: ImageInput,     size: Union[int, tuple[int, int]...

[View in documentation](image_processing_pixtral.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...age_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_pixtral.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ort ImagesKwargs from ...utils import TensorType, is_vision_available, logging from ...utils.import_utils import requir...

[View in documentation](image_processing_pixtral.py_docs.md)

### `longest_edge`

Occurrences: 11

Context: ... image can be. Must be a dictionary with the key "longest_edge".         patch_size (`int` or `tuple[int, int]`)...

[View in documentation](image_processing_pixtral.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_pixtral.py_docs.md)

### `math`

Occurrences: 3

Context: ... """Image processor class for Pixtral."""  import math from typing import Optional, Union  import numpy ...

[View in documentation](image_processing_pixtral.py_docs.md)

### `max_height`

Occurrences: 2

Context: ...n of the output image after resizing.     """     max_height, max_width = size if isinstance(size, (tuple, lis...

[View in documentation](image_processing_pixtral.py_docs.md)

### `max_shape`

Occurrences: 3

Context: ...darray`]: The padded images.         """          max_shape = (             max(size[0] for size in image_siz...

[View in documentation](image_processing_pixtral.py_docs.md)

### `max_width`

Occurrences: 2

Context: ...put image after resizing.     """     max_height, max_width = size if isinstance(size, (tuple, list)) else (s...

[View in documentation](image_processing_pixtral.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...Whether to convert the image to RGB.     """      model_input_names = ["pixel_values", "image_sizes"]     valid_kwarg...

[View in documentation](image_processing_pixtral.py_docs.md)

### `new_image`

Occurrences: 5

Context: ...# Create a new image with a white background.     new_image = PIL.Image.new("RGBA", image.size, "WHITE")     ...

[View in documentation](image_processing_pixtral.py_docs.md)

### `num_channels`

Occurrences: 8

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                     - `"c...

[View in documentation](image_processing_pixtral.py_docs.md)

### `num_height_tokens`

Occurrences: 4

Context: ...width_tokens = (width - 1) // patch_width + 1     num_height_tokens = (height - 1) // patch_height + 1     return num...

[View in documentation](image_processing_pixtral.py_docs.md)

### `num_of_patches`

Occurrences: 1

Context: ...e,     ):         """         Pads images on the `num_of_patches` dimension with zeros to form a batch of same num...

[View in documentation](image_processing_pixtral.py_docs.md)

### `num_width_tokens`

Occurrences: 4

Context: ... (tuple, list)) else (patch_size, patch_size)     num_width_tokens = (width - 1) // patch_width + 1     num_height_t...

[View in documentation](image_processing_pixtral.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...t math from typing import Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_pixtral.py_docs.md)

### `output_size`

Occurrences: 2

Context: ...hortest_edge' or 'height' and 'width'.")          output_size = get_resize_output_image_size(             image...

[View in documentation](image_processing_pixtral.py_docs.md)

### `patch_height`

Occurrences: 5

Context: ...okens.     """     height, width = image_size     patch_height, patch_width = patch_size if isinstance(patch_siz...

[View in documentation](image_processing_pixtral.py_docs.md)

### `patch_size`

Occurrences: 51

Context: ...sorKwargs(ImagesKwargs, total=False):     """     patch_size (`Union[dict[str, int], int]` *optional*, default...

[View in documentation](image_processing_pixtral.py_docs.md)

### `patch_width`

Occurrences: 5

Context: ...     height, width = image_size     patch_height, patch_width = patch_size if isinstance(patch_size, (tuple, li...

[View in documentation](image_processing_pixtral.py_docs.md)

### `pixel_values`

Occurrences: 11

Context: ... image to RGB.     """      model_input_names = ["pixel_values", "image_sizes"]     valid_kwargs = PixtralImageP...

[View in documentation](image_processing_pixtral.py_docs.md)

### `preprocess`

Occurrences: 12

Context: ...e size. Can be overridden by `patch_size` in the `preprocess` method.     """      patch_size: Union[dict[str,...

[View in documentation](image_processing_pixtral.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...rgs,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorTy...

[View in documentation](image_processing_pixtral.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...ilable, logging from ...utils.import_utils import requires_backends   logger = logging.get_logger(__name__)   if is_v...

[View in documentation](image_processing_pixtral.py_docs.md)

### `rescale_factor`

Occurrences: 17

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by `do_rescale` in           ...

[View in documentation](image_processing_pixtral.py_docs.md)

### `resize`

Occurrences: 8

Context: ...ct from ...image_transforms import (     pad,     resize,     to_channel_dimension_format, ) from ...image...

[View in documentation](image_processing_pixtral.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ..._std",             "do_convert_rgb",             "return_tensors",             "data_format",             "input_d...

[View in documentation](image_processing_pixtral.py_docs.md)

### `shortest_edge`

Occurrences: 2

Context: ...he shortest edge of the image is resized to size["shortest_edge"], with the longest edge         resized to keep ...

[View in documentation](image_processing_pixtral.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ... pixel_values, "image_sizes": batch_image_sizes}, tensor_type=return_tensors         )   __all__ = ["PixtralIma...

[View in documentation](image_processing_pixtral.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 2

Context: ...mage_transforms import (     pad,     resize,     to_channel_dimension_format, ) from ...image_utils import (     ChannelDimens...

[View in documentation](image_processing_pixtral.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...s_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_kwargs,     valid...

[View in documentation](image_processing_pixtral.py_docs.md)

### `typing`

Occurrences: 1

Context: ...processor class for Pixtral."""  import math from typing import Optional, Union  import numpy as np  from ...

[View in documentation](image_processing_pixtral.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_kwargs,     validate_preprocess_arg...

[View in documentation](image_processing_pixtral.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...input_names = ["pixel_values", "image_sizes"]     valid_kwargs = PixtralImageProcessorKwargs      def __init__( ...

[View in documentation](image_processing_pixtral.py_docs.md)

### `valid_processor_keys`

Occurrences: 1

Context: ...   validate_kwargs(captured_kwargs=kwargs.keys(), valid_processor_keys=self._valid_processor_keys)          images = sel...

[View in documentation](image_processing_pixtral.py_docs.md)

### `validate_kwargs`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_kwargs,     validate_preprocess_arguments, ) from ...pro...

[View in documentation](image_processing_pixtral.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...array,     valid_images,     validate_kwargs,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_pixtral.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...nd is_scaled_image(images[0]):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_pixtral.py_docs.md)

