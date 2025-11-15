# Keywords: image_processing_zoedepth.py

**File**: `src/transformers/models/zoedepth/image_processing_zoedepth.py`
**Keywords extracted**: 108

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...atorOutput  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transf...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import Pa...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `ChannelDimension`

Occurrences: 28

Context: ...NET_STANDARD_MEAN,     IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     get_...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ... IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     get_image_size,     ...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...cess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import (     TensorType,     filter...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `Iterable`

Occurrences: 2

Context: ...epth."""  import math from collections.abc import Iterable from typing import TYPE_CHECKING, Optional, Union...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `PaddingMode`

Occurrences: 4

Context: ...re, get_size_dict from ...image_transforms import PaddingMode, pad, to_channel_dimension_format from ...image_u...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions and depth PIL images.         Only supports PyTorch.          Args:             outputs ([`ZoeDepthDe...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...ollections.abc import Iterable from typing import TYPE_CHECKING, Optional, Union  import numpy as np   if TYPE_CH...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `TensorType`

Occurrences: 11

Context: ...ls import ImagesKwargs from ...utils import (     TensorType,     filter_out_non_signature_kwargs,     is_torc...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...in size or "width" not in size:             raise ValueError(f"The size dictionary must contain the keys 'heig...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `ZoeDepth`

Occurrences: 5

Context: ...s under the License. """Image processor class for ZoeDepth."""  import math from collections.abc import Iter...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `ZoeDepthDepthEstimatorOutput`

Occurrences: 6

Context: ...TYPE_CHECKING:     from .modeling_zoedepth import ZoeDepthDepthEstimatorOutput  from ...image_processing_utils import BaseImageP...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `ZoeDepthImageProcessor`

Occurrences: 2

Context: ...iple)      return (new_height, new_width)   class ZoeDepthImageProcessor(BaseImageProcessor):     r"""     Constructs a Zo...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `ZoeDepthImageProcessorKwargs`

Occurrences: 2

Context: ...n   logger = logging.get_logger(__name__)   class ZoeDepthImageProcessorKwargs(ImagesKwargs, total=False):     """     keep_aspe...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...id_kwargs = ZoeDepthImageProcessorKwargs      def __init__(         self,         do_pad: bool = True,      ...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `align_corners`

Occurrences: 4

Context: ...ls_last" else torch_image          # TODO support align_corners=True in image_transforms.resize         requires_...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...`, *optional*):                 Tensor of shape `(batch_size, 2)` or list of tuples (`tuple[int, int]`) contai...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `channels_first`

Occurrences: 3

Context: ... output image. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `channels_last`

Occurrences: 4

Context: ...mage.permute(0, 3, 1, 2) if input_data_format == "channels_last" else torch_image          # TODO support align_c...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...rocessor class for ZoeDepth."""  import math from collections.abc import Iterable from typing import TYPE_CHECKING,...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `constrain_to_multiple_of`

Occurrences: 3

Context: ...Dimension]] = None, ) -> tuple[int, int]:     def constrain_to_multiple_of(val, multiple, min_val=0):         x = (np.round(...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `data_format`

Occurrences: 13

Context: ...Resampling = PILImageResampling.BILINEAR,         data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `depth_model`

Occurrences: 1

Context: ...45458569e24f50250ef1ed08c015f17a7/zoedepth/models/depth_model.py#L57)         # for the original implementation...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `do_normalize`

Occurrences: 15

Context: ...dden by `rescale_factor` in `preprocess`.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `do_pad`

Occurrences: 13

Context: ...ts a ZoeDepth image processor.      Args:         do_pad (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `do_remove_padding`

Occurrences: 8

Context: ...epthDepthEstimatorOutput", None]] = None,         do_remove_padding: Optional[Union[bool, None]] = None,     ) -> lis...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `do_rescale`

Occurrences: 19

Context: ...          Whether to apply pad the input.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `do_resize`

Occurrences: 20

Context: ... (`int`, *optional*, defaults to 32):         If `do_resize` is `True`, the image is resized to a size that i...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `ensure_multiple_of`

Occurrences: 27

Context: ...         within the desired output size. In case `ensure_multiple_of` is also set, the image is further resized to a  ...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 2

Context: ...Kwargs from ...utils import (     TensorType,     filter_out_non_signature_kwargs,     is_torch_available,     is_vision_available,...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `flipped`

Occurrences: 1

Context: ...*):                 Raw outputs of the model from flipped input (averaged out in the end).             do_r...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ... width = output_size          torch_image = torch.from_numpy(image).unsqueeze(0)         torch_image = torch_i...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `get_image_size`

Occurrences: 3

Context: ...sion,     ImageInput,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scale...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...torch     from torch import nn   logger = logging.get_logger(__name__)   class ZoeDepthImageProcessorKwargs(Im...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 2

Context: ...ect_ratio: bool     ensure_multiple_of: int   def get_resize_output_image_size(     input_image: np.ndarray,     output_size: Un...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `get_size_dict`

Occurrences: 4

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import PaddingMode, pad,...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `image_mean`

Occurrences: 16

Context: ...r in the `preprocess`             method.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...epth import ZoeDepthDepthEstimatorOutput  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `image_std`

Occurrences: 16

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `image_transforms`

Occurrences: 2

Context: ...ageProcessor, BatchFeature, get_size_dict from ...image_transforms import PaddingMode, pad, to_channel_dimension_for...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ingMode, pad, to_channel_dimension_format from ...image_utils import (     IMAGENET_STANDARD_MEAN,     IMAGENET...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `img_h`

Occurrences: 1

Context: ... map         # The padding length is `int(np.sqrt(img_h/2) * fh)` for the height and similar for the widt...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 3

Context: ...,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `input_channel_dim`

Occurrences: 2

Context: ...n_format(             resized_image, data_format, input_channel_dim=ChannelDimension.FIRST         )          return ...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `input_data_format`

Occurrences: 28

Context: ...  keep_aspect_ratio: bool,     multiple: int,     input_data_format: Optional[Union[str, ChannelDimension]] = None, )...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `input_height`

Occurrences: 3

Context: ...sinstance(output_size, int) else output_size      input_height, input_width = get_image_size(input_image, input_...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `input_image`

Occurrences: 2

Context: ...e_of: int   def get_resize_output_image_size(     input_image: np.ndarray,     output_size: Union[int, Iterable...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `input_width`

Occurrences: 3

Context: ...ut_size, int) else output_size      input_height, input_width = get_image_size(input_image, input_data_format) ...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...age_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...sorType,     filter_out_non_signature_kwargs,     is_torch_available,     is_vision_available,     logging,     requir...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...non_signature_kwargs,     is_torch_available,     is_vision_available,     logging,     requires_backends, )   if is_vi...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `keep_aspect_ratio`

Occurrences: 29

Context: ...sorKwargs(ImagesKwargs, total=False):     """     keep_aspect_ratio (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `math`

Occurrences: 2

Context: ..."""Image processor class for ZoeDepth."""  import math from collections.abc import Iterable from typing ...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `min_val`

Occurrences: 2

Context: ...:     def constrain_to_multiple_of(val, multiple, min_val=0):         x = (np.round(val / multiple) * multi...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...ple_of`             in `preprocess`.     """      model_input_names = ["pixel_values"]     valid_kwargs = ZoeDepthIma...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `modeling_zoedepth`

Occurrences: 1

Context: ... import numpy as np   if TYPE_CHECKING:     from .modeling_zoedepth import ZoeDepthDepthEstimatorOutput  from ...imag...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `new_height`

Occurrences: 2

Context: ...eight             scale_width = scale_height      new_height = constrain_to_multiple_of(scale_height * input_h...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...ale_height * input_height, multiple=multiple)     new_width = constrain_to_multiple_of(scale_width * input_wi...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `num_channels`

Occurrences: 8

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                 - `"chann...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `numpy`

Occurrences: 4

Context: ...ing import TYPE_CHECKING, Optional, Union  import numpy as np   if TYPE_CHECKING:     from .modeling_zoed...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `output_height`

Occurrences: 2

Context: ...et_image_size(input_image, input_data_format)     output_height, output_width = output_size      # determine new ...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `output_size`

Occurrences: 10

Context: ...tput_image_size(     input_image: np.ndarray,     output_size: Union[int, Iterable[int]],     keep_aspect_ratio...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `output_width`

Occurrences: 2

Context: ...nput_image, input_data_format)     output_height, output_width = output_size      # determine new height and wid...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `outputs_flipped`

Occurrences: 7

Context: ...pe, list[tuple[int, int]], None]] = None,         outputs_flipped: Optional[Union["ZoeDepthDepthEstimatorOutput", N...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `pad_h`

Occurrences: 6

Context: ...      if source_size is not None:                 pad_h = pad_w = 0                  if do_remove_padding...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `pad_height`

Occurrences: 3

Context: ...get_image_size(image, input_data_format)          pad_height = int(np.sqrt(height / 2) * 3)         pad_width ...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `pad_image`

Occurrences: 2

Context: ...         )          return resized_image      def pad_image(         self,         image: np.ndarray,        ...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `pad_w`

Occurrences: 6

Context: ... source_size is not None:                 pad_h = pad_w = 0                  if do_remove_padding:       ...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `pad_width`

Occurrences: 3

Context: ...pad_height = int(np.sqrt(height / 2) * 3)         pad_width = int(np.sqrt(width / 2) * 3)          return pad...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `padding_factor_h`

Occurrences: 2

Context: ...he final depth image and depth prediction         padding_factor_h = padding_factor_w = 3          results = []     ...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `padding_factor_w`

Occurrences: 2

Context: ...e and depth prediction         padding_factor_h = padding_factor_w = 3          results = []         target_sizes = ...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ... `preprocess`.     """      model_input_names = ["pixel_values"]     valid_kwargs = ZoeDepthImageProcessorKwargs...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `post_process_depth_estimation`

Occurrences: 1

Context: ...e(data=data, tensor_type=return_tensors)      def post_process_depth_estimation(         self,         outputs: "ZoeDepthDepthEst...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `post_processing`

Occurrences: 1

Context: ... depth map, so we need remove this padding during post_processing. The                 parameter exists here in cas...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `predicted_depth`

Occurrences: 15

Context: ...        requires_backends(self, "torch")          predicted_depth = outputs.predicted_depth          if (outputs_fl...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `preprocess`

Occurrences: 15

Context: ...     Can be overridden by `keep_aspect_ratio` in `preprocess`.     ensure_multiple_of (`int`, *optional*, defa...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ges,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import (     Te...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `requires_backends`

Occurrences: 3

Context: ...ilable,     is_vision_available,     logging,     requires_backends, )   if is_vision_available():     import PIL  if...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `resample_to_mode`

Occurrences: 2

Context: ...         requires_backends(self, "torch")         resample_to_mode = {PILImageResampling.BILINEAR: "bilinear", PILIm...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `rescale_factor`

Occurrences: 16

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by `do_rescale` in           ...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `resize`

Occurrences: 6

Context: ...nal*, defaults to `True`):             Whether to resize the image's (height, width) dimensions. Can be ov...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `resized_image`

Occurrences: 6

Context: ...        mode = resample_to_mode[resample]         resized_image = nn.functional.interpolate(             torch_im...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...ple: Optional[PILImageResampling] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `scale_height`

Occurrences: 5

Context: ...ut_size      # determine new height and width     scale_height = output_height / input_height     scale_width = ...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `scale_width`

Occurrences: 5

Context: ...  scale_height = output_height / input_height     scale_width = output_width / input_width      if keep_aspect_...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `source_size`

Occurrences: 6

Context: ...else source_sizes         for depth, target_size, source_size in zip(predicted_depth, target_sizes, source_size...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `source_sizes`

Occurrences: 10

Context: ... outputs: "ZoeDepthDepthEstimatorOutput",         source_sizes: Optional[Union[TensorType, list[tuple[int, int]]...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `target_size`

Occurrences: 6

Context: ...izes is None else source_sizes         for depth, target_size, source_size in zip(predicted_depth, target_sizes...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `target_sizes`

Occurrences: 8

Context: ...pe, list[tuple[int, int]], None]] = None,         target_sizes: Optional[Union[TensorType, list[tuple[int, int]]...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...": images}         return BatchFeature(data=data, tensor_type=return_tensors)      def post_process_depth_estim...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 3

Context: ...from ...image_transforms import PaddingMode, pad, to_channel_dimension_format from ...image_utils import (     IMAGENET_STANDAR...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...s_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `torch`

Occurrences: 8

Context: ...  import PIL  if is_torch_available():     import torch     from torch import nn   logger = logging.get_l...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `torch_image`

Occurrences: 5

Context: ...  )          height, width = output_size          torch_image = torch.from_numpy(image).unsqueeze(0)         to...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt math from collections.abc import Iterable from typing import TYPE_CHECKING, Optional, Union  import num...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...pro...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ..."""      model_input_names = ["pixel_values"]     valid_kwargs = ZoeDepthImageProcessorKwargs      def __init__(...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_zoedepth.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...nd is_scaled_image(images[0]):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_zoedepth.py_docs.md)

