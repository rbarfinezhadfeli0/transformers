# Keywords: image_processing_lfm2_vl_fast.py

**File**: `src/transformers/models/lfm2_vl/image_processing_lfm2_vl_fast.py`
**Keywords extracted**: 140

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... from ...image_processing_utils_fast import (     BaseImageProcessorFast,     group_images_by_shape,     reorder_images, )...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...ional as F  from ...image_processing_utils import BatchFeature from ...image_processing_utils_fast import (     ...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...NET_STANDARD_MEAN,     IMAGENET_STANDARD_STD,     ImageInput,     PILImageResampling,     SizeDict, ) from ......

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...,     SizeDict, ) from ...processing_utils import ImagesKwargs, Unpack from ...utils import (     TensorType,   ...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 3

Context: ...bnail_size: tuple[int],         interpolation: "F.InterpolationMode" = None,         antialias: bool = True,         ...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `Lfm2VlImageProcessorFast`

Occurrences: 2

Context: ...return_row_col_info: bool   @auto_docstring class Lfm2VlImageProcessorFast(BaseImageProcessorFast):     downsample_factor = ...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `Lfm2VlImageProcessorKwargs`

Occurrences: 3

Context: ...ength:] = 0     return images, pixel_mask   class Lfm2VlImageProcessorKwargs(ImagesKwargs, total=False):     """     downsampl...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `Qwen`

Occurrences: 1

Context: ...ages, grid_width, grid_height      # Adapted from Qwen-VL with minor differences     def smart_resize(  ...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `Siglip2ImageProcessor`

Occurrences: 1

Context: ...io = ratio      return best_ratio   # copied from Siglip2ImageProcessor @lru_cache(maxsize=256) def get_image_size_for_ma...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `SizeDict`

Occurrences: 2

Context: ..._STD,     ImageInput,     PILImageResampling,     SizeDict, ) from ...processing_utils import ImagesKwargs, ...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...t ImagesKwargs, Unpack from ...utils import (     TensorType,     auto_docstring,     logging, )   logger = lo...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `Union`

Occurrences: 4

Context: ...rom functools import lru_cache from typing import Union  import torch from torchvision.transforms.v2 impo...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ting and min_tiles > max_tiles:             raise ValueError("min_tiles must be less than or equal to max_tile...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...pixel_attention_mask", "spatial_shapes"]      def __init__(self, **kwargs: Unpack[Lfm2VlImageProcessorKwargs...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `_get_grid_layout`

Occurrences: 2

Context: ...(set(ratios), key=lambda x: x[0] * x[1])      def _get_grid_layout(         self,         height: int,         width...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `_is_image_too_large`

Occurrences: 2

Context: ...otal_factor          return w_bar, h_bar      def _is_image_too_large(         self,         height: int,         width...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ... images, num_rows, num_cols, image_sizes      def _preprocess(         self,         images: ImageInput,       ...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `_target_ratios`

Occurrences: 2

Context: ...s,         )      @lru_cache(maxsize=256)     def _target_ratios(self, min_tiles: int, max_tiles: int) -> list[tup...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `aspect_ratio`

Occurrences: 5

Context: ...or) * factor   def find_closest_aspect_ratio(     aspect_ratio: float,     target_ratios: list[tuple[int, int]],...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...Unpack from ...utils import (     TensorType,     auto_docstring,     logging, )   logger = logging.get_logger(__n...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `batch_cols`

Occurrences: 2

Context: ...mages(rows_grouped, grouped_images_index)         batch_cols = reorder_images(cols_grouped, grouped_images_ind...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `batch_rows`

Occurrences: 2

Context: ...zed_images_grouped, grouped_images_index)         batch_rows = reorder_images(rows_grouped, grouped_images_ind...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `batch_size`

Occurrences: 14

Context: ...ch_size * patch_size * num_channels).     """     batch_size, num_channels, image_height, image_width = images...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `best_ratio`

Occurrences: 4

Context: ...s.     """     best_ratio_diff = float("inf")     best_ratio = (1, 1)     area = width * height      for ratio...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `best_ratio_diff`

Occurrences: 4

Context: ...ng ratio as (width, height) integers.     """     best_ratio_diff = float("inf")     best_ratio = (1, 1)     area =...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `cols_grouped`

