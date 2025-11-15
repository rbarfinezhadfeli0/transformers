# Keywords: image_processing_videomae.py

**File**: `src/transformers/models/videomae/image_processing_videomae.py`
**Keywords extracted**: 63

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transf...

[View in documentation](image_processing_videomae.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import ( ...

[View in documentation](image_processing_videomae.py_docs.md)

### `ChannelDimension`

Occurrences: 19

Context: ...NET_STANDARD_MEAN,     IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     infe...

[View in documentation](image_processing_videomae.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_videomae.py_docs.md)

### `ImageInput`

Occurrences: 5

Context: ... IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     infer_channel_dimens...

[View in documentation](image_processing_videomae.py_docs.md)

### `Optional`

Occurrences: 31

Context: ...cessor class for VideoMAE."""  from typing import Optional, Union  import numpy as np  from ...image_process...

[View in documentation](image_processing_videomae.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ...date_preprocess_arguments, ) from ...utils import TensorType, filter_out_non_signature_kwargs, is_vision_avail...

[View in documentation](image_processing_videomae.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...age(videos):         return [[videos]]      raise ValueError(f"Could not make batched video from {videos}")   ...

[View in documentation](image_processing_videomae.py_docs.md)

### `VideoMAEImageProcessor`

Occurrences: 2

Context: ...videos}")   @requires(backends=("vision",)) class VideoMAEImageProcessor(BaseImageProcessor):     r"""     Constructs a Vi...

[View in documentation](image_processing_videomae.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...    model_input_names = ["pixel_values"]      def __init__(         self,         do_resize: bool = True,   ...

[View in documentation](image_processing_videomae.py_docs.md)

### `_preprocess_image`

Occurrences: 2

Context: ..._format,             **kwargs,         )      def _preprocess_image(         self,         image: ImageInput,        ...

[View in documentation](image_processing_videomae.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...      if do_center_crop:             image = self.center_crop(image, size=crop_size, input_data_format=input_da...

[View in documentation](image_processing_videomae.py_docs.md)

### `channels_first`

Occurrences: 1

Context: ...e input image. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_videomae.py_docs.md)

### `channels_last`

Occurrences: 1

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_videomae.py_docs.md)

### `crop_size`

Occurrences: 28

Context: ...hether to center crop the image to the specified `crop_size`. Can be overridden by the `do_center_crop`      ...

[View in documentation](image_processing_videomae.py_docs.md)

### `data_format`

Occurrences: 10

Context: ...Resampling = PILImageResampling.BILINEAR,         data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_videomae.py_docs.md)

### `default_to_square`

Occurrences: 4

Context: ...st_edge": 224}         size = get_size_dict(size, default_to_square=False)         crop_size = crop_size if crop_size...

[View in documentation](image_processing_videomae.py_docs.md)

### `do_center_crop`

Occurrences: 17

Context: ...r in the             `preprocess` method.         do_center_crop (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_videomae.py_docs.md)

### `do_centre_crop`

Occurrences: 1

Context: ...enter_crop (`bool`, *optional*, defaults to `self.do_centre_crop`):                 Whether to centre crop the ima...

[View in documentation](image_processing_videomae.py_docs.md)

### `do_normalize`

Occurrences: 18

Context: ...r             in the `preprocess` method.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_videomae.py_docs.md)

### `do_rescale`

Occurrences: 22

Context: ...r in the             `preprocess` method.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_videomae.py_docs.md)

### `do_resize`

Occurrences: 19

Context: ...ts a VideoMAE image processor.      Args:         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_videomae.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 2

Context: ...ess_arguments, ) from ...utils import TensorType, filter_out_non_signature_kwargs, is_vision_available, logging from ...utils.impor...

