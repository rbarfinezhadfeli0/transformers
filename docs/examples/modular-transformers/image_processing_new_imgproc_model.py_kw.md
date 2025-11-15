# Keywords: image_processing_new_imgproc_model.py

**File**: `examples/modular-transformers/image_processing_new_imgproc_model.py`
**Keywords extracted**: 60

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...port torch  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transf...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import co...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `ChannelDimension`

Occurrences: 22

Context: ... (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     infe...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ...image_processing_method(self, pixel_values: torch.FloatTensor):         return pixel_values / 2 ...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ...N,     OPENAI_CLIP_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     infer_channel_dimens...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `ImgprocModelImageProcessor`

Occurrences: 1

Context: ...L   logger = logging.get_logger(__name__)   class ImgprocModelImageProcessor(BaseImageProcessor):     r"""     Constructs a IM...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `Optional`

Occurrences: 17

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 from typing import Optional, Union  import numpy as np import torch  from ......

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ...date_preprocess_arguments, ) from ...utils import TensorType, filter_out_non_signature_kwargs, is_vision_avail...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...in size or "width" not in size:             raise ValueError(f"The `size` dictionary must contain the keys `he...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...    model_input_names = ["pixel_values"]      def __init__(         self,         do_resize: bool = True,   ...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `channels_first`

Occurrences: 4

Context: ...image is used. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `channels_last`

Occurrences: 4

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `convert_to_rgb`

Occurrences: 2

Context: ...re, get_size_dict from ...image_transforms import convert_to_rgb, resize, to_channel_dimension_format from ...imag...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `data_format`

Occurrences: 7

Context: ...eResampling = PILImageResampling.BICUBIC,         data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `default_to_square`

Occurrences: 2

Context: ... "width": 384}         size = get_size_dict(size, default_to_square=True)          self.do_resize = do_resize        ...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `do_convert_rgb`

Occurrences: 12

Context: ...td` parameter in the `preprocess` method.         do_convert_rgb (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `do_normalize`

Occurrences: 18

Context: ...or` parameter in the `preprocess` method.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `do_rescale`

Occurrences: 20

Context: ...le` parameter in the `preprocess` method.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `do_resize`

Occurrences: 17

Context: ...IMGPROC_MODEL image processor.      Args:         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `encoded_outputs`

Occurrences: 2

Context: ...ta_format) for image in images         ]          encoded_outputs = BatchFeature(data={"pixel_values": images}, ten...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `examples`

Occurrences: 1

Context: ...       This file was automatically generated from examples/modular-transformers/modular_new_imgproc_model.py...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `fetch_images`

Occurrences: 1

Context: ...e, default_to_square=False)         images = self.fetch_images(images)         images = make_flat_list_of_images...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 2

Context: ...ess_arguments, ) from ...utils import TensorType, filter_out_non_signature_kwargs, is_vision_available, logging   if is_vision_avai...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...on_available():     import PIL   logger = logging.get_logger(__name__)   class ImgprocModelImageProcessor(Base...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `get_size_dict`

Occurrences: 4

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import convert_to_rgb, r...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `image_mean`

Occurrences: 17

Context: ...ze` parameter in the `preprocess` method.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ..., Union  import numpy as np import torch  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `image_std`

Occurrences: 17

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ageProcessor, BatchFeature, get_size_dict from ...image_transforms import convert_to_rgb, resize, to_channel_dimensi...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ..._rgb, resize, to_channel_dimension_format from ...image_utils import (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_ST...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 2

Context: ...sion,     ImageInput,     PILImageResampling,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...  to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format) for image in images         ] ...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `input_data_format`

Occurrences: 15

Context: ...nal[Union[str, ChannelDimension]] = None,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...sampling,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...port TensorType, filter_out_non_signature_kwargs, is_vision_available, logging   if is_vision_available():     import P...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...Whether to convert the image to RGB.     """      model_input_names = ["pixel_values"]      def __init__(         sel...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `modular_new_imgproc_model`

Occurrences: 2

Context: ...ally generated from examples/modular-transformers/modular_new_imgproc_model.py. #               Do NOT edit this file manuall...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `new_image_processing_method`

Occurrences: 1

Context: ...tensors)          return encoded_outputs      def new_image_processing_method(self, pixel_values: torch.FloatTensor):         r...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `num_channels`

Occurrences: 8

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                 - `"chann...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...🚨🚨🚨🚨🚨🚨 from typing import Optional, Union  import numpy as np import torch  from ...image_processing_util...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `output_size`

Occurrences: 2

Context: ...`height` and `width`. Got {size.keys()}")         output_size = (size["height"], size["width"])         return ...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ... image to RGB.     """      model_input_names = ["pixel_values"]      def __init__(         self,         do_res...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `preprocess`

Occurrences: 13

Context: ... by the             `do_resize` parameter in the `preprocess` method.         size (`dict`, *optional*, defaul...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `rescale_factor`

Occurrences: 16

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by the             `do_rescal...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `resize`

Occurrences: 8

Context: ...t from ...image_transforms import convert_to_rgb, resize, to_channel_dimension_format from ...image_utils ...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...tional[Union[float, list[float]]] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `shortest_edge`

Occurrences: 3

Context: ...of the image is resized to                 `size["shortest_edge"]` whilst preserving the aspect ratio. If the lon...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...uts = BatchFeature(data={"pixel_values": images}, tensor_type=return_tensors)          return encoded_outputs  ...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 2

Context: .....image_transforms import convert_to_rgb, resize, to_channel_dimension_format from ...image_utils import (     OPENAI_CLIP_MEAN...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...s_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `torch`

Occurrences: 4

Context: ...import Optional, Union  import numpy as np import torch  from ...image_processing_utils import BaseImageP...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `typing`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 from typing import Optional, Union  import numpy as np import...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...uti...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...utils import TensorType, filter_out_no...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...nd is_scaled_image(images[0]):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_new_imgproc_model.py_docs.md)