Occurrences: 3

Context: ...   resized_image_sizes = {}         rows_grouped, cols_grouped = {}, {}         for shape, stacked_images in gro...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `convert_image_to_patches`

Occurrences: 2

Context: ...ize)     return target_height, target_width   def convert_image_to_patches(images: "torch.Tensor", patch_size: int) -> "torc...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `crop_image_to_patches`

Occurrences: 2

Context: ...rget_width, target_height, total_patches      def crop_image_to_patches(         self,         image: "torch.Tensor",    ...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `current_length`

Occurrences: 2

Context: ... the array along the first dimension.     """     current_length = images.shape[1]     padding_length = target_len...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `disable_grouping`

Occurrences: 5

Context: ...  return_tensors: Union[str, TensorType],         disable_grouping: bool,         do_pad: bool,         return_row_c...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `do_image_splitting`

Occurrences: 10

Context: ...he image.     """      downsample_factor: int     do_image_splitting: bool     min_tiles: int     max_tiles: int     u...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...o_rescale = True     rescale_factor = 1 / 255     do_normalize = True     do_pad = True     return_row_col_info ...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `do_pad`

Occurrences: 5

Context: ...ile_size: int     max_pixels_tolerance: float     do_pad: bool     return_row_col_info: bool   @auto_docst...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...2}     resample = PILImageResampling.BILINEAR     do_rescale = True     rescale_factor = 1 / 255     do_normal...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `do_resize`

Occurrences: 4

Context: ...ile_size = 512     max_pixels_tolerance = 2.0     do_resize = True     size = {"height": 512, "width": 512}  ...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `downsample_factor`

Occurrences: 21

Context: ...sorKwargs(ImagesKwargs, total=False):     """     downsample_factor (`int`, *optional*, defaults to `2`):         The...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `encoder_patch_size`

Occurrences: 25

Context: ...n_image_tokens: int     max_image_tokens: int     encoder_patch_size: int     tile_size: int     max_pixels_tolerance:...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `find_closest_aspect_ratio`

Occurrences: 2

Context: ...     return round(number / factor) * factor   def find_closest_aspect_ratio(     aspect_ratio: float,     target_ratios: list...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `functional`

Occurrences: 2

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils import Batch...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `functools`

Occurrences: 1

Context: ...# limitations under the License. import math from functools import lru_cache from typing import Union  import...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `get_image_size_for_max_num_patches`

Occurrences: 1

Context: ...Siglip2ImageProcessor @lru_cache(maxsize=256) def get_image_size_for_max_num_patches(     image_height: int, image_width: int, patch_s...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...auto_docstring,     logging, )   logger = logging.get_logger(__name__)   def round_by_factor(number: float, fa...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `get_scaled_image_size`

Occurrences: 5

Context: ...e: (target_height, target_width)     """      def get_scaled_image_size(scale: float, size: int, patch_size: int) -> int:...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `grid_height`

Occurrences: 7

Context: ...t matching grid configuration         grid_width, grid_height = find_closest_aspect_ratio(aspect_ratio, target_...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `grid_width`

Occurrences: 7

Context: ...  # find best matching grid configuration         grid_width, grid_height = find_closest_aspect_ratio(aspect_r...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 3

Context: ...ils_fast import (     BaseImageProcessorFast,     group_images_by_shape,     reorder_images, ) from ...image_utils import...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `grouped_images`

Occurrences: 4

Context: ...            tile_size_patches,         )          grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 9

Context: ..._size_patches,         )          grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `h_bar`

Occurrences: 8

