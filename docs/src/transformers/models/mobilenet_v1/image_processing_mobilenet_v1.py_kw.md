# Keywords: image_processing_mobilenet_v1.py

**File**: `src/transformers/models/mobilenet_v1/image_processing_mobilenet_v1.py`
**Keywords extracted**: 61

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transf...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import ( ...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `ChannelDimension`

Occurrences: 16

Context: ...NET_STANDARD_MEAN,     IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     infe...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ... IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     infer_channel_dimens...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `MobileNetV1ImageProcessor`

Occurrences: 2

Context: ...__name__)   @requires(backends=("vision",)) class MobileNetV1ImageProcessor(BaseImageProcessor):     r"""     Constructs a Mo...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `Optional`

Occurrences: 19

Context: ...sor class for MobileNetV1."""  from typing import Optional, Union  import numpy as np  from ...image_process...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ...date_preprocess_arguments, ) from ...utils import TensorType, filter_out_non_signature_kwargs, logging from .....

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...], size["width"])         else:             raise ValueError("Size must contain either 'shortest_edge' or 'hei...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...    model_input_names = ["pixel_values"]      def __init__(         self,         do_resize: bool = True,   ...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `all_images`

Occurrences: 3

Context: ...nfer_channel_dimension_format(images[0])          all_images = []         for image in images:             if ...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...  if do_center_crop:                 image = self.center_crop(image=image, size=crop_size, input_data_format=in...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `channels_first`

Occurrences: 2

Context: ... output image. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `channels_last`

Occurrences: 2

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `crop_size`

Occurrences: 23

Context: ...rop the image. If the input size is smaller than `crop_size` along any edge, the image             is padded ...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `data_format`

Occurrences: 7

Context: ...eResampling = PILImageResampling.BICUBIC,         data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `default_to_square`

Occurrences: 6

Context: ...st_edge": 256}         size = get_size_dict(size, default_to_square=False)         crop_size = crop_size if crop_size...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `do_center_crop`

Occurrences: 17

Context: ...r in the             `preprocess` method.         do_center_crop (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `do_normalize`

Occurrences: 17

Context: ...r in the             `preprocess` method.         do_normalize:             Whether to normalize the image. Can ...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `do_rescale`

Occurrences: 19

Context: ...ze` parameter in the `preprocess` method.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `do_resize`

Occurrences: 16

Context: ...a MobileNetV1 image processor.      Args:         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 2

Context: ...ess_arguments, ) from ...utils import TensorType, filter_out_non_signature_kwargs, logging from ...utils.import_utils import requir...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s.import_utils import requires   logger = logging.get_logger(__name__)   @requires(backends=("vision",)) class...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 2

Context: ...t_size_dict from ...image_transforms import (     get_resize_output_image_size,     resize,     to_channel_dimension_format, ) f...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `get_size_dict`

Occurrences: 5

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     get_resize_...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `image_mean`

Occurrences: 16

Context: ...r in the `preprocess`             method.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `image_processing_clip`

Occurrences: 1

Context: ...D_STD      # Copied from transformers.models.clip.image_processing_clip.CLIPImageProcessor.resize     def resize(        ...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `image_std`

Occurrences: 16

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     get_resize_output_image_size,     re...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...esize,     to_channel_dimension_format, ) from ...image_utils import (     IMAGENET_STANDARD_MEAN,     IMAGENET...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...r_out_non_signature_kwargs, logging from ...utils.import_utils import requires   logger = logging.get_logger(__n...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 2

Context: ...sion,     ImageInput,     PILImageResampling,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...  to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format)             for image in all_i...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `input_data_format`

Occurrences: 19

Context: ...nal[Union[str, ChannelDimension]] = None,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...sampling,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...arameter in the `preprocess` method.     """      model_input_names = ["pixel_values"]      def __init__(         sel...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                 - `"chann...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...1."""  from typing import Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `output_size`

Occurrences: 2

Context: ...hortest_edge' or 'height' and 'width'.")          output_size = get_resize_output_image_size(             image...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...ocess` method.     """      model_input_names = ["pixel_values"]      def __init__(         self,         do_res...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `preprocess`

Occurrences: 12

Context: ... be overridden by             `do_resize` in the `preprocess` method.         size (`dict[str, int]` *optional...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `requires`

Occurrences: 2

Context: ...kwargs, logging from ...utils.import_utils import requires   logger = logging.get_logger(__name__)   @requir...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `rescale_factor`

Occurrences: 16

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by the `do_rescale`          ...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `resize`

Occurrences: 8

Context: ...ms import (     get_resize_output_image_size,     resize,     to_channel_dimension_format, ) from ...image...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...tional[Union[float, list[float]]] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `shortest_edge`

Occurrences: 8

Context: ...size (`dict[str, int]` *optional*, defaults to `{"shortest_edge": 256}`):             Size of the image after res...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...": images}         return BatchFeature(data=data, tensor_type=return_tensors)   __all__ = ["MobileNetV1ImagePro...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 2

Context: ...    get_resize_output_image_size,     resize,     to_channel_dimension_format, ) from ...image_utils import (     IMAGENET_STAN...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...s_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `transformers.models.clip.image_processing_clip.CLIPImageProcessor.resize`

Occurrences: 1

Context: ...one else IMAGENET_STANDARD_STD      # Copied from transformers.models.clip.image_processing_clip.CLIPImageProcessor.resize     def resize(         self,         image: np.n...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `typing`

Occurrences: 1

Context: ...""Image processor class for MobileNetV1."""  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...uti...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...utils import TensorType, filter_out_no...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...nd is_scaled_image(images[0]):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_mobilenet_v1.py_docs.md)

