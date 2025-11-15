# Keywords: image_processing_perception_lm_fast.py

**File**: `src/transformers/models/perception_lm/image_processing_perception_lm_fast.py`
**Keywords extracted**: 97

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... from ...image_processing_utils_fast import (     BaseImageProcessorFast,     get_image_size,     group_images_by_shape,  ...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `BatchFeature`

Occurrences: 4

Context: ...as F  from ...image_processing_utils import (     BatchFeature, ) from ...image_processing_utils_fast import (  ...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `ChannelDimension`

Occurrences: 2

Context: ...NET_STANDARD_MEAN,     IMAGENET_STANDARD_STD,     ChannelDimension,     PILImageResampling, ) from ...processing_uti...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 Meta Platforms, Inc. and the HuggingFace Inc. team. All rights reserved. # Licensed under ...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...mageResampling, ) from ...processing_utils import ImagesKwargs, Unpack from ...utils import (     TensorType,   ...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `Optional`

Occurrences: 9

Context: ...h from functools import reduce from typing import Optional, Union  import numpy as np import torch from torc...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `PerceptionLMImageProcessorFast`

Occurrences: 2

Context: ...nt     max_num_tiles: int   @auto_docstring class PerceptionLMImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `PerceptionLMImageProcessorKwargs`

Occurrences: 5

Context: ...t (     TensorType,     auto_docstring, )   class PerceptionLMImageProcessorKwargs(ImagesKwargs, total=False):     r"""     vision_i...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...t ImagesKwargs, Unpack from ...utils import (     TensorType,     auto_docstring, )   class PerceptionLMImageP...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...wargs = PerceptionLMImageProcessorKwargs      def __init__(self, **kwargs: Unpack[PerceptionLMImageProcessor...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `_factors`

Occurrences: 4

Context: ...cess(images, **kwargs)      @staticmethod     def _factors(n: int):         """Return all factors of a numbe...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `_find_closest_aspect_ratio`

Occurrences: 2

Context: ...dth_height         return optimal_canvas      def _find_closest_aspect_ratio(self, img_width: int, img_height: int, tile_size:...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `_find_supported_aspect_ratios`

Occurrences: 4

Context: ... if n % i == 0),             )         )      def _find_supported_aspect_ratios(self):         """         This function computes...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `_fit_image_to_canvas`

Occurrences: 4

Context: ...rder of returned items matters for the result of `_fit_image_to_canvas` function.         If tie exists in `_fit_image_t...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `_get_image_height_width`

Occurrences: 3

Context: ...k].append(ratio)         return asp_dict      def _get_image_height_width(         self, image_width: int, image_height: in...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...mple)         return image, aspect_ratio      def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `_split`

Occurrences: 2

Context: ..._given_aspect_ratio, key=lambda x: x[1])      def _split(self, image: torch.Tensor, ncw: int, nch: int) ->...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `arranging`

Occurrences: 1

Context: ...t into any of the canvases that can be build from arranging the tiles in a grid.         If the image can be ...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `asp_dict`

Occurrences: 10

Context: ...      2.0: [(2, 1)]         }         """         asp_dict = {}         for chunk_size in range(self.max_num...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `aspect_ratio`

Occurrences: 7

Context: ...format)         if max_num_tiles > 1:             aspect_ratio = self._fit_image_to_canvas(img_width=width, img_...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...Unpack from ...utils import (     TensorType,     auto_docstring, )   class PerceptionLMImageProcessorKwargs(Image...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ...number of required tiles (width x height)         batch_size, num_channels, height, width = image.size()      ...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `canvas_height`

Occurrences: 2

Context: ...Compute the canvas size             canvas_width, canvas_height = n_w * tile_size, n_h * tile_size              #...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `canvas_width`

Occurrences: 2

Context: ...            # Compute the canvas size             canvas_width, canvas_height = n_w * tile_size, n_h * tile_size...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `channel_dim`

Occurrences: 1

Context: ... ):         height, width = get_image_size(image, channel_dim=input_data_format)         if max_num_tiles > 1: ...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `chunk_size`

Occurrences: 3

Context: ...  }         """         asp_dict = {}         for chunk_size in range(self.max_num_tiles, 0, -1):             ...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `closest_aspect_ratio`

Occurrences: 5

Context: ...ct = self._find_supported_aspect_ratios()         closest_aspect_ratio = None         if target_aspect_ratio >= 1:      ...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `disable_grouping`

Occurrences: 5

Context: ...ensors: Optional[Union[str, TensorType]],         disable_grouping: bool,         **kwargs: Unpack[PerceptionLMImage...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `do_center_crop`

Occurrences: 1

Context: ... = IMAGENET_STANDARD_STD     do_resize = True     do_center_crop = False     do_rescale = True     do_normalize = ...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `do_convert_rgb`

Occurrences: 1

Context: ...    do_rescale = True     do_normalize = True     do_convert_rgb = True     vision_input_type = "thumb+tile"     t...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ... do_center_crop = False     do_rescale = True     do_normalize = True     do_convert_rgb = True     vision_input...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...  do_resize = True     do_center_crop = False     do_rescale = True     do_normalize = True     do_convert_rgb...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `do_resize`

Occurrences: 3

Context: ...RD_MEAN     image_std = IMAGENET_STANDARD_STD     do_resize = True     do_center_crop = False     do_rescale ...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `functional`

Occurrences: 1

Context: ...p import torch from torchvision.transforms import functional as F  from ...image_processing_utils import (    ...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `functools`

Occurrences: 1

Context: ...ssor class for PerceptionLM."""  import math from functools import reduce from typing import Optional, Union ...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `get_image_size`

