# Keywords: image_processing_aria.py

**File**: `src/transformers/models/aria/image_processing_aria.py`
**Keywords extracted**: 107

---

## Keyword Index

### `AriaImageProcessor`

Occurrences: 3

Context: ...patches.append(patch)      return patches   class AriaImageProcessor(BaseImageProcessor):     """     A vision process...

[View in documentation](image_processing_aria.py_docs.md)

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_patch_output_size, select_best...

[View in documentation](image_processing_aria.py_docs.md)

### `BatchFeature`

Occurrences: 4

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_patch_output_size, select_best_resolution fr...

[View in documentation](image_processing_aria.py_docs.md)

### `ChannelDimension`

Occurrences: 27

Context: ...dimension_format from ...image_utils import (     ChannelDimension,     ImageInput,     PILImageResampling,     get_...

[View in documentation](image_processing_aria.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...opyright 2024 The Rhymes-AI Teams Authors and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_aria.py_docs.md)

### `ImageInput`

Occurrences: 5

Context: ......image_utils import (     ChannelDimension,     ImageInput,     PILImageResampling,     get_image_size,     ...

[View in documentation](image_processing_aria.py_docs.md)

### `Iterable`

Occurrences: 5

Context: ...ns under the License. from collections.abc import Iterable from typing import Optional, Union  import numpy ...

[View in documentation](image_processing_aria.py_docs.md)

### `NumPy`

Occurrences: 1

Context: ...eturns:             `list[np.ndarray]`: A list of NumPy arrays containing the processed image patches.   ...

[View in documentation](image_processing_aria.py_docs.md)

### `Optional`

Occurrences: 22

Context: ...ollections.abc import Iterable from typing import Optional, Union  import numpy as np  from ...image_process...

[View in documentation](image_processing_aria.py_docs.md)

### `PaddingMode`

Occurrences: 8

Context: ...t_best_resolution from ...image_transforms import PaddingMode, convert_to_rgb, pad, resize, to_channel_dimensio...

[View in documentation](image_processing_aria.py_docs.md)

### `TensorType`

Occurrences: 3

Context: ...date_preprocess_arguments, ) from ...utils import TensorType, logging   logger = logging.get_logger(__name__) ...

[View in documentation](image_processing_aria.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...instance(grid_pinpoints, list):             raise TypeError("grid_pinpoints must be a list of possible resolu...

[View in documentation](image_processing_aria.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...x_image_size not in [490, 980]:             raise ValueError("max_image_size must be either 490 or 980")      ...

[View in documentation](image_processing_aria.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ixel_values", "pixel_mask", "num_crops"]      def __init__(         self,         image_mean: Optional[list[...

[View in documentation](image_processing_aria.py_docs.md)

### `_get_padding_size`

Occurrences: 2

Context: ...ta_format)          return resized_image      def _get_padding_size(self, original_resolution: tuple, target_resoluti...

[View in documentation](image_processing_aria.py_docs.md)

### `_pad_for_patching`

Occurrences: 2

Context: ...paste_y + r_y), (paste_x, paste_x + r_x)      def _pad_for_patching(         self, image: np.ndarray, target_resoluti...

[View in documentation](image_processing_aria.py_docs.md)

### `_resize_for_patching`

Occurrences: 2

Context: ...   tensor_type=return_tensors,         )      def _resize_for_patching(         self, image: np.ndarray, target_resoluti...

[View in documentation](image_processing_aria.py_docs.md)

### `after_height`

Occurrences: 1

Context: ...hree formats:                 - `((before_height, after_height), (before_width, after_width))` unique pad widths...

[View in documentation](image_processing_aria.py_docs.md)

### `after_width`

Occurrences: 1

Context: ...- `((before_height, after_height), (before_width, after_width))` unique pad widths for each axis.              ...

[View in documentation](image_processing_aria.py_docs.md)

### `before_height`

Occurrences: 1

Context: ...Can be one of three formats:                 - `((before_height, after_height), (before_width, after_width))` uni...

[View in documentation](image_processing_aria.py_docs.md)

### `before_width`

Occurrences: 1

Context: ...              - `((before_height, after_height), (before_width, after_width))` unique pad widths for each axis. ...

[View in documentation](image_processing_aria.py_docs.md)

### `best_resolution`

Occurrences: 3

Context: ...ize(image, channel_dim=input_data_format)         best_resolution = select_best_resolution(image_size, possible_res...

[View in documentation](image_processing_aria.py_docs.md)

### `channel_dim`

Occurrences: 3

Context: ...es = []     height, width = get_image_size(image, channel_dim=input_data_format)     for i in range(0, height, ...

[View in documentation](image_processing_aria.py_docs.md)

### `channels_first`

Occurrences: 4

Context: ...put image. Can be one of:                     - `"channels_first"` or `ChannelDimension.FIRST`:                   ...

[View in documentation](image_processing_aria.py_docs.md)

### `channels_last`

Occurrences: 4

Context: ...s, height, width) format.                     - `"channels_last"` or `ChannelDimension.LAST`:                    ...

[View in documentation](image_processing_aria.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...issions and # limitations under the License. from collections.abc import Iterable from typing import Optional, Unio...

[View in documentation](image_processing_aria.py_docs.md)

### `constant_values`

Occurrences: 5

Context: ...mode: PaddingMode = PaddingMode.CONSTANT,         constant_values: Union[float, Iterable[float]] = 0.0,         dat...

[View in documentation](image_processing_aria.py_docs.md)

### `convert_to_rgb`

Occurrences: 2

Context: ...tion from ...image_transforms import PaddingMode, convert_to_rgb, pad, resize, to_channel_dimension_format from .....

[View in documentation](image_processing_aria.py_docs.md)

### `crop_image`

Occurrences: 3

Context: ...    num_crops = len(crop_images)              for crop_image in crop_images:                 # At this point t...

[View in documentation](image_processing_aria.py_docs.md)

### `crop_image_padded`

Occurrences: 9

Context: ...[0], max_image_size - new_size[1]                 crop_image_padded = pad(                     crop_image_resized,   ...

[View in documentation](image_processing_aria.py_docs.md)

### `crop_image_resized`

Occurrences: 2

Context: ...scale), min_image_size))  # h, w                  crop_image_resized = resize(                     crop_image,        ...

[View in documentation](image_processing_aria.py_docs.md)

### `crop_images`

Occurrences: 5

Context: ...ages:             if split_image:                 crop_images = self.get_image_patches(                     ima...

[View in documentation](image_processing_aria.py_docs.md)

### `data_format`

Occurrences: 16

Context: ... Optional[Union[str, TensorType]] = "pt",         data_format: Optional[ChannelDimension] = ChannelDimension.FI...

[View in documentation](image_processing_aria.py_docs.md)

### `divide_to_patches`

Occurrences: 2

Context: ...ing   logger = logging.get_logger(__name__)   def divide_to_patches(image: np.ndarray, patch_size: int, input_data_fo...

[View in documentation](image_processing_aria.py_docs.md)

### `do_convert_rgb`

Occurrences: 12

Context: ...:             Whether to split the image.         do_convert_rgb (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_aria.py_docs.md)

### `do_normalize`

Occurrences: 14

Context: ...` in the `preprocess`             method.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_aria.py_docs.md)

### `do_rescale`

Occurrences: 18

Context: ...     Whether to convert the image to RGB.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_aria.py_docs.md)

### `fetch_images`

Occurrences: 1

Context: ...ust be either 490 or 980")          images = self.fetch_images(images)         images = make_flat_list_of_images...

[View in documentation](image_processing_aria.py_docs.md)

### `get_image_patches`

Occurrences: 2

Context: ...f split_image:                 crop_images = self.get_image_patches(                     image,                     s...

[View in documentation](image_processing_aria.py_docs.md)

### `get_image_size`

Occurrences: 4

Context: ...sion,     ImageInput,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scale...

[View in documentation](image_processing_aria.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ils import TensorType, logging   logger = logging.get_logger(__name__)   def divide_to_patches(image: np.ndarr...

[View in documentation](image_processing_aria.py_docs.md)

### `get_number_of_image_patches`

Occurrences: 1

Context: ...patches         ]         return patches      def get_number_of_image_patches(self, height: int, width: int, images_kwargs=None...

[View in documentation](image_processing_aria.py_docs.md)

### `get_patch_output_size`

Occurrences: 3

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_patch_output_size, select_best_resolution from ...image_transforms ...

[View in documentation](image_processing_aria.py_docs.md)

### `grid_pinpoints`

Occurrences: 5

Context: ...         self,         image: np.ndarray,         grid_pinpoints: list[tuple[int, int]],         patch_size: int, ...

[View in documentation](image_processing_aria.py_docs.md)

### `image_mean`

Occurrences: 15

Context: ...ialize the AriaImageProcessor.      Args:         image_mean (`list`, *optional*, defaults to [0.5, 0.5, 0.5])...

[View in documentation](image_processing_aria.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_patc...

[View in documentation](image_processing_aria.py_docs.md)

### `image_size`

Occurrences: 2

Context: ...   possible_resolutions = grid_pinpoints          image_size = get_image_size(image, channel_dim=input_data_fo...

[View in documentation](image_processing_aria.py_docs.md)

### `image_std`

Occurrences: 15

Context: ...           Mean values for normalization.         image_std (`list`, *optional*, defaults to [0.5, 0.5, 0.5])...

[View in documentation](image_processing_aria.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...patch_output_size, select_best_resolution from ...image_transforms import PaddingMode, convert_to_rgb, pad, resize, ...

[View in documentation](image_processing_aria.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ... pad, resize, to_channel_dimension_format from ...image_utils import (     ChannelDimension,     ImageInput,   ...

[View in documentation](image_processing_aria.py_docs.md)

### `images_kwargs`

Occurrences: 4

Context: ...r_of_image_patches(self, height: int, width: int, images_kwargs=None):         """         A utility that returns...

