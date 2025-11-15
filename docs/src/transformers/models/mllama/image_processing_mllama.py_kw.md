# Keywords: image_processing_mllama.py

**File**: `src/transformers/models/mllama/image_processing_mllama.py`
**Keywords extracted**: 127

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature from ...image_transforms import (  ...

[View in documentation](image_processing_mllama.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature from ...image_transforms import (     PaddingMode...

[View in documentation](image_processing_mllama.py_docs.md)

### `ChannelDimension`

Occurrences: 23

Context: ...NET_STANDARD_MEAN,     IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     infe...

[View in documentation](image_processing_mllama.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](image_processing_mllama.py_docs.md)

### `Image`

Occurrences: 16

Context: ...g   if is_vision_available():     from PIL import Image   logger = logging.get_logger(__name__)   class M...

[View in documentation](image_processing_mllama.py_docs.md)

### `ImageInput`

Occurrences: 5

Context: ... IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     infer_channel_dimens...

[View in documentation](image_processing_mllama.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...cess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorType, logging   if is_...

[View in documentation](image_processing_mllama.py_docs.md)

### `MllamaImageProcessor`

Occurrences: 5

Context: ...es):     if not do_pad:         raise ValueError("MllamaImageProcessor doesn't support `do_pad=False` mode.")     if not...

[View in documentation](image_processing_mllama.py_docs.md)

### `MllamaImageProcessorKwargs`

Occurrences: 2

Context: ...e   logger = logging.get_logger(__name__)   class MllamaImageProcessorKwargs(ImagesKwargs, total=False):     """     max_image...

[View in documentation](image_processing_mllama.py_docs.md)

### `Optional`

Occurrences: 22

Context: ...rom functools import lru_cache from typing import Optional, Union  import numpy as np  from ...image_process...

[View in documentation](image_processing_mllama.py_docs.md)

### `PaddingMode`

Occurrences: 2

Context: ...atchFeature from ...image_transforms import (     PaddingMode,     get_image_size,     pad,     resize, ) from ...

[View in documentation](image_processing_mllama.py_docs.md)

### `TensorType`

Occurrences: 7

Context: ...ng_utils import ImagesKwargs from ...utils import TensorType, logging   if is_vision_available():     from PIL...

[View in documentation](image_processing_mllama.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ... not isinstance(image, np.ndarray):         raise TypeError(f"Input image must be of type np.ndarray, got {ty...

[View in documentation](image_processing_mllama.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...mage.transpose((1, 2, 0))     else:         raise ValueError(f"Unsupported channel dimension format: {channel_...

[View in documentation](image_processing_mllama.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...alid_kwargs = MllamaImageProcessorKwargs      def __init__(         self,         do_convert_rgb: bool = Tru...

[View in documentation](image_processing_mllama.py_docs.md)

### `_validate_mllama_preprocess_arguments`

Occurrences: 3

Context: ...ave the same height and width, got {size}")   def _validate_mllama_preprocess_arguments(do_resize, size, do_pad, max_image_tiles):     if...

[View in documentation](image_processing_mllama.py_docs.md)

### `_validate_size`

Occurrences: 4

Context: ...e.convert("RGB")     return alpha_composite   def _validate_size(size: dict[str, int]) -> None:     if not ("heigh...

[View in documentation](image_processing_mllama.py_docs.md)

### `all_num_tiles`

Occurrences: 4

Context: ...channels, tile_height, tile_width).             - all_num_tiles (`list[list[int]]`):                 A list of li...

[View in documentation](image_processing_mllama.py_docs.md)

### `alpha_composite`

Occurrences: 6

Context: ...ground     # for transparent images. The call to `alpha_composite` handles this case     if image.mode == "RGB":   ...

[View in documentation](image_processing_mllama.py_docs.md)

### `aspect_ratio`

Occurrences: 8

Context: ...s not supported, validated                 image, aspect_ratio = self.resize(                     image=image,  ...

[View in documentation](image_processing_mllama.py_docs.md)

### `aspect_ratio_ids`

Occurrences: 6

Context: ...odel_input_names = ["pixel_values", "num_tiles", "aspect_ratio_ids", "aspect_ratio_mask"]     valid_kwargs = MllamaI...

[View in documentation](image_processing_mllama.py_docs.md)

### `aspect_ratio_mask`

Occurrences: 9

Context: ...ges = max(len(row) for row in aspect_ratios)      aspect_ratio_mask = np.zeros((batch_size, max_num_images, max_image...

[View in documentation](image_processing_mllama.py_docs.md)

### `aspect_ratios`

Occurrences: 13

Context: ... 4), (2, 1), (2, 2), (3, 1), (4, 1)]      """     aspect_ratios = []     for width in range(1, max_image_tiles + ...

[View in documentation](image_processing_mllama.py_docs.md)

### `aspect_ratios_ids`

Occurrences: 3

Context: ...all_supported_aspect_ratios(max_image_tiles)      aspect_ratios_ids = np.zeros((batch_size, max_num_images), dtype=np...

[View in documentation](image_processing_mllama.py_docs.md)

### `batch_aspect_ratios`

Occurrences: 4

Context: ...n images_list]          batch_images = []         batch_aspect_ratios = []          # iterate over batch samples       ...

[View in documentation](image_processing_mllama.py_docs.md)

### `batch_images`

Occurrences: 9

Context: ...  return aspect_ratio_mask   def pack_images(     batch_images: list[list[np.ndarray]],     max_image_tiles: int...

[View in documentation](image_processing_mllama.py_docs.md)

### `batch_size`

Occurrences: 14

Context: ...         `np.ndarray`: A 3D numpy array of shape (batch_size, max_num_images, max_image_tiles).             Th...

[View in documentation](image_processing_mllama.py_docs.md)

### `build_aspect_ratio_mask`

Occurrences: 2

Context: ...th)      return np.ascontiguousarray(image)   def build_aspect_ratio_mask(aspect_ratios: list[list[tuple[int, int]]], max_i...

[View in documentation](image_processing_mllama.py_docs.md)

### `canvas_height`

Occurrences: 8

Context: ...     image_height: int,     image_width: int,     canvas_height: int,     canvas_width: int,     tile_size: int, ...

[View in documentation](image_processing_mllama.py_docs.md)

### `canvas_size`

Occurrences: 1

Context: ... Set target image size in between `tile_size` and canvas_size     target_width = np.clip(image_width, tile_size...

[View in documentation](image_processing_mllama.py_docs.md)

### `canvas_width`

Occurrences: 8

Context: ...    image_width: int,     canvas_height: int,     canvas_width: int,     tile_size: int, ) -> tuple[int, int]:  ...

[View in documentation](image_processing_mllama.py_docs.md)

### `channel_dim`

Occurrences: 8

Context: ...nnel_dimension_format(     image: np.ndarray,     channel_dim: Union[ChannelDimension, str],     input_channel_...

[View in documentation](image_processing_mllama.py_docs.md)

### `channels_first`

Occurrences: 1

Context: ...e input image. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_mllama.py_docs.md)

### `channels_last`

Occurrences: 2

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_mllama.py_docs.md)

### `chosen_canvas`

Occurrences: 6

Context: ... 224x224, 224x448, 224x672 without distortion     chosen_canvas = possible_canvas_sizes[scales == selected_scale]...

[View in documentation](image_processing_mllama.py_docs.md)

### `constant_values`

Occurrences: 1

Context: ...           mode=PaddingMode.CONSTANT,             constant_values=0,             data_format=data_format,          ...

[View in documentation](image_processing_mllama.py_docs.md)

### `convert_aspect_ratios_to_ids`

Occurrences: 2

Context: ...)      return stacked_images, all_num_tiles   def convert_aspect_ratios_to_ids(aspect_ratios: list[list[tuple[int, int]]], max_i...

[View in documentation](image_processing_mllama.py_docs.md)

### `convert_to_rgb`

Occurrences: 3

Context: ...formers.models.idefics2.image_processing_idefics2.convert_to_rgb def convert_to_rgb(image: ImageInput) -> ImageInp...

[View in documentation](image_processing_mllama.py_docs.md)

### `data_format`

Occurrences: 22

Context: ...not supported by `split_to_tiles`                 data_format = ChannelDimension.FIRST                 image = ...

[View in documentation](image_processing_mllama.py_docs.md)

### `do_convert_rgb`

Occurrences: 12

Context: ...ucts a Mllama image processor.      Args:         do_convert_rgb (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_mllama.py_docs.md)

### `do_normalize`

Occurrences: 18

Context: ...mage by if `do_rescale` is set to `True`.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_mllama.py_docs.md)

### `do_pad`

Occurrences: 17

Context: ...date_mllama_preprocess_arguments(do_resize, size, do_pad, max_image_tiles):     if not do_pad:         rai...

[View in documentation](image_processing_mllama.py_docs.md)

### `do_rescale`

Occurrences: 16

Context: ...n effect if `do_resize` is set to `True`.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_mllama.py_docs.md)

### `do_resize`

Occurrences: 21

Context: ...ze}")   def _validate_mllama_preprocess_arguments(do_resize, size, do_pad, max_image_tiles):     if not do_pa...

[View in documentation](image_processing_mllama.py_docs.md)

### `downscaling_options`

Occurrences: 2

Context: ...imum downscaling (max scale for scales<1)         downscaling_options = scales[scales < 1]         selected_scale = np....

[View in documentation](image_processing_mllama.py_docs.md)

### `encoded_inputs`

Occurrences: 3

Context: ...ch image, padded to max_num_images with 0         encoded_inputs = BatchFeature(             data={               ...

[View in documentation](image_processing_mllama.py_docs.md)

### `fetch_images`

Occurrences: 1

Context: ..., do_pad, max_image_tiles)          images = self.fetch_images(images)         images_list = make_nested_list_of...

[View in documentation](image_processing_mllama.py_docs.md)

### `functools`

Occurrences: 1

Context: ... limitations under the License.  import math from functools import lru_cache from typing import Optional, Uni...

[View in documentation](image_processing_mllama.py_docs.md)

### `get_all_supported_aspect_ratios`

Occurrences: 4

Context: ...max_image_tiles: int   @lru_cache(maxsize=10) def get_all_supported_aspect_ratios(max_image_tiles: int) -> list[tuple[int, int]]:  ...

[View in documentation](image_processing_mllama.py_docs.md)

### `get_image_size`

Occurrences: 3

Context: ......image_transforms import (     PaddingMode,     get_image_size,     pad,     resize, ) from ...image_utils impor...

[View in documentation](image_processing_mllama.py_docs.md)

### `get_image_size_fit_to_canvas`

Occurrences: 2

Context: ...d((width, height))     return aspect_ratios   def get_image_size_fit_to_canvas(     image_height: int,     image_width: int,    ...

[View in documentation](image_processing_mllama.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...e():     from PIL import Image   logger = logging.get_logger(__name__)   class MllamaImageProcessorKwargs(Imag...

[View in documentation](image_processing_mllama.py_docs.md)

### `get_optimal_tiled_canvas`

Occurrences: 2

Context: ...w_height, new_width   @lru_cache(maxsize=100) def get_optimal_tiled_canvas(     image_height: int,     image_width: int,    ...

[View in documentation](image_processing_mllama.py_docs.md)

### `image_height`

Occurrences: 15

Context: ...ct_ratios   def get_image_size_fit_to_canvas(     image_height: int,     image_width: int,     canvas_height: in...

[View in documentation](image_processing_mllama.py_docs.md)

### `image_mean`

Occurrences: 16

Context: ...          Whether to normalize the image.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_mllama.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature from ...i...

[View in documentation](image_processing_mllama.py_docs.md)

### `image_rgba`

Occurrences: 3

Context: ...if image.mode == "RGB":         return image      image_rgba = image.convert("RGBA")     background = Image.ne...

[View in documentation](image_processing_mllama.py_docs.md)

### `image_std`

Occurrences: 16

Context: ...ffect if `do_normalize` is set to `True`.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_mllama.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...s import BaseImageProcessor, BatchFeature from ...image_transforms import (     PaddingMode,     get_image_size,    ...

[View in documentation](image_processing_mllama.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...   get_image_size,     pad,     resize, ) from ...image_utils import (     IMAGENET_STANDARD_MEAN,     IMAGENET...

[View in documentation](image_processing_mllama.py_docs.md)

### `image_width`

Occurrences: 15

Context: ...ge_size_fit_to_canvas(     image_height: int,     image_width: int,     canvas_height: int,     canvas_width: i...

[View in documentation](image_processing_mllama.py_docs.md)

### `images_list`

Occurrences: 4

Context: ...       images = self.fetch_images(images)         images_list = make_nested_list_of_images(images)          if ...

[View in documentation](image_processing_mllama.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 2

Context: ...sion,     ImageInput,     PILImageResampling,     infer_channel_dimension_format,     is_vision_available,     make_nested_list_of...

[View in documentation](image_processing_mllama.py_docs.md)

### `input_channel_dim`

Occurrences: 6

Context: ...   channel_dim: Union[ChannelDimension, str],     input_channel_dim: Optional[Union[ChannelDimension, str]] = None, )...

[View in documentation](image_processing_mllama.py_docs.md)

### `input_data_format`

Occurrences: 19

Context: ...   max_image_tiles: Optional[int] = None,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_mllama.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...sampling,     infer_channel_dimension_format,     is_vision_available,     make_nested_list_of_images,     to_numpy_arr...

[View in documentation](image_processing_mllama.py_docs.md)

### `lru_cache`

Occurrences: 3

Context: ...r the License.  import math from functools import lru_cache from typing import Optional, Union  import numpy ...

[View in documentation](image_processing_mllama.py_docs.md)

### `make_nested_list_of_images`

Occurrences: 2

Context: ...el_dimension_format,     is_vision_available,     make_nested_list_of_images,     to_numpy_array,     validate_preprocess_argu...

[View in documentation](image_processing_mllama.py_docs.md)

### `math`

Occurrences: 3

Context: ...ions and # limitations under the License.  import math from functools import lru_cache from typing impor...

[View in documentation](image_processing_mllama.py_docs.md)

### `max_image_tiles`

Occurrences: 54

Context: ...sorKwargs(ImagesKwargs, total=False):     """     max_image_tiles (`int`, *optional*):         The maximum number o...

[View in documentation](image_processing_mllama.py_docs.md)

### `max_num_images`

Occurrences: 15

Context: ....ndarray`: A 3D numpy array of shape (batch_size, max_num_images, max_image_tiles).             The mask contains ...

[View in documentation](image_processing_mllama.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...er of tiles to split the image into.     """      model_input_names = ["pixel_values", "num_tiles", "aspect_ratio_ids...

[View in documentation](image_processing_mllama.py_docs.md)

### `new_height`

Occurrences: 5

Context: ... height is 1 to avoid invalid height of 0         new_height = min(math.floor(image_height * scale_w) or 1, ta...

[View in documentation](image_processing_mllama.py_docs.md)

### `new_width`

Occurrences: 5

Context: ... / image_width      if scale_w < scale_h:         new_width = target_width         # minimum height is 1 to a...

[View in documentation](image_processing_mllama.py_docs.md)

### `num_channels`

Occurrences: 10

Context: ...---+-------+-------+      For each tile, you have num_channels (usually RGB so 3), tile_width, tile_height      ...

[View in documentation](image_processing_mllama.py_docs.md)

### `num_images_in_batch`

Occurrences: 1

Context: ...  # num_tiles (list[list[int]]) with (batch_size, num_images_in_batch) - real number of tiles for each image, not padde...

[View in documentation](image_processing_mllama.py_docs.md)

### `num_sample_tiles`

Occurrences: 3

Context: ...for i, images in enumerate(batch_images):         num_sample_tiles = []         for j, image in enumerate(images):  ...

[View in documentation](image_processing_mllama.py_docs.md)

### `num_tiles`

Occurrences: 11

Context: ...        /\_/\       ( o.o )        > ^ <      If `num_tiles=6`, possible tile grids would look like this:    ...

[View in documentation](image_processing_mllama.py_docs.md)

### `num_tiles_h`

Occurrences: 4

Context: ...rate(aspect_ratios):         for j, (num_tiles_w, num_tiles_h) in enumerate(sample_aspect_ratios):             ...

[View in documentation](image_processing_mllama.py_docs.md)

### `num_tiles_height`

Occurrences: 15

Context: ...al_canvas   def split_to_tiles(image: np.ndarray, num_tiles_height: int, num_tiles_width: int) -> np.ndarray:     ""...

[View in documentation](image_processing_mllama.py_docs.md)

### `num_tiles_w`

Occurrences: 4

Context: ...tios in enumerate(aspect_ratios):         for j, (num_tiles_w, num_tiles_h) in enumerate(sample_aspect_ratios):...

[View in documentation](image_processing_mllama.py_docs.md)

### `num_tiles_width`

Occurrences: 15

Context: ...o_tiles(image: np.ndarray, num_tiles_height: int, num_tiles_width: int) -> np.ndarray:     """     Split an image i...

[View in documentation](image_processing_mllama.py_docs.md)

### `numpy`

Occurrences: 7

Context: ..._cache from typing import Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_mllama.py_docs.md)

### `optimal_canvas`

Occurrences: 3

Context: ...1]         optimal_idx = np.argmin(areas)         optimal_canvas = chosen_canvas[optimal_idx]     else:         op...

[View in documentation](image_processing_mllama.py_docs.md)

### `optimal_idx`

Occurrences: 2

Context: ...chosen_canvas[:, 0] * chosen_canvas[:, 1]         optimal_idx = np.argmin(areas)         optimal_canvas = chose...

[View in documentation](image_processing_mllama.py_docs.md)

### `pack_images`

Occurrences: 2

Context: ..._tiles_h] = 1      return aspect_ratio_mask   def pack_images(     batch_images: list[list[np.ndarray]],     ma...

[View in documentation](image_processing_mllama.py_docs.md)

### `pad_size`

Occurrences: 2

Context: ...d_width = num_tiles_width * size["width"]         pad_size = ((0, padded_height - image_height), (0, padded_...

[View in documentation](image_processing_mllama.py_docs.md)

### `padded_height`

Occurrences: 2

Context: ...es_height, num_tiles_width = aspect_ratio         padded_height = num_tiles_height * size["height"]         padde...

[View in documentation](image_processing_mllama.py_docs.md)

### `padded_width`

Occurrences: 2

Context: ...eight = num_tiles_height * size["height"]         padded_width = num_tiles_width * size["width"]         pad_siz...

[View in documentation](image_processing_mllama.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ...he image into.     """      model_input_names = ["pixel_values", "num_tiles", "aspect_ratio_ids", "aspect_ratio_...

[View in documentation](image_processing_mllama.py_docs.md)

### `possible_canvas_sizes`

Occurrences: 3

Context: ..._all_supported_aspect_ratios(max_image_tiles)     possible_canvas_sizes = np.array(possible_tile_arrangements) * tile_siz...

[View in documentation](image_processing_mllama.py_docs.md)

### `possible_tile_arrangements`

Occurrences: 2

Context: ... [height, width] for the given image.     """     possible_tile_arrangements = get_all_supported_aspect_ratios(max_image_tiles...

[View in documentation](image_processing_mllama.py_docs.md)

### `preprocess`

Occurrences: 2

Context: ...size, self.do_pad, self.max_image_tiles)      def preprocess(         self,         images: ImageInput,       ...

[View in documentation](image_processing_mllama.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ray,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorTy...

[View in documentation](image_processing_mllama.py_docs.md)

### `rescale_factor`

Occurrences: 14

Context: ...            Whether to rescale the image.         rescale_factor (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](image_processing_mllama.py_docs.md)

### `resize`

Occurrences: 9

Context: ...    PaddingMode,     get_image_size,     pad,     resize, ) from ...image_utils import (     IMAGENET_STAN...

[View in documentation](image_processing_mllama.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...nal[Union[str, ChannelDimension]] = None,         return_tensors: Optional[Union[str, TensorType]] = None,     ): ...

[View in documentation](image_processing_mllama.py_docs.md)

### `sample_aspect_ratios`

Occurrences: 7

Context: ...t ratio mask for the rest of the tiles     for i, sample_aspect_ratios in enumerate(aspect_ratios):         for j, (num_...

[View in documentation](image_processing_mllama.py_docs.md)

### `sample_images`

Occurrences: 3

Context: ...es         for images in images_list:             sample_images = []             sample_aspect_ratios = []       ...

[View in documentation](image_processing_mllama.py_docs.md)

### `scale_h`

Occurrences: 6

Context: ...clip(image_height, tile_size, canvas_height)      scale_h = target_height / image_height     scale_w = targ...

[View in documentation](image_processing_mllama.py_docs.md)

### `scale_w`

Occurrences: 6

Context: ...)      scale_h = target_height / image_height     scale_w = target_width / image_width      if scale_w < sc...

[View in documentation](image_processing_mllama.py_docs.md)

### `selected_scale`

Occurrences: 3

Context: ... >= 1]     if len(upscaling_options) > 0:         selected_scale = np.min(upscaling_options)     else:         # n...

[View in documentation](image_processing_mllama.py_docs.md)

### `split_to_tiles`

Occurrences: 3

Context: ...chosen_canvas[0]      return optimal_canvas   def split_to_tiles(image: np.ndarray, num_tiles_height: int, num_til...

[View in documentation](image_processing_mllama.py_docs.md)

### `stacked_images`

Occurrences: 4

Context: ...t[list[int]]]`: A tuple containing:             - stacked_images (`np.ndarray`):                 A numpy array of ...

[View in documentation](image_processing_mllama.py_docs.md)

### `supported_aspect_ratios`

Occurrences: 2

Context: ...ages = max(len(row) for row in aspect_ratios)     supported_aspect_ratios = get_all_supported_aspect_ratios(max_image_tiles...

[View in documentation](image_processing_mllama.py_docs.md)

### `target_channel_dim`

Occurrences: 4

Context: ..._dim = infer_channel_dimension_format(image)      target_channel_dim = ChannelDimension(channel_dim)     if input_chan...

[View in documentation](image_processing_mllama.py_docs.md)

### `target_height`

Occurrences: 4

Context: ...np.clip(image_width, tile_size, canvas_width)     target_height = np.clip(image_height, tile_size, canvas_height)...

[View in documentation](image_processing_mllama.py_docs.md)

### `target_heights`

Occurrences: 2

Context: ...# get all possible resolutions heights/widths     target_heights, target_widths = np.array(possible_canvas_sizes)....

[View in documentation](image_processing_mllama.py_docs.md)

### `target_width`

Occurrences: 4

Context: ...e size in between `tile_size` and canvas_size     target_width = np.clip(image_width, tile_size, canvas_width)  ...

[View in documentation](image_processing_mllama.py_docs.md)

### `target_widths`

Occurrences: 2

Context: ...le resolutions heights/widths     target_heights, target_widths = np.array(possible_canvas_sizes).T      # get sc...

[View in documentation](image_processing_mllama.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...k": aspect_ratio_mask,             },             tensor_type=return_tensors,         )         encoded_inputs[...

[View in documentation](image_processing_mllama.py_docs.md)

### `tile_height`

Occurrences: 13

Context: ...have num_channels (usually RGB so 3), tile_width, tile_height      Args:         image_height (`int`):         ...

[View in documentation](image_processing_mllama.py_docs.md)

### `tile_size`

Occurrences: 17

Context: ...   canvas_height: int,     canvas_width: int,     tile_size: int, ) -> tuple[int, int]:     """     Calculate...

[View in documentation](image_processing_mllama.py_docs.md)

### `tile_width`

Occurrences: 13

Context: ...h tile, you have num_channels (usually RGB so 3), tile_width, tile_height      Args:         image_height (`in...

[View in documentation](image_processing_mllama.py_docs.md)

### `tiles`

Occurrences: 47

Context: ...`int`, *optional*):         The maximum number of tiles allowed.     """      max_image_tiles: int   @lru...

[View in documentation](image_processing_mllama.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 2

Context: ..._tiles_w)) + 1     return aspect_ratios_ids   def to_channel_dimension_format(     image: np.ndarray,     channel_dim: Union[Ch...

[View in documentation](image_processing_mllama.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...on_available,     make_nested_list_of_images,     to_numpy_array,     validate_preprocess_arguments, ) from ...pro...

[View in documentation](image_processing_mllama.py_docs.md)

### `transformers.models.idefics2.image_processing_idefics2.convert_to_rgb`

Occurrences: 1

Context: ...{channel_dim}")      return image   # Copied from transformers.models.idefics2.image_processing_idefics2.convert_to_rgb def convert_to_rgb(image: ImageInput) -> ImageInp...

[View in documentation](image_processing_mllama.py_docs.md)

### `typing`

Occurrences: 1

Context: ... import math from functools import lru_cache from typing import Optional, Union  import numpy as np  from ...

[View in documentation](image_processing_mllama.py_docs.md)

### `upscaling_options`

Occurrences: 3

Context: ...    # filter only scales that allow upscaling     upscaling_options = scales[scales >= 1]     if len(upscaling_option...

[View in documentation](image_processing_mllama.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...es", "aspect_ratio_ids", "aspect_ratio_mask"]     valid_kwargs = MllamaImageProcessorKwargs      def __init__(  ...

[View in documentation](image_processing_mllama.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...ke_nested_list_of_images,     to_numpy_array,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_mllama.py_docs.md)