[View in documentation](image_processing_videomae.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...on_available():     import PIL   logger = logging.get_logger(__name__)   def make_batched(videos) -> list[list...

[View in documentation](image_processing_videomae.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 2

Context: ...t_size_dict from ...image_transforms import (     get_resize_output_image_size,     resize,     to_channel_dimension_format, ) f...

[View in documentation](image_processing_videomae.py_docs.md)

### `get_size_dict`

Occurrences: 6

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     get_resize_...

[View in documentation](image_processing_videomae.py_docs.md)

### `image_mean`

Occurrences: 19

Context: ...r in the `preprocess`             method.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_videomae.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size...

[View in documentation](image_processing_videomae.py_docs.md)

### `image_std`

Occurrences: 19

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_videomae.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     get_resize_output_image_size,     re...

[View in documentation](image_processing_videomae.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...esize,     to_channel_dimension_format, ) from ...image_utils import (     IMAGENET_STANDARD_MEAN,     IMAGENET...

[View in documentation](image_processing_videomae.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...wargs, is_vision_available, logging from ...utils.import_utils import requires   if is_vision_available():     i...

[View in documentation](image_processing_videomae.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 2

Context: ...sion,     ImageInput,     PILImageResampling,     infer_channel_dimension_format,     is_scaled_image,     is_valid_image,     to_...

[View in documentation](image_processing_videomae.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...= to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format)         return image      @fil...

[View in documentation](image_processing_videomae.py_docs.md)

### `input_data_format`

Occurrences: 22

Context: ...nal[Union[str, ChannelDimension]] = None,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_videomae.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...sampling,     infer_channel_dimension_format,     is_scaled_image,     is_valid_image,     to_numpy_array,     vali...

[View in documentation](image_processing_videomae.py_docs.md)

### `is_valid_image`

Occurrences: 4

Context: ...hannel_dimension_format,     is_scaled_image,     is_valid_image,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_videomae.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...port TensorType, filter_out_non_signature_kwargs, is_vision_available, logging from ...utils.import_utils import requir...

[View in documentation](image_processing_videomae.py_docs.md)

### `make_batched`

Occurrences: 2

Context: ...PIL   logger = logging.get_logger(__name__)   def make_batched(videos) -> list[list[ImageInput]]:     if isinsta...

[View in documentation](image_processing_videomae.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...arameter in the `preprocess` method.     """      model_input_names = ["pixel_values"]      def __init__(         sel...

[View in documentation](image_processing_videomae.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...            - `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                     - `Ch...

[View in documentation](image_processing_videomae.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...E."""  from typing import Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_videomae.py_docs.md)

### `output_size`

Occurrences: 3

Context: ...)         if "shortest_edge" in size:             output_size = get_resize_output_image_size(                 i...

[View in documentation](image_processing_videomae.py_docs.md)

### `param_name`

Occurrences: 2

Context: ...224}         crop_size = get_size_dict(crop_size, param_name="crop_size")          self.do_resize = do_resize ...

[View in documentation](image_processing_videomae.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...ocess` method.     """      model_input_names = ["pixel_values"]      def __init__(         self,         do_res...

[View in documentation](image_processing_videomae.py_docs.md)

### `preprocess`

Occurrences: 12

Context: ... by the             `do_resize` parameter in the `preprocess` method.         size (`dict[str, int]` *optional...

[View in documentation](image_processing_videomae.py_docs.md)

### `requires`

Occurrences: 2

Context: ...ilable, logging from ...utils.import_utils import requires   if is_vision_available():     import PIL   logg...

[View in documentation](image_processing_videomae.py_docs.md)

### `rescale_factor`

Occurrences: 19

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by the `do_rescale`          ...

[View in documentation](image_processing_videomae.py_docs.md)

### `resize`

Occurrences: 8

Context: ...ms import (     get_resize_output_image_size,     resize,     to_channel_dimension_format, ) from ...image...

[View in documentation](image_processing_videomae.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...tional[Union[float, list[float]]] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_videomae.py_docs.md)

### `shortest_edge`

Occurrences: 7

Context: ...size (`dict[str, int]` *optional*, defaults to `{"shortest_edge": 224}`):             Size of the output image af...

[View in documentation](image_processing_videomae.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...": videos}         return BatchFeature(data=data, tensor_type=return_tensors)   __all__ = ["VideoMAEImageProces...

[View in documentation](image_processing_videomae.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 2

Context: ...    get_resize_output_image_size,     resize,     to_channel_dimension_format, ) from ...image_utils import (     IMAGENET_STAN...

[View in documentation](image_processing_videomae.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...mat,     is_scaled_image,     is_valid_image,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_videomae.py_docs.md)

### `typing`

Occurrences: 1

Context: .... """Image processor class for VideoMAE."""  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](image_processing_videomae.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...mage,     is_valid_image,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...uti...

[View in documentation](image_processing_videomae.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ..._image,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...utils import TensorType, filter_out_no...

[View in documentation](image_processing_videomae.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...le and is_scaled_image(image):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_videomae.py_docs.md)