[View in documentation](image_processing_aria.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 3

Context: ...,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](image_processing_aria.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ..._dimension_format(patch, channel_dim=data_format, input_channel_dim=input_data_format)             for patch in patch...

[View in documentation](image_processing_aria.py_docs.md)

### `input_data_format`

Occurrences: 46

Context: ...de_to_patches(image: np.ndarray, patch_size: int, input_data_format) -> list[np.ndarray]:     """     Divides an imag...

[View in documentation](image_processing_aria.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...age_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_aria.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_aria.py_docs.md)

### `max_image_size`

Occurrences: 28

Context: ...ndard deviation values for normalization.         max_image_size (`int`, *optional*, defaults to 980):            ...

[View in documentation](image_processing_aria.py_docs.md)

### `max_size`

Occurrences: 1

Context: ...he rescaling factor that would bring the image to max_size in its larger dimension                 h, w = ge...

[View in documentation](image_processing_aria.py_docs.md)

### `min_image_size`

Occurrences: 13

Context: ... to 980):             Maximum image size.         min_image_size (`int`, *optional*, defaults to 336):            ...

[View in documentation](image_processing_aria.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...filter to use if resizing the image.     """      model_input_names = ["pixel_values", "pixel_mask", "num_crops"]    ...

[View in documentation](image_processing_aria.py_docs.md)

### `modular_aria`

Occurrences: 2

Context: ...cally generated from src/transformers/models/aria/modular_aria.py. #               Do NOT edit this file manuall...

[View in documentation](image_processing_aria.py_docs.md)

### `new_height`

Occurrences: 2

Context: ...The resized and padded image.         """         new_height, new_width = get_patch_output_size(image, target_...

[View in documentation](image_processing_aria.py_docs.md)

### `new_resolution`

Occurrences: 2

Context: ...ile maintaining aspect ratio.         """         new_resolution = get_patch_output_size(image, target_resolution,...

[View in documentation](image_processing_aria.py_docs.md)

### `new_size`

Occurrences: 7

Context: ...w)                 if w >= h:                     new_size = (max(int(h * scale), min_image_size), max_image...

[View in documentation](image_processing_aria.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...and padded image.         """         new_height, new_width = get_patch_output_size(image, target_resolution,...

[View in documentation](image_processing_aria.py_docs.md)

### `num_channels`

Occurrences: 8

Context: ...mension.FIRST`:                         image in (num_channels, height, width) format.                     - `"c...

[View in documentation](image_processing_aria.py_docs.md)

### `num_crops`

Occurrences: 8

Context: ...del_input_names = ["pixel_values", "pixel_mask", "num_crops"]      def __init__(         self,         image_...

[View in documentation](image_processing_aria.py_docs.md)

### `num_patched`

Occurrences: 1

Context: ...if padding on `height/width`, otherwise it's the `num_patched` dim         if isinstance(padding, int) or len(p...

[View in documentation](image_processing_aria.py_docs.md)

### `num_patches`

Occurrences: 3

Context: ...(`height`, `width`)         dimension of in the (`num_patches`) dimension. In the second case an iterable if tu...

[View in documentation](image_processing_aria.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...erable from typing import Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_aria.py_docs.md)

### `original_height`

Occurrences: 2

Context: ...lution: tuple, target_resolution: tuple):         original_height, original_width = original_resolution         tar...

[View in documentation](image_processing_aria.py_docs.md)

### `original_resolution`

Occurrences: 2

Context: ...rn resized_image      def _get_padding_size(self, original_resolution: tuple, target_resolution: tuple):         origin...

[View in documentation](image_processing_aria.py_docs.md)

### `original_width`

Occurrences: 2

Context: ...rget_resolution: tuple):         original_height, original_width = original_resolution         target_height, targ...

[View in documentation](image_processing_aria.py_docs.md)

### `padded_image`

Occurrences: 4

Context: ..._size(new_resolution, target_resolution)          padded_image = self.pad(image, padding=padding)          retur...

[View in documentation](image_processing_aria.py_docs.md)

### `padding_bottom`

Occurrences: 2

Context: ...t_data_format,                 )                  padding_bottom, padding_right = max_image_size - new_size[0], ma...

[View in documentation](image_processing_aria.py_docs.md)

### `padding_mode_mapping`

Occurrences: 2

Context: ... = infer_channel_dimension_format(image)          padding_mode_mapping = {             PaddingMode.CONSTANT: "constant",...

[View in documentation](image_processing_aria.py_docs.md)

### `padding_right`

Occurrences: 2

Context: ...               )                  padding_bottom, padding_right = max_image_size - new_size[0], max_image_size - ...

[View in documentation](image_processing_aria.py_docs.md)

### `paste_x`

Occurrences: 3

Context: ..._height, target_width = target_resolution         paste_x, r_x = divmod(target_width - original_width, 2)  ...

[View in documentation](image_processing_aria.py_docs.md)

### `paste_y`

Occurrences: 3

Context: ... divmod(target_width - original_width, 2)         paste_y, r_y = divmod(target_height - original_height, 2)...

[View in documentation](image_processing_aria.py_docs.md)

### `patch_size`

Occurrences: 12

Context: ...ame__)   def divide_to_patches(image: np.ndarray, patch_size: int, input_data_format) -> list[np.ndarray]:    ...

[View in documentation](image_processing_aria.py_docs.md)

### `pixel_mask`

Occurrences: 6

Context: ...   """      model_input_names = ["pixel_values", "pixel_mask", "num_crops"]      def __init__(         self,  ...

[View in documentation](image_processing_aria.py_docs.md)

### `pixel_masks`

Occurrences: 3

Context: ...mat(images[0])          pixel_values = []         pixel_masks = []         num_crops = None          for image ...

[View in documentation](image_processing_aria.py_docs.md)

### `pixel_values`

Occurrences: 6

Context: ...ing the image.     """      model_input_names = ["pixel_values", "pixel_mask", "num_crops"]      def __init__(  ...

[View in documentation](image_processing_aria.py_docs.md)

### `possible_resolutions`

Occurrences: 2

Context: ...ust be a list of possible resolutions.")          possible_resolutions = grid_pinpoints          image_size = get_image_...

[View in documentation](image_processing_aria.py_docs.md)

### `preprocess`

Occurrences: 3

Context: ...be overridden by `do_rescale` in             the `preprocess` method.         rescale_factor (`int` or `float`...

[View in documentation](image_processing_aria.py_docs.md)

### `rescale_factor`

Occurrences: 16

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by `do_rescale` in           ...

[View in documentation](image_processing_aria.py_docs.md)

### `resized_height`

Occurrences: 2

Context: ...t("max_image_size", self.max_image_size)          resized_height, resized_width = select_best_resolution((height, ...

[View in documentation](image_processing_aria.py_docs.md)

### `resized_image`

Occurrences: 4

Context: ..._data_format)          # Resize the image         resized_image = resize(image, (new_height, new_width), resample...

[View in documentation](image_processing_aria.py_docs.md)

### `resized_width`

Occurrences: 2

Context: ...e", self.max_image_size)          resized_height, resized_width = select_best_resolution((height, width), self.sp...

[View in documentation](image_processing_aria.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...ple: Optional[PILImageResampling] = None,         return_tensors: Optional[Union[str, TensorType]] = "pt",        ...

[View in documentation](image_processing_aria.py_docs.md)

### `select_best_resolution`

Occurrences: 3

Context: ...geProcessor, BatchFeature, get_patch_output_size, select_best_resolution from ...image_transforms import PaddingMode, conv...

[View in documentation](image_processing_aria.py_docs.md)

### `split_image`

Occurrences: 16

Context: ...imal resolutions for splitting the image.         split_image (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](image_processing_aria.py_docs.md)

### `split_resolutions`

Occurrences: 10

Context: ... to 336):             Minimum image size.         split_resolutions (`list`, *optional*, defaults to a list of optima...

[View in documentation](image_processing_aria.py_docs.md)

### `target_height`

Occurrences: 2

Context: ...ght, original_width = original_resolution         target_height, target_width = target_resolution         paste_x...

[View in documentation](image_processing_aria.py_docs.md)

### `target_resolution`

Occurrences: 8

Context: ...ze_for_patching(         self, image: np.ndarray, target_resolution: tuple, resample, input_data_format: ChannelDimen...

[View in documentation](image_processing_aria.py_docs.md)

### `target_width`

Occurrences: 2

Context: ...idth = original_resolution         target_height, target_width = target_resolution         paste_x, r_x = divmod...

[View in documentation](image_processing_aria.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...num_crops": num_crops,             },             tensor_type=return_tensors,         )      def _resize_for_pa...

[View in documentation](image_processing_aria.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 4

Context: ... import PaddingMode, convert_to_rgb, pad, resize, to_channel_dimension_format from ...image_utils import (     ChannelDimension...

[View in documentation](image_processing_aria.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...s_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_aria.py_docs.md)

### `typing`

Occurrences: 1

Context: ...icense. from collections.abc import Iterable from typing import Optional, Union  import numpy as np  from ...

[View in documentation](image_processing_aria.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...uti...

[View in documentation](image_processing_aria.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...utils import TensorType, logging   log...

[View in documentation](image_processing_aria.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...nd is_scaled_image(images[0]):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_aria.py_docs.md)

