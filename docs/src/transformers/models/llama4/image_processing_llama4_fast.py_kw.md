# Keywords: image_processing_llama4_fast.py

**File**: `src/transformers/models/llama4/image_processing_llama4_fast.py`
**Keywords extracted**: 108

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... from ...image_processing_utils_fast import (     BaseImageProcessorFast,     group_images_by_shape,     reorder_images, )...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `BatchFeature`

Occurrences: 4

Context: ...ional as F  from ...image_processing_utils import BatchFeature from ...image_processing_utils_fast import (     ...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ... import split_to_tiles from ...image_utils import ImageInput, PILImageResampling, SizeDict from ...processing_...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...ampling, SizeDict from ...processing_utils import ImagesKwargs, Unpack from ...utils import (     TensorType,   ...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 1

Context: ..._canvas: bool,         interpolation: Optional["F.InterpolationMode"],         do_rescale: bool,         rescale_fact...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `Llama4ImageProcessorFast`

Occurrences: 2

Context: ...esize_to_max_canvas: bool   @auto_docstring class Llama4ImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `Llama4ImageProcessorKwargs`

Occurrences: 4

Context: ...osen_canvas[0]      return optimal_canvas   class Llama4ImageProcessorKwargs(ImagesKwargs, total=False):     r"""     max_patc...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...rom functools import lru_cache from typing import Optional, Union  import torch from torchvision.transforms....

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `SizeDict`

Occurrences: 4

Context: ...mage_utils import ImageInput, PILImageResampling, SizeDict from ...processing_utils import ImagesKwargs, Unp...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...t ImagesKwargs, Unpack from ...utils import (     TensorType,     auto_docstring, )   def get_factors(dividend...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ..._size.width     if height != width:         raise ValueError("`size` must be square.")      patch_size = heigh...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...alid_kwargs = Llama4ImageProcessorKwargs      def __init__(self, **kwargs: Unpack[Llama4ImageProcessorKwargs...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...urn super().preprocess(images, **kwargs)      def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `asp_dict`

Occurrences: 3

Context: ...` must be square.")      patch_size = height      asp_dict = defaultdict(list)     for chunk_size in range(m...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `aspect_ratios`

Occurrences: 3

Context: ...) if return_tensors else processed_images         aspect_ratios = torch.stack(aspect_ratios_list, dim=0) if retur...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `aspect_ratios_list`

Occurrences: 3

Context: ...d_processed_images, grouped_images_index)         aspect_ratios_list = reorder_images(grouped_aspect_ratios, grouped_i...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...Unpack from ...utils import (     TensorType,     auto_docstring, )   def get_factors(dividend: int) -> set[int]: ...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `background_color`

Occurrences: 8

Context: ...ch.Tensor",     target_size: tuple[int, int],     background_color: Union[int, tuple[int, int, int]] = 0, ) -> "torc...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `chosen_canvas`

Occurrences: 6

Context: ... 224x224, 224x448, 224x672 without distortion     chosen_canvas = possible_resolutions[scales == selected_scale] ...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `chunk_size`

Occurrences: 3

Context: ... height      asp_dict = defaultdict(list)     for chunk_size in range(max_num_chunks, 0, -1):         _factors...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `collections`

Occurrences: 1

Context: ...ocessor class for Got-OCR-2."""  import math from collections import defaultdict from functools import lru_cach...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `defaultdict`

Occurrences: 2

Context: ...ot-OCR-2."""  import math from collections import defaultdict from functools import lru_cache from typing impor...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `disable_grouping`

Occurrences: 3

Context: ...std: Optional[Union[float, list[float]]],         disable_grouping: Optional[bool],         return_tensors: Optional...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `do_convert_rgb`

Occurrences: 1

Context: ...    do_rescale = True     do_normalize = True     do_convert_rgb = True     max_patches = 16     resize_to_max_can...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `do_normalize`

Occurrences: 7

Context: ...6}     do_resize = True     do_rescale = True     do_normalize = True     do_convert_rgb = True     max_patches ...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `do_rescale`

Occurrences: 7

Context: ...ght": 336, "width": 336}     do_resize = True     do_rescale = True     do_normalize = True     do_convert_rgb...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...0.5]     size = {"height": 336, "width": 336}     do_resize = True     do_rescale = True     do_normalize = T...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `downscaling_options`

Occurrences: 2

Context: ...imum downscaling (max scale for scales<1)         downscaling_options = scales[scales < 1]         selected_scale = tor...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `factors_set`

Occurrences: 4

Context: ...containing all factors of the number.     """     factors_set = set()      for i in range(1, int(dividend**0.5)...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `find_supported_resolutions`

Occurrences: 3

Context: ...new_height, new_width   @lru_cache(maxsize=1) def find_supported_resolutions(max_num_chunks: int, patch_size: SizeDict) -> tor...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `functional`

Occurrences: 1

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils import Batch...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `functools`

Occurrences: 1

Context: ...ort math from collections import defaultdict from functools import lru_cache from typing import Optional, Uni...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `get_best_fit`

Occurrences: 3

Context: ...background_color)      return padded_images   def get_best_fit(     image_size: tuple[int, int],     possible_re...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `get_factors`

Occurrences: 2

Context: ...ort (     TensorType,     auto_docstring, )   def get_factors(dividend: int) -> set[int]:     """     Calculate...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `get_max_res_without_distortion`

Occurrences: 2

Context: ...t.add(dividend // i)     return factors_set   def get_max_res_without_distortion(     image_size: tuple[int, int],     target_size...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `global_tiles`

Occurrences: 4

Context: ...        if ratio_h * ratio_w > 1:                 global_tiles = self.resize(                     stacked_images...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 2

Context: ...ils_fast import (     BaseImageProcessorFast,     group_images_by_shape,     reorder_images, ) from ...image_transforms i...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `grouped_aspect_ratios`

Occurrences: 3

Context: ...ng)         grouped_processed_images = {}         grouped_aspect_ratios = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `grouped_images`

Occurrences: 2

Context: ...process images by batch, grouped by shape         grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 3

Context: ...y batch, grouped by shape         grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `grouped_processed_images`

Occurrences: 4

Context: ...mages, disable_grouping=disable_grouping)         grouped_processed_images = {}         grouped_aspect_ratios = {}         f...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `image_mean`

Occurrences: 7

Context: ...):     resample = PILImageResampling.BILINEAR     image_mean = [0.5, 0.5, 0.5]     image_std = [0.5, 0.5, 0.5]...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils import BatchFeature from ...image_processing_util...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_processing_utils_fast import (     BaseImageProcessorFast,     group_im...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `image_size`

Occurrences: 13

Context: ...ors_set   def get_max_res_without_distortion(     image_size: tuple[int, int],     target_size: tuple[int, int...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `image_std`

Occurrences: 7

Context: ...ing.BILINEAR     image_mean = [0.5, 0.5, 0.5]     image_std = [0.5, 0.5, 0.5]     size = {"height": 336, "wid...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...up_images_by_shape,     reorder_images, ) from ...image_transforms import split_to_tiles from ...image_utils import ...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ......image_transforms import split_to_tiles from ...image_utils import ImageInput, PILImageResampling, SizeDict f...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `lru_cache`

Occurrences: 2

Context: ...lections import defaultdict from functools import lru_cache from typing import Optional, Union  import torch ...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `math`

Occurrences: 3

Context: ...t Image processor class for Got-OCR-2."""  import math from collections import defaultdict from functool...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `max_num_chunks`

Occurrences: 7

Context: ...u_cache(maxsize=1) def find_supported_resolutions(max_num_chunks: int, patch_size: SizeDict) -> torch.Tensor:     ...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `max_patches`

Occurrences: 6

Context: ...orKwargs(ImagesKwargs, total=False):     r"""     max_patches (`int`, *optional*, defaults to 16):         The ...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `max_upscaling_size`

Occurrences: 5

Context: ...pscaling, we might want to limit the upscaling to max_upscaling_size             max_upscaling_size = None if resize_t...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `new_height`

Occurrences: 3

Context: ...scale_h:         new_width = target_width         new_height = min(math.floor(original_height * scale_w), targ...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `new_size_without_distortion`

Occurrences: 5

Context: ...et_size while preserving aspect ratio             new_size_without_distortion = get_max_res_without_distortion(image_size, targ...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `new_target_height`

Occurrences: 2

Context: ...f max_upscaling_size is not None:                 new_target_height = min(max(image_size[0], max_upscaling_size), tar...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `new_target_width`

Occurrences: 2

Context: ..._upscaling_size), target_size[0])                 new_target_width = min(max(image_size[1], max_upscaling_size), tar...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `new_width`

Occurrences: 3

Context: ...riginal_height      if scale_w < scale_h:         new_width = target_width         new_height = min(math.floo...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...  `torch.Tensor`: The padded images.     """      num_channels = images.shape[1] if len(images.shape) == 4 else ...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `optimal_canvas`

Occurrences: 4

Context: ...28, 100352]) # [672, 224], [224, 448]             optimal_canvas = tensor([224, 448])     """      original_height...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `optimal_idx`

Occurrences: 2

Context: ...chosen_canvas[:, 0] * chosen_canvas[:, 1]         optimal_idx = torch.argmin(areas)         optimal_canvas = ch...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `original_height`

Occurrences: 5

Context: ...ze = [450, 1300])         (450, 338)     """      original_height, original_width = image_size     target_height, t...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `original_width`

Occurrences: 5

Context: ...         (450, 338)     """      original_height, original_width = image_size     target_height, target_width = ta...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `pad_to_best_fit`

