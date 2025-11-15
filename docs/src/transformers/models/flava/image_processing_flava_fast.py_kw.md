# Keywords: image_processing_flava_fast.py

**File**: `src/transformers/models/flava/image_processing_flava_fast.py`
**Keywords extracted**: 113

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... from ...image_processing_utils_fast import (     BaseImageProcessorFast,     BatchFeature,     get_size_dict, ) from ...i...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `BatchFeature`

Occurrences: 4

Context: ...ils_fast import (     BaseImageProcessorFast,     BatchFeature,     get_size_dict, ) from ...image_transforms im...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `ChannelDimension`

Occurrences: 3

Context: ... get_size_dict, ) from ...image_transforms import ChannelDimension, group_images_by_shape, reorder_images from ...im...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `FlavaImageProcessor`

Occurrences: 1

Context: ...         created using from_dict and kwargs e.g. `FlavaImageProcessor.from_pretrained(checkpoint, codebook_size=600)`  ...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `FlavaImageProcessorFast`

Occurrences: 2

Context: ...elta          return mask   @auto_docstring class FlavaImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `FlavaImageProcessorKwargs`

Occurrences: 4

Context: ...,     FLAVA_IMAGE_STD,     LOGIT_LAPLACE_EPS,     FlavaImageProcessorKwargs, )   class FlavaMaskingGenerator:     def __init_...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `FlavaMaskingGenerator`

Occurrences: 3

