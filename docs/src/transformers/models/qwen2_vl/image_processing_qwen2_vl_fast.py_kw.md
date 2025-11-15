# Keywords: image_processing_qwen2_vl_fast.py

**File**: `src/transformers/models/qwen2_vl/image_processing_qwen2_vl_fast.py`
**Keywords extracted**: 83

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... from ...image_processing_utils_fast import (     BaseImageProcessorFast,     group_images_by_shape,     reorder_images, )...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `BatchFeature`

Occurrences: 5

Context: ...ional as F  from ...image_processing_utils import BatchFeature from ...image_processing_utils_fast import (     ...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `ChannelDimension`

Occurrences: 2

Context: ... (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     Size...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...pyright 2025 The Qwen team, Alibaba Group and the HuggingFace Inc. team. All rights reserved. # # This code is ...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ...N,     OPENAI_CLIP_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     SizeDict, ) from ......

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 1

Context: ...ize: SizeDict,         interpolation: Optional["F.InterpolationMode"],         do_rescale: bool,         rescale_fact...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `Optional`

Occurrences: 10

Context: ...cessor class for Qwen2-VL."""  from typing import Optional, Union  import torch from torchvision.transforms....

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `Qwen2VLImageProcessorFast`

Occurrences: 2

Context: ...ging.get_logger(__name__)   @auto_docstring class Qwen2VLImageProcessorFast(BaseImageProcessorFast):     do_resize = True    ...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `Qwen2VLImageProcessorKwargs`

Occurrences: 5

Context: ...logging, ) from .image_processing_qwen2_vl import Qwen2VLImageProcessorKwargs, smart_resize   logger = logging.get_logger(__nam...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `SizeDict`

Occurrences: 4

Context: ...sion,     ImageInput,     PILImageResampling,     SizeDict, ) from ...processing_utils import Unpack from .....

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...ng_utils import Unpack from ...utils import (     TensorType,     auto_docstring,     logging, ) from .image_p...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ...,     SizeDict, ) from ...processing_utils import Unpack from ...utils import (     TensorType,     auto_d...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ... or "longest_edge" not in size:             raise ValueError("size must contain 'shortest_edge' and 'longest_e...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...mes = ["pixel_values", "image_grid_thw"]      def __init__(self, **kwargs: Unpack[Qwen2VLImageProcessorKwarg...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `_further_process_kwargs`

Occurrences: 2

Context: ...pixels, max_pixels=max_pixels, **kwargs)      def _further_process_kwargs(         self,         size: Optional[SizeDict] =...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `_preprocess`

Occurrences: 2

Context: ...ice=device         )         batch_feature = self._preprocess(images, **kwargs)         return batch_feature   ...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `_preprocess_image_like_inputs`

Occurrences: 1

Context: ...urn super().preprocess(images, **kwargs)      def _preprocess_image_like_inputs(         self,         images: ImageInput,       ...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...Unpack from ...utils import (     TensorType,     auto_docstring,     logging, ) from .image_processing_qwen2_vl i...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `batch_feature`

Occurrences: 3

Context: ...       """         # Prepare input images         batch_feature = BatchFeature()         images = self._prepare_i...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ... torch.cat([patches, repeats], dim=1)             batch_size, grid_t, channel = patches.shape[:3]             ...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `disable_grouping`

Occurrences: 5

Context: ...patch_size: int,         merge_size: int,         disable_grouping: Optional[bool],         return_tensors: Optional...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `do_convert_rgb`

Occurrences: 4

Context: ...NAI_CLIP_MEAN     image_std = OPENAI_CLIP_STD     do_convert_rgb = True     patch_size = 14     temporal_patch_siz...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ..._edge": 28 * 28 * 1280}     do_rescale = True     do_normalize = True     image_mean = OPENAI_CLIP_MEAN     imag...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...ge": 56 * 56, "longest_edge": 28 * 28 * 1280}     do_rescale = True     do_normalize = True     image_mean = O...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `do_resize`

Occurrences: 4

Context: ...VLImageProcessorFast(BaseImageProcessorFast):     do_resize = True     resample = PILImageResampling.BICUBIC ...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `flatten_patches`

Occurrences: 2

Context: ...permute(0, 1, 4, 7, 5, 8, 3, 2, 6, 9)             flatten_patches = patches.reshape(                 batch_size,   ...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `functional`

Occurrences: 1

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils import Batch...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...eProcessorKwargs, smart_resize   logger = logging.get_logger(__name__)   @auto_docstring class Qwen2VLImagePro...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `get_number_of_image_patches`

Occurrences: 1

Context: ...w}, tensor_type=return_tensors         )      def get_number_of_image_patches(self, height: int, width: int, images_kwargs=None...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `grid_h`

Occurrences: 7

Context: ...rid_t = grid_t // temporal_patch_size             grid_h, grid_w = resized_height // patch_size, resized_w...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `grid_t`

Occurrences: 7

Context: ...patches, repeats], dim=1)             batch_size, grid_t, channel = patches.shape[:3]             grid_t =...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `grid_w`

Occurrences: 7

Context: ...grid_t // temporal_patch_size             grid_h, grid_w = resized_height // patch_size, resized_width // ...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 3

Context: ...ils_fast import (     BaseImageProcessorFast,     group_images_by_shape,     reorder_images, ) from ...image_utils import...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `grouped_images`

Occurrences: 4

Context: ...Group images by size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 5

Context: ...size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `image_grid_thw`

Occurrences: 4

