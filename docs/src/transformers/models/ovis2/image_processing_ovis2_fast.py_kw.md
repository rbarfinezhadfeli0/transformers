# Keywords: image_processing_ovis2_fast.py

**File**: `src/transformers/models/ovis2/image_processing_ovis2_fast.py`
**Keywords extracted**: 79

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... from ...image_processing_utils_fast import (     BaseImageProcessorFast,     group_images_by_shape,     reorder_images, )...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `BatchFeature`

Occurrences: 4

Context: ...ional as F  from ...image_processing_utils import BatchFeature from ...image_processing_utils_fast import (     ...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ... (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_STD,     ImageInput,     PILImageResampling,     SizeDict, ) from ......

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 3

Context: ...dict]] = None,         interpolation: Optional["F.InterpolationMode"] = None,     ):         """         Crop the ima...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `Optional`

Occurrences: 8

Context: ...imitations under the License.  from typing import Optional, Union  import torch from torchvision.transforms....

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `Ovis2ImageProcessorFast`

Occurrences: 2

Context: ... get_optimal_tiled_canvas   @auto_docstring class Ovis2ImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `Ovis2ImageProcessorKwargs`

Occurrences: 3

Context: ..._docstring, ) from .image_processing_ovis2 import Ovis2ImageProcessorKwargs, get_min_tile_covering_grid, get_optimal_tiled_ca...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `SizeDict`

Occurrences: 4

Context: ..._STD,     ImageInput,     PILImageResampling,     SizeDict, ) from ...processing_utils import Unpack from .....

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...ng_utils import Unpack from ...utils import (     TensorType,     auto_docstring, ) from .image_processing_ovi...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...,     SizeDict, ) from ...processing_utils import Unpack from ...utils import (     TensorType,     auto_d...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...]          return processed_images, grid      def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...Unpack from ...utils import (     TensorType,     auto_docstring, ) from .image_processing_ovis2 import Ovis2Image...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...enter_crop:                 stacked_images = self.center_crop(stacked_images, crop_size)             # Fused re...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `covering_threshold`

Occurrences: 4

Context: ...     use_covering_area_grid: bool = True,         covering_threshold: float = 0.9,         patch_size: Optional[Union[...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `crop_image_to_patches`

Occurrences: 2

Context: ...urn super().preprocess(images, **kwargs)      def crop_image_to_patches(         self,         images: "torch.Tensor",   ...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `crop_size`

Occurrences: 2

Context: ...tionMode"],         do_center_crop: bool,         crop_size: SizeDict,         do_rescale: bool,         resc...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `crop_to_patches`

Occurrences: 3

Context: ...do_normalize = True     do_convert_rgb = True     crop_to_patches = False     min_patches = 1     max_patches = 12 ...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `default_to_square`

Occurrences: 1

Context: ..._STD     size = {"height": 384, "width": 384}     default_to_square = None     do_resize = True     do_rescale = True...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `disable_grouping`

Occurrences: 7

Context: ...std: Optional[Union[float, list[float]]],         disable_grouping: Optional[bool],         return_tensors: Optional...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `do_center_crop`

Occurrences: 2

Context: ...olation: Optional["F.InterpolationMode"],         do_center_crop: bool,         crop_size: SizeDict,         do_re...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `do_convert_rgb`

Occurrences: 1

Context: ...    do_rescale = True     do_normalize = True     do_convert_rgb = True     crop_to_patches = False     min_patche...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...ne     do_resize = True     do_rescale = True     do_normalize = True     do_convert_rgb = True     crop_to_patc...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...default_to_square = None     do_resize = True     do_rescale = True     do_normalize = True     do_convert_rgb...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `do_resize`

Occurrences: 4

Context: ...4, "width": 384}     default_to_square = None     do_resize = True     do_rescale = True     do_normalize = T...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `functional`

Occurrences: 1

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils import Batch...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `get_min_tile_covering_grid`

Occurrences: 2

Context: ...rocessing_ovis2 import Ovis2ImageProcessorKwargs, get_min_tile_covering_grid, get_optimal_tiled_canvas   @auto_docstring class...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `get_optimal_tiled_canvas`

Occurrences: 2

Context: ...ImageProcessorKwargs, get_min_tile_covering_grid, get_optimal_tiled_canvas   @auto_docstring class Ovis2ImageProcessorFast(B...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 4

Context: ...ils_fast import (     BaseImageProcessorFast,     group_images_by_shape,     reorder_images, ) from ...image_utils import...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `grouped_images`

Occurrences: 6

Context: ... crop_to_patches and max_patches > 1:             grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 7

Context: ... and max_patches > 1:             grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...t):     resample = PILImageResampling.BICUBIC     image_mean = OPENAI_CLIP_MEAN     image_std = OPENAI_CLIP_ST...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils import BatchFeature from ...image_processing_util...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_processing_utils_fast import (     BaseImageProcessorFast,     group_im...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...ing.BICUBIC     image_mean = OPENAI_CLIP_MEAN     image_std = OPENAI_CLIP_STD     size = {"height": 384, "wid...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...up_images_by_shape,     reorder_images, ) from ...image_utils import (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_ST...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `images_list`

Occurrences: 2

Context: ...ped_images_index)             images = [image for images_list in images for image in images_list]             g...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `max_image_tiles`

Occurrences: 1

Context: ...size_height,  # square patch size                 max_image_tiles=max_patches,                 covering_threshold=c...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `max_patches`

Occurrences: 8

Context: ...  crop_to_patches = False     min_patches = 1     max_patches = 12     use_covering_area_grid = True     valid_...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `min_patches`

Occurrences: 6

Context: ...onvert_rgb = True     crop_to_patches = False     min_patches = 1     max_patches = 12     use_covering_area_gr...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `num_blocks`

Occurrences: 2

Context: ...get_height = patch_size_height * num_rows         num_blocks = num_columns * num_rows          # resize the im...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `num_columns`

Occurrences: 7

Context: ... cover at least 90% of the image area             num_columns, num_rows = get_min_tile_covering_grid(          ...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `num_image`

Occurrences: 2

Context: ...: The list of cropped images.         """         num_image = images.shape[0]         patch_size_height, patc...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `num_rows`

