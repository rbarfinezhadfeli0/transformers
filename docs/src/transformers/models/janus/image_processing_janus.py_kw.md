# Keywords: image_processing_janus.py

**File**: `src/transformers/models/janus/image_processing_janus.py`
**Keywords extracted**: 79

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transf...

[View in documentation](image_processing_janus.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import co...

[View in documentation](image_processing_janus.py_docs.md)

### `ChannelDimension`

Occurrences: 37

Context: ... (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     get_...

[View in documentation](image_processing_janus.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...coding=utf-8 # Copyright 2025 Deepseek AI and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](image_processing_janus.py_docs.md)

### `ImageInput`

Occurrences: 4

Context: ...N,     OPENAI_CLIP_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     get_image_size,     ...

[View in documentation](image_processing_janus.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...cess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorType, filter_out_non_s...

[View in documentation](image_processing_janus.py_docs.md)

### `Iterable`

Occurrences: 7

Context: ...s under the License.  from collections.abc import Iterable from typing import Optional, Union  import numpy ...

[View in documentation](image_processing_janus.py_docs.md)

### `JanusImageProcessor`

Occurrences: 2

Context: ...fter resizing.     """      min_size: int   class JanusImageProcessor(BaseImageProcessor):     r"""     Constructs a JA...

[View in documentation](image_processing_janus.py_docs.md)

### `JanusImageProcessorKwargs`

Occurrences: 2

Context: ...L   logger = logging.get_logger(__name__)   class JanusImageProcessorKwargs(ImagesKwargs, total=False):     r"""     min_size...

[View in documentation](image_processing_janus.py_docs.md)

### `NumPy`

Occurrences: 1

Context: ...          image = to_numpy_array(image)  # Ensure NumPy format              if do_normalize:             ...

[View in documentation](image_processing_janus.py_docs.md)

### `Optional`

Occurrences: 31

Context: ...ollections.abc import Iterable from typing import Optional, Union  import numpy as np  from ...image_process...

[View in documentation](image_processing_janus.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ...ng_utils import ImagesKwargs from ...utils import TensorType, filter_out_non_signature_kwargs, is_vision_avail...

[View in documentation](image_processing_janus.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...ize["height"] != size["width"]:             raise ValueError(                 f"Output height and width must b...

[View in documentation](image_processing_janus.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...valid_kwargs = JanusImageProcessorKwargs      def __init__(         self,         do_resize: bool = True,   ...

[View in documentation](image_processing_janus.py_docs.md)

### `background_color`

Occurrences: 20

Context: ...e         if image_mean is None:             self.background_color = (127, 127, 127)         else:             self....

[View in documentation](image_processing_janus.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ...rgs:             image (`torch.Tensor` of shape `(batch_size, num_channels, image_size, image_size)` or `(num_...

[View in documentation](image_processing_janus.py_docs.md)

### `channels_first`

Occurrences: 7

Context: ...image is used. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_janus.py_docs.md)

### `channels_last`

Occurrences: 7

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_janus.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from collections.abc import Iterable from typing import Optional, Unio...

[View in documentation](image_processing_janus.py_docs.md)

### `convert_to_rgb`

Occurrences: 2

Context: ...re, get_size_dict from ...image_transforms import convert_to_rgb, resize, to_channel_dimension_format from ...imag...

[View in documentation](image_processing_janus.py_docs.md)

### `data_format`

Occurrences: 11

Context: ...eResampling = PILImageResampling.BICUBIC,         data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_janus.py_docs.md)

### `default_to_square`

Occurrences: 3

Context: ... "width": 384}         size = get_size_dict(size, default_to_square=True)          self.do_resize = do_resize        ...

[View in documentation](image_processing_janus.py_docs.md)

### `do_convert_rgb`

Occurrences: 12

Context: ...td` parameter in the `preprocess` method.         do_convert_rgb (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_janus.py_docs.md)

### `do_normalize`

Occurrences: 25

Context: ...or` parameter in the `preprocess` method.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_janus.py_docs.md)

### `do_pad`

Occurrences: 12

Context: ...     Whether to convert the image to RGB.         do_pad (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_janus.py_docs.md)

### `do_rescale`

Occurrences: 27

Context: ...le` parameter in the `preprocess` method.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_janus.py_docs.md)

### `do_resize`

Occurrences: 17

Context: ...ructs a JANUS image processor.      Args:         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_janus.py_docs.md)

### `encoded_outputs`

Occurrences: 2

Context: ...ta_format) for image in images         ]          encoded_outputs = BatchFeature(data={"pixel_values": images}, ten...

[View in documentation](image_processing_janus.py_docs.md)

### `fetch_images`

Occurrences: 1

Context: ...e, default_to_square=False)         images = self.fetch_images(images)         images = make_flat_list_of_images...

[View in documentation](image_processing_janus.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 2

Context: ...ort ImagesKwargs from ...utils import TensorType, filter_out_non_signature_kwargs, is_vision_available, logging   if is_vision_avai...

[View in documentation](image_processing_janus.py_docs.md)

### `get_image_size`

Occurrences: 3

Context: ...sion,     ImageInput,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scale...

[View in documentation](image_processing_janus.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...on_available():     import PIL   logger = logging.get_logger(__name__)   class JanusImageProcessorKwargs(Image...

[View in documentation](image_processing_janus.py_docs.md)

### `get_size_dict`

Occurrences: 4

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import convert_to_rgb, r...

[View in documentation](image_processing_janus.py_docs.md)

### `image_mean`

Occurrences: 35

Context: ...ze` parameter in the `preprocess` method.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_janus.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size...

[View in documentation](image_processing_janus.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...orch.Tensor` of shape `(batch_size, num_channels, image_size, image_size)` or `(num_channels, image_size, imag...

[View in documentation](image_processing_janus.py_docs.md)

### `image_std`

Occurrences: 34

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_janus.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ageProcessor, BatchFeature, get_size_dict from ...image_transforms import convert_to_rgb, resize, to_channel_dimensi...

[View in documentation](image_processing_janus.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ..._rgb, resize, to_channel_dimension_format from ...image_utils import (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_ST...

[View in documentation](image_processing_janus.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 4

Context: ...,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](image_processing_janus.py_docs.md)

### `input`

Occurrences: 13

Context: ...ge. If unset, the channel dimension format of the input                 image is used. Can be one of:    ...

[View in documentation](image_processing_janus.py_docs.md)

### `input_channel_dim`

Occurrences: 2

Context: ...  to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format) for image in images         ] ...

[View in documentation](image_processing_janus.py_docs.md)

### `input_data_format`

Occurrences: 38

Context: ...nal[Union[str, ChannelDimension]] = None,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_janus.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...age_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_janus.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...port TensorType, filter_out_non_signature_kwargs, is_vision_available, logging   if is_vision_available():     import P...

[View in documentation](image_processing_janus.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 3

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_janus.py_docs.md)

### `max_dim`

Occurrences: 9

Context: ...e             )             return image          max_dim = max(height, width)          # Ensure background...

[View in documentation](image_processing_janus.py_docs.md)

### `max_size`

Occurrences: 2

Context: ... get_image_size(image, input_data_format)         max_size = max(height, width)          size = get_size_dic...

[View in documentation](image_processing_janus.py_docs.md)

### `min_size`

Occurrences: 8

Context: ...orKwargs(ImagesKwargs, total=False):     r"""     min_size (`int`, *optional*, defaults to 14):         The ...

[View in documentation](image_processing_janus.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...r to pad the image to square or not.     """      model_input_names = ["pixel_values"]      valid_kwargs = JanusImage...

[View in documentation](image_processing_janus.py_docs.md)

### `modular_janus`

Occurrences: 2

Context: ...ally generated from src/transformers/models/janus/modular_janus.py. #               Do NOT edit this file manuall...

[View in documentation](image_processing_janus.py_docs.md)

### `num_channels`

Occurrences: 28

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                 - `"chann...

[View in documentation](image_processing_janus.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...erable from typing import Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_janus.py_docs.md)

### `output_size_nonpadded`

Occurrences: 2

Context: ... is scaled according to the aspect ratio.         output_size_nonpadded = [             max(int(height * delta), self.min...

[View in documentation](image_processing_janus.py_docs.md)

### `pad_to_square`

Occurrences: 2

Context: ...size`             images = [                 self.pad_to_square(                     image=image,                ...

[View in documentation](image_processing_janus.py_docs.md)

### `pixel_values`

Occurrences: 6

Context: ...square or not.     """      model_input_names = ["pixel_values"]      valid_kwargs = JanusImageProcessorKwargs  ...

[View in documentation](image_processing_janus.py_docs.md)

### `postprocess`

Occurrences: 2

Context: ...width, :] = image          return result      def postprocess(         self,         images: ImageInput,       ...

[View in documentation](image_processing_janus.py_docs.md)

### `preprocess`

Occurrences: 13

Context: ... by the             `do_resize` parameter in the `preprocess` method.         size (`dict`, *optional*, defaul...

[View in documentation](image_processing_janus.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ges,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorTy...

[View in documentation](image_processing_janus.py_docs.md)

### `rescale_factor`

Occurrences: 22

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by the             `do_rescal...

[View in documentation](image_processing_janus.py_docs.md)

### `resize`

Occurrences: 9

Context: ...t from ...image_transforms import convert_to_rgb, resize, to_channel_dimension_format from ...image_utils ...

[View in documentation](image_processing_janus.py_docs.md)

### `return_tensors`

Occurrences: 9

Context: ...tional[Union[float, list[float]]] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_janus.py_docs.md)

### `rev_image_mean`

Occurrences: 2

Context: ...  image_std = [image_std] * num_channels          rev_image_mean = tuple(-mean / std for mean, std in zip(image_me...

[View in documentation](image_processing_janus.py_docs.md)

### `rev_image_std`

Occurrences: 2

Context: ... mean, std in zip(image_mean, image_std))         rev_image_std = tuple(1 / std for std in image_std)         ima...

[View in documentation](image_processing_janus.py_docs.md)

### `shortest_edge`

Occurrences: 3

Context: ...of the image is resized to                 `size["shortest_edge"]` whilst preserving the aspect ratio. If the lon...

[View in documentation](image_processing_janus.py_docs.md)

### `tensor_type`

Occurrences: 2

Context: ...uts = BatchFeature(data={"pixel_values": images}, tensor_type=return_tensors)          return encoded_outputs  ...

[View in documentation](image_processing_janus.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 4

Context: .....image_transforms import convert_to_rgb, resize, to_channel_dimension_format from ...image_utils import (     OPENAI_CLIP_MEAN...

[View in documentation](image_processing_janus.py_docs.md)

### `to_numpy_array`

Occurrences: 3

Context: ...s_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_janus.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense.  from collections.abc import Iterable from typing import Optional, Union  import numpy as np  from ...

[View in documentation](image_processing_janus.py_docs.md)

### `unnormalize`

Occurrences: 2

Context: ...    if do_normalize:                 image = self.unnormalize(                     image=image, image_mean=imag...

[View in documentation](image_processing_janus.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...pro...

[View in documentation](image_processing_janus.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...""      model_input_names = ["pixel_values"]      valid_kwargs = JanusImageProcessorKwargs      def __init__(   ...

[View in documentation](image_processing_janus.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_janus.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...nd is_scaled_image(images[0]):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_janus.py_docs.md)

