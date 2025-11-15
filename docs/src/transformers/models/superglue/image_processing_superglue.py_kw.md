# Keywords: image_processing_superglue.py

**File**: `src/transformers/models/superglue/image_processing_superglue.py`
**Keywords extracted**: 103

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transf...

[View in documentation](image_processing_superglue.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import re...

[View in documentation](image_processing_superglue.py_docs.md)

### `ChannelDimension`

Occurrences: 29

Context: ...dimension_format from ...image_utils import (     ChannelDimension,     ImageInput,     ImageType,     PILImageResam...

[View in documentation](image_processing_superglue.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](image_processing_superglue.py_docs.md)

### `Image`

Occurrences: 17

Context: ...rmissions and # limitations under the License. """Image processor class for SuperPoint."""  from typing i...

[View in documentation](image_processing_superglue.py_docs.md)

### `ImageDraw`

Occurrences: 2

Context: ...able():     import PIL     from PIL import Image, ImageDraw  logger = logging.get_logger(__name__)   # Copied...

[View in documentation](image_processing_superglue.py_docs.md)

### `ImageInput`

Occurrences: 7

Context: ......image_utils import (     ChannelDimension,     ImageInput,     ImageType,     PILImageResampling,     get_i...

[View in documentation](image_processing_superglue.py_docs.md)

### `ImageType`

Occurrences: 2

Context: ...mport (     ChannelDimension,     ImageInput,     ImageType,     PILImageResampling,     get_image_type,     ...

[View in documentation](image_processing_superglue.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...cess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorType, logging, require...

[View in documentation](image_processing_superglue.py_docs.md)

### `KeypointMatchingOutput`

Occurrences: 4

Context: ...YPE_CHECKING:     from .modeling_superglue import KeypointMatchingOutput  if is_vision_available():     import PIL     fro...

[View in documentation](image_processing_superglue.py_docs.md)

### `SuperGlue`

Occurrences: 2

Context: ...or(BaseImageProcessor):     r"""     Constructs a SuperGlue image processor.      Args:         do_resize (`b...

[View in documentation](image_processing_superglue.py_docs.md)

### `SuperGlueImageProcessor`

Occurrences: 3

Context: ...cale: bool   @requires(backends=("torch",)) class SuperGlueImageProcessor(BaseImageProcessor):     r"""     Constructs a Su...

[View in documentation](image_processing_superglue.py_docs.md)

### `SuperGlueImageProcessorKwargs`

Occurrences: 1

Context: ...pair]     raise ValueError(error_message)   class SuperGlueImageProcessorKwargs(ImagesKwargs, total=False):     r"""     do_grays...

[View in documentation](image_processing_superglue.py_docs.md)

### `SuperPoint`

Occurrences: 1

Context: ...s under the License. """Image processor class for SuperPoint."""  from typing import TYPE_CHECKING, Optional, ...

[View in documentation](image_processing_superglue.py_docs.md)

### `SuperPointImageProcessor`

Occurrences: 1

Context: ...ers.models.superpoint.image_processing_superpoint.SuperPointImageProcessor.resize     def resize(         self,         imag...

[View in documentation](image_processing_superglue.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...ssor class for SuperPoint."""  from typing import TYPE_CHECKING, Optional, Union  import numpy as np  from ...ima...

[View in documentation](image_processing_superglue.py_docs.md)

### `TensorType`

Occurrences: 6

Context: ...ng_utils import ImagesKwargs from ...utils import TensorType, logging, requires_backends from ...utils.import_...

[View in documentation](image_processing_superglue.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...pair in images for image in image_pair]     raise ValueError(error_message)   class SuperGlueImageProcessorKwa...

[View in documentation](image_processing_superglue.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...    model_input_names = ["pixel_values"]      def __init__(         self,         do_resize: bool = True,   ...

[View in documentation](image_processing_superglue.py_docs.md)

### `_get_color`

Occurrences: 3

Context: ...res"]             ):                 color = self._get_color(matching_score)                 draw.line(       ...

[View in documentation](image_processing_superglue.py_docs.md)

### `_is_valid_image`

Occurrences: 3

Context: ... - A list of pairs of 3D arrays.",     )      def _is_valid_image(image):         """images is a PIL Image or a 3D ...

[View in documentation](image_processing_superglue.py_docs.md)

### `all_images`

Occurrences: 4

Context: ...nfer_channel_dimension_format(images[0])          all_images = []         for image in images:             if ...

[View in documentation](image_processing_superglue.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ...`, *optional*):                 Tensor of shape `(batch_size, 2, 2)` or list of tuples of tuples (`tuple[int, ...

[View in documentation](image_processing_superglue.py_docs.md)

### `channels_first`

Occurrences: 4

Context: ...        image. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_superglue.py_docs.md)

### `channels_last`

Occurrences: 4

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_superglue.py_docs.md)

### `convert_to_grayscale`

Occurrences: 4

Context: ...ers.models.superpoint.image_processing_superpoint.convert_to_grayscale def convert_to_grayscale(     image: ImageInput, ...

[View in documentation](image_processing_superglue.py_docs.md)

### `crop_pct`

Occurrences: 1

Context: ...ge will be matched to `int(size["shortest_edge"]/ crop_pct)`, after which the image is cropped to           ...

[View in documentation](image_processing_superglue.py_docs.md)

### `data_format`

Occurrences: 7

Context: ...np.ndarray,         size: dict[str, int],         data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_superglue.py_docs.md)

### `default_to_square`

Occurrences: 3

Context: ... "width": 640}         size = get_size_dict(size, default_to_square=False)          self.do_resize = do_resize       ...

[View in documentation](image_processing_superglue.py_docs.md)

### `do_grayscale`

Occurrences: 16

Context: ...orKwargs(ImagesKwargs, total=False):     r"""     do_grayscale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_superglue.py_docs.md)

### `do_rescale`

Occurrences: 19

Context: ...by `resample` in the `preprocess` method.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_superglue.py_docs.md)

### `do_resize`

Occurrences: 18

Context: ...s a SuperGlue image processor.      Args:         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_superglue.py_docs.md)

### `error_message`

Occurrences: 2

Context: ...e_and_format_image_pairs(images: ImageInput):     error_message = (         "Input images must be a one of the fo...

[View in documentation](image_processing_superglue.py_docs.md)

### `get_image_type`

Occurrences: 2

Context: ...Input,     ImageType,     PILImageResampling,     get_image_type,     infer_channel_dimension_format,     is_pil_i...

[View in documentation](image_processing_superglue.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...rom PIL import Image, ImageDraw  logger = logging.get_logger(__name__)   # Copied from transformers.models.sup...

[View in documentation](image_processing_superglue.py_docs.md)

### `get_size_dict`

Occurrences: 4

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import resize, to_channe...

[View in documentation](image_processing_superglue.py_docs.md)

### `gray_image`

Occurrences: 7

Context: ...ata_format == ChannelDimension.FIRST:             gray_image = image[0, ...] * 0.2989 + image[1, ...] * 0.5870...

[View in documentation](image_processing_superglue.py_docs.md)

### `image_pair`

Occurrences: 11

Context: ...urn images         if all(             isinstance(image_pair, list)             and len(image_pair) == 2      ...

[View in documentation](image_processing_superglue.py_docs.md)

### `image_pair_sizes`

Occurrences: 3

Context: ...   if isinstance(target_sizes, list):             image_pair_sizes = torch.tensor(target_sizes, device=outputs.mask....

[View in documentation](image_processing_superglue.py_docs.md)

### `image_pairs`

Occurrences: 4

Context: ...of images into a list of pairs of images.         image_pairs = [all_images[i : i + 2] for i in range(0, len(al...

[View in documentation](image_processing_superglue.py_docs.md)

### `image_processing_efficientloftr`

Occurrences: 2

Context: ... # Copied from transformers.models.efficientloftr.image_processing_efficientloftr.EfficientLoFTRImageProcessor.visualize_keypoint_m...

[View in documentation](image_processing_superglue.py_docs.md)

### `image_processing_superpoint`

Occurrences: 3

Context: ..._)   # Copied from transformers.models.superpoint.image_processing_superpoint.is_grayscale def is_grayscale(     image: np.ndar...

[View in documentation](image_processing_superglue.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ING, Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size...

[View in documentation](image_processing_superglue.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ageProcessor, BatchFeature, get_size_dict from ...image_transforms import resize, to_channel_dimension_format from ....

[View in documentation](image_processing_superglue.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...mport resize, to_channel_dimension_format from ...image_utils import (     ChannelDimension,     ImageInput,   ...

[View in documentation](image_processing_superglue.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...sorType, logging, requires_backends from ...utils.import_utils import requires   if is_torch_available():     im...

[View in documentation](image_processing_superglue.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 2

Context: ...,     PILImageResampling,     get_image_type,     infer_channel_dimension_format,     is_pil_image,     is_scaled_image,     is_to...

[View in documentation](image_processing_superglue.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...= to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format)             all_images.append(...

[View in documentation](image_processing_superglue.py_docs.md)

### `input_data_format`

Occurrences: 24

Context: ...cale def is_grayscale(     image: np.ndarray,     input_data_format: Optional[Union[str, ChannelDimension]] = None, )...

[View in documentation](image_processing_superglue.py_docs.md)

### `is_grayscale`

Occurrences: 3

Context: ...ers.models.superpoint.image_processing_superpoint.is_grayscale def is_grayscale(     image: np.ndarray,     inpu...

[View in documentation](image_processing_superglue.py_docs.md)

### `is_pil_image`

Occurrences: 2

Context: ...age_type,     infer_channel_dimension_format,     is_pil_image,     is_scaled_image,     is_torch_available,    ...

[View in documentation](image_processing_superglue.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...r_channel_dimension_format,     is_pil_image,     is_scaled_image,     is_torch_available,     is_valid_image,     ...

[View in documentation](image_processing_superglue.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ormat,     is_pil_image,     is_scaled_image,     is_torch_available,     is_valid_image,     is_vision_available,    ...

[View in documentation](image_processing_superglue.py_docs.md)

### `is_valid_image`

Occurrences: 2

Context: ...     is_scaled_image,     is_torch_available,     is_valid_image,     is_vision_available,     to_numpy_array,    ...

[View in documentation](image_processing_superglue.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...,     is_torch_available,     is_valid_image,     is_vision_available,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_superglue.py_docs.md)

### `keypoint_matching_output`

Occurrences: 3

Context: ...        self,         images: ImageInput,         keypoint_matching_output: list[dict[str, torch.Tensor]],     ) -> list["Im...

[View in documentation](image_processing_superglue.py_docs.md)

### `keypoints_pair`

Occurrences: 3

Context: ...t32)          results = []         for mask_pair, keypoints_pair, matches, scores in zip(             outputs.mask...

[View in documentation](image_processing_superglue.py_docs.md)

### `logical_and`

Occurrences: 1

Context: ...with low scores             valid_matches = torch.logical_and(scores0 > threshold, matches0 > -1)              ...

[View in documentation](image_processing_superglue.py_docs.md)

### `mask_pair`

Occurrences: 3

Context: ...to(torch.int32)          results = []         for mask_pair, keypoints_pair, matches, scores in zip(         ...

[View in documentation](image_processing_superglue.py_docs.md)

### `matching_score`

Occurrences: 2

Context: ...ypoint0_x, keypoint0_y, keypoint1_x, keypoint1_y, matching_score in zip(                 keypoints0_x, keypoints0_...

[View in documentation](image_processing_superglue.py_docs.md)

### `matching_scores`

Occurrences: 5

Context: ...s.mask, keypoints, outputs.matches[:, 0], outputs.matching_scores[:, 0]         ):             mask0 = mask_pair[0]...

[View in documentation](image_processing_superglue.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...ayscale` in the `preprocess` method.     """      model_input_names = ["pixel_values"]      def __init__(         sel...

[View in documentation](image_processing_superglue.py_docs.md)

### `modeling_superglue`

Occurrences: 1

Context: ...():     import torch  if TYPE_CHECKING:     from .modeling_superglue import KeypointMatchingOutput  if is_vision_avail...

[View in documentation](image_processing_superglue.py_docs.md)

### `num_channels`

Occurrences: 8

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                 - `"chann...

[View in documentation](image_processing_superglue.py_docs.md)

### `numpy`

Occurrences: 4

Context: ...ing import TYPE_CHECKING, Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_superglue.py_docs.md)

### `pair_output`

Occurrences: 4

Context: ...2)]          results = []         for image_pair, pair_output in zip(image_pairs, keypoint_matching_output):   ...

[View in documentation](image_processing_superglue.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...ocess` method.     """      model_input_names = ["pixel_values"]      def __init__(         self,         do_res...

[View in documentation](image_processing_superglue.py_docs.md)

### `plot_image`

Occurrences: 4

Context: ...ht1, width1 = image_pair[1].shape[:2]             plot_image = np.zeros((max(height0, height1), width0 + width...

[View in documentation](image_processing_superglue.py_docs.md)

### `plot_image_pil`

Occurrences: 3

Context: ...e[:height1, width0:] = image_pair[1]              plot_image_pil = Image.fromarray(plot_image)             draw = ...

[View in documentation](image_processing_superglue.py_docs.md)

### `post_process_keypoint_matching`

Occurrences: 1

Context: ...e(data=data, tensor_type=return_tensors)      def post_process_keypoint_matching(         self,         outputs: "KeypointMatching...

[View in documentation](image_processing_superglue.py_docs.md)

### `preprocess`

Occurrences: 10

Context: ...cale. Can be overridden by `do_grayscale` in the `preprocess` method.     """      do_grayscale: bool   @requi...

[View in documentation](image_processing_superglue.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ges,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorTy...

[View in documentation](image_processing_superglue.py_docs.md)

### `requires`

Occurrences: 2

Context: ...quires_backends from ...utils.import_utils import requires   if is_torch_available():     import torch  if T...

[View in documentation](image_processing_superglue.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...sKwargs from ...utils import TensorType, logging, requires_backends from ...utils.import_utils import requires   if i...

[View in documentation](image_processing_superglue.py_docs.md)

### `rescale_factor`

Occurrences: 16

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by `do_rescale` in           ...

[View in documentation](image_processing_superglue.py_docs.md)

### `resize`

Occurrences: 10

Context: ...re, get_size_dict from ...image_transforms import resize, to_channel_dimension_format from ...image_utils ...

[View in documentation](image_processing_superglue.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...     do_grayscale: Optional[bool] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_superglue.py_docs.md)

### `shortest_edge`

Occurrences: 6

Context: ... image after `resize` has been applied. If `size["shortest_edge"]` >= 384, the image                 is resized t...

[View in documentation](image_processing_superglue.py_docs.md)

### `target_size`

Occurrences: 2

Context: ...ch dimension of the mask")         if not all(len(target_size) == 2 for target_size in target_sizes):          ...

[View in documentation](image_processing_superglue.py_docs.md)

### `target_sizes`

Occurrences: 11

Context: ...       outputs: "KeypointMatchingOutput",         target_sizes: Union[TensorType, list[tuple]],         threshol...

[View in documentation](image_processing_superglue.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...ge_pairs}          return BatchFeature(data=data, tensor_type=return_tensors)      def post_process_keypoint_ma...

[View in documentation](image_processing_superglue.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 2

Context: ...size_dict from ...image_transforms import resize, to_channel_dimension_format from ...image_utils import (     ChannelDimension...

[View in documentation](image_processing_superglue.py_docs.md)

### `to_numpy_array`

Occurrences: 3

Context: ...     is_valid_image,     is_vision_available,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_superglue.py_docs.md)

### `torch`

Occurrences: 11

Context: ...rt requires   if is_torch_available():     import torch  if TYPE_CHECKING:     from .modeling_superglue i...

[View in documentation](image_processing_superglue.py_docs.md)

### `transformers.models.efficientloftr.image_processing_efficientloftr.EfficientLoFTRImageProcessor._get_color`

Occurrences: 1

Context: ...ge_pil)         return results      # Copied from transformers.models.efficientloftr.image_processing_efficientloftr.EfficientLoFTRImageProcessor._get_color     def _get_color(self, score):         """Maps ...

[View in documentation](image_processing_superglue.py_docs.md)

### `transformers.models.efficientloftr.image_processing_efficientloftr.EfficientLoFTRImageProcessor.visualize_keypoint_matching`

Occurrences: 1

Context: ...     )          return results      # Copied from transformers.models.efficientloftr.image_processing_efficientloftr.EfficientLoFTRImageProcessor.visualize_keypoint_matching with EfficientLoFTR->SuperGlue     def visualize_...

[View in documentation](image_processing_superglue.py_docs.md)

### `transformers.models.superpoint.image_processing_superpoint.SuperPointImageProcessor.resize`

Occurrences: 1

Context: ...lf.do_grayscale = do_grayscale      # Copied from transformers.models.superpoint.image_processing_superpoint.SuperPointImageProcessor.resize     def resize(         self,         image: np.n...

[View in documentation](image_processing_superglue.py_docs.md)

### `transformers.models.superpoint.image_processing_superpoint.convert_to_grayscale`

Occurrences: 1

Context: ...l(image[..., 1] == image[..., 2])   # Copied from transformers.models.superpoint.image_processing_superpoint.convert_to_grayscale def convert_to_grayscale(     image: ImageInput, ...

[View in documentation](image_processing_superglue.py_docs.md)

### `transformers.models.superpoint.image_processing_superpoint.is_grayscale`

Occurrences: 1

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.superpoint.image_processing_superpoint.is_grayscale def is_grayscale(     image: np.ndarray,     inpu...

[View in documentation](image_processing_superglue.py_docs.md)

### `typing`

Occurrences: 1

Context: ..."""Image processor class for SuperPoint."""  from typing import TYPE_CHECKING, Optional, Union  import num...

[View in documentation](image_processing_superglue.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...     is_vision_available,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...pro...

[View in documentation](image_processing_superglue.py_docs.md)

### `valid_matches`

Occurrences: 4

Context: ... # Filter out matches with low scores             valid_matches = torch.logical_and(scores0 > threshold, matches0...

[View in documentation](image_processing_superglue.py_docs.md)

### `validate_and_format_image_pairs`

Occurrences: 3

Context: ...image = image.convert("L")     return image   def validate_and_format_image_pairs(images: ImageInput):     error_message = (       ...

[View in documentation](image_processing_superglue.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...ilable,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_superglue.py_docs.md)

### `visualize_keypoint_matching`

Occurrences: 2

Context: ...ssing_efficientloftr.EfficientLoFTRImageProcessor.visualize_keypoint_matching with EfficientLoFTR->SuperGlue     def visualize_...

[View in documentation](image_processing_superglue.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...age(images[0]) and do_rescale:             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_superglue.py_docs.md)