Context: ...rKwargs     model_input_names = ["pixel_values", "image_grid_thw"]      def __init__(self, **kwargs: Unpack[Qwen2V...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...    do_rescale = True     do_normalize = True     image_mean = OPENAI_CLIP_MEAN     image_std = OPENAI_CLIP_ST...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils import BatchFeature from ...image_processing_util...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_processing_utils_fast import (     BaseImageProcessorFast,     group_im...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...lize = True     image_mean = OPENAI_CLIP_MEAN     image_std = OPENAI_CLIP_STD     do_convert_rgb = True     p...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...up_images_by_shape,     reorder_images, ) from ...image_utils import (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_ST...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `images_kwargs`

Occurrences: 8

Context: ...r_of_image_patches(self, height: int, width: int, images_kwargs=None):         """         A utility that returns...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `input_data_format`

Occurrences: 3

Context: ...ImageInput,         do_convert_rgb: bool,         input_data_format: ChannelDimension,         device: Optional[Union...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `longest_edge`

Occurrences: 10

Context: ...ng.BICUBIC     size = {"shortest_edge": 56 * 56, "longest_edge": 28 * 28 * 1280}     do_rescale = True     do_no...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `max_pixels`

Occurrences: 21

Context: ... = 2     merge_size = 2     min_pixels = None     max_pixels = None     valid_kwargs = Qwen2VLImageProcessorKw...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `merge_h`

Occurrences: 1

Context: ...ng.             # (batch, grid_t, grid_h, grid_w, merge_h, merge_w, channel, temp_patch_size, patch_h, patc...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `merge_size`

Occurrences: 11

Context: ...  patch_size = 14     temporal_patch_size = 2     merge_size = 2     min_pixels = None     max_pixels = None  ...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `merge_w`

Occurrences: 1

Context: ...       # (batch, grid_t, grid_h, grid_w, merge_h, merge_w, channel, temp_patch_size, patch_h, patch_w)     ...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `min_pixels`

Occurrences: 21

Context: ...   temporal_patch_size = 2     merge_size = 2     min_pixels = None     max_pixels = None     valid_kwargs = Q...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...   valid_kwargs = Qwen2VLImageProcessorKwargs     model_input_names = ["pixel_values", "image_grid_thw"]      def __i...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `patch_h`

Occurrences: 1

Context: ...id_w, merge_h, merge_w, channel, temp_patch_size, patch_h, patch_w)             patches = patches.permute(0...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `patch_size`

Occurrences: 15

Context: ...d = OPENAI_CLIP_STD     do_convert_rgb = True     patch_size = 14     temporal_patch_size = 2     merge_size =...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `patch_w`

Occurrences: 1

Context: ...ge_h, merge_w, channel, temp_patch_size, patch_h, patch_w)             patches = patches.permute(0, 1, 4, 7...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ...2VLImageProcessorKwargs     model_input_names = ["pixel_values", "image_grid_thw"]      def __init__(self, **kwa...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `preprocess`

Occurrences: 2

Context: ...ax_pixels, **kwargs)      @auto_docstring     def preprocess(         self,         images: ImageInput,       ...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `processed_grids`

Occurrences: 5

Context: ...ng)         processed_images_grouped = {}         processed_grids = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `processed_images`

Occurrences: 2

Context: ... [[grid_t, grid_h, grid_w]] * batch_size          processed_images = reorder_images(processed_images_grouped, groupe...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         processed_images_grouped = {}         processed_grids = {}         for sha...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...,     PILImageResampling,     SizeDict, ) from ...processing_utils import Unpack from ...utils import (     TensorTy...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `reorder_images`

Occurrences: 4

Context: ...mageProcessorFast,     group_images_by_shape,     reorder_images, ) from ...image_utils import (     OPENAI_CLIP_M...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ... rescale and normalize             patches = self.rescale_and_normalize(                 stacked_images, do_rescale, resc...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...polationMode"],         do_rescale: bool,         rescale_factor: float,         do_normalize: bool,         image...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `resized_height`

Occurrences: 6

Context: ...pe[-2:]             if do_resize:                 resized_height, resized_width = smart_resize(                   ...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `resized_images`

Occurrences: 2

Context: ...ed_images_grouped[shape] = stacked_images         resized_images = reorder_images(resized_images_grouped, grouped_...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `resized_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         resized_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `resized_width`

Occurrences: 6

Context: ...    if do_resize:                 resized_height, resized_width = smart_resize(                     height,      ...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...        disable_grouping: Optional[bool],         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `shortest_edge`

Occurrences: 10

Context: ...esample = PILImageResampling.BICUBIC     size = {"shortest_edge": 56 * 56, "longest_edge": 28 * 28 * 1280}     do...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `smart_resize`

Occurrences: 3

Context: ...sing_qwen2_vl import Qwen2VLImageProcessorKwargs, smart_resize   logger = logging.get_logger(__name__)   @auto_d...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `stacked_images`

Occurrences: 8

Context: ...   resized_images_grouped = {}         for shape, stacked_images in grouped_images.items():             height, wi...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `temp_patch_size`

Occurrences: 1

Context: ...rid_t, grid_h, grid_w, merge_h, merge_w, channel, temp_patch_size, patch_h, patch_w)             patches = patches....

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `temporal_patch_size`

Occurrences: 7

Context: ...    do_convert_rgb = True     patch_size = 14     temporal_patch_size = 2     merge_size = 2     min_pixels = None     ...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ... pixel_values, "image_grid_thw": image_grid_thw}, tensor_type=return_tensors         )      def get_number_of_i...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `torch`

Occurrences: 6

Context: ...L."""  from typing import Optional, Union  import torch from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ... typing import Optional, Union  import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...Fast Image processor class for Qwen2-VL."""  from typing import Optional, Union  import torch from torchvi...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...2     min_pixels = None     max_pixels = None     valid_kwargs = Qwen2VLImageProcessorKwargs     model_input_nam...

[View in documentation](image_processing_qwen2_vl_fast.py_docs.md)