Occurrences: 5

Context: ...st 90% of the image area             num_columns, num_rows = get_min_tile_covering_grid(                 (or...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `original_height`

Occurrences: 3

Context: ...dth = patch_size.height, patch_size.width         original_height, original_width = images.shape[-2:]          if u...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `original_width`

Occurrences: 3

Context: ...height, patch_size.width         original_height, original_width = images.shape[-2:]          if use_covering_area...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `patch_image`

Occurrences: 2

Context: ...      )             # split the image             patch_image = resized_image[..., box[1] : box[3], box[0] : bo...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `patch_size`

Occurrences: 7

Context: ...         covering_threshold: float = 0.9,         patch_size: Optional[Union[tuple, int, dict]] = None,       ...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `patch_size_height`

Occurrences: 6

Context: ...  """         num_image = images.shape[0]         patch_size_height, patch_size_width = patch_size.height, patch_size...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `patch_size_width`

Occurrences: 5

Context: ...mage = images.shape[0]         patch_size_height, patch_size_width = patch_size.height, patch_size.width         ori...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...ocessed_images         return BatchFeature(data={"pixel_values": processed_images, "grids": grids}, tensor_type=...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `preprocess`

Occurrences: 2

Context: ...ImageProcessorKwargs      @auto_docstring     def preprocess(self, images: ImageInput, **kwargs: Unpack[Ovis2I...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `processed_images`

Occurrences: 12

Context: ... )         # split the image into patches         processed_images = []         for i in range(num_blocks):         ...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 6

Context: ...s, disable_grouping=disable_grouping)             processed_images_grouped = {}             grids = {}             for shape...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...,     PILImageResampling,     SizeDict, ) from ...processing_utils import Unpack from ...utils import (     TensorTy...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `reorder_images`

Occurrences: 5

Context: ...mageProcessorFast,     group_images_by_shape,     reorder_images, ) from ...image_utils import (     OPENAI_CLIP_M...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...e and normalize             stacked_images = self.rescale_and_normalize(                 stacked_images, do_rescale, resc...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...size: SizeDict,         do_rescale: bool,         rescale_factor: float,         do_normalize: bool,         image...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `resized_image`

Occurrences: 2

Context: ...image so that each patch is of patch_size         resized_image = self.resize(             images, SizeDict(heigh...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `resized_images`

Occurrences: 2

Context: ...ed_images_grouped[shape] = stacked_images         resized_images = reorder_images(resized_images_grouped, grouped_...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `resized_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         resized_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...        disable_grouping: Optional[bool],         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `stacked_images`

Occurrences: 14

Context: ... {}             grids = {}             for shape, stacked_images in grouped_images.items():                 stacke...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `target_height`

Occurrences: 2

Context: ...et_width = patch_size_width * num_columns         target_height = patch_size_height * num_rows         num_blocks...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `target_patch_size`

Occurrences: 1

Context: ...original_height, original_width),                 target_patch_size=patch_size_height,  # square patch size          ...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `target_width`

Occurrences: 2

Context: ...  # calculate the target width and height         target_width = patch_size_width * num_columns         target_h...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...pixel_values": processed_images, "grids": grids}, tensor_type=return_tensors)   __all__ = ["Ovis2ImageProcessor...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `thumbnail_img`

Occurrences: 2

Context: ...       if len(processed_images) != 1:             thumbnail_img = self.resize(images, patch_size, interpolation=i...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `torch`

Occurrences: 6

Context: ...ense.  from typing import Optional, Union  import torch from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ... typing import Optional, Union  import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional, Union  import torch from torchvi...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `use_covering_area_grid`

Occurrences: 8

Context: ...alse     min_patches = 1     max_patches = 12     use_covering_area_grid = True     valid_kwargs = Ovis2ImageProcessorKwar...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...atches = 12     use_covering_area_grid = True     valid_kwargs = Ovis2ImageProcessorKwargs      @auto_docstring ...

[View in documentation](image_processing_ovis2_fast.py_docs.md)

