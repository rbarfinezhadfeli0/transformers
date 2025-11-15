# Keywords: image_processing_siglip2.py

**File**: `src/transformers/models/siglip2/image_processing_siglip2.py`
**Keywords extracted**: 85

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature from ...image_transforms import (  ...

[View in documentation](image_processing_siglip2.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature from ...image_transforms import (     convert_to_...

[View in documentation](image_processing_siglip2.py_docs.md)

### `ChannelDimension`

Occurrences: 7

Context: ...ension_format, ) from ...image_utils import (     ChannelDimension,     ImageInput,     PILImageResampling,     infe...

[View in documentation](image_processing_siglip2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_siglip2.py_docs.md)

### `Image`

Occurrences: 10

Context: ...rmissions and # limitations under the License. """Image processor class for SigLIP2."""  import math from...

[View in documentation](image_processing_siglip2.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ......image_utils import (     ChannelDimension,     ImageInput,     PILImageResampling,     infer_channel_dimens...

[View in documentation](image_processing_siglip2.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...cess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorType, filter_out_non_s...

[View in documentation](image_processing_siglip2.py_docs.md)

### `Optional`

Occurrences: 16

Context: ...rom functools import lru_cache from typing import Optional, Union  import numpy as np  from ...image_process...

[View in documentation](image_processing_siglip2.py_docs.md)

### `Siglip2ImageProcessor`

Occurrences: 2

Context: ...dding_length:] = 0     return array, mask   class Siglip2ImageProcessor(BaseImageProcessor):     r"""     Constructs a Si...

[View in documentation](image_processing_siglip2.py_docs.md)

### `Siglip2ImageProcessorKwargs`

Occurrences: 2

Context: ...on_available():     from PIL import Image   class Siglip2ImageProcessorKwargs(ImagesKwargs, total=False):     """     patch_siz...

[View in documentation](image_processing_siglip2.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ...ng_utils import ImagesKwargs from ...utils import TensorType, filter_out_non_signature_kwargs, is_vision_avail...

[View in documentation](image_processing_siglip2.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...   if not valid_images(images):             raise ValueError("Invalid image type. Must be of type PIL.Image.Im...

[View in documentation](image_processing_siglip2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...lid_kwargs = Siglip2ImageProcessorKwargs      def __init__(         self,         do_resize: bool = True,   ...

[View in documentation](image_processing_siglip2.py_docs.md)

### `batch_feature`

Occurrences: 2

Context: ...es)             pixel_masks.append(mask)          batch_feature = BatchFeature(             data={               ...

[View in documentation](image_processing_siglip2.py_docs.md)

### `channels_first`

Occurrences: 1

Context: ...e input image. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_siglip2.py_docs.md)

### `channels_last`

Occurrences: 1

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_siglip2.py_docs.md)

### `constant_values`

Occurrences: 1

Context: ... array = np.pad(array, paddings, mode="constant", constant_values=pad_value)         mask[-padding_length:] = 0    ...

[View in documentation](image_processing_siglip2.py_docs.md)

### `convert_image_to_patches`

Occurrences: 2

Context: ...ize)     return target_height, target_width   def convert_image_to_patches(image: np.ndarray, patch_size: int) -> np.ndarray...

[View in documentation](image_processing_siglip2.py_docs.md)

### `convert_to_rgb`

Occurrences: 2

Context: ...atchFeature from ...image_transforms import (     convert_to_rgb,     resize,     to_channel_dimension_format, ) f...

[View in documentation](image_processing_siglip2.py_docs.md)

### `current_length`

Occurrences: 2

Context: ... the array along the first dimension.     """     current_length = array.shape[0]     padding_length = target_leng...

[View in documentation](image_processing_siglip2.py_docs.md)

### `data_format`

Occurrences: 5

Context: ...tput formats, because it returns patches.         data_format = ChannelDimension.LAST          images = self.fe...

[View in documentation](image_processing_siglip2.py_docs.md)

### `do_convert_rgb`

Occurrences: 12

Context: ...td` parameter in the `preprocess` method.         do_convert_rgb (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_siglip2.py_docs.md)

### `do_normalize`

Occurrences: 17

Context: ...` in the `preprocess`             method.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_siglip2.py_docs.md)

### `do_rescale`

Occurrences: 19

Context: ...by `resample` in the `preprocess` method.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_siglip2.py_docs.md)

### `do_resize`

Occurrences: 14

Context: ...cts a SigLIP2 image processor.      Args:         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_siglip2.py_docs.md)

### `fetch_images`

Occurrences: 1

Context: ...at = ChannelDimension.LAST          images = self.fetch_images(images)         images = make_flat_list_of_images...

[View in documentation](image_processing_siglip2.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 2

Context: ...ort ImagesKwargs from ...utils import TensorType, filter_out_non_signature_kwargs, is_vision_available, logging   logger = logging....

[View in documentation](image_processing_siglip2.py_docs.md)

### `functools`

Occurrences: 1

Context: ...processor class for SigLIP2."""  import math from functools import lru_cache from typing import Optional, Uni...

[View in documentation](image_processing_siglip2.py_docs.md)

### `get_image_size_for_max_num_patches`

Occurrences: 2

Context: ...ax_num_patches: int   @lru_cache(maxsize=256) def get_image_size_for_max_num_patches(     image_height: int, image_width: int, patch_s...

[View in documentation](image_processing_siglip2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..., is_vision_available, logging   logger = logging.get_logger(__name__)   if is_vision_available():     from PI...

[View in documentation](image_processing_siglip2.py_docs.md)

### `get_scaled_image_size`

Occurrences: 5

Context: ...e: (target_height, target_width)     """      def get_scaled_image_size(scale: float, size: int, patch_size: int) -> int:...

[View in documentation](image_processing_siglip2.py_docs.md)

### `image_height`

Occurrences: 8

Context: ...=256) def get_image_size_for_max_num_patches(     image_height: int, image_width: int, patch_size: int, max_num_...

[View in documentation](image_processing_siglip2.py_docs.md)

### `image_mean`

Occurrences: 18

Context: ...do_normalize` in the `preprocess` method.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_siglip2.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature from ...i...

[View in documentation](image_processing_siglip2.py_docs.md)

### `image_std`

Occurrences: 19

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_siglip2.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...s import BaseImageProcessor, BatchFeature from ...image_transforms import (     convert_to_rgb,     resize,     to_c...

[View in documentation](image_processing_siglip2.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...esize,     to_channel_dimension_format, ) from ...image_utils import (     ChannelDimension,     ImageInput,   ...

[View in documentation](image_processing_siglip2.py_docs.md)

### `image_width`

Occurrences: 8

Context: ..._size_for_max_num_patches(     image_height: int, image_width: int, patch_size: int, max_num_patches: int, eps:...

[View in documentation](image_processing_siglip2.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 2

Context: ...sion,     ImageInput,     PILImageResampling,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](image_processing_siglip2.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...= to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format)              if do_resize:    ...

[View in documentation](image_processing_siglip2.py_docs.md)

### `input_data_format`

Occurrences: 8

Context: ... Optional[Union[str, TensorType]] = None,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_siglip2.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...sampling,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_siglip2.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...port TensorType, filter_out_non_signature_kwargs, is_vision_available, logging   logger = logging.get_logger(__name__) ...

[View in documentation](image_processing_siglip2.py_docs.md)

### `lru_cache`

Occurrences: 2

Context: ...or SigLIP2."""  import math from functools import lru_cache from typing import Optional, Union  import numpy ...

[View in documentation](image_processing_siglip2.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_siglip2.py_docs.md)

### `math`

Occurrences: 2

Context: ... """Image processor class for SigLIP2."""  import math from functools import lru_cache from typing impor...

[View in documentation](image_processing_siglip2.py_docs.md)

### `max_num_patches`

Occurrences: 20

Context: ...on) of each patch the image will be split to.     max_num_patches (`int`, *optional*, defaults to 256):         The...

[View in documentation](image_processing_siglip2.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...ension to match this number exactly.     """      model_input_names = ["pixel_values", "pixel_attention_mask", "spati...

[View in documentation](image_processing_siglip2.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ... array image of shape (image_height, image_width, num_channels) into 2D array of patches of shape     (num_patch...

[View in documentation](image_processing_siglip2.py_docs.md)

### `num_patches`

Occurrences: 2

Context: ...mage_size(scale, image_width, patch_size)         num_patches = (target_height / patch_size) * (target_width / ...

[View in documentation](image_processing_siglip2.py_docs.md)

### `num_patches_height`

Occurrences: 6

Context: ..._channels) into 2D array of patches of shape     (num_patches_height * num_patches_width, patch_size * patch_size * nu...

[View in documentation](image_processing_siglip2.py_docs.md)

### `num_patches_width`

Occurrences: 6

Context: ...ray of patches of shape     (num_patches_height * num_patches_width, patch_size * patch_size * num_channels).     """...

[View in documentation](image_processing_siglip2.py_docs.md)

### `numpy`

Occurrences: 3

Context: ..._cache from typing import Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_siglip2.py_docs.md)

### `pad_along_first_dim`

Occurrences: 2

Context: ...patches_width, -1)     return patched_image   def pad_along_first_dim(array: np.ndarray, target_length: int, pad_value:...

[View in documentation](image_processing_siglip2.py_docs.md)

### `pad_value`

Occurrences: 2

Context: ..._first_dim(array: np.ndarray, target_length: int, pad_value: int = 0) -> tuple[np.ndarray, np.ndarray]:     "...

[View in documentation](image_processing_siglip2.py_docs.md)

### `padding_length`

Occurrences: 4

Context: ....     """     current_length = array.shape[0]     padding_length = target_length - current_length     mask = np.on...

[View in documentation](image_processing_siglip2.py_docs.md)

### `patch_size`

Occurrences: 39

Context: ...sorKwargs(ImagesKwargs, total=False):     """     patch_size (`int`, *optional*, defaults to 16):         The ...

[View in documentation](image_processing_siglip2.py_docs.md)

### `patched_image`

Occurrences: 6

Context: ...num_patches_width = image_width // patch_size     patched_image = image.reshape(num_patches_height, patch_size, n...

[View in documentation](image_processing_siglip2.py_docs.md)

### `pixel_attention_mask`

Occurrences: 2

Context: ...   """      model_input_names = ["pixel_values", "pixel_attention_mask", "spatial_shapes"]     valid_kwargs = Siglip2Ima...

[View in documentation](image_processing_siglip2.py_docs.md)

### `pixel_masks`

Occurrences: 3

Context: ...nfer_channel_dimension_format(images[0])          pixel_masks = []         pixel_values = []         spatial_sh...

[View in documentation](image_processing_siglip2.py_docs.md)

### `pixel_values`

Occurrences: 5

Context: ...umber exactly.     """      model_input_names = ["pixel_values", "pixel_attention_mask", "spatial_shapes"]     v...

[View in documentation](image_processing_siglip2.py_docs.md)

### `preprocess`

Occurrences: 10

Context: ...         Can be overridden by `do_resize` in the `preprocess` method.         resample (`PILImageResampling`, ...

[View in documentation](image_processing_siglip2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ges,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorTy...

[View in documentation](image_processing_siglip2.py_docs.md)

### `rescale_factor`

Occurrences: 16

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by `do_rescale` in           ...

[View in documentation](image_processing_siglip2.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...tional[Union[float, list[float]]] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_siglip2.py_docs.md)

### `scale_max`

Occurrences: 4

Context: ... # Binary search for optimal scale     scale_min, scale_max = eps / 10, 100.0     while (scale_max - scale_mi...

[View in documentation](image_processing_siglip2.py_docs.md)

### `scale_min`

Occurrences: 5

Context: ..._size)      # Binary search for optimal scale     scale_min, scale_max = eps / 10, 100.0     while (scale_max...

[View in documentation](image_processing_siglip2.py_docs.md)

### `scaled_size`

Occurrences: 6

Context: ...loat, size: int, patch_size: int) -> int:         scaled_size = size * scale         scaled_size = math.ceil(sc...

[View in documentation](image_processing_siglip2.py_docs.md)

### `spatial_shapes`

Occurrences: 5

Context: ...names = ["pixel_values", "pixel_attention_mask", "spatial_shapes"]     valid_kwargs = Siglip2ImageProcessorKwargs ...

[View in documentation](image_processing_siglip2.py_docs.md)

### `target_height`

Occurrences: 5

Context: ... for binary search.      Returns:         Tuple: (target_height, target_width)     """      def get_scaled_image_...

[View in documentation](image_processing_siglip2.py_docs.md)

### `target_length`

Occurrences: 3

Context: ...mage   def pad_along_first_dim(array: np.ndarray, target_length: int, pad_value: int = 0) -> tuple[np.ndarray, np...

[View in documentation](image_processing_siglip2.py_docs.md)

### `target_width`

Occurrences: 5

Context: ...rch.      Returns:         Tuple: (target_height, target_width)     """      def get_scaled_image_size(scale: fl...

[View in documentation](image_processing_siglip2.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...apes": spatial_shapes,             },             tensor_type=return_tensors,         )          return batch_f...

[View in documentation](image_processing_siglip2.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 2

Context: ...orms import (     convert_to_rgb,     resize,     to_channel_dimension_format, ) from ...image_utils import (     ChannelDimens...

[View in documentation](image_processing_siglip2.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...s_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_siglip2.py_docs.md)

### `typing`

Occurrences: 1

Context: ... import math from functools import lru_cache from typing import Optional, Union  import numpy as np  from ...

[View in documentation](image_processing_siglip2.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...pro...

[View in documentation](image_processing_siglip2.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...s", "pixel_attention_mask", "spatial_shapes"]     valid_kwargs = Siglip2ImageProcessorKwargs      def __init__( ...

[View in documentation](image_processing_siglip2.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_siglip2.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...nd is_scaled_image(images[0]):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_siglip2.py_docs.md)

