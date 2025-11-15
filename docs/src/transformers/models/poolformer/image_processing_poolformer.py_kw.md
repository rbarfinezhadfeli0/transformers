# Keywords: image_processing_poolformer.py

**File**: `src/transformers/models/poolformer/image_processing_poolformer.py`
**Keywords extracted**: 65

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transf...

[View in documentation](image_processing_poolformer.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import ( ...

[View in documentation](image_processing_poolformer.py_docs.md)

### `ChannelDimension`

Occurrences: 16

Context: ...GENET_DEFAULT_MEAN,     IMAGENET_DEFAULT_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     infe...

[View in documentation](image_processing_poolformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_poolformer.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ...  IMAGENET_DEFAULT_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     infer_channel_dimens...

[View in documentation](image_processing_poolformer.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...cess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorType, filter_out_non_s...

[View in documentation](image_processing_poolformer.py_docs.md)

### `Optional`

Occurrences: 21

Context: ...ssor class for PoolFormer."""  from typing import Optional, Union  import numpy as np  from ...image_process...

[View in documentation](image_processing_poolformer.py_docs.md)

### `PoolFormer`

Occurrences: 2

Context: ...s under the License. """Image processor class for PoolFormer."""  from typing import Optional, Union  import n...

[View in documentation](image_processing_poolformer.py_docs.md)

### `PoolFormerImageProcessor`

Occurrences: 2

Context: ...t to `True`.     """      crop_pct: float   class PoolFormerImageProcessor(BaseImageProcessor):     r"""     Constructs a Po...

[View in documentation](image_processing_poolformer.py_docs.md)

### `PoolFormerImageProcessorKwargs`

Occurrences: 2

Context: ...L   logger = logging.get_logger(__name__)   class PoolFormerImageProcessorKwargs(ImagesKwargs, total=False):     r"""     crop_pct...

[View in documentation](image_processing_poolformer.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ...ng_utils import ImagesKwargs from ...utils import TensorType, filter_out_non_signature_kwargs, is_vision_avail...

[View in documentation](image_processing_poolformer.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...n size or "width" not in size):             raise ValueError(f"size must contain 'height' and 'width' or 'shor...

[View in documentation](image_processing_poolformer.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._kwargs = PoolFormerImageProcessorKwargs      def __init__(         self,         do_resize: bool = True,   ...

[View in documentation](image_processing_poolformer.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...crop:             images = [                 self.center_crop(image=image, size=crop_size, input_data_format=in...

[View in documentation](image_processing_poolformer.py_docs.md)

### `channels_first`

Occurrences: 1

Context: ...e input image. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_poolformer.py_docs.md)

### `channels_last`

Occurrences: 1

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_poolformer.py_docs.md)

### `crop_pct`

Occurrences: 36

Context: ...orKwargs(ImagesKwargs, total=False):     r"""     crop_pct (`float`, *optional*, defaults to `self.crop_pct`...

[View in documentation](image_processing_poolformer.py_docs.md)

### `crop_size`

Occurrences: 25

Context: ...rop the image. If the input size is smaller than `crop_size` along any edge, the image             is padded ...

[View in documentation](image_processing_poolformer.py_docs.md)

### `data_format`

Occurrences: 7

Context: ...eResampling = PILImageResampling.BICUBIC,         data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_poolformer.py_docs.md)

### `default_to_square`

Occurrences: 5

Context: ...st_edge": 224}         size = get_size_dict(size, default_to_square=False)         crop_size = crop_size if crop_size...

[View in documentation](image_processing_poolformer.py_docs.md)

### `do_center_crop`

Occurrences: 16

Context: ...by `resample` in the `preprocess` method.         do_center_crop (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_poolformer.py_docs.md)

### `do_normalize`

Occurrences: 15

Context: ...    parameter in the `preprocess` method.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_poolformer.py_docs.md)

### `do_rescale`

Occurrences: 19

Context: ...r in the             `preprocess` method.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_poolformer.py_docs.md)

### `do_resize`

Occurrences: 18

Context: ...tage of the image to crop. Only has an effect if `do_resize` is set to `True`.     """      crop_pct: float  ...

[View in documentation](image_processing_poolformer.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 2

Context: ...ort ImagesKwargs from ...utils import TensorType, filter_out_non_signature_kwargs, is_vision_available, logging   if is_vision_avai...

[View in documentation](image_processing_poolformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...on_available():     import PIL   logger = logging.get_logger(__name__)   class PoolFormerImageProcessorKwargs(...

[View in documentation](image_processing_poolformer.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 3

Context: ...t_size_dict from ...image_transforms import (     get_resize_output_image_size,     resize,     to_channel_dimension_format, ) f...

[View in documentation](image_processing_poolformer.py_docs.md)

### `get_size_dict`

Occurrences: 6

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     get_resize_...

[View in documentation](image_processing_poolformer.py_docs.md)

### `image_mean`

Occurrences: 16

Context: ...r in the             `preprocess` method.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_poolformer.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size...

[View in documentation](image_processing_poolformer.py_docs.md)

### `image_std`

Occurrences: 16

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_poolformer.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     get_resize_output_image_size,     re...

[View in documentation](image_processing_poolformer.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...esize,     to_channel_dimension_format, ) from ...image_utils import (     IMAGENET_DEFAULT_MEAN,     IMAGENET_...

[View in documentation](image_processing_poolformer.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 2

Context: ...sion,     ImageInput,     PILImageResampling,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](image_processing_poolformer.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...  to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format) for image in images         ] ...

[View in documentation](image_processing_poolformer.py_docs.md)

### `input_data_format`

Occurrences: 21

Context: ...nal[Union[str, ChannelDimension]] = None,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_poolformer.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...sampling,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_poolformer.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...port TensorType, filter_out_non_signature_kwargs, is_vision_available, logging   if is_vision_available():     import P...

[View in documentation](image_processing_poolformer.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_poolformer.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...arameter in the `preprocess` method.     """      model_input_names = ["pixel_values"]     valid_kwargs = PoolFormerI...

[View in documentation](image_processing_poolformer.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...            - `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                     - `Ch...

[View in documentation](image_processing_poolformer.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...r."""  from typing import Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_poolformer.py_docs.md)

### `output_size`

Occurrences: 4

Context: ...(f"Invalid size for resize: {size}")              output_size = get_resize_output_image_size(                 i...

[View in documentation](image_processing_poolformer.py_docs.md)

### `param_name`

Occurrences: 2

Context: ...224}         crop_size = get_size_dict(crop_size, param_name="crop_size")          self.do_resize = do_resize ...

[View in documentation](image_processing_poolformer.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...ocess` method.     """      model_input_names = ["pixel_values"]     valid_kwargs = PoolFormerImageProcessorKwar...

[View in documentation](image_processing_poolformer.py_docs.md)

### `preprocess`

Occurrences: 13

Context: ... be overridden by             `do_resize` in the `preprocess` method.         size (`dict[str, int]` *optional...

[View in documentation](image_processing_poolformer.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ges,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorTy...

[View in documentation](image_processing_poolformer.py_docs.md)

### `rescale_factor`

Occurrences: 16

Context: ...ze` parameter in the `preprocess` method.         rescale_factor (`int` or `float`, *optional*, defaults to `1/255...

[View in documentation](image_processing_poolformer.py_docs.md)

### `resize`

Occurrences: 10

Context: ...ms import (     get_resize_output_image_size,     resize,     to_channel_dimension_format, ) from ...image...

[View in documentation](image_processing_poolformer.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...tional[Union[float, list[float]]] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_poolformer.py_docs.md)

### `scale_size`

Occurrences: 4

Context: ...      if "shortest_edge" in size:                 scale_size = int(size["shortest_edge"] / crop_pct)          ...

[View in documentation](image_processing_poolformer.py_docs.md)

### `shortest_edge`

Occurrences: 12

Context: ...size (`dict[str, int]` *optional*, defaults to `{"shortest_edge": 224}`):             Size of the image after res...

[View in documentation](image_processing_poolformer.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...": images}         return BatchFeature(data=data, tensor_type=return_tensors)   __all__ = ["PoolFormerImageProc...

[View in documentation](image_processing_poolformer.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 2

Context: ...    get_resize_output_image_size,     resize,     to_channel_dimension_format, ) from ...image_utils import (     IMAGENET_DEFA...

[View in documentation](image_processing_poolformer.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...s_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_poolformer.py_docs.md)

### `typing`

Occurrences: 1

Context: ..."""Image processor class for PoolFormer."""  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](image_processing_poolformer.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...pro...

[View in documentation](image_processing_poolformer.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ..."""      model_input_names = ["pixel_values"]     valid_kwargs = PoolFormerImageProcessorKwargs      def __init_...

[View in documentation](image_processing_poolformer.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_poolformer.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...nd is_scaled_image(images[0]):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_poolformer.py_docs.md)