Occurrences: 2

Context: ...ils_fast import (     BaseImageProcessorFast,     get_image_size,     group_images_by_shape,     reorder_images, )...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 3

Context: ...  BaseImageProcessorFast,     get_image_size,     group_images_by_shape,     reorder_images, ) from ...image_utils import...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `grouped_images`

Occurrences: 4

Context: ...images by size for batched transformation         grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 4

Context: ...or batched transformation         grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `image_height`

Occurrences: 7

Context: ...age_height_width(         self, image_width: int, image_height: int, target_width: int, target_height: int     )...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...t):     resample = PILImageResampling.BICUBIC     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...vision.transforms import functional as F  from ...image_processing_utils import (     BatchFeature, ) from ...image_proces...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...essing_utils import (     BatchFeature, ) from ...image_processing_utils_fast import (     BaseImageProcessorFast,     get_imag...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...CUBIC     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET_STANDARD_STD     do_resize = True     ...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `image_tiles`

Occurrences: 2

Context: ...m_tiles                     )                     image_tiles = self._split(images_for_tiling, tiles_w, tiles_h...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...up_images_by_shape,     reorder_images, ) from ...image_utils import (     IMAGENET_STANDARD_MEAN,     IMAGENET...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `image_width`

Occurrences: 7

Context: ...t      def _get_image_height_width(         self, image_width: int, image_height: int, target_width: int, targe...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `image_width_height`

Occurrences: 4

Context: ...is beneficial to performance.                     image_width_height = self._get_image_height_width(                  ...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `images_for_tiling`

Occurrences: 2

Context: ..., tile_size, max_num_tiles=1)                     images_for_tiling, (tiles_w, tiles_h) = self.resize(               ...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `img_height`

Occurrences: 9

Context: ...   def _fit_image_to_canvas(self, img_width: int, img_height: int, tile_size: int):         """         Given ...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `img_width`

Occurrences: 9

Context: ... new_w, new_h      def _fit_image_to_canvas(self, img_width: int, img_height: int, tile_size: int):         "...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `input_data_format`

Occurrences: 2

Context: ...eResampling = PILImageResampling.BICUBIC,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `math`

Occurrences: 3

Context: ...mage processor class for PerceptionLM."""  import math from functools import reduce from typing import O...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `max_num_tiles`

Occurrences: 11

Context: ...xels) of each tile used for image processing.     max_num_tiles (`int`, *optional*, defaults to `36`):         Ma...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `new_h`

Occurrences: 4

Context: ...ew_w = rescaling_factor * image_width             new_h = math.floor(new_w / scale)          else:       ...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `new_height`

Occurrences: 2

Context: ...         aspect_ratio = (1, 1)         new_width, new_height = aspect_ratio[0] * tile_size, aspect_ratio[1] * ...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `new_w`

Occurrences: 4

Context: ...th and height to the rescaled height.             new_w = rescaling_factor * image_width             new_...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...  else:             aspect_ratio = (1, 1)         new_width, new_height = aspect_ratio[0] * tile_size, aspect...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...quired tiles (width x height)         batch_size, num_channels, height, width = image.size()         image = ima...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `num_tiles`

Occurrences: 1

Context: ..._aspect_ratios` wins.          For example, with `num_tiles=5`, it will return:         {             0.2: [(...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...reduce from typing import Optional, Union  import numpy as np import torch from torchvision.transforms im...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `optimal_canvas`

Occurrences: 5

Context: ... where image fits, function returns None.         optimal_canvas = None         optimal_image_width_height = None ...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `optimal_image_width_height`

Occurrences: 5

Context: ...turns None.         optimal_canvas = None         optimal_image_width_height = None          scale = img_width / img_height   ...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...ocessed_images         return BatchFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors) ...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `potential_arrangements`

Occurrences: 2

Context: ...d iterate through them to find best match         potential_arrangements = [             item for sublist in self._find_su...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `preprocess`

Occurrences: 2

Context: ...).__init__(**kwargs)      @auto_docstring     def preprocess(self, images, **kwargs: Unpack[PerceptionLMImageP...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `processed_images`

Occurrences: 7

Context: ...ed_images_grouped[shape] = stacked_images         processed_images = reorder_images(processed_images_grouped, groupe...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         processed_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...annelDimension,     PILImageResampling, ) from ...processing_utils import ImagesKwargs, Unpack from ...utils import ...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `reduce`

Occurrences: 2

Context: ...rceptionLM."""  import math from functools import reduce from typing import Optional, Union  import numpy ...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `reorder_images`

Occurrences: 3

Context: ...   get_image_size,     group_images_by_shape,     reorder_images, ) from ...image_utils import (     IMAGENET_STAN...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...e and normalize             stacked_images = self.rescale_and_normalize(                 stacked_images,                 ...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...bool,         do_rescale: Optional[bool],         rescale_factor: Optional[Union[int, float]],         do_normaliz...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `rescaling_factor`

Occurrences: 4

Context: ... side would be outside of the canvas.             rescaling_factor = min(target_width / image_width, target_height /...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `resize`

Occurrences: 5

Context: ... nch, width // ncw)         return image      def resize(         self,         image: np.ndarray,        ...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `resized_images`

Occurrences: 2

Context: ...ed_images_grouped[shape] = stacked_images         resized_images = reorder_images(resized_images_grouped, grouped_...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `resized_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         resized_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...le_size: int,         max_num_tiles: int,         return_tensors: Optional[Union[str, TensorType]],         disabl...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `stacked_images`

Occurrences: 11

Context: ...   resized_images_grouped = {}         for shape, stacked_images in grouped_images.items():             if do_resi...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `target_aspect_ratio`

Occurrences: 6

Context: ...osest supported aspect ratio.         """         target_aspect_ratio = img_width / img_height         asp_dict = self....

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `target_height`

Occurrences: 5

Context: ...width: int, image_height: int, target_width: int, target_height: int     ) -> tuple[int, int]:         """       ...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `target_width`

Occurrences: 5

Context: ...       self, image_width: int, image_height: int, target_width: int, target_height: int     ) -> tuple[int, int]...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...hFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors)   __all__ = ["PerceptionLMImagePr...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `tile_size`

Occurrences: 22

Context: ...wise uses single tile for lower memory usage.     tile_size (`int`, *optional*, defaults to `448`):         H...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `tiles_given_aspect_ratio`

Occurrences: 4

Context: ...- target_aspect_ratio),             )             tiles_given_aspect_ratio = asp_dict[closest_aspect_ratio]             # se...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `tiles_h`

Occurrences: 2

Context: ...                     images_for_tiling, (tiles_w, tiles_h) = self.resize(                         stacked_i...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `tiles_w`

Occurrences: 2

Context: ..._tiles=1)                     images_for_tiling, (tiles_w, tiles_h) = self.resize(                         ...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `torch`

Occurrences: 6

Context: ...import Optional, Union  import numpy as np import torch from torchvision.transforms import functional as ...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `torchvision.transforms`

Occurrences: 1

Context: ...onal, Union  import numpy as np import torch from torchvision.transforms import functional as F  from ...image_processing_...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...""  import math from functools import reduce from typing import Optional, Union  import numpy as np import...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...: 448}  # for backward compatibility in tests     valid_kwargs = PerceptionLMImageProcessorKwargs      def __ini...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

### `vision_input_type`

Occurrences: 5

Context: ...orKwargs(ImagesKwargs, total=False):     r"""     vision_input_type (`str`, *optional*, defaults to `"thumb+tile"`): ...

[View in documentation](image_processing_perception_lm_fast.py_docs.md)

