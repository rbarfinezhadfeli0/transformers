# Keywords: image_processing_depth_pro.py

**File**: `src/transformers/models/depth_pro/image_processing_depth_pro.py`
**Keywords extracted**: 74

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...atorOutput  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transf...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import to...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `ChannelDimension`

Occurrences: 26

Context: ...NET_STANDARD_MEAN,     IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     infe...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `DepthPro`

Occurrences: 2

Context: ...s under the License. """Image processor class for DepthPro."""  from typing import TYPE_CHECKING, Optional, ...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `DepthProDepthEstimatorOutput`

Occurrences: 3

Context: ...YPE_CHECKING:     from .modeling_depth_pro import DepthProDepthEstimatorOutput  from ...image_processing_utils import BaseImageP...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `DepthProImageProcessor`

Occurrences: 3

Context: ...requires(backends=("torchvision", "torch")) class DepthProImageProcessor(BaseImageProcessor):     r"""     Constructs a De...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ... IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     infer_channel_dimens...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...cessor class for DepthPro."""  from typing import TYPE_CHECKING, Optional, Union  import numpy as np  from ...uti...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `TensorType`

Occurrences: 9

Context: ...y_array,     valid_images, ) from ...utils import TensorType, filter_out_non_signature_kwargs, is_torchvision_...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ...in size or "width" not in size:             raise ValueError(f"The `size` dictionary must contain the keys `he...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...    model_input_names = ["pixel_values"]      def __init__(         self,         do_resize: bool = True,   ...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `_validate_input_arguments`

Occurrences: 2

Context: ...(0).numpy()         return resized_image      def _validate_input_arguments(         self,         do_resize: bool,         s...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `all_images`

Occurrences: 3

Context: ...nfer_channel_dimension_format(images[0])          all_images = []         for image in images:             if ...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...the depth predictions. Can be a tensor of shape `(batch_size, 2)`                 or a list of tuples `(height...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `channels_first`

Occurrences: 4

Context: ...image is used. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `channels_last`

Occurrences: 4

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `data_format`

Occurrences: 9

Context: ...Resampling = PILImageResampling.BILINEAR,         data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `do_normalize`

Occurrences: 20

Context: ...r in the             `preprocess` method.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `do_rescale`

Occurrences: 22

Context: ...r in the             `preprocess` method.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `do_resize`

Occurrences: 19

Context: ...ts a DepthPro image processor.      Args:         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `field_of_view`

Occurrences: 3

Context: ...d of view (degrees) and focal length (pixels) if `field_of_view` is given in `outputs`.          Raises:         ...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 2

Context: ... valid_images, ) from ...utils import TensorType, filter_out_non_signature_kwargs, is_torchvision_available, logging, requires_back...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `focal_length`

Occurrences: 5

Context: ...(predicted_depth, fov, target_sizes):             focal_length = None             if target_size is not None:   ...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `fov_value`

Occurrences: 4

Context: ...izes is None else target_sizes         for depth, fov_value, target_size in zip(predicted_depth, fov, target_...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...ould be (B, C, H, W)         image_tensor = torch.from_numpy(image).unsqueeze(0)         resized_image = torch...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...il_torch_interpolation_mapping   logger = logging.get_logger(__name__)   @requires(backends=("torchvision", "t...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `get_size_dict`

Occurrences: 3

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import to_channel_dimens...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `image_mean`

Occurrences: 18

Context: ...r in the `preprocess`             method.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ..._pro import DepthProDepthEstimatorOutput  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `image_std`

Occurrences: 18

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `image_tensor`

Occurrences: 2

Context: ...20         # input should be (B, C, H, W)         image_tensor = torch.from_numpy(image).unsqueeze(0)         re...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ageProcessor, BatchFeature, get_size_dict from ...image_transforms import to_channel_dimension_format from ...image_...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `image_utils`

Occurrences: 2

Context: ...sforms import to_channel_dimension_format from ...image_utils import (     IMAGENET_STANDARD_MEAN,     IMAGENET...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...ptional, Union  import numpy as np  from ...utils.import_utils import requires   if TYPE_CHECKING:     from .mod...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 2

Context: ...sion,     ImageInput,     PILImageResampling,     infer_channel_dimension_format,     is_scaled_image,     is_torch_available,    ...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `input_channel_dim`

Occurrences: 3

Context: ...l_dimension_format(image, ChannelDimension.FIRST, input_channel_dim=input_data_format)                 image = self.r...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `input_data_format`

Occurrences: 12

Context: ...nal[Union[str, ChannelDimension]] = None,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...sampling,     infer_channel_dimension_format,     is_scaled_image,     is_torch_available,     make_flat_list_of_im...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...hannel_dimension_format,     is_scaled_image,     is_torch_available,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `is_torchvision_available`

Occurrences: 2

Context: ...port TensorType, filter_out_non_signature_kwargs, is_torchvision_available, logging, requires_backends   if is_torch_availab...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...     is_scaled_image,     is_torch_available,     make_flat_list_of_images,     to_numpy_array,     valid_images, ) from ......

[View in documentation](image_processing_depth_pro.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...arameter in the `preprocess` method.     """      model_input_names = ["pixel_values"]      def __init__(         sel...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `modeling_depth_pro`

Occurrences: 1

Context: ...ils import requires   if TYPE_CHECKING:     from .modeling_depth_pro import DepthProDepthEstimatorOutput  from ...imag...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `num_channels`

Occurrences: 8

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                 - `"chann...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `numpy`

Occurrences: 4

Context: ...ing import TYPE_CHECKING, Optional, Union  import numpy as np  from ...utils.import_utils import requires...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `output_size`

Occurrences: 2

Context: ...`height` and `width`. Got {size.keys()}")         output_size = (size["height"], size["width"])          # we u...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `pil_torch_interpolation_mapping`

Occurrences: 3

Context: ...ision_available():     from ...image_utils import pil_torch_interpolation_mapping   logger = logging.get_logger(__name__)   @requir...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...ocess` method.     """      model_input_names = ["pixel_values"]      def __init__(         self,         do_res...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `post_process_depth_estimation`

Occurrences: 1

Context: ...e(data=data, tensor_type=return_tensors)      def post_process_depth_estimation(         self,         outputs: "DepthProDepthEst...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `predicted_depth`

Occurrences: 5

Context: ...        requires_backends(self, "torch")          predicted_depth = outputs.predicted_depth         fov = outputs.f...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `predicted_depths`

Occurrences: 1

Context: ... `ValueError`:                 If the lengths of `predicted_depths`, `fovs`, or `target_sizes` are mismatched.      ...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `preprocess`

Occurrences: 10

Context: ...e overridden by the `do_resize` parameter in the `preprocess` method.         size (`dict`, *optional*, defaul...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `requires`

Occurrences: 3

Context: ...rt numpy as np  from ...utils.import_utils import requires   if TYPE_CHECKING:     from .modeling_depth_pro ...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `requires_backends`

Occurrences: 3

Context: ...nature_kwargs, is_torchvision_available, logging, requires_backends   if is_torch_available():     import torch  if i...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `rescale_factor`

Occurrences: 18

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by the `do_rescale`          ...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `resize`

Occurrences: 8

Context: ...nal*, defaults to `True`):             Whether to resize the image's (height, width) dimensions to the spe...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `resized_image`

Occurrences: 4

Context: ...or = torch.from_numpy(image).unsqueeze(0)         resized_image = torch.nn.functional.interpolate(             in...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...tional[Union[float, list[float]]] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `target_size`

Occurrences: 4

Context: ...e else target_sizes         for depth, fov_value, target_size in zip(predicted_depth, fov, target_sizes):      ...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `target_sizes`

Occurrences: 9

Context: ... outputs: "DepthProDepthEstimatorOutput",         target_sizes: Optional[Union[TensorType, list[tuple[int, int]]...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...ll_images}         return BatchFeature(data=data, tensor_type=return_tensors)      def post_process_depth_estim...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 4

Context: ...re, get_size_dict from ...image_transforms import to_channel_dimension_format from ...image_utils import (     IMAGENET_STANDAR...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...orch_available,     make_flat_list_of_images,     to_numpy_array,     valid_images, ) from ...utils import TensorT...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `torch`

Occurrences: 14

Context: ...es_backends   if is_torch_available():     import torch  if is_torchvision_available():     from ...image...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `typing`

Occurrences: 1

Context: .... """Image processor class for DepthPro."""  from typing import TYPE_CHECKING, Optional, Union  import num...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images, ) from ...utils import TensorType, filter_out_no...

[View in documentation](image_processing_depth_pro.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...age(images[0]) and do_rescale:             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_depth_pro.py_docs.md)

