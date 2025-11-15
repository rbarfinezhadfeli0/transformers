# Keywords: image_processing_llava.py

**File**: `src/transformers/models/llava/image_processing_llava.py`
**Keywords extracted**: 70

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transf...

[View in documentation](image_processing_llava.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import ( ...

[View in documentation](image_processing_llava.py_docs.md)

### `ChannelDimension`

Occurrences: 26

Context: ... (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     get_...

[View in documentation](image_processing_llava.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_llava.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ...N,     OPENAI_CLIP_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     get_image_size,     ...

[View in documentation](image_processing_llava.py_docs.md)

### `LlavaImageProcessor`

Occurrences: 2

Context: ... if is_vision_available():     import PIL   class LlavaImageProcessor(BaseImageProcessor):     r"""     Constructs a LL...

[View in documentation](image_processing_llava.py_docs.md)

### `Optional`

Occurrences: 24

Context: ...processor class for LLaVa."""  from typing import Optional, Union  import numpy as np  from ...image_process...

[View in documentation](image_processing_llava.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ...date_preprocess_arguments, ) from ...utils import TensorType, is_vision_available, logging   logger = logging....

[View in documentation](image_processing_llava.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...kground_color) != num_channels:             raise ValueError(                 f"background_color must have no ...

[View in documentation](image_processing_llava.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...    model_input_names = ["pixel_values"]      def __init__(         self,         do_pad: bool = False,     ...

[View in documentation](image_processing_llava.py_docs.md)

### `background_color`

Occurrences: 11

Context: ...         self,         image: np.ndarray,         background_color: Union[int, tuple[int, int, int]] = 0,         da...

[View in documentation](image_processing_llava.py_docs.md)

### `captured_kwargs`

Occurrences: 1

Context: ...else self.do_convert_rgb          validate_kwargs(captured_kwargs=kwargs.keys(), valid_processor_keys=self._valid_p...

[View in documentation](image_processing_llava.py_docs.md)

### `center_crop`

Occurrences: 2

Context: ...         Size of the output image after applying `center_crop`. Can be overridden by `crop_size` in the `prepro...

[View in documentation](image_processing_llava.py_docs.md)

### `channels_first`

Occurrences: 4

Context: ...put image. Can be one of:                     - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_llava.py_docs.md)

### `channels_last`

Occurrences: 4

Context: ...s, height, width) format.                     - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_llava.py_docs.md)

### `convert_to_rgb`

Occurrences: 2

Context: ...t_size_dict from ...image_transforms import (     convert_to_rgb,     get_resize_output_image_size,     resize,   ...

[View in documentation](image_processing_llava.py_docs.md)

### `crop_size`

Occurrences: 26

Context: ...hether to center crop the image to the specified `crop_size`. Can be overridden by `do_center_crop` in the   ...

[View in documentation](image_processing_llava.py_docs.md)

### `data_format`

Occurrences: 14

Context: ..._rgb",             "return_tensors",             "data_format",             "input_data_format",         ]     ...

[View in documentation](image_processing_llava.py_docs.md)

### `default_to_square`

Occurrences: 8

Context: ...st_edge": 224}         size = get_size_dict(size, default_to_square=False)         crop_size = crop_size if crop_size...

[View in documentation](image_processing_llava.py_docs.md)

### `do_center_crop`

Occurrences: 17

Context: ...by `resample` in the `preprocess` method.         do_center_crop (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_llava.py_docs.md)

### `do_convert_rgb`

Occurrences: 13

Context: ...td` parameter in the `preprocess` method.         do_convert_rgb (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_llava.py_docs.md)

### `do_normalize`

Occurrences: 18

Context: ...` in the `preprocess`             method.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_llava.py_docs.md)

### `do_pad`

Occurrences: 15

Context: ...ructs a LLaVa image processor.      Args:         do_pad (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](image_processing_llava.py_docs.md)

### `do_rescale`

Occurrences: 20

Context: ...` in the `preprocess`             method.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_llava.py_docs.md)

### `do_resize`

Occurrences: 17

Context: ...n by `do_pad` in the `preprocess` method.         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_llava.py_docs.md)

### `fetch_images`

Occurrences: 1

Context: ...elf._valid_processor_keys)          images = self.fetch_images(images)         images = make_flat_list_of_images...

[View in documentation](image_processing_llava.py_docs.md)

### `get_image_size`

Occurrences: 2

Context: ...sion,     ImageInput,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scale...

[View in documentation](image_processing_llava.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..., is_vision_available, logging   logger = logging.get_logger(__name__)   if is_vision_available():     import ...

[View in documentation](image_processing_llava.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 2

Context: ...image_transforms import (     convert_to_rgb,     get_resize_output_image_size,     resize,     to_channel_dimension_format, ) f...

[View in documentation](image_processing_llava.py_docs.md)

### `get_size_dict`

Occurrences: 5

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     convert_to_...

[View in documentation](image_processing_llava.py_docs.md)

### `image_mean`

Occurrences: 20

Context: ...          The padding value is determined by the `image_mean` parameter.             Can be overridden by `do_...

[View in documentation](image_processing_llava.py_docs.md)

### `image_processing_clip`

Occurrences: 1

Context: ...image      # Copied from transformers.models.clip.image_processing_clip.CLIPImageProcessor.resize     def resize(        ...

[View in documentation](image_processing_llava.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size...

[View in documentation](image_processing_llava.py_docs.md)

### `image_std`

Occurrences: 18

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_llava.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     convert_to_rgb,     get_resize_outpu...

[View in documentation](image_processing_llava.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...esize,     to_channel_dimension_format, ) from ...image_utils import (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_ST...

[View in documentation](image_processing_llava.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 2

Context: ...,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](image_processing_llava.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...= to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format)             processed_images.a...

[View in documentation](image_processing_llava.py_docs.md)

### `input_data_format`

Occurrences: 29

Context: ...tensors",             "data_format",             "input_data_format",         ]      def pad_to_square(         self,...

[View in documentation](image_processing_llava.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...age_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_llava.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ess_arguments, ) from ...utils import TensorType, is_vision_available, logging   logger = logging.get_logger(__name__) ...

[View in documentation](image_processing_llava.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_llava.py_docs.md)

### `max_dim`

Occurrences: 9

Context: ...e             )             return image          max_dim = max(height, width)          # Ensure background...

[View in documentation](image_processing_llava.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...Whether to convert the image to RGB.     """      model_input_names = ["pixel_values"]      def __init__(         sel...

[View in documentation](image_processing_llava.py_docs.md)

### `num_channels`

Occurrences: 13

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                     - `"c...

[View in documentation](image_processing_llava.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...a."""  from typing import Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_llava.py_docs.md)

### `output_size`

Occurrences: 2

Context: ...hortest_edge' or 'height' and 'width'.")          output_size = get_resize_output_image_size(             image...

[View in documentation](image_processing_llava.py_docs.md)

### `pad_to_square`

Occurrences: 2

Context: ...          "input_data_format",         ]      def pad_to_square(         self,         image: np.ndarray,        ...

[View in documentation](image_processing_llava.py_docs.md)

### `param_name`

Occurrences: 3

Context: ... get_size_dict(crop_size, default_to_square=True, param_name="crop_size")          self.do_pad = do_pad       ...

[View in documentation](image_processing_llava.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ... image to RGB.     """      model_input_names = ["pixel_values"]      def __init__(         self,         do_pad...

[View in documentation](image_processing_llava.py_docs.md)

### `preprocess`

Occurrences: 14

Context: ...            Can be overridden by `do_pad` in the `preprocess` method.         do_resize (`bool`, *optional*, d...

[View in documentation](image_processing_llava.py_docs.md)

### `processed_images`

Occurrences: 3

Context: ...nfer_channel_dimension_format(images[0])          processed_images = []         for image in images:             if ...

[View in documentation](image_processing_llava.py_docs.md)

### `rescale_factor`

Occurrences: 17

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by `do_rescale` in           ...

[View in documentation](image_processing_llava.py_docs.md)

### `resize`

Occurrences: 8

Context: ...ert_to_rgb,     get_resize_output_image_size,     resize,     to_channel_dimension_format, ) from ...image...

[View in documentation](image_processing_llava.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ..._std",             "do_convert_rgb",             "return_tensors",             "data_format",             "input_d...

[View in documentation](image_processing_llava.py_docs.md)

### `shortest_edge`

Occurrences: 8

Context: ...size (`dict[str, int]` *optional*, defaults to `{"shortest_edge": 224}`):             Size of the image after res...

[View in documentation](image_processing_llava.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...hFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors)   __all__ = ["LlavaImageProcessor...

[View in documentation](image_processing_llava.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 4

Context: ...    get_resize_output_image_size,     resize,     to_channel_dimension_format, ) from ...image_utils import (     OPENAI_CLIP_M...

[View in documentation](image_processing_llava.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...s_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_kwargs,     valid...

[View in documentation](image_processing_llava.py_docs.md)

### `transformers.models.clip.image_processing_clip.CLIPImageProcessor.resize`

Occurrences: 1

Context: ...        )         return image      # Copied from transformers.models.clip.image_processing_clip.CLIPImageProcessor.resize     def resize(         self,         image: np.n...

[View in documentation](image_processing_llava.py_docs.md)

### `typing`

Occurrences: 1

Context: ...nse. """Image processor class for LLaVa."""  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](image_processing_llava.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_kwargs,     validate_preprocess_arg...

[View in documentation](image_processing_llava.py_docs.md)

### `valid_processor_keys`

Occurrences: 1

Context: ...   validate_kwargs(captured_kwargs=kwargs.keys(), valid_processor_keys=self._valid_processor_keys)          images = sel...

[View in documentation](image_processing_llava.py_docs.md)

### `validate_kwargs`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_kwargs,     validate_preprocess_arguments, ) from ...uti...

[View in documentation](image_processing_llava.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...array,     valid_images,     validate_kwargs,     validate_preprocess_arguments, ) from ...utils import TensorType, is_vision_ava...

[View in documentation](image_processing_llava.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...age(images[0]) and do_rescale:             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_llava.py_docs.md)

