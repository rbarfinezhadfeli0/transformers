# Keywords: image_processing_chameleon.py

**File**: `src/transformers/models/chameleon/image_processing_chameleon.py`
**Keywords extracted**: 65

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transf...

[View in documentation](image_processing_chameleon.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import ge...

[View in documentation](image_processing_chameleon.py_docs.md)

### `ChameleonImageProcessor`

Occurrences: 2

Context: ... if is_vision_available():     import PIL   class ChameleonImageProcessor(BaseImageProcessor):     r"""     Constructs a Ch...

[View in documentation](image_processing_chameleon.py_docs.md)

### `ChannelDimension`

Occurrences: 16

Context: ...dimension_format from ...image_utils import (     ChannelDimension,     ImageInput,     PILImageResampling,     infe...

[View in documentation](image_processing_chameleon.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 Meta Inc. and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_chameleon.py_docs.md)

### `ImageInput`

Occurrences: 6

Context: ......image_utils import (     ChannelDimension,     ImageInput,     PILImageResampling,     infer_channel_dimens...

[View in documentation](image_processing_chameleon.py_docs.md)

### `Optional`

Occurrences: 21

Context: ...essor class for Chameleon."""  from typing import Optional, Union  import numpy as np  from ...image_process...

[View in documentation](image_processing_chameleon.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ...date_preprocess_arguments, ) from ...utils import TensorType, filter_out_non_signature_kwargs, is_vision_avail...

[View in documentation](image_processing_chameleon.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...], size["width"])         else:             raise ValueError("Size must contain either 'shortest_edge' or 'hei...

[View in documentation](image_processing_chameleon.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...    model_input_names = ["pixel_values"]      def __init__(         self,         do_resize: bool = True,   ...

[View in documentation](image_processing_chameleon.py_docs.md)

### `all_images`

Occurrences: 3

Context: ...infer_channel_dimension_format(images[0])         all_images = []         for image in images:             if ...

[View in documentation](image_processing_chameleon.py_docs.md)

### `blend_rgba`

Occurrences: 2

Context: ...    if do_convert_rgb:             images = [self.blend_rgba(image) for image in images]          # All transf...

[View in documentation](image_processing_chameleon.py_docs.md)

### `center_crop`

Occurrences: 2

Context: ...         Size of the output image after applying `center_crop`. Can be overridden by `crop_size` in the `prepro...

[View in documentation](image_processing_chameleon.py_docs.md)

### `channels_first`

Occurrences: 2

Context: ... output image. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_chameleon.py_docs.md)

### `channels_last`

Occurrences: 2

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_chameleon.py_docs.md)

### `crop_size`

Occurrences: 25

Context: ...hether to center crop the image to the specified `crop_size`. Can be overridden by `do_center_crop` in the   ...

[View in documentation](image_processing_chameleon.py_docs.md)

### `data_format`

Occurrences: 7

Context: ...eResampling = PILImageResampling.BICUBIC,         data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_chameleon.py_docs.md)

### `default_to_square`

Occurrences: 8

Context: ...st_edge": 512}         size = get_size_dict(size, default_to_square=False)         crop_size = crop_size if crop_size...

[View in documentation](image_processing_chameleon.py_docs.md)

### `do_center_crop`

Occurrences: 16

Context: ...by `resample` in the `preprocess` method.         do_center_crop (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_chameleon.py_docs.md)

### `do_convert_rgb`

Occurrences: 12

Context: ...td` parameter in the `preprocess` method.         do_convert_rgb (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_chameleon.py_docs.md)

### `do_normalize`

Occurrences: 17

Context: ...` in the `preprocess`             method.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_chameleon.py_docs.md)

### `do_rescale`

Occurrences: 19

Context: ...` in the `preprocess`             method.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_chameleon.py_docs.md)

### `do_resize`

Occurrences: 16

Context: ...s a Chameleon image processor.      Args:         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_chameleon.py_docs.md)

### `fetch_images`

Occurrences: 1

Context: ...e else self.do_convert_rgb          images = self.fetch_images(images)         images = make_flat_list_of_images...

[View in documentation](image_processing_chameleon.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 2

Context: ...ess_arguments, ) from ...utils import TensorType, filter_out_non_signature_kwargs, is_vision_available, logging   logger = logging....

[View in documentation](image_processing_chameleon.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..., is_vision_available, logging   logger = logging.get_logger(__name__)  if is_vision_available():     import P...

[View in documentation](image_processing_chameleon.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 2

Context: ...re, get_size_dict from ...image_transforms import get_resize_output_image_size, resize, to_channel_dimension_format from ...imag...

[View in documentation](image_processing_chameleon.py_docs.md)

### `get_size_dict`

Occurrences: 5

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import get_resize_output...

[View in documentation](image_processing_chameleon.py_docs.md)

### `image_mean`

Occurrences: 16

Context: ...do_normalize` in the `preprocess` method.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_chameleon.py_docs.md)

### `image_processing_clip`

Occurrences: 1

Context: ...t_rgb      # Copied from transformers.models.clip.image_processing_clip.CLIPImageProcessor.resize     def resize(        ...

[View in documentation](image_processing_chameleon.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size...

[View in documentation](image_processing_chameleon.py_docs.md)

### `image_std`

Occurrences: 17

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_chameleon.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ageProcessor, BatchFeature, get_size_dict from ...image_transforms import get_resize_output_image_size, resize, to_c...

[View in documentation](image_processing_chameleon.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...size, resize, to_channel_dimension_format from ...image_utils import (     ChannelDimension,     ImageInput,   ...

[View in documentation](image_processing_chameleon.py_docs.md)

### `img_rgb`

Occurrences: 2

Context: ...        alpha = img_rgba[:, :, 3] / 255.0         img_rgb = (1 - alpha[:, :, np.newaxis]) * 255 + alpha[:, ...

[View in documentation](image_processing_chameleon.py_docs.md)

### `img_rgba`

Occurrences: 4

Context: ....mode == "RGB":             return image          img_rgba = np.array(image.convert("RGBA"))          # If t...

[View in documentation](image_processing_chameleon.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 2

Context: ...sion,     ImageInput,     PILImageResampling,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](image_processing_chameleon.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...  to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format)             for image in all_i...

[View in documentation](image_processing_chameleon.py_docs.md)

### `input_data_format`

Occurrences: 19

Context: ...nal[Union[str, ChannelDimension]] = None,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_chameleon.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...sampling,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_chameleon.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...port TensorType, filter_out_non_signature_kwargs, is_vision_available, logging   logger = logging.get_logger(__name__) ...

[View in documentation](image_processing_chameleon.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_chameleon.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...Whether to convert the image to RGB.     """      model_input_names = ["pixel_values"]      def __init__(         sel...

[View in documentation](image_processing_chameleon.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                 - `"chann...

[View in documentation](image_processing_chameleon.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...n."""  from typing import Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_chameleon.py_docs.md)

### `output_size`

Occurrences: 2

Context: ...hortest_edge' or 'height' and 'width'.")          output_size = get_resize_output_image_size(             image...

[View in documentation](image_processing_chameleon.py_docs.md)

### `param_name`

Occurrences: 3

Context: ... get_size_dict(crop_size, default_to_square=True, param_name="crop_size")          self.do_resize = do_resize ...

[View in documentation](image_processing_chameleon.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ... image to RGB.     """      model_input_names = ["pixel_values"]      def __init__(         self,         do_res...

[View in documentation](image_processing_chameleon.py_docs.md)

### `preprocess`

Occurrences: 13

Context: ... be overridden by             `do_resize` in the `preprocess` method.         size (`dict[str, int]` *optional...

[View in documentation](image_processing_chameleon.py_docs.md)

### `rescale_factor`

Occurrences: 16

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by `do_rescale` in           ...

[View in documentation](image_processing_chameleon.py_docs.md)

### `resize`

Occurrences: 8

Context: ...e_transforms import get_resize_output_image_size, resize, to_channel_dimension_format from ...image_utils ...

[View in documentation](image_processing_chameleon.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...   do_convert_rgb: Optional[bool] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_chameleon.py_docs.md)

### `shortest_edge`

Occurrences: 8

Context: ...size (`dict[str, int]` *optional*, defaults to `{"shortest_edge": 512}`):             Size of the image after res...

[View in documentation](image_processing_chameleon.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...": images}         return BatchFeature(data=data, tensor_type=return_tensors)      def blend_rgba(self, image: ...

[View in documentation](image_processing_chameleon.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 2

Context: ...orms import get_resize_output_image_size, resize, to_channel_dimension_format from ...image_utils import (     ChannelDimension...

[View in documentation](image_processing_chameleon.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...s_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_chameleon.py_docs.md)

### `transformers.models.clip.image_processing_clip.CLIPImageProcessor.resize`

Occurrences: 1

Context: ...o_convert_rgb = do_convert_rgb      # Copied from transformers.models.clip.image_processing_clip.CLIPImageProcessor.resize     def resize(         self,         image: np.n...

[View in documentation](image_processing_chameleon.py_docs.md)

### `typing`

Occurrences: 1

Context: ... """Image processor class for Chameleon."""  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](image_processing_chameleon.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...uti...

[View in documentation](image_processing_chameleon.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...utils import TensorType, filter_out_no...

[View in documentation](image_processing_chameleon.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...nd is_scaled_image(images[0]):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_chameleon.py_docs.md)

