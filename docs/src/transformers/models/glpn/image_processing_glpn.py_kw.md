# Keywords: image_processing_glpn.py

**File**: `src/transformers/models/glpn/image_processing_glpn.py`
**Keywords extracted**: 71

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ... PIL.Image  from ...image_processing_utils import BaseImageProcessor, BatchFeature from ...image_transforms import res...

[View in documentation](image_processing_glpn.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature from ...image_transforms import resize, to_channe...

[View in documentation](image_processing_glpn.py_docs.md)

### `ChannelDimension`

Occurrences: 20

Context: ...dimension_format from ...image_utils import (     ChannelDimension,     PILImageResampling,     get_image_size,     ...

[View in documentation](image_processing_glpn.py_docs.md)

### `DepthEstimatorOutput`

Occurrences: 4

Context: ...YPE_CHECKING:     from ...modeling_outputs import DepthEstimatorOutput  import numpy as np import PIL.Image  from ...ima...

[View in documentation](image_processing_glpn.py_docs.md)

### `GLPNImageProcessor`

Occurrences: 2

Context: ...esampling   @requires(backends=("vision",)) class GLPNImageProcessor(BaseImageProcessor):     r"""     Constructs a GL...

[View in documentation](image_processing_glpn.py_docs.md)

### `GLPNImageProcessorKwargs`

Occurrences: 2

Context: ...h   logger = logging.get_logger(__name__)   class GLPNImageProcessorKwargs(ImagesKwargs, total=False):     """     size_divi...

[View in documentation](image_processing_glpn.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_glpn.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...cess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorType, filter_out_non_s...

[View in documentation](image_processing_glpn.py_docs.md)

### `PIL.Image`

Occurrences: 9

Context: ...t DepthEstimatorOutput  import numpy as np import PIL.Image  from ...image_processing_utils import BaseImageP...

[View in documentation](image_processing_glpn.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions and depth PIL images.         Only supports PyTorch.          Args:             outputs ([`DepthEstim...

[View in documentation](image_processing_glpn.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ... processor class for GLPN."""  from typing import TYPE_CHECKING, Optional, Union  from ...utils.import_utils impo...

[View in documentation](image_processing_glpn.py_docs.md)

### `TensorType`

Occurrences: 13

Context: ...ng_utils import ImagesKwargs from ...utils import TensorType, filter_out_non_signature_kwargs, logging, requir...

[View in documentation](image_processing_glpn.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...   if not valid_images(images):             raise ValueError("Invalid image type. Must be of type PIL.Image.Im...

[View in documentation](image_processing_glpn.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... valid_kwargs = GLPNImageProcessorKwargs      def __init__(         self,         do_resize: bool = True,   ...

[View in documentation](image_processing_glpn.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...erpolate(depth, size=target_size, mode="bicubic", align_corners=False)                 depth = depth.squeeze()   ...

[View in documentation](image_processing_glpn.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ...`, *optional*):                 Tensor of shape `(batch_size, 2)` or list of tuples (`tuple[int, int]`) contai...

[View in documentation](image_processing_glpn.py_docs.md)

### `channel_dim`

Occurrences: 1

Context: ..."""         height, width = get_image_size(image, channel_dim=input_data_format)         # Rounds the height an...

[View in documentation](image_processing_glpn.py_docs.md)

### `channels_first`

Occurrences: 2

Context: ...e input image. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_glpn.py_docs.md)

### `channels_last`

Occurrences: 2

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_glpn.py_docs.md)

### `data_format`

Occurrences: 7

Context: ...Resampling = PILImageResampling.BILINEAR,         data_format: Optional[ChannelDimension] = None,         input...

[View in documentation](image_processing_glpn.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ...in images with pixel values between 0 and 1, set `do_normalize=False`.             do_resize (`bool`, *optional*...

[View in documentation](image_processing_glpn.py_docs.md)

### `do_rescale`

Occurrences: 15

Context: ...overridden by `resample` in `preprocess`.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_glpn.py_docs.md)

### `do_resize`

Occurrences: 19

Context: ...`int`, *optional*, defaults to 32):         When `do_resize` is `True`, images are resized so their height an...

[View in documentation](image_processing_glpn.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 2

Context: ...ort ImagesKwargs from ...utils import TensorType, filter_out_non_signature_kwargs, logging, requires_backends   if is_torch_availab...

[View in documentation](image_processing_glpn.py_docs.md)

### `get_image_size`

Occurrences: 2

Context: ...    ChannelDimension,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scale...

[View in documentation](image_processing_glpn.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._available():     import torch   logger = logging.get_logger(__name__)   class GLPNImageProcessorKwargs(Images...

[View in documentation](image_processing_glpn.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...put  import numpy as np import PIL.Image  from ...image_processing_utils import BaseImageProcessor, BatchFeature from ...i...

[View in documentation](image_processing_glpn.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...s import BaseImageProcessor, BatchFeature from ...image_transforms import resize, to_channel_dimension_format from ....

[View in documentation](image_processing_glpn.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...mport resize, to_channel_dimension_format from ...image_utils import (     ChannelDimension,     PILImageResamp...

[View in documentation](image_processing_glpn.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...ort TYPE_CHECKING, Optional, Union  from ...utils.import_utils import requires   if TYPE_CHECKING:     from ...m...

[View in documentation](image_processing_glpn.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 2

Context: ...,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scaled_image,     is_torch_available,    ...

[View in documentation](image_processing_glpn.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...  to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format) for image in images         ] ...

[View in documentation](image_processing_glpn.py_docs.md)

### `input_data_format`

Occurrences: 14

Context: ...ormat: Optional[ChannelDimension] = None,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_glpn.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...age_size,     infer_channel_dimension_format,     is_scaled_image,     is_torch_available,     make_flat_list_of_im...

[View in documentation](image_processing_glpn.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...hannel_dimension_format,     is_scaled_image,     is_torch_available,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_glpn.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...     is_scaled_image,     is_torch_available,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_glpn.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...by `rescale_factor` in `preprocess`.     """      model_input_names = ["pixel_values"]     valid_kwargs = GLPNImagePr...

[View in documentation](image_processing_glpn.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...s import requires   if TYPE_CHECKING:     from ...modeling_outputs import DepthEstimatorOutput  import numpy as np i...

[View in documentation](image_processing_glpn.py_docs.md)

### `new_h`

Occurrences: 2

Context: ...n to the closest multiple of size_divisor         new_h = height // size_divisor * size_divisor         n...

[View in documentation](image_processing_glpn.py_docs.md)

### `new_w`

Occurrences: 2

Context: ...h = height // size_divisor * size_divisor         new_w = width // size_divisor * size_divisor         im...

[View in documentation](image_processing_glpn.py_docs.md)

### `num_channels`

Occurrences: 8

Context: ...            - `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                 - `Channe...

[View in documentation](image_processing_glpn.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...eling_outputs import DepthEstimatorOutput  import numpy as np import PIL.Image  from ...image_processing_...

[View in documentation](image_processing_glpn.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ... `preprocess`.     """      model_input_names = ["pixel_values"]     valid_kwargs = GLPNImageProcessorKwargs    ...

[View in documentation](image_processing_glpn.py_docs.md)

### `post_process_depth_estimation`

Occurrences: 1

Context: ...e(data=data, tensor_type=return_tensors)      def post_process_depth_estimation(         self,         outputs: "DepthEstimatorOu...

[View in documentation](image_processing_glpn.py_docs.md)

### `predicted_depth`

Occurrences: 6

Context: ...        requires_backends(self, "torch")          predicted_depth = outputs.predicted_depth          if (target_siz...

[View in documentation](image_processing_glpn.py_docs.md)

### `preprocess`

Occurrences: 7

Context: ...ze_divisor`. Can be overridden by `do_resize` in `preprocess`.         size_divisor (`int`, *optional*, defaul...

[View in documentation](image_processing_glpn.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ges,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorTy...

[View in documentation](image_processing_glpn.py_docs.md)

### `requires`

Occurrences: 2

Context: ...ptional, Union  from ...utils.import_utils import requires   if TYPE_CHECKING:     from ...modeling_outputs ...

[View in documentation](image_processing_glpn.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...orType, filter_out_non_signature_kwargs, logging, requires_backends   if is_torch_available():     import torch   log...

[View in documentation](image_processing_glpn.py_docs.md)

### `rescale_factor`

Occurrences: 13

Context: ...erridden by `do_rescale` in `preprocess`.         rescale_factor (`float`, *optional*, defaults to `1 / 255`):    ...

[View in documentation](image_processing_glpn.py_docs.md)

### `resize`

Occurrences: 7

Context: ...sor, BatchFeature from ...image_transforms import resize, to_channel_dimension_format from ...image_utils ...

[View in documentation](image_processing_glpn.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...  rescale_factor: Optional[float] = None,         return_tensors: Optional[Union[TensorType, str]] = None,        ...

[View in documentation](image_processing_glpn.py_docs.md)

### `size_divisor`

Occurrences: 33

Context: ...sorKwargs(ImagesKwargs, total=False):     """     size_divisor (`int`, *optional*, defaults to 32):         When...

[View in documentation](image_processing_glpn.py_docs.md)

### `target_size`

Occurrences: 3

Context: ...izes is None else target_sizes         for depth, target_size in zip(predicted_depth, target_sizes):           ...

[View in documentation](image_processing_glpn.py_docs.md)

### `target_sizes`

Occurrences: 8

Context: ...         outputs: "DepthEstimatorOutput",         target_sizes: Optional[Union[TensorType, list[tuple[int, int]]...

[View in documentation](image_processing_glpn.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...": images}         return BatchFeature(data=data, tensor_type=return_tensors)      def post_process_depth_estim...

[View in documentation](image_processing_glpn.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 2

Context: ...chFeature from ...image_transforms import resize, to_channel_dimension_format from ...image_utils import (     ChannelDimension...

[View in documentation](image_processing_glpn.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...orch_available,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_glpn.py_docs.md)

### `torch`

Occurrences: 5

Context: ...es_backends   if is_torch_available():     import torch   logger = logging.get_logger(__name__)   class G...

[View in documentation](image_processing_glpn.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ense. """Image processor class for GLPN."""  from typing import TYPE_CHECKING, Optional, Union  from ...ut...

[View in documentation](image_processing_glpn.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...pro...

[View in documentation](image_processing_glpn.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ..."""      model_input_names = ["pixel_values"]     valid_kwargs = GLPNImageProcessorKwargs      def __init__(    ...

[View in documentation](image_processing_glpn.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_glpn.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...nd is_scaled_image(images[0]):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_glpn.py_docs.md)

