# Keywords: image_processing_imagegpt.py

**File**: `src/transformers/models/imagegpt/image_processing_imagegpt.py`
**Keywords extracted**: 72

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transf...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import re...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `ChannelDimension`

Occurrences: 27

Context: ...dimension_format from ...image_utils import (     ChannelDimension,     ImageInput,     PILImageResampling,     infe...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `ImageGPTImageProcessor`

Occurrences: 3

Context: ..., axis=1)   @requires(backends=("vision",)) class ImageGPTImageProcessor(BaseImageProcessor):     r"""     Constructs a Im...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `ImageGPTImageProcessorKwargs`

Occurrences: 2

Context: ...ch  logger = logging.get_logger(__name__)   class ImageGPTImageProcessorKwargs(ImagesKwargs, total=False):     """     clusters ...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ......image_utils import (     ChannelDimension,     ImageInput,     PILImageResampling,     infer_channel_dimens...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...cess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorType, filter_out_non_s...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `Optional`

Occurrences: 17

Context: ...cessor class for ImageGPT."""  from typing import Optional, Union  import numpy as np  from ...image_process...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ...ng_utils import ImagesKwargs from ...utils import TensorType, filter_out_non_signature_kwargs, is_torch_availa...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...in size or "width" not in size:             raise ValueError(f"The `size` dictionary must contain the keys `he...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...id_kwargs = ImageGPTImageProcessorKwargs      def __init__(         self,         # clusters is a first argu...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...age in images]             # color quantize from (batch_size, height, width, 3) to (batch_size, height, width)...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `channels_first`

Occurrences: 3

Context: ...image is used. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `channels_last`

Occurrences: 3

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `color_quantize`

Occurrences: 2

Context: ..., None] - 2 * ab + b2[None, :]     return d   def color_quantize(x, clusters):     x = x.reshape(-1, 3)     d = sq...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `data_format`

Occurrences: 11

Context: ...Resampling = PILImageResampling.BILINEAR,         data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `do_color_quantize`

Occurrences: 19

Context: ...ridden by `clusters`         in `preprocess`.     do_color_quantize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `do_normalize`

Occurrences: 16

Context: ...overridden by `resample` in `preprocess`.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `do_rescale`

Occurrences: 1

Context: ... = ["image_mean", "image_std", "rescale_factor", "do_rescale"]         for key in missing_keys:             if...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `do_resize`

Occurrences: 16

Context: ...y `clusters`             in `preprocess`.         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 2

Context: ...ort ImagesKwargs from ...utils import TensorType, filter_out_non_signature_kwargs, is_torch_available, is_vision_available, logging...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...h_available():     import torch  logger = logging.get_logger(__name__)   class ImageGPTImageProcessorKwargs(Im...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `get_size_dict`

Occurrences: 4

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import rescale, resize, ...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `image_mean`

Occurrences: 2

Context: ...values.         # hence, the method does not need image_mean and image_std.         validate_preprocess_argume...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `image_processing_vit`

Occurrences: 1

Context: ...antize      # Copied from transformers.models.vit.image_processing_vit.ViTImageProcessor.resize     def resize(         ...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `image_std`

Occurrences: 2

Context: ... # hence, the method does not need image_mean and image_std.         validate_preprocess_arguments(          ...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ageProcessor, BatchFeature, get_size_dict from ...image_transforms import rescale, resize, to_channel_dimension_form...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...cale, resize, to_channel_dimension_format from ...image_utils import (     ChannelDimension,     ImageInput,   ...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...lable, is_vision_available, logging from ...utils.import_utils import requires   if is_vision_available():     i...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 2

Context: ...sion,     ImageInput,     PILImageResampling,     infer_channel_dimension_format,     is_scaled_image,     make_list_of_images,   ...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `input_data_format`

Occurrences: 18

Context: ...nal[Union[str, ChannelDimension]] = None,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...       images = list(images)             data = {"input_ids": images}         else:             images = [to_...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...sampling,     infer_channel_dimension_format,     is_scaled_image,     make_list_of_images,     to_numpy_array,    ...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...port TensorType, filter_out_non_signature_kwargs, is_torch_available, is_vision_available, logging from ...utils.impor...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ter_out_non_signature_kwargs, is_torch_available, is_vision_available, logging from ...utils.import_utils import requir...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `make_list_of_images`

Occurrences: 2

Context: ...hannel_dimension_format,     is_scaled_image,     make_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `missing_keys`

Occurrences: 2

Context: ...ave/load tests compared to fast processor         missing_keys = ["image_mean", "image_std", "rescale_factor", "...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...`do_color_quantize` in `preprocess`.     """      model_input_names = ["pixel_values"]     valid_kwargs = ImageGPTIma...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `n_clusters`

Occurrences: 3

Context: ...*):         The color clusters to use, of shape `(n_clusters, 3)` when color quantizing. Can be overridden by ...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `normalize`

