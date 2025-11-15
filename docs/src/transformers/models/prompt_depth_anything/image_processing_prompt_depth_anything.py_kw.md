# Keywords: image_processing_prompt_depth_anything.py

**File**: `src/transformers/models/prompt_depth_anything/image_processing_prompt_depth_anything.py`
**Keywords extracted**: 105

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transf...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import pa...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `ChannelDimension`

Occurrences: 28

Context: ...NET_STANDARD_MEAN,     IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     get_...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `DepthEstimatorOutput`

Occurrences: 4

Context: ...YPE_CHECKING:     from ...modeling_outputs import DepthEstimatorOutput  import numpy as np  from ...image_processing_uti...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # Licensed under the A...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `ImageInput`

Occurrences: 5

Context: ... IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     get_image_size,     ...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...cess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import (     TensorType,     filter...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `PromptDepthAnything`

Occurrences: 3

Context: ...s under the License. """Image processor class for PromptDepthAnything."""  import math from typing import TYPE_CHECKING...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `PromptDepthAnythingImageProcessor`

Occurrences: 2

Context: ...iple)      return (new_height, new_width)   class PromptDepthAnythingImageProcessor(BaseImageProcessor):     r"""     Constructs a Pr...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `PromptDepthAnythingImageProcessorKwargs`

Occurrences: 2

Context: ...h   logger = logging.get_logger(__name__)   class PromptDepthAnythingImageProcessorKwargs(ImagesKwargs, total=False):     r"""     keep_asp...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions and depth PIL images.         Only supports PyTorch.          Args:             outputs ([`DepthEstim...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...DepthAnything."""  import math from typing import TYPE_CHECKING, Optional, Union   if TYPE_CHECKING:     from ......

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `TensorType`

Occurrences: 9

Context: ...ls import ImagesKwargs from ...utils import (     TensorType,     filter_out_non_signature_kwargs,     logging...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...in size or "width" not in size:             raise ValueError(f"The size dictionary must contain the keys 'heig...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... PromptDepthAnythingImageProcessorKwargs      def __init__(         self,         do_resize: bool = True,   ...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `_constrain_to_multiple_of`

Occurrences: 3

Context: ...visor: int     prompt_scale_to_meter: float   def _constrain_to_multiple_of(val, multiple, min_val=0, max_val=None):     x = ...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `_get_pad`

Occurrences: 3

Context: ... (height, width) format.         """          def _get_pad(size, size_divisor):             new_size = math....

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `_get_resize_output_image_size`

Occurrences: 2

Context: ...il(val / multiple) * multiple      return x   def _get_resize_output_image_size(     input_image: np.ndarray,     output_size: tu...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...).unsqueeze(1), size=target_size, mode="bicubic", align_corners=False                 ).squeeze()              re...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ...`, *optional*):                 Tensor of shape `(batch_size, 2)` or list of tuples (`tuple[int, int]`) contai...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `channels_first`

Occurrences: 3

Context: ... output image. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `channels_last`

Occurrences: 3

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `data_format`

Occurrences: 12

Context: ...eResampling = PILImageResampling.BICUBIC,         data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `do_normalize`

Occurrences: 15

Context: ...dden by `rescale_factor` in `preprocess`.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `do_pad`

Occurrences: 11

Context: ...td` parameter in the `preprocess` method.         do_pad (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `do_rescale`

Occurrences: 19

Context: ... by `ensure_multiple_of` in `preprocess`.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `do_resize`

Occurrences: 18

Context: ...sure_multiple_of (`int`, *optional*):         If `do_resize` is `True`, the image is resized to a size that i...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `ensure_multiple_of`

Occurrences: 21

Context: ...size such that the aspect ratio is preserved.     ensure_multiple_of (`int`, *optional*):         If `do_resize` is `T...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `expected_ndims`

Occurrences: 1

Context: ...t_depths = make_flat_list_of_images(prompt_depth, expected_ndims=2)              # Validate prompt_depths has same...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 2

Context: ...Kwargs from ...utils import (     TensorType,     filter_out_non_signature_kwargs,     logging,     requires_backends, )   if is_to...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `get_image_size`

Occurrences: 3

Context: ...sion,     ImageInput,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scale...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._available():     import torch   logger = logging.get_logger(__name__)   class PromptDepthAnythingImageProcess...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `get_size_dict`

Occurrences: 4

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import pad, resize, to_c...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `image_mean`

Occurrences: 16

Context: ...r in the `preprocess`             method.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `image_processing_dpt`

Occurrences: 1

Context: ...nsors)      # Copied from transformers.models.dpt.image_processing_dpt.DPTImageProcessor.post_process_depth_estimation w...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...DepthEstimatorOutput  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `image_std`