Context: ...ACE_EPS,     FlavaImageProcessorKwargs, )   class FlavaMaskingGenerator:     def __init__(         self,         input_si...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ..._shape, reorder_images from ...image_utils import ImageInput, PILImageResampling, SizeDict, pil_torch_interpol...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 3

Context: ...ize: SizeDict,         interpolation: Optional["F.InterpolationMode"],         do_center_crop: bool,         crop_siz...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `MaskingGenerator`

Occurrences: 1

Context: ...io))      def __repr__(self):         repr_str = "MaskingGenerator(%d, %d -> [%d ~ %d], max = %d, %.3f ~ %.3f)" % ( ...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `SizeDict`

Occurrences: 15

Context: ...mage_utils import ImageInput, PILImageResampling, SizeDict, pil_torch_interpolation_mapping from ...processi...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `TensorType`

Occurrences: 3

Context: ...ng_utils import Unpack from ...utils import (     TensorType,     auto_docstring, ) from .image_processing_fla...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...Checking PILImageResampling will fail with error `TypeError: isinstance() arg 2 must be a type or tuple of ty...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...rpolation_mapping from ...processing_utils import Unpack from ...utils import (     TensorType,     auto_d...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...              break         return delta      def __call__(self):         mask = torch.zeros(self.get_shape(...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...rKwargs, )   class FlavaMaskingGenerator:     def __init__(         self,         input_size: Union[int, tup...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `__repr__`

Occurrences: 1

Context: ..., math.log(mask_group_max_aspect_ratio))      def __repr__(self):         repr_str = "MaskingGenerator(%d, %...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `_further_process_kwargs`

Occurrences: 1

Context: ...LAPLACE_EPS) * image + LOGIT_LAPLACE_EPS      def _further_process_kwargs(         self,         size: Optional[SizeDict] =...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `_mask`

Occurrences: 2

Context: ...:         return self.height, self.width      def _mask(self, mask, max_mask_patches):         delta = 0 ...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ..._images          return processed_images      def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `_preprocess_image`

Occurrences: 3

Context: ...esample         )          return kwargs      def _preprocess_image(         self,         images: list["torch.Tensor...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `aspect_ratio`

Occurrences: 3

Context: ..._group_min_patches, max_mask_patches)             aspect_ratio = math.exp(random.uniform(*self.log_aspect_ratio)...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...Unpack from ...utils import (     TensorType,     auto_docstring, ) from .image_processing_flava import (     FLAV...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `bool_masked_pos`

Occurrences: 1

Context: ...0) if return_tensors else masks             data["bool_masked_pos"] = masks          return BatchFeature(data=data,...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...enter_crop:                 stacked_images = self.center_crop(stacked_images, crop_size)             # Fused re...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `codebook_crop_size`

Occurrences: 13

Context: ...ng.BICUBIC     codebook_do_center_crop = True     codebook_crop_size = {"height": 112, "width": 112}     codebook_do_r...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `codebook_do_center_crop`

Occurrences: 3

Context: ...odebook_resample = PILImageResampling.BICUBIC     codebook_do_center_crop = True     codebook_crop_size = {"height": 112, "...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `codebook_do_map_pixels`

Occurrences: 3

Context: ... = True     codebook_rescale_factor = 1 / 255     codebook_do_map_pixels = True     codebook_do_normalize = True     codeb...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `codebook_do_normalize`

Occurrences: 3

Context: ...r = 1 / 255     codebook_do_map_pixels = True     codebook_do_normalize = True     codebook_image_mean = FLAVA_CODEBOOK_M...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `codebook_do_rescale`

Occurrences: 3

Context: ...ook_crop_size = {"height": 112, "width": 112}     codebook_do_rescale = True     codebook_rescale_factor = 1 / 255     ...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `codebook_do_resize`

Occurrences: 3

Context: ...ted params     return_codebook_pixels = False     codebook_do_resize = True     codebook_size = {"height": 112, "width...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `codebook_image_mean`

Occurrences: 9

Context: ...ixels = True     codebook_do_normalize = True     codebook_image_mean = FLAVA_CODEBOOK_MEAN     codebook_image_std = FL...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `codebook_image_std`

Occurrences: 9

Context: ...    codebook_image_mean = FLAVA_CODEBOOK_MEAN     codebook_image_std = FLAVA_CODEBOOK_STD     valid_kwargs = FlavaImag...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `codebook_interpolation`

Occurrences: 3

Context: ...args["data_format"] = data_format         kwargs["codebook_interpolation"] = (             pil_torch_interpolation_mapping...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `codebook_pixel_values`

Occurrences: 1

Context: ...s=return_tensors,             )             data["codebook_pixel_values"] = codebook_processed_images          if return_...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `codebook_processed_images`

Occurrences: 2

Context: ...}          if return_codebook_pixels:             codebook_processed_images = self._preprocess_image(                 images=...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `codebook_resample`

Occurrences: 5

Context: ...ch Tensor. Use BICUBIC as closest alternative     codebook_resample = PILImageResampling.BICUBIC     codebook_do_cent...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `codebook_rescale_factor`

Occurrences: 3

Context: ... "width": 112}     codebook_do_rescale = True     codebook_rescale_factor = 1 / 255     codebook_do_map_pixels = True     c...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `codebook_size`

Occurrences: 13

Context: ..._pixels = False     codebook_do_resize = True     codebook_size = {"height": 112, "width": 112}     # LANCZOS res...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `crop_size`

Occurrences: 14

Context: ..._STD     size = {"height": 224, "width": 224}     crop_size = {"height": 224, "width": 224}     do_resize = T...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `data_format`

Occurrences: 5

Context: ...ple: Optional[PILImageResampling] = None,         data_format: Optional[ChannelDimension] = None,         **kwa...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `default_to_square`

Occurrences: 5

Context: ...    crop_size: Optional[SizeDict] = None,         default_to_square: Optional[bool] = None,         image_mean: Optio...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `disable_grouping`

Occurrences: 10

Context: ...std: Optional[Union[float, list[float]]],         disable_grouping: Optional[bool],         return_tensors: Optional...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `do_center_crop`

Occurrences: 7

Context: ...ght": 224, "width": 224}     do_resize = True     do_center_crop = True     do_rescale = True     do_normalize = T...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `do_map_pixels`

Occurrences: 4

Context: ...actor: float,         do_normalize: bool,         do_map_pixels: bool,         image_mean: Optional[Union[float, ...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `do_normalize`

Occurrences: 7

Context: ...  do_center_crop = True     do_rescale = True     do_normalize = True      # Mask related params     return_imag...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `do_rescale`

Occurrences: 7

Context: ...   do_resize = True     do_center_crop = True     do_rescale = True     do_normalize = True      # Mask relate...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `do_resize`

Occurrences: 8

Context: ...    crop_size = {"height": 224, "width": 224}     do_resize = True     do_center_crop = True     do_rescale =...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `from_dict`

Occurrences: 4

Context: ...ocess(images, **kwargs)      @classmethod     def from_dict(cls, image_processor_dict: dict[str, Any], **kwar...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...ng from_dict and kwargs e.g. `FlavaImageProcessor.from_pretrained(checkpoint, codebook_size=600)`         """      ...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `functional`

Occurrences: 1

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils_fast import ...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `functools`

Occurrences: 1

Context: ...ass for Flava."""  import math import random from functools import lru_cache from typing import Any, Optional...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `get_shape`

Occurrences: 2

Context: ...io[1],         )         return repr_str      def get_shape(self):         return self.height, self.width    ...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `get_size_dict`

Occurrences: 5

Context: ...    BaseImageProcessorFast,     BatchFeature,     get_size_dict, ) from ...image_transforms import ChannelDimensi...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 3

Context: ...from ...image_transforms import ChannelDimension, group_images_by_shape, reorder_images from ...image_utils import ImageI...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `grouped_images`

Occurrences: 4

Context: ...Group images by size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 4

Context: ...size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `image_mean`

Occurrences: 13

Context: ...t):     resample = PILImageResampling.BICUBIC     image_mean = FLAVA_IMAGE_MEAN     image_std = FLAVA_IMAGE_ST...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `image_processing_flava`

Occurrences: 1

Context: ...ort (     TensorType,     auto_docstring, ) from .image_processing_flava import (     FLAVA_CODEBOOK_MEAN,     FLAVA_CODEB...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils_fast import (     BaseImageProcessorFast,     BatchFea...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `image_processor_dict`

Occurrences: 6

Context: ...*kwargs)      @classmethod     def from_dict(cls, image_processor_dict: dict[str, Any], **kwargs):         """         O...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `image_std`

Occurrences: 13

Context: ...ing.BICUBIC     image_mean = FLAVA_IMAGE_MEAN     image_std = FLAVA_IMAGE_STD     size = {"height": 224, "wid...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...t,     BatchFeature,     get_size_dict, ) from ...image_transforms import ChannelDimension, group_images_by_shape, r...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...on, group_images_by_shape, reorder_images from ...image_utils import ImageInput, PILImageResampling, SizeDict, ...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `input_size`

Occurrences: 6

Context: ...enerator:     def __init__(         self,         input_size: Union[int, tuple[int, int]] = 14,         total_...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `input_size_patches`

Occurrences: 6

Context: ... related params     return_image_mask = False     input_size_patches = 14     total_mask_patches = 75     mask_group_m...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `log_aspect_ratio`

Occurrences: 4

Context: ...o or 1 / mask_group_min_aspect_ratio         self.log_aspect_ratio = (math.log(mask_group_min_aspect_ratio), math.lo...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `lru_cache`

Occurrences: 2

Context: ...  import math import random from functools import lru_cache from typing import Any, Optional, Union  import t...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `map_pixels`

Occurrences: 2

Context: ...o=mask_group_max_aspect_ratio,         )      def map_pixels(self, image: "torch.Tensor") -> "torch.Tensor":  ...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `mask_count`

Occurrences: 4

Context: ....zeros(self.get_shape(), dtype=torch.int)         mask_count = 0         while mask_count < self.total_mask_pa...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `mask_generator`

Occurrences: 2

Context: ...images          if return_image_mask:             mask_generator = self.masking_generator(                 input_s...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `mask_group_max_aspect_ratio`

Occurrences: 11

Context: ..._min_aspect_ratio: Optional[float] = 0.3,         mask_group_max_aspect_ratio: Optional[float] = None,     ):         if not is...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `mask_group_max_patches`

Occurrences: 13

Context: ...14,         total_mask_patches: int = 75,         mask_group_max_patches: Optional[int] = None,         mask_group_min_pat...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `mask_group_min_aspect_ratio`

Occurrences: 10

Context: ...        mask_group_min_patches: int = 16,         mask_group_min_aspect_ratio: Optional[float] = 0.3,         mask_group_max_as...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `mask_group_min_patches`

Occurrences: 12

Context: ..._group_max_patches: Optional[int] = None,         mask_group_min_patches: int = 16,         mask_group_min_aspect_ratio: O...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `masking_generator`

Occurrences: 2

Context: ...processor_dict, **kwargs)      @lru_cache     def masking_generator(         self,         input_size_patches,       ...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `math`

Occurrences: 6

Context: ..."Fast Image processor class for Flava."""  import math import random from functools import lru_cache fro...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `max_mask_patches`

Occurrences: 7

Context: ...elf.height, self.width      def _mask(self, mask, max_mask_patches):         delta = 0         for _attempt in range...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `num_masked`

Occurrences: 2

Context: ...m.randint(0, self.width - width)                  num_masked = mask[top : top + height, left : left + width].s...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `num_patches`

Occurrences: 1

Context: ...elf.height, self.width = input_size          self.num_patches = self.height * self.width         self.total_mas...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `param_name`

Occurrences: 2

Context: ...  crop_size = SizeDict(**get_size_dict(crop_size, param_name="crop_size"))         if isinstance(image_mean, l...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `pil_torch_interpolation_mapping`

Occurrences: 3

Context: ... import ImageInput, PILImageResampling, SizeDict, pil_torch_interpolation_mapping from ...processing_utils import Unpack from ...ut...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ..._tensors,         )         data = {             "pixel_values": processed_images,         }          if return_...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `preprocess`

Occurrences: 2

Context: ...).__init__(**kwargs)      @auto_docstring     def preprocess(self, images: ImageInput, **kwargs: Unpack[FlavaI...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `processed_images`

Occurrences: 7

Context: ...d_images_grouped[shape] = stacked_images          processed_images = reorder_images(processed_images_grouped, groupe...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         processed_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...SizeDict, pil_torch_interpolation_mapping from ...processing_utils import Unpack from ...utils import (     TensorTy...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `random`

Occurrences: 5

Context: ...processor class for Flava."""  import math import random from functools import lru_cache from typing impor...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `reorder_images`

Occurrences: 3

Context: ...s import ChannelDimension, group_images_by_shape, reorder_images from ...image_utils import ImageInput, PILImageRe...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `repr_str`

Occurrences: 2

Context: ...x_aspect_ratio))      def __repr__(self):         repr_str = "MaskingGenerator(%d, %d -> [%d ~ %d], max = %d...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...e and normalize             stacked_images = self.rescale_and_normalize(                 stacked_images, do_rescale, resc...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `rescale_factor`

Occurrences: 6

Context: ...size: SizeDict,         do_rescale: bool,         rescale_factor: float,         do_normalize: bool,         do_ma...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `resized_images`

Occurrences: 2

Context: ...ed_images_grouped[shape] = stacked_images         resized_images = reorder_images(resized_images_grouped, grouped_...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `resized_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         resized_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `return_codebook_pixels`

Occurrences: 3

Context: ...ct_ratio = None     # Codebook related params     return_codebook_pixels = False     codebook_do_resize = True     codeboo...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `return_image_mask`

Occurrences: 3

Context: ...o_normalize = True      # Mask related params     return_image_mask = False     input_size_patches = 14     total_mas...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `return_tensors`

Occurrences: 9

Context: ...        disable_grouping: Optional[bool],         return_tensors: Optional[Union[str, TensorType]],     ) -> "torc...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `stacked_images`

Occurrences: 12

Context: ...   resized_images_grouped = {}         for shape, stacked_images in grouped_images.items():             if do_resi...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `target_area`

Occurrences: 3

Context: ... 0         for _attempt in range(10):             target_area = random.uniform(self.mask_group_min_patches, max...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...] = masks          return BatchFeature(data=data, tensor_type=return_tensors)   __all__ = ["FlavaImageProcessor...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `torch`

Occurrences: 12

Context: ...e from typing import Any, Optional, Union  import torch from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ...ng import Any, Optional, Union  import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `total_mask_patches`

Occurrences: 14

Context: ...t_size: Union[int, tuple[int, int]] = 14,         total_mask_patches: int = 75,         mask_group_max_patches: Option...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport random from functools import lru_cache from typing import Any, Optional, Union  import torch from to...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...N     codebook_image_std = FLAVA_CODEBOOK_STD     valid_kwargs = FlavaImageProcessorKwargs      def __init__(sel...

[View in documentation](image_processing_flava_fast.py_docs.md)

### `zeros_pos`

Occurrences: 3

Context: ...m_masked <= max_mask_patches:                     zeros_pos = mask[top : top + height, left : left + width] =...

[View in documentation](image_processing_flava_fast.py_docs.md)

