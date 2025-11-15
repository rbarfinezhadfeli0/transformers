# Keywords: image_processing_deepseek_vl_hybrid.py

**File**: `src/transformers/models/deepseek_vl_hybrid/image_processing_deepseek_vl_hybrid.py`
**Keywords extracted**: 83

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor from ...image_processing_utils_fast import BatchF...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...cessor from ...image_processing_utils_fast import BatchFeature, get_size_dict from ...image_transforms import co...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `ChannelDimension`

Occurrences: 31

Context: ... (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     get_...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `DeepseekVLHybridImageProcessor`

Occurrences: 2

Context: ...on[float, list[float], tuple[float, ...]]   class DeepseekVLHybridImageProcessor(BaseImageProcessor):     r"""     Constructs a DE...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `DeepseekVLHybridImageProcessorKwargs`

Occurrences: 2

Context: ...L   logger = logging.get_logger(__name__)   class DeepseekVLHybridImageProcessorKwargs(ImagesKwargs, total=False):     r"""     min_size...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # Copyright 2025 Deepseek AI and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ...N,     OPENAI_CLIP_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     get_image_size,     ...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...cess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorType, filter_out_non_s...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `Optional`

Occurrences: 29

Context: ...imitations under the License.  from typing import Optional, Union  import numpy as np  from ...image_process...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ...ng_utils import ImagesKwargs from ...utils import TensorType, filter_out_non_signature_kwargs, is_vision_avail...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...ize["height"] != size["width"]:             raise ValueError(                 f"Output height and width must b...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...s = DeepseekVLHybridImageProcessorKwargs      def __init__(         self,         do_resize: bool = True,   ...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `all_high_res_images`

Occurrences: 3

Context: ...ormat(images[0])          all_images = []         all_high_res_images = []         for image in images:             # h...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `all_images`

Occurrences: 3

Context: ...nfer_channel_dimension_format(images[0])          all_images = []         all_high_res_images = []         for...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `background_color`

Occurrences: 22

Context: ...e         if image_mean is None:             self.background_color = (127, 127, 127)         else:             self....

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `channels_first`

Occurrences: 6

Context: ...image is used. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `channels_last`

Occurrences: 6

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `convert_to_rgb`

Occurrences: 2

Context: ...re, get_size_dict from ...image_transforms import convert_to_rgb, resize, to_channel_dimension_format from ...imag...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `data_format`

Occurrences: 12

Context: ...eResampling = PILImageResampling.BICUBIC,         data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `deepseek_vl_hybrid`

Occurrences: 1

Context: ...omatically generated from src/transformers/models/deepseek_vl_hybrid/modular_deepseek_vl_hybrid.py. #               Do...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `default_to_square`

Occurrences: 3

Context: ...     high_res_size = get_size_dict(high_res_size, default_to_square=True)          self.high_res_size = high_res_size...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `do_convert_rgb`

Occurrences: 12

Context: ...td` parameter in the `preprocess` method.         do_convert_rgb (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `do_normalize`

Occurrences: 20

Context: ...or` parameter in the `preprocess` method.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `do_pad`

Occurrences: 13

Context: ...     Whether to convert the image to RGB.         do_pad (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `do_rescale`

Occurrences: 20

Context: ...le` parameter in the `preprocess` method.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `do_resize`

Occurrences: 20

Context: ...use if resizing the image. Only has an effect if `do_resize` is set to `True`. Can be         overridden by t...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `fetch_images`

Occurrences: 1

Context: ...t_size_dict(high_res_size)          images = self.fetch_images(images)         images = make_flat_list_of_images...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 2

Context: ...ort ImagesKwargs from ...utils import TensorType, filter_out_non_signature_kwargs, is_vision_available, logging   if is_vision_avai...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `get_image_size`

Occurrences: 3

Context: ...sion,     ImageInput,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scale...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...on_available():     import PIL   logger = logging.get_logger(__name__)   class DeepseekVLHybridImageProcessorK...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `get_size_dict`

Occurrences: 6

Context: ....image_processing_utils_fast import BatchFeature, get_size_dict from ...image_transforms import convert_to_rgb, r...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `high_res_background_color`

Occurrences: 2

Context: ... if high_res_image_mean is None:             self.high_res_background_color = (127, 127, 127)         else:             self....

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `high_res_image`

Occurrences: 14

Context: ...s = []         for image in images:             # high_res_image: resize (high) -> rescale -> normalize (high)    ...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `high_res_image_mean`

Occurrences: 19

Context: ...sample` parameter in the `preprocess` method.     high_res_image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `high_res_image_std`

Occurrences: 17

Context: ...e_mean` parameter in the `preprocess` method.     high_res_image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `high_res_pixel_values`

Occurrences: 2

Context: ...   """      model_input_names = ["pixel_values", "high_res_pixel_values"]     valid_kwargs = DeepseekVLHybridImageProcess...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `high_res_resample`

Occurrences: 15

Context: ...parameter in the `preprocess`         method.     high_res_resample (`PILImageResampling`, *optional*, defaults to `R...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `high_res_size`

Occurrences: 21

Context: ...      falls below this value after resizing.      high_res_size (`dict`, *optional*, defaults to `{"height": 1024...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `high_res_size_dict`

Occurrences: 2

Context: ..._size is not None else self.high_res_size         high_res_size_dict = get_size_dict(high_res_size)          images = ...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `image_mean`

Occurrences: 19

Context: ...ze` parameter in the `preprocess` method.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor from ...image_processin...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...rocessing_utils import BaseImageProcessor from ...image_processing_utils_fast import BatchFeature, get_size_dict from ...image_...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `image_std`

Occurrences: 17

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...s_fast import BatchFeature, get_size_dict from ...image_transforms import convert_to_rgb, resize, to_channel_dimensi...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ..._rgb, resize, to_channel_dimension_format from ...image_utils import (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_ST...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 3

Context: ...,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `input`

Occurrences: 10

Context: ...ge. If unset, the channel dimension format of the input                 image is used. Can be one of:    ...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `input_channel_dim`

Occurrences: 2

Context: ...= to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format)             high_res_image = t...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `input_data_format`

Occurrences: 35

Context: ...nal[Union[str, ChannelDimension]] = None,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...age_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...port TensorType, filter_out_non_signature_kwargs, is_vision_available, logging   if is_vision_available():     import P...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `low_res_image`

Occurrences: 1

Context: ...igh) -> rescale -> normalize (high)             # low_res_image:  resize (high) -> rescale -> resize (low) -> nor...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `max_dim`

Occurrences: 9

Context: ...e             )             return image          max_dim = max(height, width)          # Ensure background...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `max_size`

Occurrences: 2

Context: ... get_image_size(image, input_data_format)         max_size = max(height, width)          size = get_size_dic...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `min_size`

Occurrences: 8

Context: ...orKwargs(ImagesKwargs, total=False):     r"""     min_size (`int`, *optional*, defaults to 14):         The ...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...r to pad the image to square or not.     """      model_input_names = ["pixel_values", "high_res_pixel_values"]     v...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `modular_deepseek_vl_hybrid`

Occurrences: 2

Context: ...d from src/transformers/models/deepseek_vl_hybrid/modular_deepseek_vl_hybrid.py. #               Do NOT edit this file manuall...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `num_channels`

Occurrences: 17

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                 - `"chann...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...ense.  from typing import Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `output_size_nonpadded`

Occurrences: 2

Context: ... is scaled according to the aspect ratio.         output_size_nonpadded = [             max(int(height * delta), self.min...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `pad_to_square`

Occurrences: 3

Context: ...x size`                     high_res_image = self.pad_to_square(                         image=high_res_image,   ...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...square or not.     """      model_input_names = ["pixel_values", "high_res_pixel_values"]     valid_kwargs = Dee...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `preprocess`

Occurrences: 21

Context: ...erridden by the `high_res_size` parameter in the `preprocess`         method.     high_res_resample (`PILImage...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ges,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorTy...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `rescale_factor`

Occurrences: 17

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by the             `do_rescal...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `resize`

Occurrences: 12

Context: ...t from ...image_transforms import convert_to_rgb, resize, to_channel_dimension_format from ...image_utils ...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...tional[Union[float, list[float]]] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `size_dict`

Occurrences: 2

Context: ...= size if size is not None else self.size         size_dict = get_size_dict(size)         high_res_size = hig...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...es_images}         return BatchFeature(data=data, tensor_type=return_tensors)      def pad_to_square(         s...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 4

Context: .....image_transforms import convert_to_rgb, resize, to_channel_dimension_format from ...image_utils import (     OPENAI_CLIP_MEAN...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...s_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...pro...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...s = ["pixel_values", "high_res_pixel_values"]     valid_kwargs = DeepseekVLHybridImageProcessorKwargs      def _...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...nd is_scaled_image(images[0]):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_deepseek_vl_hybrid.py_docs.md)