Context: ...der_patch_size**2 * downsample_factor**2          h_bar = max(total_factor, round_by_factor(height, total...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `image_cols`

Occurrences: 1

Context: ...data["image_rows"] = batch_rows             data["image_cols"] = batch_cols             data["image_sizes"] = ...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `image_height`

Occurrences: 7

Context: ...=256) def get_image_size_for_max_num_patches(     image_height: int, image_width: int, patch_size: int, max_num_...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...do_pad = True     return_row_col_info = False     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils import BatchFeature from ...image_processing_util...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_processing_utils_fast import (     BaseImageProcessorFast,     group_im...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `image_rows`

Occurrences: 1

Context: ...        if return_row_col_info:             data["image_rows"] = batch_rows             data["image_cols"] = b...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...[int, int]],     width: int,     height: int,     image_size: int, ) -> tuple[int, int]:     """Find the close...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `image_sizes`

Occurrences: 6

Context: ...       num_cols = [num_cols] * batch_size         image_sizes = [[new_height, new_width]] * batch_size         ...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...False     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET_STANDARD_STD     valid_kwargs = Lfm2Vl...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...up_images_by_shape,     reorder_images, ) from ...image_utils import (     IMAGENET_STANDARD_MEAN,     IMAGENET...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `image_width`

Occurrences: 7

Context: ..._size_for_max_num_patches(     image_height: int, image_width: int, patch_size: int, max_num_patches: int, eps:...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `is_image_large`

Occurrences: 2

Context: ...litting = not min_tiles == max_tiles == 1         is_image_large = self._is_image_too_large(             height=he...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `is_nested`

Occurrences: 4

Context: ...esized_images, disable_grouping=disable_grouping, is_nested=True         )          processed_images_grouped ...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `lru_cache`

Occurrences: 3

Context: ...er the License. import math from functools import lru_cache from typing import Union  import torch from torch...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `math`

Occurrences: 9

Context: ...sions and # limitations under the License. import math from functools import lru_cache from typing impor...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `max_image_tokens`

Occurrences: 16

Context: ...use_thumbnail: bool     min_image_tokens: int     max_image_tokens: int     encoder_patch_size: int     tile_size: i...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `max_num_patches`

Occurrences: 6

Context: ...e_height: int, image_width: int, patch_size: int, max_num_patches: int, eps: float = 1e-5 ) -> tuple[int, int]:    ...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `max_pixels_tolerance`

Occurrences: 10

Context: ...   encoder_patch_size: int     tile_size: int     max_pixels_tolerance: float     do_pad: bool     return_row_col_info: ...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `max_thumbnail_image_patches`

Occurrences: 4

Context: ...gs]):         super().__init__(**kwargs)          max_thumbnail_image_patches = self.max_image_tokens * self.downsample_factor*...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `max_tiles`

Occurrences: 21

Context: ...  do_image_splitting: bool     min_tiles: int     max_tiles: int     use_thumbnail: bool     min_image_tokens...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `min_image_tokens`

Occurrences: 10

Context: ...nt     max_tiles: int     use_thumbnail: bool     min_image_tokens: int     max_image_tokens: int     encoder_patch_...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `min_tiles`

Occurrences: 21

Context: ...mple_factor: int     do_image_splitting: bool     min_tiles: int     max_tiles: int     use_thumbnail: bool  ...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...    valid_kwargs = Lfm2VlImageProcessorKwargs     model_input_names = ["pixel_values", "pixel_attention_mask", "spati...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `new_height`

Occurrences: 4

Context: ...x_pixels_tolerance,         )          new_width, new_height = self.smart_resize(             height=height,  ...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `new_width`

Occurrences: 4

Context: ...olerance=max_pixels_tolerance,         )          new_width, new_height = self.smart_resize(             heig...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `num_channels`

Occurrences: 7

Context: ... array image of shape (image_height, image_width, num_channels) into 2D array of patches of shape     (num_patch...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `num_cols`

Occurrences: 8

Context: ...large and do_image_splitting:             images, num_cols, num_rows = self.crop_image_to_patches(          ...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `num_patches`

Occurrences: 2

Context: ...mage_size(scale, image_width, patch_size)         num_patches = (target_height / patch_size) * (target_width / ...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `num_patches_height`

Occurrences: 6

Context: ..._channels) into 2D array of patches of shape     (num_patches_height * num_patches_width, patch_size * patch_size * nu...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `num_patches_width`

Occurrences: 6

Context: ...ray of patches of shape     (num_patches_height * num_patches_width, patch_size * patch_size * num_channels).     """...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `num_rows`

Occurrences: 8

Context: ...do_image_splitting:             images, num_cols, num_rows = self.crop_image_to_patches(                 ima...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `pad_along_first_dim`

Occurrences: 2

Context: ...patches_width, -1)     return patched_image   def pad_along_first_dim(     images: "torch.Tensor", target_length: int, ...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `pad_value`

Occurrences: 2

Context: ...(     images: "torch.Tensor", target_length: int, pad_value: int = 0 ) -> tuple["torch.Tensor", "torch.Tensor...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `padding_length`

Occurrences: 4

Context: ...     """     current_length = images.shape[1]     padding_length = target_length - current_length     pixel_mask =...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `patch_size`

Occurrences: 20

Context: ...patches(     image_height: int, image_width: int, patch_size: int, max_num_patches: int, eps: float = 1e-5 ) -...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `patched_image`

Occurrences: 6

Context: ...num_patches_width = image_width // patch_size     patched_image = images.reshape(         batch_size, num_channel...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `pixel_attention_mask`

Occurrences: 2

Context: ...rKwargs     model_input_names = ["pixel_values", "pixel_attention_mask", "spatial_shapes"]      def __init__(self, **kwa...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `pixel_mask`

Occurrences: 5

Context: ...dding_length = target_length - current_length     pixel_mask = torch.ones((target_length,), dtype=torch.int32)...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...2VlImageProcessorKwargs     model_input_names = ["pixel_values", "pixel_attention_mask", "spatial_shapes"]      ...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `processed_images`

Occurrences: 8

Context: ...)          # split the image into patches         processed_images = (             resized_image.unfold(2, size=tile...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 3

Context: ...sable_grouping, is_nested=True         )          processed_images_grouped = {}         processed_masks, processed_spatial_s...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `processed_masks`

Occurrences: 7

Context: ... )          processed_images_grouped = {}         processed_masks, processed_spatial_shapes = {}, {}         for sh...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `processed_spatial_shapes`

Occurrences: 7

Context: ...ssed_images_grouped = {}         processed_masks, processed_spatial_shapes = {}, {}         for shape, stacked_images in gro...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...,     PILImageResampling,     SizeDict, ) from ...processing_utils import ImagesKwargs, Unpack from ...utils import ...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `ratio_diff`

Occurrences: 4

Context: ...target_aspect_ratio = ratio[0] / ratio[1]         ratio_diff = abs(aspect_ratio - target_aspect_ratio)        ...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `reorder_images`

Occurrences: 8

Context: ...mageProcessorFast,     group_images_by_shape,     reorder_images, ) from ...image_utils import (     IMAGENET_STAN...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...e and normalize             stacked_images = self.rescale_and_normalize(                 stacked_images, do_rescale, resc...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `rescale_factor`

Occurrences: 3

Context: ...mageResampling.BILINEAR     do_rescale = True     rescale_factor = 1 / 255     do_normalize = True     do_pad = Tr...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `resize_and_split`

Occurrences: 2

Context: ...nsample_factor**2 * max_pixels_tolerance      def resize_and_split(         self,         images: "torch.Tensor",   ...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `resized_image`

Occurrences: 2

Context: ...=max_tiles, tile_size=tile_size         )         resized_image = F.resize(             image, (target_height, ta...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `resized_image_sizes`

Occurrences: 5

Context: ...ping)         resized_images_grouped = {}         resized_image_sizes = {}         rows_grouped, cols_grouped = {}, {} ...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `resized_images`

Occurrences: 2

Context: ...ed_images_grouped[shape] = stacked_images         resized_images = reorder_images(resized_images_grouped, grouped_...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `resized_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         resized_images_grouped = {}         resized_image_sizes = {}         row...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `return_row_col_info`

Occurrences: 4

Context: ... max_pixels_tolerance: float     do_pad: bool     return_row_col_info: bool   @auto_docstring class Lfm2VlImageProcesso...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...int,         max_pixels_tolerance: float,         return_tensors: Union[str, TensorType],         disable_grouping...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `round_by_factor`

Occurrences: 5

Context: ..., )   logger = logging.get_logger(__name__)   def round_by_factor(number: float, factor: int) -> int:     """Return...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `rows_grouped`

Occurrences: 3

Context: ...ped = {}         resized_image_sizes = {}         rows_grouped, cols_grouped = {}, {}         for shape, stacked...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `scale_max`

Occurrences: 4

Context: ... # Binary search for optimal scale     scale_min, scale_max = eps / 10, 100.0     while (scale_max - scale_mi...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `scale_min`

Occurrences: 5

Context: ..._size)      # Binary search for optimal scale     scale_min, scale_max = eps / 10, 100.0     while (scale_max...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `scaled_size`

Occurrences: 6

Context: ...loat, size: int, patch_size: int) -> int:         scaled_size = size * scale         scaled_size = math.ceil(sc...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `smart_resize`

Occurrences: 2

Context: ...apted from Qwen-VL with minor differences     def smart_resize(         self,         height: int,         width...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `smart_resize_max_pixels`

Occurrences: 4

Context: ... is within the range ['smart_resize_min_pixels', 'smart_resize_max_pixels'].         3. The aspect ratio of the image is ma...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `smart_resize_min_pixels`

Occurrences: 4

Context: ... The total number of pixels is within the range ['smart_resize_min_pixels', 'smart_resize_max_pixels'].         3. The aspe...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `spatial_shape`

Occurrences: 2

Context: ...shapes = torch.cat(                 [torch.tensor(spatial_shape) for spatial_shape in processed_spatial_shapes]  ...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `spatial_shapes`

Occurrences: 2

Context: ...names = ["pixel_values", "pixel_attention_mask", "spatial_shapes"]      def __init__(self, **kwargs: Unpack[Lfm2Vl...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `stacked_images`

Occurrences: 17

Context: ...grouped, cols_grouped = {}, {}         for shape, stacked_images in grouped_images.items():             num_rows =...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `target_area`

Occurrences: 2

Context: ...  elif ratio_diff == best_ratio_diff:             target_area = image_size * image_size * ratio[0] * ratio[1]  ...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `target_aspect_ratio`

Occurrences: 2

Context: ...* height      for ratio in target_ratios:         target_aspect_ratio = ratio[0] / ratio[1]         ratio_diff = abs(as...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `target_height`

Occurrences: 9

Context: ... for binary search.      Returns:         Tuple: (target_height, target_width)     """      def get_scaled_image_...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `target_length`

Occurrences: 3

Context: ... pad_along_first_dim(     images: "torch.Tensor", target_length: int, pad_value: int = 0 ) -> tuple["torch.Tensor...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `target_ratios`

Occurrences: 6

Context: ...losest_aspect_ratio(     aspect_ratio: float,     target_ratios: list[tuple[int, int]],     width: int,     heigh...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `target_width`

Occurrences: 9

Context: ...rch.      Returns:         Tuple: (target_height, target_width)     """      def get_scaled_image_size(scale: fl...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...sizes          encoding = BatchFeature(data=data, tensor_type=return_tensors)         return encoding   __all__...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `thumbnail_image`

Occurrences: 2

Context: ... != 1:             total_patches += 1             thumbnail_image = F.resize(image, thumbnail_size, interpolation=i...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `thumbnail_size`

Occurrences: 3

Context: ...e_size: int,         use_thumbnail: bool,         thumbnail_size: tuple[int],         interpolation: "F.Interpolat...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `tile_size`

Occurrences: 25

Context: ...image_tokens: int     encoder_patch_size: int     tile_size: int     max_pixels_tolerance: float     do_pad: ...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `tile_size_patches`

Occurrences: 4

Context: ..._image_tokens * self.downsample_factor**2         tile_size_patches = (self.tile_size // self.encoder_patch_size) ** ...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `torch`

Occurrences: 19

Context: ...import lru_cache from typing import Union  import torch from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ...cache from typing import Union  import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `total_factor`

Occurrences: 20

Context: ...ained as closely as possible.         """         total_factor = encoder_patch_size * downsample_factor         ...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `total_patches`

Occurrences: 4

Context: ...  target_height = tile_size * grid_height         total_patches = grid_width * grid_height          return grid_w...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ... import math from functools import lru_cache from typing import Union  import torch from torchvision.trans...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `use_thumbnail`

Occurrences: 10

Context: ...g: bool     min_tiles: int     max_tiles: int     use_thumbnail: bool     min_image_tokens: int     max_image_tok...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...RD_MEAN     image_std = IMAGENET_STANDARD_STD     valid_kwargs = Lfm2VlImageProcessorKwargs     model_input_name...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

### `w_bar`

Occurrences: 8

Context: ...r, round_by_factor(height, total_factor))         w_bar = max(total_factor, round_by_factor(width, total_...

[View in documentation](image_processing_lfm2_vl_fast.py_docs.md)