Occurrences: 16

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ageProcessor, BatchFeature, get_size_dict from ...image_transforms import pad, resize, to_channel_dimension_format f...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ... pad, resize, to_channel_dimension_format from ...image_utils import (     IMAGENET_STANDARD_MEAN,     IMAGENET...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 3

Context: ...,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scaled_image,     is_torch_available,    ...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `input_channel_dim`

Occurrences: 2

Context: ...= to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format)             preprocessed_image...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `input_data_format`

Occurrences: 26

Context: ...  keep_aspect_ratio: bool,     multiple: int,     input_data_format: Optional[Union[str, ChannelDimension]] = None, )...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `input_height`

Occurrences: 3

Context: ...nnelDimension]] = None, ) -> tuple[int, int]:     input_height, input_width = get_image_size(input_image, input_...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `input_image`

Occurrences: 2

Context: ...return x   def _get_resize_output_image_size(     input_image: np.ndarray,     output_size: tuple[int, int],   ...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `input_width`

Occurrences: 3

Context: ...] = None, ) -> tuple[int, int]:     input_height, input_width = get_image_size(input_image, input_data_format) ...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...age_size,     infer_channel_dimension_format,     is_scaled_image,     is_torch_available,     make_flat_list_of_im...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...hannel_dimension_format,     is_scaled_image,     is_torch_available,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `keep_aspect_ratio`

Occurrences: 24

Context: ...orKwargs(ImagesKwargs, total=False):     r"""     keep_aspect_ratio (`bool`, *optional*):         If `True`, the imag...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 3

Context: ...     is_scaled_image,     is_torch_available,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `math`

Occurrences: 4

Context: ...ocessor class for PromptDepthAnything."""  import math from typing import TYPE_CHECKING, Optional, Union...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `max_val`

Occurrences: 3

Context: ...onstrain_to_multiple_of(val, multiple, min_val=0, max_val=None):     x = round(val / multiple) * multiple  ...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `min_val`

Occurrences: 2

Context: ...at   def _constrain_to_multiple_of(val, multiple, min_val=0, max_val=None):     x = round(val / multiple) *...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ... convert the prompt depth to meters.     """      model_input_names = ["pixel_values", "prompt_depth"]     valid_kwar...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..., Optional, Union   if TYPE_CHECKING:     from ...modeling_outputs import DepthEstimatorOutput  import numpy as np  ...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `multi`

Occurrences: 1

Context: ...eprocess, which can be sparse depth obtained from multi-view geometry or                 low-resolution d...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `new_height`

Occurrences: 2

Context: ...eight             scale_width = scale_height      new_height = _constrain_to_multiple_of(scale_height * input_...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `new_size`

Occurrences: 2

Context: ...    def _get_pad(size, size_divisor):             new_size = math.ceil(size / size_divisor) * size_divisor  ...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...ale_height * input_height, multiple=multiple)     new_width = _constrain_to_multiple_of(scale_width * input_w...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `num_channels`

Occurrences: 8

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                 - `"chann...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...eling_outputs import DepthEstimatorOutput  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `output_height`

Occurrences: 2

Context: ...et_image_size(input_image, input_data_format)     output_height, output_width = output_size      # determine new ...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `output_size`

Occurrences: 5

Context: ...tput_image_size(     input_image: np.ndarray,     output_size: tuple[int, int],     keep_aspect_ratio: bool,   ...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `output_width`

Occurrences: 2

Context: ...nput_image, input_data_format)     output_height, output_width = output_size      # determine new height and wid...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `pad_image`

Occurrences: 2

Context: ..._format,             **kwargs,         )      def pad_image(         self,         image: np.ndarray,        ...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `pad_size`

Occurrences: 3

Context: ...l(size / size_divisor) * size_divisor             pad_size = new_size - size             pad_size_left = pad...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `pad_size_bottom`

Occurrences: 2

Context: ...(image, input_data_format)          pad_size_top, pad_size_bottom = _get_pad(height, size_divisor)         pad_size...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `pad_size_left`

Occurrences: 5

Context: ...           pad_size = new_size - size             pad_size_left = pad_size // 2             pad_size_right = pad_...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `pad_size_right`

Occurrences: 4

Context: ...        pad_size_left = pad_size // 2             pad_size_right = pad_size - pad_size_left             return pad...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `pad_size_top`

Occurrences: 2

Context: ...get_image_size(image, input_data_format)          pad_size_top, pad_size_bottom = _get_pad(height, size_divisor)...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `padded_image`

Occurrences: 2

Context: ...ze_right = _get_pad(width, size_divisor)          padded_image = pad(             image, ((pad_size_top, pad_siz...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...pth to meters.     """      model_input_names = ["pixel_values", "prompt_depth"]     valid_kwargs = PromptDepthA...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `post_process_depth_estimation`

