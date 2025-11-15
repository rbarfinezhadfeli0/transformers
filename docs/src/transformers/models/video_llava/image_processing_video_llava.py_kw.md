# Keywords: image_processing_video_llava.py

**File**: `src/transformers/models/video_llava/image_processing_video_llava.py`
**Keywords extracted**: 62

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transf...

[View in documentation](image_processing_video_llava.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import ( ...

[View in documentation](image_processing_video_llava.py_docs.md)

### `ChannelDimension`

Occurrences: 19

Context: ... (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     infe...

[View in documentation](image_processing_video_llava.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_video_llava.py_docs.md)

### `ImageInput`

Occurrences: 4

Context: ...N,     OPENAI_CLIP_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     infer_channel_dimens...

[View in documentation](image_processing_video_llava.py_docs.md)

### `Optional`

Occurrences: 35

Context: ...sor class for Video-LLaVA."""  from typing import Optional, Union  import numpy as np  from ...image_process...

[View in documentation](image_processing_video_llava.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ...date_preprocess_arguments, ) from ...utils import TensorType, filter_out_non_signature_kwargs, logging   logge...

[View in documentation](image_processing_video_llava.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...], size["width"])         else:             raise ValueError("Size must contain either 'shortest_edge' or 'hei...

[View in documentation](image_processing_video_llava.py_docs.md)

### `VideoLlavaImageProcessor`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class VideoLlavaImageProcessor(BaseImageProcessor):     r"""     Constructs a CL...

[View in documentation](image_processing_video_llava.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...    model_input_names = ["pixel_values"]      def __init__(         self,         do_resize: bool = True,   ...

[View in documentation](image_processing_video_llava.py_docs.md)

### `_preprocess_image`

Occurrences: 2

Context: ...         pixel_values_images = [             self._preprocess_image(                 image=image,                 do_...

[View in documentation](image_processing_video_llava.py_docs.md)

### `center_crop`

Occurrences: 2

Context: ...         Size of the output image after applying `center_crop`. Can be overridden by `crop_size` in the `prepro...

[View in documentation](image_processing_video_llava.py_docs.md)

### `channels_first`

Occurrences: 2

Context: ... output image. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_video_llava.py_docs.md)

### `channels_last`

Occurrences: 2

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_video_llava.py_docs.md)

### `convert_to_rgb`

Occurrences: 2

Context: ...t_size_dict from ...image_transforms import (     convert_to_rgb,     get_resize_output_image_size,     resize,   ...

[View in documentation](image_processing_video_llava.py_docs.md)

### `crop_size`

Occurrences: 28

Context: ...hether to center crop the image to the specified `crop_size`. Can be overridden by `do_center_crop` in the   ...

[View in documentation](image_processing_video_llava.py_docs.md)

### `data_format`

Occurrences: 10

Context: ...eResampling = PILImageResampling.BICUBIC,         data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_video_llava.py_docs.md)

### `default_to_square`

Occurrences: 8

Context: ...st_edge": 224}         size = get_size_dict(size, default_to_square=False)         crop_size = crop_size if crop_size...

[View in documentation](image_processing_video_llava.py_docs.md)

### `do_center_crop`

Occurrences: 19

Context: ...by `resample` in the `preprocess` method.         do_center_crop (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_video_llava.py_docs.md)

### `do_convert_rgb`

Occurrences: 15

Context: ...td` parameter in the `preprocess` method.         do_convert_rgb (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_video_llava.py_docs.md)

### `do_normalize`

Occurrences: 20

Context: ...` in the `preprocess`             method.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_video_llava.py_docs.md)

### `do_rescale`

Occurrences: 22

Context: ...` in the `preprocess`             method.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_video_llava.py_docs.md)

### `do_resize`

Occurrences: 19

Context: ...tructs a CLIP image processor.      Args:         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_video_llava.py_docs.md)

### `encoded_outputs`

Occurrences: 2

Context: ...ixel_values_images": pixel_values_images}         encoded_outputs = BatchFeature(data, tensor_type=return_tensors) ...

[View in documentation](image_processing_video_llava.py_docs.md)

### `fetch_images`

Occurrences: 1

Context: ... if images is not None:             images = self.fetch_images(images)             images = make_flat_list_of_im...

[View in documentation](image_processing_video_llava.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 2

Context: ...ess_arguments, ) from ...utils import TensorType, filter_out_non_signature_kwargs, logging   logger = logging.get_logger(__name__) ...

[View in documentation](image_processing_video_llava.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._non_signature_kwargs, logging   logger = logging.get_logger(__name__)   class VideoLlavaImageProcessor(BaseIm...

[View in documentation](image_processing_video_llava.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 2

Context: ...image_transforms import (     convert_to_rgb,     get_resize_output_image_size,     resize,     to_channel_dimension_format, ) f...

[View in documentation](image_processing_video_llava.py_docs.md)

### `get_size_dict`

Occurrences: 5

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     convert_to_...

[View in documentation](image_processing_video_llava.py_docs.md)

### `image_mean`

Occurrences: 19

Context: ...do_normalize` in the `preprocess` method.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_video_llava.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size...

[View in documentation](image_processing_video_llava.py_docs.md)

### `image_std`

Occurrences: 20

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_video_llava.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     convert_to_rgb,     get_resize_outpu...

[View in documentation](image_processing_video_llava.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...esize,     to_channel_dimension_format, ) from ...image_utils import (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_ST...

[View in documentation](image_processing_video_llava.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 2

Context: ...sion,     ImageInput,     PILImageResampling,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](image_processing_video_llava.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...= to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format)          return image   __all_...

[View in documentation](image_processing_video_llava.py_docs.md)

### `input_data_format`

Occurrences: 22

Context: ...nal[Union[str, ChannelDimension]] = None,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_video_llava.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...sampling,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_video_llava.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_video_llava.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...Whether to convert the image to RGB.     """      model_input_names = ["pixel_values"]      def __init__(         sel...

[View in documentation](image_processing_video_llava.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                 - `"chann...

[View in documentation](image_processing_video_llava.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...A."""  from typing import Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_video_llava.py_docs.md)

### `output_size`

Occurrences: 2

Context: ...hortest_edge' or 'height' and 'width'.")          output_size = get_resize_output_image_size(             image...

[View in documentation](image_processing_video_llava.py_docs.md)

### `param_name`

Occurrences: 3

Context: ... get_size_dict(crop_size, default_to_square=True, param_name="crop_size")          self.do_resize = do_resize ...

[View in documentation](image_processing_video_llava.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ... image to RGB.     """      model_input_names = ["pixel_values"]      def __init__(         self,         do_res...

[View in documentation](image_processing_video_llava.py_docs.md)

### `pixel_values_images`

Occurrences: 3

Context: ....Image, numpy.ndarray, or torch.Tensor")          pixel_values_images = [             self._preprocess_image(          ...

[View in documentation](image_processing_video_llava.py_docs.md)

### `preprocess`

Occurrences: 13

Context: ... be overridden by             `do_resize` in the `preprocess` method.         size (`dict[str, int]` *optional...

[View in documentation](image_processing_video_llava.py_docs.md)

### `rescale_factor`

Occurrences: 19

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by `do_rescale` in           ...

[View in documentation](image_processing_video_llava.py_docs.md)

### `resize`

Occurrences: 7

Context: ...ert_to_rgb,     get_resize_output_image_size,     resize,     to_channel_dimension_format, ) from ...image...

[View in documentation](image_processing_video_llava.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...   do_convert_rgb: Optional[bool] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_video_llava.py_docs.md)

### `shortest_edge`

Occurrences: 8

Context: ...size (`dict[str, int]` *optional*, defaults to `{"shortest_edge": 224}`):             Size of the image after res...

[View in documentation](image_processing_video_llava.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...ges}         encoded_outputs = BatchFeature(data, tensor_type=return_tensors)          return encoded_outputs  ...

[View in documentation](image_processing_video_llava.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 2

Context: ...    get_resize_output_image_size,     resize,     to_channel_dimension_format, ) from ...image_utils import (     OPENAI_CLIP_M...

[View in documentation](image_processing_video_llava.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...s_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_video_llava.py_docs.md)

### `typing`

Occurrences: 1

Context: ...""Image processor class for Video-LLaVA."""  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](image_processing_video_llava.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...uti...

[View in documentation](image_processing_video_llava.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...utils import TensorType, filter_out_no...

[View in documentation](image_processing_video_llava.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...le and is_scaled_image(image):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_video_llava.py_docs.md)

