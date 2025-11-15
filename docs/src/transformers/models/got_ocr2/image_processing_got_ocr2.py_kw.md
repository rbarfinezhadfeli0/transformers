# Keywords: image_processing_got_ocr2.py

**File**: `src/transformers/models/got_ocr2/image_processing_got_ocr2.py`
**Keywords extracted**: 102

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transf...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import ( ...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `ChannelDimension`

Occurrences: 29

Context: ... (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     infe...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `GotOcr2ImageProcessor`

Occurrences: 2

Context: ...   best_grid = grid      return best_grid   class GotOcr2ImageProcessor(BaseImageProcessor):     r"""     Constructs a GO...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `GotOcr2ImageProcessorKwargs`

Occurrences: 2

Context: ...L   logger = logging.get_logger(__name__)   class GotOcr2ImageProcessorKwargs(ImagesKwargs, total=False):     """     crop_to_p...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ...N,     OPENAI_CLIP_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     infer_channel_dimens...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...cess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorType, filter_out_non_s...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `Optional`

Occurrences: 22

Context: ...rom functools import lru_cache from typing import Optional, Union  import numpy as np  from ...image_process...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ...ng_utils import ImagesKwargs from ...utils import TensorType, filter_out_non_signature_kwargs, is_vision_avail...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...in size or "width" not in size:             raise ValueError(f"The `size` dictionary must contain the keys `he...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...lid_kwargs = GotOcr2ImageProcessorKwargs      def __init__(         self,         do_resize: bool = True,   ...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `aspect_ratio`

Occurrences: 2

Context: ..._height, target_tile_width = target_tile_size     aspect_ratio = original_width / original_height     area = ori...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `aspect_ratios`

Occurrences: 5

Context: ... 3), (3, 1), (1, 4), (2, 2), (4, 1)]      """     aspect_ratios = []     for width in range(1, max_image_tiles + ...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `best_grid`

Occurrences: 4

Context: ...pect ratio     best_ratio_diff = float("inf")     best_grid = (1, 1)     for grid in possible_tile_arrangemen...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `best_ratio_diff`

Occurrences: 4

Context: ...   # find the grid with the best aspect ratio     best_ratio_diff = float("inf")     best_grid = (1, 1)     for gri...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `channels_first`

Occurrences: 4

Context: ...image is used. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `channels_last`

Occurrences: 4

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `convert_to_rgb`

Occurrences: 2

Context: ...t_size_dict from ...image_transforms import (     convert_to_rgb,     resize,     to_channel_dimension_format, ) f...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `crop_image_to_patches`

Occurrences: 2

Context: ... > 1:             images = [                 self.crop_image_to_patches(                     image,                     m...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `crop_to_patches`

Occurrences: 26

Context: ...sorKwargs(ImagesKwargs, total=False):     """     crop_to_patches (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `data_format`

Occurrences: 17

Context: ...eResampling = PILImageResampling.BICUBIC,         data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `default_to_square`

Occurrences: 2

Context: ... "width": 384}         size = get_size_dict(size, default_to_square=True)          self.do_resize = do_resize        ...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `do_convert_rgb`

Occurrences: 12

Context: ...td` parameter in the `preprocess` method.         do_convert_rgb (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `do_normalize`

Occurrences: 18

Context: ...or` parameter in the `preprocess` method.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `do_rescale`

Occurrences: 20

Context: ...le` parameter in the `preprocess` method.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `do_resize`

Occurrences: 17

Context: ...ts a GOT_OCR2 image processor.      Args:         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `encoded_outputs`

Occurrences: 2

Context: ...at, input_channel_dim=input_data_format)          encoded_outputs = BatchFeature(             data={"pixel_values":...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `fetch_images`

Occurrences: 1

Context: ..., default_to_square=False)          images = self.fetch_images(images)         images = make_flat_list_of_images...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 2

Context: ...ort ImagesKwargs from ...utils import TensorType, filter_out_non_signature_kwargs, is_vision_available, logging   if is_vision_avai...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `functools`

Occurrences: 1

Context: ... """Image processor class for Got-OCR-2."""  from functools import lru_cache from typing import Optional, Uni...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `get_all_supported_aspect_ratios`

Occurrences: 4

Context: ...tches: int   # Similar to image_processing_mllama.get_all_supported_aspect_ratios @lru_cache(maxsize=10) def get_all_supported_aspe...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...on_available():     import PIL   logger = logging.get_logger(__name__)   class GotOcr2ImageProcessorKwargs(Ima...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `get_number_of_image_patches`

Occurrences: 1

Context: ...il_img)          return processed_images      def get_number_of_image_patches(self, height: int, width: int, images_kwargs=None...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `get_optimal_tiled_canvas`

Occurrences: 3

Context: ...eturn aspect_ratios   @lru_cache(maxsize=100) def get_optimal_tiled_canvas(     original_image_size: tuple[int, int],     ta...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `get_size_dict`

Occurrences: 4

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     convert_to_...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `grid_aspect_ratio`

Occurrences: 2

Context: ...  for grid in possible_tile_arrangements:         grid_aspect_ratio = grid[0] / grid[1]         ratio_diff = abs(aspe...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `image_mean`

Occurrences: 17

Context: ...ze` parameter in the `preprocess` method.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `image_processing_mllama`

Occurrences: 1

Context: ..._patches: int     max_patches: int   # Similar to image_processing_mllama.get_all_supported_aspect_ratios @lru_cache(maxsiz...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `image_std`

Occurrences: 17

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     convert_to_rgb,     resize,     to_c...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...esize,     to_channel_dimension_format, ) from ...image_utils import (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_ST...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `images_kwargs`

Occurrences: 6

Context: ...r_of_image_patches(self, height: int, width: int, images_kwargs=None):         """         A utility that returns...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `images_list`

Occurrences: 2

Context: ...image in images])             images = [image for images_list in images for image in images_list]         else:...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 3

Context: ...sion,     ImageInput,     PILImageResampling,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ..._channel_dimension_format(images[i], data_format, input_channel_dim=input_data_format)          encoded_outputs = Bat...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `input_data_format`

Occurrences: 18

Context: ...nal[Union[str, ChannelDimension]] = None,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...sampling,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...port TensorType, filter_out_non_signature_kwargs, is_vision_available, logging   if is_vision_available():     import P...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `lru_cache`

Occurrences: 3

Context: ...or class for Got-OCR-2."""  from functools import lru_cache from typing import Optional, Union  import numpy ...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `max_image_tiles`

Occurrences: 7

Context: ...all_supported_aspect_ratios(min_image_tiles: int, max_image_tiles: int) -> list[tuple[int, int]]:     """     Compu...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `max_patches`

Occurrences: 26

Context: ...atches` parameter in the `preprocess` method.     max_patches (`int`, *optional*, defaults to 12):         The ...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `min_image_tiles`

Occurrences: 5

Context: ...e(maxsize=10) def get_all_supported_aspect_ratios(min_image_tiles: int, max_image_tiles: int) -> list[tuple[int, in...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `min_patches`

Occurrences: 24

Context: ...parameter in the         `preprocess` method.     min_patches (`int`, *optional*, defaults to 1):         The m...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...Whether to convert the image to RGB.     """      model_input_names = ["pixel_values"]     valid_kwargs = GotOcr2Imag...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `num_blocks`

Occurrences: 2

Context: ...get_height = patch_size_height * num_rows         num_blocks = num_columns * num_rows          # resize the im...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `num_channels`

Occurrences: 8

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                 - `"chann...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `num_columns`

Occurrences: 8

Context: ...nd the closest aspect ratio to the target         num_columns, num_rows = get_optimal_tiled_canvas(            ...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `num_patches`

Occurrences: 7

Context: ...    for image in images             ]             num_patches = np.array([len(image) for image in images])     ...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `num_rows`

Occurrences: 6

Context: ...t aspect ratio to the target         num_columns, num_rows = get_optimal_tiled_canvas(             (original...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `numpy`

Occurrences: 3

Context: ..._cache from typing import Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `original_height`

Occurrences: 5

Context: ...ect_ratios(min_image_tiles, max_image_tiles)      original_height, original_width = original_image_size     target_...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `original_image_size`

Occurrences: 2

Context: ...he(maxsize=100) def get_optimal_tiled_canvas(     original_image_size: tuple[int, int],     target_tile_size: tuple[int...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `original_width`

Occurrences: 5

Context: ...age_tiles, max_image_tiles)      original_height, original_width = original_image_size     target_tile_height, tar...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `output_size`

Occurrences: 2

Context: ...`height` and `width`. Got {size.keys()}")         output_size = (size["height"], size["width"])         return ...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `patch_image`

Occurrences: 4

Context: ...      )             # split the image             patch_image = resized_image[..., box[1] : box[3], box[0] : bo...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `patch_size`

Occurrences: 11

Context: ...     max_patches=max_patches,                     patch_size=size,                     data_format=input_data_...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `patch_size_height`

Occurrences: 5

Context: ...ges, ChannelDimension.FIRST, data_format)         patch_size_height, patch_size_width = patch_size["height"], patch_s...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `patch_size_width`

Occurrences: 5

Context: ...on.FIRST, data_format)         patch_size_height, patch_size_width = patch_size["height"], patch_size["width"]      ...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ... image to RGB.     """      model_input_names = ["pixel_values"]     valid_kwargs = GotOcr2ImageProcessorKwargs ...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `possible_tile_arrangements`

Occurrences: 2

Context: ...d unnecessarily     excessive tiling.     """     possible_tile_arrangements = get_all_supported_aspect_ratios(min_image_tiles...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `preprocess`

Occurrences: 19

Context: ...y the `crop_to_patches` parameter in the         `preprocess` method.     min_patches (`int`, *optional*, defa...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `processed_images`

Occurrences: 5

Context: ... )         # split the image into patches         processed_images = []         for i in range(num_blocks):         ...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ges,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorTy...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `ratio_diff`

Occurrences: 4

Context: ...    grid_aspect_ratio = grid[0] / grid[1]         ratio_diff = abs(aspect_ratio - grid_aspect_ratio)         i...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `rescale_factor`

Occurrences: 16

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by the             `do_rescal...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `resize`

Occurrences: 11

Context: ...image_transforms import (     convert_to_rgb,     resize,     to_channel_dimension_format, ) from ...image...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `resized_image`

Occurrences: 2

Context: ...image so that each patch is of patch_size         resized_image = self.resize(             images,             {"...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...tional[Union[float, list[float]]] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `shortest_edge`

Occurrences: 3

Context: ...of the image is resized to                 `size["shortest_edge"]` whilst preserving the aspect ratio. If the lon...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `target_height`

Occurrences: 2

Context: ...et_width = patch_size_width * num_columns         target_height = patch_size_height * num_rows         num_blocks...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `target_tile_height`

Occurrences: 2

Context: ..._height, original_width = original_image_size     target_tile_height, target_tile_width = target_tile_size     aspect_...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `target_tile_size`

Occurrences: 2

Context: ...as(     original_image_size: tuple[int, int],     target_tile_size: tuple[int, int],     min_image_tiles: int,     m...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `target_tile_width`

Occurrences: 2

Context: ...dth = original_image_size     target_tile_height, target_tile_width = target_tile_size     aspect_ratio = original_wi...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `target_width`

Occurrences: 2

Context: ...  # calculate the target width and height         target_width = patch_size_width * num_columns         target_h...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...xel_values": images, "num_patches": num_patches}, tensor_type=return_tensors         )          return encoded_...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `thumbnail_img`

Occurrences: 2

Context: ...bnail and len(processed_images) != 1:             thumbnail_img = self.resize(                 images, patch_size...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 4

Context: ...orms import (     convert_to_rgb,     resize,     to_channel_dimension_format, ) from ...image_utils import (     OPENAI_CLIP_M...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...s_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t-OCR-2."""  from functools import lru_cache from typing import Optional, Union  import numpy as np  from ...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `use_thumbnail`

Occurrences: 3

Context: ...n_patches: int,         max_patches: int,         use_thumbnail: bool = True,         patch_size: Optional[Union[...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...pro...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ..."""      model_input_names = ["pixel_values"]     valid_kwargs = GotOcr2ImageProcessorKwargs      def __init__( ...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_got_ocr2.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...nd is_scaled_image(images[0]):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_got_ocr2.py_docs.md)

