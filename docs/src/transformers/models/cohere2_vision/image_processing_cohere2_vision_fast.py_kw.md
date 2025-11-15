# Keywords: image_processing_cohere2_vision_fast.py

**File**: `src/transformers/models/cohere2_vision/image_processing_cohere2_vision_fast.py`
**Keywords extracted**: 94

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ...eature from ...image_processing_utils_fast import BaseImageProcessorFast, group_images_by_shape, reorder_images from ...im...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `BatchFeature`

Occurrences: 4

Context: ...ional as F  from ...image_processing_utils import BatchFeature from ...image_processing_utils_fast import BaseIm...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `Cohere2VisionFastImageProcessorKwargs`

Occurrences: 4

Context: .....utils import TensorType, auto_docstring   class Cohere2VisionFastImageProcessorKwargs(ImagesKwargs, total=False):     """     crop_to_p...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `Cohere2VisionImageProcessorFast`

Occurrences: 2

Context: ...le)]     return best_grid   @auto_docstring class Cohere2VisionImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...e_utils import OPENAI_CLIP_MEAN, OPENAI_CLIP_STD, ImageInput, PILImageResampling, SizeDict from ...processing_...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...ampling, SizeDict from ...processing_utils import ImagesKwargs, Unpack from ...utils import TensorType, auto_doc...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 2

Context: ...dict]] = None,         interpolation: Optional["F.InterpolationMode"] = None,     ):         """         Crop the ima...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `OPENAI_CLIP_MEAN`

Occurrences: 2

Context: ..._shape, reorder_images from ...image_utils import OPENAI_CLIP_MEAN, OPENAI_CLIP_STD, ImageInput, PILImageResampling,...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `Optional`

Occurrences: 8

Context: ...rom functools import lru_cache from typing import Optional, Union  import numpy as np import torch from torc...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `SizeDict`

Occurrences: 4

Context: ... OPENAI_CLIP_STD, ImageInput, PILImageResampling, SizeDict from ...processing_utils import ImagesKwargs, Unp...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ... import ImagesKwargs, Unpack from ...utils import TensorType, auto_docstring   class Cohere2VisionFastImagePro...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ImageProcessorKwargs     patch_size = 16      def __init__(self, **kwargs: Unpack[Cohere2VisionFastImageProc...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...guous()          return processed_images      def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `aspect_ratios`

Occurrences: 3

Context: ... 4), (2, 1), (2, 2), (3, 1), (4, 1)]      """     aspect_ratios = []     for width in range(1, max_image_tiles + ...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...esKwargs, Unpack from ...utils import TensorType, auto_docstring   class Cohere2VisionFastImageProcessorKwargs(Ima...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `best_grid`

Occurrences: 3

Context: ...try to minimize the amount of downscaling         best_grid = possible_resolutions[np.argmax(required_scale)]...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `candidate_resolutions`

Occurrences: 2

Context: ...idth = target_tile_size  # (height == width)      candidate_resolutions = np.array(possible_resolutions) * patch_size_hei...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...enter_crop:                 stacked_images = self.center_crop(stacked_images, crop_size)             # Fused re...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `crop_image_to_patches`

Occurrences: 2

Context: ...urn super().preprocess(images, **kwargs)      def crop_image_to_patches(         self,         images: "torch.Tensor",   ...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `crop_size`

Occurrences: 2

Context: ...tionMode"],         do_center_crop: bool,         crop_size: SizeDict,         do_rescale: bool,         resc...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `crop_to_patches`

Occurrences: 12

Context: ...sorKwargs(ImagesKwargs, total=False):     """     crop_to_patches (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `disable_grouping`

Occurrences: 7

Context: ...std: Optional[Union[float, list[float]]],         disable_grouping: Optional[bool],         return_tensors: Optional...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `do_center_crop`

Occurrences: 2

Context: ...olation: Optional["F.InterpolationMode"],         do_center_crop: bool,         crop_size: SizeDict,         do_re...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `do_convert_rgb`

Occurrences: 1

Context: ...    do_rescale = True     do_normalize = True     do_convert_rgb = True     crop_to_patches = True     min_patches...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...2}     do_resize = True     do_rescale = True     do_normalize = True     do_convert_rgb = True     crop_to_patc...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...ght": 512, "width": 512}     do_resize = True     do_rescale = True     do_normalize = True     do_convert_rgb...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `do_resize`

Occurrences: 4