Occurrences: 2

Context: ...models.dpt.image_processing_dpt.DPTImageProcessor.post_process_depth_estimation with DPT->PromptDepthAnything     def post_proces...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `predicted_depth`

Occurrences: 6

Context: ...        requires_backends(self, "torch")          predicted_depth = outputs.predicted_depth          if (target_siz...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `preprocess`

Occurrences: 13

Context: ... dimensions. Can be overridden by `do_resize` in `preprocess`.         size (`dict[str, int]` *optional*, defa...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `preprocessed_images`

Occurrences: 3

Context: ...nfer_channel_dimension_format(images[0])          preprocessed_images = []         for image in images:             if ...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `processed_prompt_depths`

Occurrences: 3

Context: ...o_meter = self.prompt_scale_to_meter              processed_prompt_depths = []             for depth in prompt_depths:     ...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ges,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import (     Te...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `prompt_depth`

Occurrences: 7

Context: ...   """      model_input_names = ["pixel_values", "prompt_depth"]     valid_kwargs = PromptDepthAnythingImageProc...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `prompt_depths`

Occurrences: 7

Context: ... images with shape (1, height, width)             prompt_depths = make_flat_list_of_images(prompt_depth, expected...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `prompt_scale_to_meter`

Occurrences: 14

Context: ...d to a size that is a multiple of this value.     prompt_scale_to_meter (`float`, *optional*):         Scale factor to co...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...filter_out_non_signature_kwargs,     logging,     requires_backends, )   if is_torch_available():     import torch   ...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `rescale_factor`

Occurrences: 16

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by `do_rescale` in           ...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `resize`

Occurrences: 7

Context: ...et_size_dict from ...image_transforms import pad, resize, to_channel_dimension_format from ...image_utils ...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...t_scale_to_meter: Optional[float] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `scale_height`

Occurrences: 5

Context: ...ut_size      # determine new height and width     scale_height = output_height / input_height     scale_width = ...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `scale_width`

Occurrences: 5

Context: ...  scale_height = output_height / input_height     scale_width = output_width / input_width      if keep_aspect_...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `size_divisor`

Occurrences: 19

Context: ...spect_ratio: bool     ensure_multiple_of: int     size_divisor: int     prompt_scale_to_meter: float   def _cons...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `target_size`

Occurrences: 3

Context: ...izes is None else target_sizes         for depth, target_size in zip(predicted_depth, target_sizes):           ...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `target_sizes`

Occurrences: 8

Context: ...         outputs: "DepthEstimatorOutput",         target_sizes: Optional[Union[TensorType, list[tuple[int, int]]...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...mpt_depths         return BatchFeature(data=data, tensor_type=return_tensors)      # Copied from transformers.m...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 3

Context: ...dict from ...image_transforms import pad, resize, to_channel_dimension_format from ...image_utils import (     IMAGENET_STANDAR...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `to_numpy_array`

Occurrences: 3

Context: ...orch_available,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `torch`

Occurrences: 5

Context: ...backends, )   if is_torch_available():     import torch   logger = logging.get_logger(__name__)   class P...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `transformers.models.dpt.image_processing_dpt.DPTImageProcessor.post_process_depth_estimation`

Occurrences: 1

Context: ...a, tensor_type=return_tensors)      # Copied from transformers.models.dpt.image_processing_dpt.DPTImageProcessor.post_process_depth_estimation with DPT->PromptDepthAnything     def post_proces...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ass for PromptDepthAnything."""  import math from typing import TYPE_CHECKING, Optional, Union   if TYPE_C...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...pro...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...nput_names = ["pixel_values", "prompt_depth"]     valid_kwargs = PromptDepthAnythingImageProcessorKwargs      de...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...age(images[0]) and do_rescale:             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_prompt_depth_anything.py_docs.md)

