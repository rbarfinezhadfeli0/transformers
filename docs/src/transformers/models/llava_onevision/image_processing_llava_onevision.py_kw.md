# Keywords: image_processing_llava_onevision.py

**File**: `src/transformers/models/llava_onevision/image_processing_llava_onevision.py`
**Keywords extracted**: 131

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...s np  from ...image_processing_utils import (     BaseImageProcessor,     BatchFeature,     get_patch_output_size,    ...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...essing_utils import (     BaseImageProcessor,     BatchFeature,     get_patch_output_size,     get_size_dict,   ...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `ChannelDimension`

Occurrences: 58

Context: ... (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     get_...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `Image`

Occurrences: 14

Context: ...rmissions and # limitations under the License. """Image processor class for LLaVa-Onevision."""  from col...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `ImageInput`

Occurrences: 4

Context: ...N,     OPENAI_CLIP_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     get_image_size,     ...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...cess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorType, is_vision_availa...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `Iterable`

Occurrences: 5

Context: ... LLaVa-Onevision."""  from collections.abc import Iterable from typing import Optional, Union  import numpy ...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `LlavaImageProcessor`

Occurrences: 1

Context: ... transformers.models.llava.image_processing_llava.LlavaImageProcessor.pad_to_square     def pad_to_square(         self...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `LlavaNextImageProcessor`

Occurrences: 6

Context: ...ers.models.llava_next.image_processing_llava_next.LlavaNextImageProcessor.pad     def pad(         self,         image: np....

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `LlavaOnevisionImageProcessor`

Occurrences: 2

Context: ... 2 + width] = image         return result   class LlavaOnevisionImageProcessor(BaseImageProcessor):     r"""     Constructs a LL...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `LlavaOnevisionImageProcessorKwargs`

Occurrences: 2

Context: ...on_available():     from PIL import Image   class LlavaOnevisionImageProcessorKwargs(ImagesKwargs, total=False):     r"""     image_gr...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `NumPy`

Occurrences: 2

Context: ... Returns:             list[np.ndarray]: A list of NumPy arrays containing the processed image patches.   ...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `Optional`

Occurrences: 37

Context: ...ollections.abc import Iterable from typing import Optional, Union  import numpy as np  from ...image_process...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `PaddingMode`

Occurrences: 8

Context: ...solution, ) from ...image_transforms import (     PaddingMode,     convert_to_rgb,     pad,     resize,     to_...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both channels-first and c...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `SiglipImageProcessor`

Occurrences: 1

Context: ...cts a LLaVa-Onevision image processor. Based on [`SiglipImageProcessor`] with incorporation of processing each video fra...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ...ng_utils import ImagesKwargs from ...utils import TensorType, is_vision_available, logging   logger = logging....

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...instance(grid_pinpoints, list):             raise TypeError("grid_pinpoints must be a list of possible resolu...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...mode="symmetric")         else:             raise ValueError(f"Invalid padding mode: {mode}")         image = ...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...rgs = LlavaOnevisionImageProcessorKwargs      def __init__(         self,         do_resize: bool = True,   ...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `_get_padding_size`

Occurrences: 3

Context: ...age_processing_llava_next.LlavaNextImageProcessor._get_padding_size     def _get_padding_size(self, original_resoluti...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `_pad_for_batching`

Occurrences: 3

Context: ...age_processing_llava_next.LlavaNextImageProcessor._pad_for_batching     def _pad_for_batching(         self,         ...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `_pad_for_patching`

Occurrences: 3

Context: ...age_processing_llava_next.LlavaNextImageProcessor._pad_for_patching     def _pad_for_patching(         self, image: n...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `_preprocess`

Occurrences: 2

Context: ...se result         )         return image      def _preprocess(         self,         images: ImageInput,       ...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `_resize_for_patching`

Occurrences: 3

Context: ...age_processing_llava_next.LlavaNextImageProcessor._resize_for_patching     def _resize_for_patching(         self, image...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `after_height`

Occurrences: 1

Context: ...hree formats:                 - `((before_height, after_height), (before_width, after_width))` unique pad widths...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `after_width`

Occurrences: 1

Context: ...- `((before_height, after_height), (before_width, after_width))` unique pad widths for each axis.              ...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `background_color`

Occurrences: 14

Context: ...to_square def expand_to_square(image: np.ndarray, background_color, input_data_format) -> np.ndarray:     """     Ex...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `batch_num_images`

Occurrences: 7

Context: ...el_input_names = ["pixel_values", "image_sizes", "batch_num_images"]     valid_kwargs = LlavaOnevisionImageProcessor...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ...n array of pixel values of each images of shape (`batch_size`, `num_patches`, `image_in_3D`)             data_...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `before_height`

Occurrences: 1

Context: ...Can be one of three formats:                 - `((before_height, after_height), (before_width, after_width))` uni...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `before_width`

Occurrences: 1

Context: ...              - `((before_height, after_height), (before_width, after_width))` unique pad widths for each axis. ...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `best_resolution`

Occurrences: 3

Context: ...ize(image, channel_dim=input_data_format)         best_resolution = select_best_resolution(image_size, possible_res...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `channel_dim`

Occurrences: 5

Context: ...es = []     height, width = get_image_size(image, channel_dim=input_data_format)     for i in range(0, height, ...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `channels_first`

Occurrences: 10

Context: ...put image. Can be one of:                     - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `channels_last`

Occurrences: 10

Context: ...s, height, width) format.                     - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...age processor class for LLaVa-Onevision."""  from collections.abc import Iterable from typing import Optional, Unio...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `constant_values`

Occurrences: 5

Context: ...mode: PaddingMode = PaddingMode.CONSTANT,         constant_values: Union[float, Iterable[float]] = 0.0,         dat...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `convert_to_rgb`

Occurrences: 2

Context: ......image_transforms import (     PaddingMode,     convert_to_rgb,     pad,     resize,     to_channel_dimension_fo...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `data_format`

Occurrences: 28

Context: ...ues: Union[float, Iterable[float]] = 0.0,         data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `default_to_square`

Occurrences: 2

Context: ... "width": 384}         size = get_size_dict(size, default_to_square=False)         image_grid_pinpoints = (          ...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `divide_to_patches`

Occurrences: 3

Context: ...ers.models.llava_next.image_processing_llava_next.divide_to_patches def divide_to_patches(image: np.ndarray, patch_si...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `do_convert_rgb`

Occurrences: 13

Context: ...plied to the bottom and right with zeros.         do_convert_rgb (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `do_normalize`

Occurrences: 24

Context: ...` in the `preprocess`             method.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `do_pad`

Occurrences: 12

Context: ...td` parameter in the `preprocess` method.         do_pad (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `do_rescale`

Occurrences: 25

Context: ...by `resample` in the `preprocess` method.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `do_resize`

Occurrences: 22

Context: ...f processing each video frame.      Args:         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `expand_to_square`

Occurrences: 2

Context: ...ers.models.llava_next.image_processing_llava_next.expand_to_square def expand_to_square(image: np.ndarray, backgroun...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `fetch_images`

Occurrences: 1

Context: ..._images for _ in range(n)]          images = self.fetch_images(images)         images = make_flat_list_of_images...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `get_image_patches`

Occurrences: 3

Context: ...age_processing_llava_next.LlavaNextImageProcessor.get_image_patches     def get_image_patches(         self,         ...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `get_image_size`

Occurrences: 6

Context: ...sion,     ImageInput,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scale...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..., is_vision_available, logging   logger = logging.get_logger(__name__)   if is_vision_available():     from PI...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `get_patch_output_size`

Occurrences: 3

Context: ...t (     BaseImageProcessor,     BatchFeature,     get_patch_output_size,     get_size_dict,     select_best_resolution, )...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `get_size_dict`

Occurrences: 3

Context: ...     BatchFeature,     get_patch_output_size,     get_size_dict,     select_best_resolution, ) from ...image_tran...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `grid_pinpoints`

Occurrences: 5

Context: ...         self,         image: np.ndarray,         grid_pinpoints,         size: tuple,         patch_size: int,   ...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `image_grid_pinpoints`

Occurrences: 19

Context: ...orKwargs(ImagesKwargs, total=False):     r"""     image_grid_pinpoints (`list[list[int]]`, *optional*):         A list o...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `image_mean`

Occurrences: 22

Context: ...do_normalize` in the `preprocess` method.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `image_patches`

Occurrences: 5

Context: ...data_format=input_data_format,         )          image_patches = [resized_original_image] + patches          ret...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `image_processing_llava`

Occurrences: 1

Context: ...lues      # Copied from transformers.models.llava.image_processing_llava.LlavaImageProcessor.pad_to_square     def pad_to_...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `image_processing_llava_next`

Occurrences: 8

Context: ...]]   # Copied from transformers.models.llava_next.image_processing_llava_next.divide_to_patches def divide_to_patches(image: np...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_processing_utils import (     BaseImageProcessor,     BatchFeature...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `image_size`

Occurrences: 2

Context: ...   possible_resolutions = grid_pinpoints          image_size = get_image_size(image, channel_dim=input_data_fo...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `image_sizes`

Occurrences: 4

Context: ...   """      model_input_names = ["pixel_values", "image_sizes", "batch_num_images"]     valid_kwargs = LlavaOne...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `image_std`

Occurrences: 22

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ..._size_dict,     select_best_resolution, ) from ...image_transforms import (     PaddingMode,     convert_to_rgb,    ...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...esize,     to_channel_dimension_format, ) from ...image_utils import (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_ST...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 3

Context: ...,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `input_channel_dim`

Occurrences: 2

Context: ..._dimension_format(patch, channel_dim=data_format, input_channel_dim=input_data_format)             for patch in patch...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `input_data_format`

Occurrences: 63

Context: ...de_to_patches(image: np.ndarray, patch_size: int, input_data_format) -> list[np.ndarray]:     """     Divides an imag...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...age_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ort ImagesKwargs from ...utils import TensorType, is_vision_available, logging   logger = logging.get_logger(__name__) ...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `llava_next`

Occurrences: 8

Context: ...st[list[int]]   # Copied from transformers.models.llava_next.image_processing_llava_next.divide_to_patches def...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `max_dim`

Occurrences: 9

Context: ...e             )             return image          max_dim = max(height, width)          # Ensure background...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `max_patch`

Occurrences: 2

Context: ...ndarray`]: The padded images.         """         max_patch = max(len(x) for x in pixel_values)         pixel...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...Whether to convert the image to RGB.     """      model_input_names = ["pixel_values", "image_sizes", "batch_num_imag...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `need_patching`

Occurrences: 2

Context: ...# only single image patching is supported         need_patching = [n == 1 for n in batch_num_images for _ in rang...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `new_height`

Occurrences: 2

Context: ...The resized and padded image.         """         new_height, new_width = get_patch_output_size(image, target_...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `new_resolution`

Occurrences: 2

Context: ...ile maintaining aspect ratio.         """         new_resolution = get_patch_output_size(image, target_resolution,...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...and padded image.         """         new_height, new_width = get_patch_output_size(image, target_resolution,...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `num_channels`

Occurrences: 25

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                     - `"c...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `num_of_patches`

Occurrences: 1

Context: ...e,     ):         """         Pads images on the `num_of_patches` dimension with zeros to form a batch of same num...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `num_patched`

Occurrences: 1

Context: ...if padding on `height/width`, otherwise it's the `num_patched` dim         if isinstance(padding, int) or len(p...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `num_patches`

Occurrences: 2

Context: ...(`height`, `width`)         dimension of in the (`num_patches`) dimension. In the second case an iterable if tu...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...erable from typing import Optional, Union  import numpy as np  from ...image_processing_utils import (   ...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `original_height`

Occurrences: 2

Context: ...lution: tuple, target_resolution: tuple):         original_height, original_width = original_resolution         tar...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `original_resolution`

Occurrences: 2

Context: ..._get_padding_size     def _get_padding_size(self, original_resolution: tuple, target_resolution: tuple):         origin...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `original_width`

Occurrences: 2

Context: ...rget_resolution: tuple):         original_height, original_width = original_resolution         target_height, targ...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `pad_to_square`

Occurrences: 3

Context: ....llava.image_processing_llava.LlavaImageProcessor.pad_to_square     def pad_to_square(         self,         imag...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `padded_image`

Occurrences: 6

Context: ..._size(new_resolution, target_resolution)          padded_image = self.pad(image, padding=padding)          retur...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `paste_x`

Occurrences: 3

Context: ..._height, target_width = target_resolution         paste_x, r_x = divmod(target_width - original_width, 2)  ...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `paste_y`

Occurrences: 3

Context: ... divmod(target_width - original_width, 2)         paste_y, r_y = divmod(target_height - original_height, 2)...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `patch_size`

Occurrences: 13

Context: ..._patches def divide_to_patches(image: np.ndarray, patch_size: int, input_data_format) -> list[np.ndarray]:    ...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `pixel_values`

Occurrences: 12

Context: ... image to RGB.     """      model_input_names = ["pixel_values", "image_sizes", "batch_num_images"]     valid_kw...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `possible_resolutions`

Occurrences: 2

Context: ...ust be a list of possible resolutions.")          possible_resolutions = grid_pinpoints          image_size = get_image_...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `preprocess`

Occurrences: 14

Context: ...n be overridden by `image_grid_pinpoints` in the `preprocess`         method.     """      image_grid_pinpoint...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `processed_images`

Occurrences: 5

Context: ...edge"], size["shortest_edge"])         )          processed_images = []         image_sizes = [get_image_size(image,...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ges,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorTy...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `rescale_factor`

Occurrences: 21

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by `do_rescale` in           ...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `resized_image`

Occurrences: 4

Context: ..._data_format)          # Resize the image         resized_image = resize(image, (new_height, new_width), resample...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `resized_original_image`

Occurrences: 2

Context: ...          for patch in patches         ]          resized_original_image = resize(             image,             size=siz...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...   do_convert_rgb: Optional[bool] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `select_best_resolution`

Occurrences: 2

Context: ...    get_patch_output_size,     get_size_dict,     select_best_resolution, ) from ...image_transforms import (     PaddingM...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `shortest_edge`

Occurrences: 6

Context: ...size (`dict[str, int]` *optional*, defaults to `{"shortest_edge": 224}`):             Size of the image after res...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `size_tuple`

Occurrences: 4

Context: ...nfer_channel_dimension_format(images[0])          size_tuple = (             (size["height"], size["width"])  ...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `target_height`

Occurrences: 2

Context: ...ght, original_width = original_resolution         target_height, target_width = target_resolution         paste_x...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `target_resolution`

Occurrences: 8

Context: ...ze_for_patching(         self, image: np.ndarray, target_resolution: tuple, resample, input_data_format: ChannelDimen...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `target_width`

Occurrences: 2

Context: ...idth = original_resolution         target_height, target_width = target_resolution         paste_x, r_x = divmod...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...batch_num_images": batch_num_images},             tensor_type=return_tensors,         )   __all__ = ["LlavaOnev...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 6

Context: ...ode,     convert_to_rgb,     pad,     resize,     to_channel_dimension_format, ) from ...image_utils import (     OPENAI_CLIP_M...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...s_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `transformers.models.llava.image_processing_llava.LlavaImageProcessor.pad_to_square`

Occurrences: 1

Context: ...]          return pixel_values      # Copied from transformers.models.llava.image_processing_llava.LlavaImageProcessor.pad_to_square     def pad_to_square(         self,         imag...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `transformers.models.llava_next.image_processing_llava_next.LlavaNextImageProcessor._get_padding_size`

Occurrences: 1

Context: ...          return resized_image      # Copied from transformers.models.llava_next.image_processing_llava_next.LlavaNextImageProcessor._get_padding_size     def _get_padding_size(self, original_resoluti...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `transformers.models.llava_next.image_processing_llava_next.LlavaNextImageProcessor._pad_for_batching`

Occurrences: 1

Context: ...          return image_patches      # Copied from transformers.models.llava_next.image_processing_llava_next.LlavaNextImageProcessor._pad_for_batching     def _pad_for_batching(         self,         ...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `transformers.models.llava_next.image_processing_llava_next.LlavaNextImageProcessor._pad_for_patching`

Occurrences: 1

Context: ...r_y), (paste_x, paste_x + r_x)      # Copied from transformers.models.llava_next.image_processing_llava_next.LlavaNextImageProcessor._pad_for_patching     def _pad_for_patching(         self, image: n...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `transformers.models.llava_next.image_processing_llava_next.LlavaNextImageProcessor._resize_for_patching`

Occurrences: 1

Context: ...        )         return image      # Copied from transformers.models.llava_next.image_processing_llava_next.LlavaNextImageProcessor._resize_for_patching     def _resize_for_patching(         self, image...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `transformers.models.llava_next.image_processing_llava_next.LlavaNextImageProcessor.get_image_patches`

Occurrences: 1

Context: ...)          return padded_image      # Copied from transformers.models.llava_next.image_processing_llava_next.LlavaNextImageProcessor.get_image_patches     def get_image_patches(         self,         ...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `transformers.models.llava_next.image_processing_llava_next.LlavaNextImageProcessor.pad`

Occurrences: 1

Context: ...o_convert_rgb = do_convert_rgb      # Copied from transformers.models.llava_next.image_processing_llava_next.LlavaNextImageProcessor.pad     def pad(         self,         image: np.ndar...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `transformers.models.llava_next.image_processing_llava_next.divide_to_patches`

Occurrences: 1

Context: ...e_grid_pinpoints: list[list[int]]   # Copied from transformers.models.llava_next.image_processing_llava_next.divide_to_patches def divide_to_patches(image: np.ndarray, patch_si...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `transformers.models.llava_next.image_processing_llava_next.expand_to_square`

Occurrences: 1

Context: ...append(patch)      return patches   # Copied from transformers.models.llava_next.image_processing_llava_next.expand_to_square def expand_to_square(image: np.ndarray, backgroun...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `typing`

Occurrences: 1

Context: ...on."""  from collections.abc import Iterable from typing import Optional, Union  import numpy as np  from ...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...pro...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...l_values", "image_sizes", "batch_num_images"]     valid_kwargs = LlavaOnevisionImageProcessorKwargs      def __i...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_llava_onevision.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...nd is_scaled_image(images[0]):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_llava_onevision.py_docs.md)