Occurrences: 7

Context: ... smaller resolution     (such as 32x32 or 64x64), normalize them and finally color quantize them to obtain se...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `num_channels`

Occurrences: 8

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                 - `"chann...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...T."""  from typing import Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `output_size`

Occurrences: 2

Context: ...`height` and `width`. Got {size.keys()}")         output_size = (size["height"], size["width"])         return ...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ... `preprocess`.     """      model_input_names = ["pixel_values"]     valid_kwargs = ImageGPTImageProcessorKwargs...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `preprocess`

Occurrences: 9

Context: ...zing. Can be overridden by `clusters`         in `preprocess`.     do_color_quantize (`bool`, *optional*, defa...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ges,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorTy...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `requires`

Occurrences: 2

Context: ...ilable, logging from ...utils.import_utils import requires   if is_vision_available():     import PIL  if is...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `rescale`

Occurrences: 3

Context: ...re, get_size_dict from ...image_transforms import rescale, resize, to_channel_dimension_format from ...imag...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `rescale_factor`

Occurrences: 1

Context: ...      missing_keys = ["image_mean", "image_std", "rescale_factor", "do_rescale"]         for key in missing_keys: ...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `resize`

Occurrences: 9

Context: ...ize_dict from ...image_transforms import rescale, resize, to_channel_dimension_format from ...image_utils ...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...ion[list[list[int]], np.ndarray]] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `slow`

Occurrences: 1

Context: ....tolist()         # Need to set missing keys from slow processor to match the expected behavior in save/...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `squared_euclidean_distance`

Occurrences: 2

Context: ...torch.Tensor"]]     do_color_quantize: bool   def squared_euclidean_distance(a, b):     b = b.T     a2 = np.sum(np.square(a), ...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...": images}         return BatchFeature(data=data, tensor_type=return_tensors)      def to_dict(self):         o...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 3

Context: ... from ...image_transforms import rescale, resize, to_channel_dimension_format from ...image_utils import (     ChannelDimension...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...e(data=data, tensor_type=return_tensors)      def to_dict(self):         output = super().to_dict()        ...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...    is_scaled_image,     make_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `torch`

Occurrences: 5

Context: ...  import PIL  if is_torch_available():     import torch  logger = logging.get_logger(__name__)   class Im...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `transformers.models.vit.image_processing_vit.ViTImageProcessor.resize`

Occurrences: 1

Context: ...r_quantize = do_color_quantize      # Copied from transformers.models.vit.image_processing_vit.ViTImageProcessor.resize     def resize(         self,         image: np.n...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `typing`

Occurrences: 1

Context: .... """Image processor class for ImageGPT."""  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...     make_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...pro...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ..."""      model_input_names = ["pixel_values"]     valid_kwargs = ImageGPTImageProcessorKwargs      def __init__(...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_imagegpt.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...nd is_scaled_image(images[0]):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_imagegpt.py_docs.md)

