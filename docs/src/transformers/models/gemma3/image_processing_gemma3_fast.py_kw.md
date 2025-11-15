# Keywords: image_processing_gemma3_fast.py

**File**: `src/transformers/models/gemma3/image_processing_gemma3_fast.py`
**Keywords extracted**: 79

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... from ...image_processing_utils_fast import (     BaseImageProcessorFast,     BatchFeature,     group_images_by_shape,    ...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `BatchFeature`

Occurrences: 4

Context: ...ils_fast import (     BaseImageProcessorFast,     BatchFeature,     group_images_by_shape,     reorder_images, )...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `Gemma3ImageProcessorFast`

Occurrences: 2

Context: ...ging.get_logger(__name__)   @auto_docstring class Gemma3ImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `Gemma3ImageProcessorKwargs`

Occurrences: 4

Context: ...  logging, ) from .image_processing_gemma3 import Gemma3ImageProcessorKwargs   logger = logging.get_logger(__name__)   @auto_d...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `IMAGENET_STANDARD_MEAN`

Occurrences: 2

Context: ...     reorder_images, ) from ...image_utils import IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_STD, ImageInput, PILImageResam...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...rt IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_STD, ImageInput, PILImageResampling, SizeDict from ...processing_...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 1

Context: ...tional[float],         interpolation: Optional["F.InterpolationMode"],         do_rescale: bool,         rescale_fact...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `Optional`

Occurrences: 10

Context: ...  import itertools import math from typing import Optional, Union  import torch from torchvision.transforms....

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `SizeDict`

Occurrences: 2