Occurrences: 2

Context: ...tch_size))      return possible_resolutions   def pad_to_best_fit(     images: "torch.Tensor",     target_size: tup...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `padded_images`

Occurrences: 2

Context: ...th     paste_y_right = target_height - height     padded_images = F.pad(images, padding=[0, 0, paste_x_right, pas...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `paste_x_right`

Occurrences: 2

Context: ...    target_height, target_width = target_size     paste_x_right = target_width - width     paste_y_right = target...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `paste_y_right`

Occurrences: 2

Context: ...size     paste_x_right = target_width - width     paste_y_right = target_height - height     padded_images = F.pa...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `patch_size`

Occurrences: 14

Context: ...f find_supported_resolutions(max_num_chunks: int, patch_size: SizeDict) -> torch.Tensor:     """     Computes ...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...t         return BatchFeature(             data={"pixel_values": processed_images, "aspect_ratios": aspect_ratio...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `possible_resolutions`

Occurrences: 14

Context: ... the resolutions multiplied by the patch_size     possible_resolutions = []     for value in asp_dict.values():         ...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `preprocess`

Occurrences: 3

Context: ...overridden by the `max_patches` parameter in the `preprocess` method.     resize_to_max_canvas (`bool`, *optio...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `processed_images`

Occurrences: 14

Context: ...thout_distortion[1], 1)             )             processed_images = self.resize(                 stacked_images,   ...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ImageInput, PILImageResampling, SizeDict from ...processing_utils import ImagesKwargs, Unpack from ...utils import ...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `ratio_float`

Occurrences: 2

Context: ...    for height, width in _asp_ratios:             ratio_float = height / width             asp_dict[ratio_float...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `ratio_h`

Occurrences: 4

Context: ... image_mean, image_std             )              ratio_h, ratio_w = (                 target_size[0] // si...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `ratio_w`

Occurrences: 4

Context: ...an, image_std             )              ratio_h, ratio_w = (                 target_size[0] // size.height...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `reorder_images`

Occurrences: 3

Context: ...mageProcessorFast,     group_images_by_shape,     reorder_images, ) from ...image_transforms import split_to_tiles...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 3

Context: ...iled versions     @torch.compiler.disable     def rescale_and_normalize(         self,         images: "torch.Tensor",   ...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `rescale_factor`

Occurrences: 6

Context: ..."torch.Tensor",         do_rescale: bool,         rescale_factor: float,         do_normalize: bool,         image...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `resize_to_max_canvas`

Occurrences: 11

Context: ...int],     possible_resolutions: torch.Tensor,     resize_to_max_canvas: bool = False, ) -> tuple[int, int]:     """     ...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...        disable_grouping: Optional[bool],         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `scale_h`

Occurrences: 7

Context: ...      scale_w = target_width / original_width     scale_h = target_height / original_height      if scale_w...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `scale_w`

Occurrences: 7

Context: ...   target_height, target_width = target_size      scale_w = target_width / original_width     scale_h = tar...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `selected_scale`

Occurrences: 4

Context: ...> 0:         if resize_to_max_canvas:             selected_scale = torch.max(upscaling_options)         else:     ...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `smallest_rescale`

Occurrences: 1

Context: ...g_possible = tensor([1.1200, 1.1200])             smallest_rescale = tensor(1.1200)         So we pick the resolutio...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `split_to_tiles`

Occurrences: 2

Context: ...reorder_images, ) from ...image_transforms import split_to_tiles from ...image_utils import ImageInput, PILImageRe...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `stacked_images`

Occurrences: 5

Context: ...    grouped_aspect_ratios = {}         for shape, stacked_images in grouped_images.items():             image_size...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `target_height`

Occurrences: 6

Context: ... original_height, original_width = image_size     target_height, target_width = target_size      scale_w = target...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `target_heights`

Occurrences: 2

Context: ...# get all possible resolutions heights/widths     target_heights, target_widths = (         possible_resolutions[:...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `target_resolution`

Occurrences: 1

Context: ... resolution of the image (height, width).         target_resolution (tuple[int, int]): The desired resolution to fit ...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `target_size`

Occurrences: 15

Context: ..._distortion(     image_size: tuple[int, int],     target_size: tuple[int, int], ) -> tuple[int, int]:     """  ...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `target_size_without_distortion`

Occurrences: 2

Context: ..._upscaling_size), target_size[1])                 target_size_without_distortion = (new_target_height, new_target_width)          ...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `target_width`

Occurrences: 6

Context: ...t, original_width = image_size     target_height, target_width = target_size      scale_w = target_width / origi...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `target_widths`

Occurrences: 2

Context: ...le resolutions heights/widths     target_heights, target_widths = (         possible_resolutions[:, 0],         p...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...rocessed_images, "aspect_ratios": aspect_ratios}, tensor_type=return_tensors         )   __all__ = ["Llama4Imag...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `torch`

Occurrences: 25

Context: ..._cache from typing import Optional, Union  import torch from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ... typing import Optional, Union  import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ... defaultdict from functools import lru_cache from typing import Optional, Union  import torch from torchvi...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `upscaling_options`

Occurrences: 4

Context: ...    # filter only scales that allow upscaling     upscaling_options = scales[scales >= 1]     if len(upscaling_option...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `upscaling_possible`

Occurrences: 1

Context: ...)         Only one of the scales > 1:             upscaling_possible = tensor([1.1200, 1.1200])             smallest_r...

[View in documentation](image_processing_llama4_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...patches = 16     resize_to_max_canvas = False     valid_kwargs = Llama4ImageProcessorKwargs      def __init__(se...

[View in documentation](image_processing_llama4_fast.py_docs.md)

