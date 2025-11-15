# Keywords: image_processing_tvlt.py

**File**: `src/transformers/models/deprecated/tvlt/image_processing_tvlt.py`
**Keywords extracted**: 74

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...mpy as np  from ....image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ....image_trans...

[View in documentation](image_processing_tvlt.py_docs.md)

### `BatchFeature`

Occurrences: 5

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ....image_transforms import (...

[View in documentation](image_processing_tvlt.py_docs.md)

### `ChannelDimension`

Occurrences: 19

Context: ...NET_STANDARD_MEAN,     IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     infe...

[View in documentation](image_processing_tvlt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_tvlt.py_docs.md)

### `ImageInput`

Occurrences: 5

Context: ... IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     infer_channel_dimens...

[View in documentation](image_processing_tvlt.py_docs.md)

### `Optional`

Occurrences: 33

Context: ... processor class for TVLT."""  from typing import Optional, Union  import numpy as np  from ....image_proces...

[View in documentation](image_processing_tvlt.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ...ate_preprocess_arguments, ) from ....utils import TensorType, logging   logger = logging.get_logger(__name__) ...

[View in documentation](image_processing_tvlt.py_docs.md)

### `TvltImageProcessor`

Occurrences: 2

Context: ...ld not make batched video from {videos}")   class TvltImageProcessor(BaseImageProcessor):     r"""     Constructs a TV...

[View in documentation](image_processing_tvlt.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...os_dim == 5:             return videos      raise ValueError(f"Could not make batched video from {videos}")   ...

[View in documentation](image_processing_tvlt.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ixed",         "pixel_mask_mixed",     ]      def __init__(         self,         do_resize: bool = True,   ...

[View in documentation](image_processing_tvlt.py_docs.md)

### `_preprocess_image`

Occurrences: 2

Context: ..._format,             **kwargs,         )      def _preprocess_image(         self,         image: ImageInput,        ...

[View in documentation](image_processing_tvlt.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ...* -- Pixel values to be fed to a model, of shape (batch_size, num_channels, height,               width).     ...

[View in documentation](image_processing_tvlt.py_docs.md)

### `captured_kwargs`

Occurrences: 1

Context: ...one else self.num_frames          validate_kwargs(captured_kwargs=kwargs.keys(), valid_processor_keys=self._valid_p...

[View in documentation](image_processing_tvlt.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...      if do_center_crop:             image = self.center_crop(image, size=crop_size, input_data_format=input_da...

[View in documentation](image_processing_tvlt.py_docs.md)

### `channels_first`

Occurrences: 1

Context: ...e input image. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_tvlt.py_docs.md)

### `channels_last`

Occurrences: 1

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_tvlt.py_docs.md)

### `crop_size`

Occurrences: 29

Context: ...hether to center crop the image to the specified `crop_size`. Can be overridden by the `do_center_crop`      ...

[View in documentation](image_processing_tvlt.py_docs.md)

### `data_format`

Occurrences: 11

Context: ...ixed",             "return_tensors",             "data_format",             "input_data_format",         ]     ...

[View in documentation](image_processing_tvlt.py_docs.md)

### `default_to_square`

Occurrences: 4

Context: ...st_edge": 224}         size = get_size_dict(size, default_to_square=False)         crop_size = crop_size if crop_size...

[View in documentation](image_processing_tvlt.py_docs.md)

### `do_center_crop`

Occurrences: 18

Context: ...r in the             `preprocess` method.         do_center_crop (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_tvlt.py_docs.md)

### `do_centre_crop`

Occurrences: 1

Context: ...enter_crop (`bool`, *optional*, defaults to `self.do_centre_crop`):                 Whether to centre crop the ima...

[View in documentation](image_processing_tvlt.py_docs.md)

### `do_normalize`

Occurrences: 19

Context: ...r             in the `preprocess` method.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_tvlt.py_docs.md)

### `do_rescale`

Occurrences: 23

Context: ...r in the             `preprocess` method.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_tvlt.py_docs.md)

### `do_resize`

Occurrences: 20

Context: ...ting images to 1-frame videos.      Args:         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_tvlt.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ils import TensorType, logging   logger = logging.get_logger(__name__)   def make_batched(videos) -> list[list...

[View in documentation](image_processing_tvlt.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 2

Context: ..._size_dict from ....image_transforms import (     get_resize_output_image_size,     resize,     to_channel_dimension_format, ) f...

[View in documentation](image_processing_tvlt.py_docs.md)

### `get_size_dict`

Occurrences: 6

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_size_dict from ....image_transforms import (     get_resize...

[View in documentation](image_processing_tvlt.py_docs.md)

### `image_mean`

Occurrences: 19

Context: ...r in the `preprocess`             method.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_tvlt.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ort Optional, Union  import numpy as np  from ....image_processing_utils import BaseImageProcessor, BatchFeature, get_size...

[View in documentation](image_processing_tvlt.py_docs.md)

### `image_std`

Occurrences: 19

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_tvlt.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...geProcessor, BatchFeature, get_size_dict from ....image_transforms import (     get_resize_output_image_size,     re...

[View in documentation](image_processing_tvlt.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...size,     to_channel_dimension_format, ) from ....image_utils import (     IMAGENET_STANDARD_MEAN,     IMAGENET...

[View in documentation](image_processing_tvlt.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 2

Context: ...sion,     ImageInput,     PILImageResampling,     infer_channel_dimension_format,     is_scaled_image,     is_valid_image,     to_...

[View in documentation](image_processing_tvlt.py_docs.md)

### `init_mask_generator`

Occurrences: 1

Context: ...t, list[float]]] = IMAGENET_STANDARD_STD,         init_mask_generator=False,         **kwargs,     ) -> None:         s...

[View in documentation](image_processing_tvlt.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...= to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format)         return image      def ...

[View in documentation](image_processing_tvlt.py_docs.md)

### `input_data_format`

Occurrences: 23

Context: ...tensors",             "data_format",             "input_data_format",         ]      def resize(         self,       ...

[View in documentation](image_processing_tvlt.py_docs.md)

### `is_mixed`

Occurrences: 4

Context: ...mage_mean",             "image_std",             "is_mixed",             "return_tensors",             "data...

[View in documentation](image_processing_tvlt.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...sampling,     infer_channel_dimension_format,     is_scaled_image,     is_valid_image,     to_numpy_array,     vali...

[View in documentation](image_processing_tvlt.py_docs.md)

### `is_valid_image`

Occurrences: 3

Context: ...hannel_dimension_format,     is_scaled_image,     is_valid_image,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_tvlt.py_docs.md)

### `make_batched`

Occurrences: 2

Context: ...ing   logger = logging.get_logger(__name__)   def make_batched(videos) -> list[list[ImageInput]]:     if isinsta...

[View in documentation](image_processing_tvlt.py_docs.md)

### `max_num_frames`

Occurrences: 2

Context: ...el {self.num_frames}."                 )          max_num_frames = max(len(video) for video in videos)         num...

[View in documentation](image_processing_tvlt.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...arameter in the `preprocess` method.     """      model_input_names = [         "pixel_values",         "pixel_mask",...

[View in documentation](image_processing_tvlt.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...            - `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                     - `Ch...

[View in documentation](image_processing_tvlt.py_docs.md)

### `num_frames`

Occurrences: 13

Context: ... The patch size of image patch embedding.         num_frames (`int` *optional*, defaults to 8):             Th...

[View in documentation](image_processing_tvlt.py_docs.md)

### `num_patches_per_image`

Occurrences: 3

Context: ...mes = max(len(video) for video in videos)         num_patches_per_image = (size["shortest_edge"] // patch_size[0]) ** 2  ...

[View in documentation](image_processing_tvlt.py_docs.md)

### `num_pixel_patches`

Occurrences: 2

Context: ...masks to be fed to a model, of shape (batch_size, num_pixel_patches).              - **pixel_values_mixed** -- Pixel ...

[View in documentation](image_processing_tvlt.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...T."""  from typing import Optional, Union  import numpy as np  from ....image_processing_utils import Bas...

[View in documentation](image_processing_tvlt.py_docs.md)

### `output_size`

Occurrences: 3

Context: ...)         if "shortest_edge" in size:             output_size = get_resize_output_image_size(                 i...

[View in documentation](image_processing_tvlt.py_docs.md)

### `param_name`

Occurrences: 2

Context: ...224}         crop_size = get_size_dict(crop_size, param_name="crop_size")          self.do_resize = do_resize ...

[View in documentation](image_processing_tvlt.py_docs.md)

### `patch_size`

Occurrences: 14

Context: ...       `size` in the `preprocess` method.         patch_size (`list[int]` *optional*, defaults to [16,16]):   ...

[View in documentation](image_processing_tvlt.py_docs.md)

### `pixel_mask`

Occurrences: 3

Context: ..._input_names = [         "pixel_values",         "pixel_mask",         "pixel_values_mixed",         "pixel_ma...

[View in documentation](image_processing_tvlt.py_docs.md)

### `pixel_mask_mixed`

Occurrences: 3

Context: ...xel_mask",         "pixel_values_mixed",         "pixel_mask_mixed",     ]      def __init__(         self,         ...

[View in documentation](image_processing_tvlt.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ...thod.     """      model_input_names = [         "pixel_values",         "pixel_mask",         "pixel_values_mix...

[View in documentation](image_processing_tvlt.py_docs.md)

### `pixel_values_mixed`

Occurrences: 3

Context: ...   "pixel_values",         "pixel_mask",         "pixel_values_mixed",         "pixel_mask_mixed",     ]      def __in...

[View in documentation](image_processing_tvlt.py_docs.md)

### `preprocess`

Occurrences: 12

Context: ... by the             `do_resize` parameter in the `preprocess` method.         size (`dict[str, int]` *optional...

[View in documentation](image_processing_tvlt.py_docs.md)

### `rescale_factor`

Occurrences: 20

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by the `do_rescale`          ...

[View in documentation](image_processing_tvlt.py_docs.md)

### `resize`

Occurrences: 8

Context: ...ms import (     get_resize_output_image_size,     resize,     to_channel_dimension_format, ) from ....imag...

[View in documentation](image_processing_tvlt.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ..."image_std",             "is_mixed",             "return_tensors",             "data_format",             "input_d...

[View in documentation](image_processing_tvlt.py_docs.md)

### `shortest_edge`

Occurrences: 8

Context: ...size (`dict[str, int]` *optional*, defaults to `{"shortest_edge": 224}`):             Size of the output image af...

[View in documentation](image_processing_tvlt.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...eo_masks}          return BatchFeature(data=data, tensor_type=return_tensors)   __all__ = ["TvltImageProcessor"...

[View in documentation](image_processing_tvlt.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 2

Context: ...    get_resize_output_image_size,     resize,     to_channel_dimension_format, ) from ....image_utils import (     IMAGENET_STA...

[View in documentation](image_processing_tvlt.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...mat,     is_scaled_image,     is_valid_image,     to_numpy_array,     valid_images,     validate_kwargs,     valid...

[View in documentation](image_processing_tvlt.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ense. """Image processor class for TVLT."""  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](image_processing_tvlt.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...mage,     is_valid_image,     to_numpy_array,     valid_images,     validate_kwargs,     validate_preprocess_arg...

[View in documentation](image_processing_tvlt.py_docs.md)

### `valid_processor_keys`

Occurrences: 1

Context: ...   validate_kwargs(captured_kwargs=kwargs.keys(), valid_processor_keys=self._valid_processor_keys)          if not valid...

[View in documentation](image_processing_tvlt.py_docs.md)

### `validate_kwargs`

Occurrences: 2

Context: ..._image,     to_numpy_array,     valid_images,     validate_kwargs,     validate_preprocess_arguments, ) from ....ut...

[View in documentation](image_processing_tvlt.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...array,     valid_images,     validate_kwargs,     validate_preprocess_arguments, ) from ....utils import TensorType, logging   lo...

[View in documentation](image_processing_tvlt.py_docs.md)

### `video_masks`

Occurrences: 3

Context: ...e["shortest_edge"] // patch_size[0]) ** 2         video_masks = np.array(             [                 len(vid...

[View in documentation](image_processing_tvlt.py_docs.md)

### `videos_dim`

Occurrences: 7

Context: ...t, tuple)) and is_valid_image(videos[0]):         videos_dim = np.array(videos[0]).ndim         if videos_dim ...

[View in documentation](image_processing_tvlt.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...le and is_scaled_image(image):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_tvlt.py_docs.md)