Context: ...NET_STANDARD_STD, ImageInput, PILImageResampling, SizeDict from ...processing_utils import Unpack from ...ut...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...ng_utils import Unpack from ...utils import (     TensorType,     auto_docstring,     logging, ) from .image_p...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...ampling, SizeDict from ...processing_utils import Unpack from ...utils import (     TensorType,     auto_d...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...alid_kwargs = Gemma3ImageProcessorKwargs      def __init__(self, **kwargs: Unpack[Gemma3ImageProcessorKwargs...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...urn super().preprocess(images, **kwargs)      def _preprocess(         self,         images: list[list["torch.T...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `_process_images_for_pan_and_scan`

Occurrences: 2

Context: ...positions_h, crop_positions_w)         ]      def _process_images_for_pan_and_scan(         self,         images: list["torch.Tensor...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...Unpack from ...utils import (     TensorType,     auto_docstring,     logging, ) from .image_processing_gemma3 imp...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `crop_positions_h`

Occurrences: 2

Context: ...p_size_w * i for i in range(num_crops_w)]         crop_positions_h = [crop_size_h * i for i in range(num_crops_h)]  ...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `crop_positions_w`

Occurrences: 2

Context: ...can_min_crop_size:             return []          crop_positions_w = [crop_size_w * i for i in range(num_crops_w)]  ...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `crop_size`

Occurrences: 2

Context: ...ops close to the image aspect ratio and such that crop_size > min_crop_size.             num_crops_w = int(ma...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `crop_size_h`

Occurrences: 4

Context: ...e_w = int(math.ceil(width / num_crops_w))         crop_size_h = int(math.ceil(height / num_crops_h))          #...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `crop_size_w`

Occurrences: 4

Context: ...num_crops_h)             num_crops_w = 1          crop_size_w = int(math.ceil(width / num_crops_w))         cro...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `default_to_square`

Occurrences: 1

Context: ..._STD     size = {"height": 224, "width": 224}     default_to_square = True     do_convert_rgb = True     do_resize = ...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `disable_grouping`

Occurrences: 7

Context: ...std: Optional[Union[float, list[float]]],         disable_grouping: Optional[bool],         return_tensors: Optional...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `do_convert_rgb`

Occurrences: 1

Context: ...4, "width": 224}     default_to_square = True     do_convert_rgb = True     do_resize = True     do_rescale = True...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...ue     do_resize = True     do_rescale = True     do_normalize = True     do_pan_and_scan = None     pan_and_sca...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `do_pan_and_scan`

Occurrences: 7

Context: ...    do_rescale = True     do_normalize = True     do_pan_and_scan = None     pan_and_scan_min_crop_size = None     ...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...   do_convert_rgb = True     do_resize = True     do_rescale = True     do_normalize = True     do_pan_and_sca...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `do_resize`

Occurrences: 4

Context: ...lt_to_square = True     do_convert_rgb = True     do_resize = True     do_rescale = True     do_normalize = T...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `functional`

Occurrences: 1

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils_fast import ...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort Gemma3ImageProcessorKwargs   logger = logging.get_logger(__name__)   @auto_docstring class Gemma3ImageProc...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 4

Context: ...    BaseImageProcessorFast,     BatchFeature,     group_images_by_shape,     reorder_images, ) from ...image_utils import...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `grouped_image_patches`

Occurrences: 2

Context: ...cessed_image_patches_grouped = {}                 grouped_image_patches, grouped_image_patches_index = group_images_by_sh...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `grouped_image_patches_index`

Occurrences: 2

Context: ...ouped = {}                 grouped_image_patches, grouped_image_patches_index = group_images_by_shape(                     stac...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `grouped_images`

Occurrences: 4

Context: ...ouped = {}         num_crops_grouped = {}         grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 5

Context: ...   num_crops_grouped = {}         grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...):     resample = PILImageResampling.BILINEAR     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils_fast import (     BaseImageProcessorFast,     BatchFea...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...INEAR     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET_STANDARD_STD     size = {"height": 224...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...up_images_by_shape,     reorder_images, ) from ...image_utils import IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `images_list`

Occurrences: 2

Context: ...and_scan:             resized_images = [image for images_list in resized_images for image in images_list]      ...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `itertools`

Occurrences: 2

Context: ...Fast Image processor class for SigLIP."""  import itertools import math from typing import Optional, Union  i...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `math`

Occurrences: 7

Context: ...sor class for SigLIP."""  import itertools import math from typing import Optional, Union  import torch ...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `min_crop_size`

Occurrences: 2

Context: ... the image aspect ratio and such that crop_size > min_crop_size.             num_crops_w = int(math.floor(width /...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `num_crops`

Occurrences: 8

Context: ...and_scan_min_ratio_to_activate,         )         num_crops = [len(pas_images) for _ in images]         retur...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `num_crops_grouped`

Occurrences: 3

Context: ...ing         processed_images_grouped = {}         num_crops_grouped = {}         grouped_images, grouped_images_index...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `num_crops_h`

Occurrences: 10

Context: ..._and_scan_max_num_crops, num_crops_w)             num_crops_h = 1          # Portrait image.         else:     ...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `num_crops_w`

Occurrences: 10

Context: ... such that crop_size > min_crop_size.             num_crops_w = int(math.floor(width / height + 0.5))  # Half r...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `pan_and_scan_batched`

Occurrences: 2

Context: ...gs]):         super().__init__(**kwargs)      def pan_and_scan_batched(         self,         images: "torch.Tensor",   ...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `pan_and_scan_max_num_crops`

Occurrences: 13

Context: ... = None     pan_and_scan_min_crop_size = None     pan_and_scan_max_num_crops = None     pan_and_scan_min_ratio_to_activate = N...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `pan_and_scan_min_crop_size`

Occurrences: 12

Context: ...o_normalize = True     do_pan_and_scan = None     pan_and_scan_min_crop_size = None     pan_and_scan_max_num_crops = None     ...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `pan_and_scan_min_ratio_to_activate`

Occurrences: 11

Context: ... = None     pan_and_scan_max_num_crops = None     pan_and_scan_min_ratio_to_activate = None     valid_kwargs = Gemma3ImageProcessorKwa...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `pas_images`

Occurrences: 5

Context: ...scan_min_ratio_to_activate: float,     ):         pas_images = self.pan_and_scan_batched(             images=i...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...s         return BatchFeature(             data={"pixel_values": processed_images, "num_crops": num_crops}, tens...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `pos_h`

Occurrences: 3

Context: ...ops_h)]          return [             images[..., pos_h : pos_h + crop_size_h, pos_w : pos_w + crop_size_...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `pos_w`

Occurrences: 3

Context: ...         images[..., pos_h : pos_h + crop_size_h, pos_w : pos_w + crop_size_w]             for pos_h, pos...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `preprocess`

Occurrences: 2

Context: ...as_images, num_crops      @auto_docstring     def preprocess(         self,         images: ImageInput,       ...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `processed_image_patches`

Occurrences: 2

Context: ...ed[shape] = stacked_image_patches                 processed_image_patches = reorder_images(processed_image_patches_grouped,...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `processed_image_patches_grouped`

Occurrences: 3

Context: ...her and cropped patches together)                 processed_image_patches_grouped = {}                 grouped_image_patches, group...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `processed_images`

Occurrences: 5

Context: ...d_images_grouped[shape] = stacked_images          processed_images = reorder_images(processed_images_grouped, groupe...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 6

Context: ...oup images by size for batched processing         processed_images_grouped = {}         num_crops_grouped = {}         group...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ImageInput, PILImageResampling, SizeDict from ...processing_utils import Unpack from ...utils import (     TensorTy...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `reorder_images`

Occurrences: 5

Context: ...     BatchFeature,     group_images_by_shape,     reorder_images, ) from ...image_utils import IMAGENET_STANDARD_M...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...e and normalize             stacked_images = self.rescale_and_normalize(                 stacked_images, do_rescale, resc...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...polationMode"],         do_rescale: bool,         rescale_factor: float,         do_normalize: bool,         image...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `resized_images`

Occurrences: 4

Context: ...es_grouped[shape_images] = stacked_images         resized_images = reorder_images(processed_images_grouped, groupe...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...        disable_grouping: Optional[bool],         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `shape_images`

Occurrences: 3

Context: ...s, disable_grouping=disable_grouping)         for shape_images, stacked_images in grouped_images.items():       ...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `stacked_image_patches`

Occurrences: 4

Context: ...ping                 )                 for shape, stacked_image_patches in grouped_image_patches.items():                ...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `stacked_images`

Occurrences: 14

Context: ...uping=disable_grouping)         for shape_images, stacked_images in grouped_images.items():             if do_pan_...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...lues": processed_images, "num_crops": num_crops}, tensor_type=return_tensors         )   __all__ = ["Gemma3Imag...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `torch`

Occurrences: 7

Context: ...t math from typing import Optional, Union  import torch from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ... typing import Optional, Union  import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...for SigLIP."""  import itertools import math from typing import Optional, Union  import torch from torchvi...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...    pan_and_scan_min_ratio_to_activate = None     valid_kwargs = Gemma3ImageProcessorKwargs      def __init__(se...

[View in documentation](image_processing_gemma3_fast.py_docs.md)