Context: ..._STD     size = {"height": 512, "width": 512}     do_resize = True     do_rescale = True     do_normalize = T...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `functional`

Occurrences: 1

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils import Batch...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `functools`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from functools import lru_cache from typing import Optional, Uni...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `get_all_supported_aspect_ratios`

Occurrences: 3

Context: ...    max_patches: int   @lru_cache(maxsize=10) def get_all_supported_aspect_ratios(max_image_tiles: int) -> list[tuple[int, int]]:  ...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `get_number_of_image_patches`

Occurrences: 1

Context: ...s}, tensor_type=return_tensors         )      def get_number_of_image_patches(self, height: int, width: int, images_kwargs=None...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `get_optimal_tiled_canvas`

Occurrences: 3

Context: ...d((width, height))     return aspect_ratios   def get_optimal_tiled_canvas(     original_image_size: tuple[int, int],     ta...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 4

Context: ...cessing_utils_fast import BaseImageProcessorFast, group_images_by_shape, reorder_images from ...image_utils import OPENAI...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `grouped_images`

Occurrences: 6

Context: ...hFeature:         if crop_to_patches:             grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 7

Context: ...  if crop_to_patches:             grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `image_height`

Occurrences: 2

Context: ...sible_resolutions, key=lambda x: x[0] * x[1])     image_height, image_width = original_image_size     patch_size...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...t):     resample = PILImageResampling.BICUBIC     image_mean = OPENAI_CLIP_MEAN     image_std = OPENAI_CLIP_ST...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils import BatchFeature from ...image_processing_util...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_processing_utils_fast import BaseImageProcessorFast, group_images_by_sh...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...ing.BICUBIC     image_mean = OPENAI_CLIP_MEAN     image_std = OPENAI_CLIP_STD     size = {"height": 512, "wid...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...st, group_images_by_shape, reorder_images from ...image_utils import OPENAI_CLIP_MEAN, OPENAI_CLIP_STD, ImageIn...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `image_width`

Occurrences: 2

Context: ...ons, key=lambda x: x[0] * x[1])     image_height, image_width = original_image_size     patch_size_height, patc...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `images_kwargs`

Occurrences: 6

Context: ...r_of_image_patches(self, height: int, width: int, images_kwargs=None):         """         A utility that returns...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `images_list`

Occurrences: 2

Context: ...ped_images_index)             images = [image for images_list in images for image in images_list]             n...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `lru_cache`

Occurrences: 2

Context: ...tations under the License.  from functools import lru_cache from typing import Optional, Union  import numpy ...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `max_image_tiles`

Occurrences: 7

Context: ...e(maxsize=10) def get_all_supported_aspect_ratios(max_image_tiles: int) -> list[tuple[int, int]]:     """     Compu...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `max_patches`

Occurrences: 14

