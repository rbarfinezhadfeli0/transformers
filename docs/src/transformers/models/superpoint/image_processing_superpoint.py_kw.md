# Keywords: image_processing_superpoint.py

**File**: `src/transformers/models/superpoint/image_processing_superpoint.py`
**Keywords extracted**: 70

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...n_available from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transf...

[View in documentation](image_processing_superpoint.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import re...

[View in documentation](image_processing_superpoint.py_docs.md)

### `ChannelDimension`

Occurrences: 29

Context: ...dimension_format from ...image_utils import (     ChannelDimension,     ImageInput,     PILImageResampling,     infe...

[View in documentation](image_processing_superpoint.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](image_processing_superpoint.py_docs.md)

### `ImageInput`

Occurrences: 4

Context: ......image_utils import (     ChannelDimension,     ImageInput,     PILImageResampling,     infer_channel_dimens...

[View in documentation](image_processing_superpoint.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...  valid_images, ) from ...processing_utils import ImagesKwargs from ...utils import TensorType, logging, require...

[View in documentation](image_processing_superpoint.py_docs.md)

### `SuperPoint`

Occurrences: 2

Context: ...s under the License. """Image processor class for SuperPoint."""  from typing import TYPE_CHECKING, Optional, ...

[View in documentation](image_processing_superpoint.py_docs.md)

### `SuperPointForKeypointDetection`

Occurrences: 1

Context: ...         """         Converts the raw output of [`SuperPointForKeypointDetection`] into lists of keypoints, scores and descriptors...

[View in documentation](image_processing_superpoint.py_docs.md)

### `SuperPointImageProcessor`

Occurrences: 2

Context: ...age = image.convert("L")     return image   class SuperPointImageProcessor(BaseImageProcessor):     r"""     Constructs a Su...

[View in documentation](image_processing_superpoint.py_docs.md)

### `SuperPointImageProcessorKwargs`

Occurrences: 2

Context: ...IL  logger = logging.get_logger(__name__)   class SuperPointImageProcessorKwargs(ImagesKwargs, total=False):     r"""     do_grays...

[View in documentation](image_processing_superpoint.py_docs.md)

### `SuperPointKeypointDescriptionOutput`

Occurrences: 3

Context: ...PE_CHECKING:     from .modeling_superpoint import SuperPointKeypointDescriptionOutput  if is_vision_available():     import PIL  logger...

[View in documentation](image_processing_superpoint.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...ssor class for SuperPoint."""  from typing import TYPE_CHECKING, Optional, Union  import numpy as np  from ... im...

[View in documentation](image_processing_superpoint.py_docs.md)

### `TensorType`

Occurrences: 6

Context: ...ng_utils import ImagesKwargs from ...utils import TensorType, logging, requires_backends   if is_torch_availab...

[View in documentation](image_processing_superpoint.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...   if not valid_images(images):             raise ValueError("Invalid image type. Must be of type PIL.Image.Im...

[View in documentation](image_processing_superpoint.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._kwargs = SuperPointImageProcessorKwargs      def __init__(         self,         do_resize: bool = True,   ...

[View in documentation](image_processing_superpoint.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ...e[int, int]]`):                 Tensor of shape `(batch_size, 2)` or list of tuples (`tuple[int, int]`) contai...

[View in documentation](image_processing_superpoint.py_docs.md)

### `channels_first`

Occurrences: 4

Context: ...        image. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_superpoint.py_docs.md)

### `channels_last`

Occurrences: 4

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_superpoint.py_docs.md)

### `convert_to_grayscale`

Occurrences: 3

Context: ... and np.all(image[..., 1] == image[..., 2])   def convert_to_grayscale(     image: ImageInput,     input_data_format: Op...

[View in documentation](image_processing_superpoint.py_docs.md)

### `crop_pct`

Occurrences: 1

Context: ...ge will be matched to `int(size["shortest_edge"]/ crop_pct)`, after which the image is cropped to           ...

[View in documentation](image_processing_superpoint.py_docs.md)

### `data_format`

Occurrences: 7

Context: ...np.ndarray,         size: dict[str, int],         data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_superpoint.py_docs.md)

### `default_to_square`

Occurrences: 3

Context: ... "width": 640}         size = get_size_dict(size, default_to_square=False)          self.do_resize = do_resize       ...

[View in documentation](image_processing_superpoint.py_docs.md)

### `do_grayscale`

Occurrences: 16

Context: ...orKwargs(ImagesKwargs, total=False):     r"""     do_grayscale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_superpoint.py_docs.md)

### `do_rescale`

Occurrences: 19

Context: ...by `resample` in the `preprocess` method.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_superpoint.py_docs.md)

### `do_resize`

Occurrences: 17

Context: ... a SuperPoint image processor.      Args:         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_superpoint.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ion_available():     import PIL  logger = logging.get_logger(__name__)   class SuperPointImageProcessorKwargs(...

[View in documentation](image_processing_superpoint.py_docs.md)

### `get_size_dict`

Occurrences: 4

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import resize, to_channe...

[View in documentation](image_processing_superpoint.py_docs.md)

### `gray_image`

Occurrences: 7

Context: ...ata_format == ChannelDimension.FIRST:             gray_image = image[0, ...] * 0.2989 + image[1, ...] * 0.5870...

[View in documentation](image_processing_superpoint.py_docs.md)

### `image_mask`

Occurrences: 2

Context: ...to(torch.int32)          results = []         for image_mask, keypoints, scores, descriptors in zip(          ...

[View in documentation](image_processing_superpoint.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...t is_torch_available, is_vision_available from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size...

[View in documentation](image_processing_superpoint.py_docs.md)

### `image_sizes`

Occurrences: 5

Context: ...   if isinstance(target_sizes, list):             image_sizes = torch.tensor(target_sizes, device=outputs.mask....

[View in documentation](image_processing_superpoint.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ageProcessor, BatchFeature, get_size_dict from ...image_transforms import resize, to_channel_dimension_format from ....

[View in documentation](image_processing_superpoint.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...mport resize, to_channel_dimension_format from ...image_utils import (     ChannelDimension,     ImageInput,   ...

[View in documentation](image_processing_superpoint.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 3

Context: ...sion,     ImageInput,     PILImageResampling,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](image_processing_superpoint.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...  to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format) for image in images         ] ...

[View in documentation](image_processing_superpoint.py_docs.md)

### `input_data_format`

Occurrences: 26

Context: ...ol   def is_grayscale(     image: np.ndarray,     input_data_format: Optional[Union[str, ChannelDimension]] = None, )...

[View in documentation](image_processing_superpoint.py_docs.md)

### `is_grayscale`

Occurrences: 2

Context: ...ss` method.     """      do_grayscale: bool   def is_grayscale(     image: np.ndarray,     input_data_format: Op...

[View in documentation](image_processing_superpoint.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...sampling,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_superpoint.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ional, Union  import numpy as np  from ... import is_torch_available, is_vision_available from ...image_processing_uti...

[View in documentation](image_processing_superpoint.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ... numpy as np  from ... import is_torch_available, is_vision_available from ...image_processing_utils import BaseImagePr...

[View in documentation](image_processing_superpoint.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images, ) from ......

[View in documentation](image_processing_superpoint.py_docs.md)

### `masked_keypoints`

Occurrences: 5

Context: ...mage_sizes = torch.flip(image_sizes, [1])         masked_keypoints = outputs.keypoints * image_sizes[:, None]       ...

[View in documentation](image_processing_superpoint.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...ayscale` in the `preprocess` method.     """      model_input_names = ["pixel_values"]     valid_kwargs = SuperPointI...

[View in documentation](image_processing_superpoint.py_docs.md)

### `modeling_superpoint`

Occurrences: 1

Context: ...():     import torch  if TYPE_CHECKING:     from .modeling_superpoint import SuperPointKeypointDescriptionOutput  if is...

[View in documentation](image_processing_superpoint.py_docs.md)

### `num_channels`

Occurrences: 8

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                 - `"chann...

[View in documentation](image_processing_superpoint.py_docs.md)

### `numpy`

Occurrences: 4

Context: ...ing import TYPE_CHECKING, Optional, Union  import numpy as np  from ... import is_torch_available, is_vis...

[View in documentation](image_processing_superpoint.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...ocess` method.     """      model_input_names = ["pixel_values"]     valid_kwargs = SuperPointImageProcessorKwar...

[View in documentation](image_processing_superpoint.py_docs.md)

### `post_process_keypoint_detection`

Occurrences: 1

Context: ...e(data=data, tensor_type=return_tensors)      def post_process_keypoint_detection(         self, outputs: "SuperPointKeypointDescri...

[View in documentation](image_processing_superpoint.py_docs.md)

### `preprocess`

Occurrences: 9

Context: ...cale. Can be overridden by `do_grayscale` in the `preprocess` method.     """      do_grayscale: bool   def is...

[View in documentation](image_processing_superpoint.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...,     to_numpy_array,     valid_images, ) from ...processing_utils import ImagesKwargs from ...utils import TensorTy...

[View in documentation](image_processing_superpoint.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...sKwargs from ...utils import TensorType, logging, requires_backends   if is_torch_available():     import torch  if T...

[View in documentation](image_processing_superpoint.py_docs.md)

### `rescale_factor`

Occurrences: 15

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by `do_rescale` in           ...

[View in documentation](image_processing_superpoint.py_docs.md)

### `resize`

Occurrences: 9

Context: ...re, get_size_dict from ...image_transforms import resize, to_channel_dimension_format from ...image_utils ...

[View in documentation](image_processing_superpoint.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...     do_grayscale: Optional[bool] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_superpoint.py_docs.md)

### `shortest_edge`

Occurrences: 6

Context: ... image after `resize` has been applied. If `size["shortest_edge"]` >= 384, the image                 is resized t...

[View in documentation](image_processing_superpoint.py_docs.md)

### `target_sizes`

Occurrences: 9

Context: ..., outputs: "SuperPointKeypointDescriptionOutput", target_sizes: Union[TensorType, list[tuple]]     ) -> list[dic...

[View in documentation](image_processing_superpoint.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...: images}          return BatchFeature(data=data, tensor_type=return_tensors)      def post_process_keypoint_de...

[View in documentation](image_processing_superpoint.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 2

Context: ...size_dict from ...image_transforms import resize, to_channel_dimension_format from ...image_utils import (     ChannelDimension...

[View in documentation](image_processing_superpoint.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...s_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images, ) from ...processing_utils imp...

[View in documentation](image_processing_superpoint.py_docs.md)

### `torch`

Occurrences: 9

Context: ...es_backends   if is_torch_available():     import torch  if TYPE_CHECKING:     from .modeling_superpoint ...

[View in documentation](image_processing_superpoint.py_docs.md)

### `typing`

Occurrences: 1

Context: ..."""Image processor class for SuperPoint."""  from typing import TYPE_CHECKING, Optional, Union  import num...

[View in documentation](image_processing_superpoint.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_superpoint.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ..."""      model_input_names = ["pixel_values"]     valid_kwargs = SuperPointImageProcessorKwargs      def __init_...

[View in documentation](image_processing_superpoint.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...nd is_scaled_image(images[0]):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_superpoint.py_docs.md)