Context: ...atches` parameter in the `preprocess` method.     max_patches (`int`, *optional*, defaults to 12):         The ...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `min_image_tiles`

Occurrences: 1

Context: ... int],     target_tile_size: tuple[int, int],     min_image_tiles: int,     max_image_tiles: int, ) -> tuple[int, i...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `min_patches`

Occurrences: 13

Context: ...parameter in the         `preprocess` method.     min_patches (`int`, *optional*, defaults to 1):         The m...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `n_resolutions`

Occurrences: 1

Context: ....min(required_scales, axis=-1, keepdims=True)  # [n_resolutions, 1]     if np.all(required_scale < 1):         # ...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `num_blocks`

Occurrences: 2

Context: ...get_height = patch_size_height * num_rows         num_blocks = num_columns * num_rows          # resize the im...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `num_columns`

Occurrences: 8

Context: ...nd the closest aspect ratio to the target         num_columns, num_rows = get_optimal_tiled_canvas(            ...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `num_patches`

Occurrences: 10

Context: ...        processed_images_grouped = {}             num_patches = {}             for shape, stacked_images in gro...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `num_rows`

Occurrences: 6

Context: ...t aspect ratio to the target         num_columns, num_rows = get_optimal_tiled_canvas(             (original...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `numpy`

Occurrences: 1

Context: ..._cache from typing import Optional, Union  import numpy as np import torch from torchvision.transforms.v2...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `original_height`

Occurrences: 2

Context: ...dth = patch_size.height, patch_size.width         original_height, original_width = images.shape[-2:]         # fin...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `original_image_size`

Occurrences: 2

Context: ...aspect_ratios   def get_optimal_tiled_canvas(     original_image_size: tuple[int, int],     target_tile_size: tuple[int...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `original_size`

Occurrences: 2

Context: ...ray(possible_resolutions) * patch_size_height     original_size = np.stack([image_height, image_width])     requi...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `original_width`

Occurrences: 2

Context: ...height, patch_size.width         original_height, original_width = images.shape[-2:]         # find the closest as...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `patch_image`

Occurrences: 2

Context: ...      )             # split the image             patch_image = resized_image[..., box[1] : box[3], box[0] : bo...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `patch_size`

Occurrences: 12

Context: ...wargs = Cohere2VisionFastImageProcessorKwargs     patch_size = 16      def __init__(self, **kwargs: Unpack[Coh...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `patch_size_height`

Occurrences: 7

Context: ...age_height, image_width = original_image_size     patch_size_height, patch_size_width = target_tile_size  # (height =...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `patch_size_width`

Occurrences: 6

Context: ...idth = original_image_size     patch_size_height, patch_size_width = target_tile_size  # (height == width)      cand...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...          return BatchFeature(             data={"pixel_values": processed_images, "num_patches": num_patches}, ...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `possible_resolutions`

Occurrences: 6

Context: ...  max_image_tiles: int, ) -> tuple[int, int]:     possible_resolutions = get_all_supported_aspect_ratios(max_image_tiles...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `preprocess`

Occurrences: 5

Context: ...y the `crop_to_patches` parameter in the         `preprocess` method.     min_patches (`int`, *optional*, defa...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `processed_images`

Occurrences: 12

Context: ... )         # split the image into patches         processed_images = []         for i in range(num_blocks):         ...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 6

Context: ...s, disable_grouping=disable_grouping)             processed_images_grouped = {}             num_patches = {}             for...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ImageInput, PILImageResampling, SizeDict from ...processing_utils import ImagesKwargs, Unpack from ...utils import ...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `reorder_images`

Occurrences: 5

Context: ...rt BaseImageProcessorFast, group_images_by_shape, reorder_images from ...image_utils import OPENAI_CLIP_MEAN, OPEN...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `required_scale`

Occurrences: 7

Context: ...cales = candidate_resolutions / original_size     required_scale = np.min(required_scales, axis=-1, keepdims=True)...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `required_scales`

Occurrences: 2

Context: ..._size = np.stack([image_height, image_width])     required_scales = candidate_resolutions / original_size     requi...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...e and normalize             stacked_images = self.rescale_and_normalize(                 stacked_images, do_rescale, resc...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...size: SizeDict,         do_rescale: bool,         rescale_factor: float,         do_normalize: bool,         image...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `resized_image`

Occurrences: 2

Context: ...image so that each patch is of patch_size         resized_image = self.resize(             images, SizeDict(heigh...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `resized_images`

Occurrences: 2

Context: ...ed_images_grouped[shape] = stacked_images         resized_images = reorder_images(resized_images_grouped, grouped_...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `resized_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         resized_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...        disable_grouping: Optional[bool],         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `stacked_images`

Occurrences: 16

Context: ...          num_patches = {}             for shape, stacked_images in grouped_images.items():                 stacke...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `target_height`

Occurrences: 2

Context: ...et_width = patch_size_width * num_columns         target_height = patch_size_height * num_rows         num_blocks...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `target_tile_size`

Occurrences: 2

Context: ...as(     original_image_size: tuple[int, int],     target_tile_size: tuple[int, int],     min_image_tiles: int,     m...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `target_width`

Occurrences: 2

Context: ...  # calculate the target width and height         target_width = patch_size_width * num_columns         target_h...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...": processed_images, "num_patches": num_patches}, tensor_type=return_tensors         )      def get_number_of_i...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `thumbnail_img`

Occurrences: 2

Context: ...bnail and len(processed_images) != 1:             thumbnail_img = self.resize(images, patch_size, interpolation=i...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `torch`

Occurrences: 6

Context: ...import Optional, Union  import numpy as np import torch from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ...onal, Union  import numpy as np import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...he License.  from functools import lru_cache from typing import Optional, Union  import numpy as np import...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `use_thumbnail`

Occurrences: 3

Context: ...n_patches: int,         max_patches: int,         use_thumbnail: bool = True,         patch_size: Optional[Union[...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...True     min_patches = 1     max_patches = 12     valid_kwargs = Cohere2VisionFastImageProcessorKwargs     patch...

[View in documentation](image_processing_cohere2_vision_fast.py_docs.md)

