# Keywords: image_processing_video_llama_3_fast.py

**File**: `src/transformers/models/video_llama_3/image_processing_video_llama_3_fast.py`
**Keywords extracted**: 85

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ...eature from ...image_processing_utils_fast import BaseImageProcessorFast, group_images_by_shape, reorder_images from ...im...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `BatchFeature`

Occurrences: 5

Context: ...nal as F  from ...feature_extraction_utils import BatchFeature from ...image_processing_utils_fast import BaseIm...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `ChannelDimension`

Occurrences: 2

Context: ...NET_STANDARD_MEAN,     IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     Size...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ... IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     SizeDict, ) from ......

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 1

Context: ...ize: SizeDict,         interpolation: Optional["F.InterpolationMode"],         do_rescale: bool,         rescale_fact...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `Optional`

Occurrences: 10

Context: ...under the License. import math from typing import Optional, Union  import torch import torch.nn.functional a...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `SizeDict`

Occurrences: 4

Context: ...sion,     ImageInput,     PILImageResampling,     SizeDict, ) from ...processing_utils import Unpack from .....

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TensorType, auto_docstring from .image_processing_video_llam...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ...,     SizeDict, ) from ...processing_utils import Unpack from ...utils import TensorType, auto_docstring f...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ... width) / min(height, width) > 200:         raise ValueError(             f"absolute aspect ratio must be smal...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `VideoLlama3ImageProcessorFast`

Occurrences: 2

Context: ...r     return h_bar, w_bar   @auto_docstring class VideoLlama3ImageProcessorFast(BaseImageProcessorFast):     do_resize = True    ...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `VideoLlama3ImageProcessorKwargs`

Occurrences: 5

Context: ...tring from .image_processing_video_llama_3 import VideoLlama3ImageProcessorKwargs   def smart_resize(     height: int, width: int, ...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...thw",         "image_merge_sizes",     ]      def __init__(self, **kwargs: Unpack[VideoLlama3ImageProcessorK...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `_further_process_kwargs`

Occurrences: 2

Context: ...pixels, max_pixels=max_pixels, **kwargs)      def _further_process_kwargs(         self,         size: Optional[SizeDict] =...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `_preprocess`

Occurrences: 2

Context: ...ice=device         )         batch_feature = self._preprocess(images, **kwargs)         batch_feature["image_me...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `_preprocess_image_like_inputs`

Occurrences: 1

Context: ...urn super().preprocess(images, **kwargs)      def _preprocess_image_like_inputs(         self,         images: ImageInput,       ...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...ls import Unpack from ...utils import TensorType, auto_docstring from .image_processing_video_llama_3 import Video...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `batch_feature`

Occurrences: 7

Context: ...       """         # Prepare input images         batch_feature = BatchFeature()         if kwargs["temporal_patc...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ... torch.cat([patches, repeats], dim=1)             batch_size, grid_t, channel = patches.shape[:3]             ...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `disable_grouping`

Occurrences: 5

Context: ...patch_size: int,         merge_size: int,         disable_grouping: Optional[bool],         return_tensors: Optional...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `do_convert_rgb`

Occurrences: 4

Context: ...RD_MEAN     image_std = IMAGENET_STANDARD_STD     do_convert_rgb = True     patch_size = 14     temporal_patch_siz...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ..._edge": 28 * 28 * 1280}     do_rescale = True     do_normalize = True     image_mean = IMAGENET_STANDARD_MEAN   ...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...ge": 56 * 56, "longest_edge": 28 * 28 * 1280}     do_rescale = True     do_normalize = True     image_mean = I...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `do_resize`

Occurrences: 4

Context: ...a3ImageProcessorFast(BaseImageProcessorFast):     do_resize = True     resample = PILImageResampling.BICUBIC ...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...rt torch import torch.nn.functional as F  from ...feature_extraction_utils import BatchFeature from ...image_processing_util...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `flatten_patches`

Occurrences: 2

Context: ...permute(0, 1, 4, 7, 5, 8, 3, 2, 6, 9)             flatten_patches = patches.reshape(                 batch_size,   ...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `get_number_of_image_patches`

Occurrences: 1

Context: ...w}, tensor_type=return_tensors         )      def get_number_of_image_patches(self, height: int, width: int, images_kwargs=None...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `grid_h`

Occurrences: 7

Context: ...rid_t = grid_t // temporal_patch_size             grid_h, grid_w = resized_height // patch_size, resized_w...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `grid_t`

Occurrences: 7

Context: ...patches, repeats], dim=1)             batch_size, grid_t, channel = patches.shape[:3]             grid_t =...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `grid_w`

Occurrences: 7

Context: ...grid_t // temporal_patch_size             grid_h, grid_w = resized_height // patch_size, resized_width // ...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 3

Context: ...cessing_utils_fast import BaseImageProcessorFast, group_images_by_shape, reorder_images from ...image_utils import (     ...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `grouped_images`

Occurrences: 4

Context: ...Group images by size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 5

Context: ...size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `h_bar`

Occurrences: 6

Context: ...ight, width) / min(height, width)}"         )     h_bar = round(height / factor) * factor     w_bar = rou...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `image_grid_thw`

Occurrences: 7

Context: ..._input_names = [         "pixel_values",         "image_grid_thw",         "image_merge_sizes",     ]      def __i...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...    do_rescale = True     do_normalize = True     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `image_merge_sizes`

Occurrences: 2

Context: ...pixel_values",         "image_grid_thw",         "image_merge_sizes",     ]      def __init__(self, **kwargs: Unpack[...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...image_processing_utils_fast import BaseImageProcessorFast, group_images_by_sh...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `image_std`

Occurrences: 3

Context: ... True     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET_STANDARD_STD     do_convert_rgb = True...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...st, group_images_by_shape, reorder_images from ...image_utils import (     IMAGENET_STANDARD_MEAN,     IMAGENET...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `images_kwargs`

Occurrences: 8

Context: ...r_of_image_patches(self, height: int, width: int, images_kwargs=None):         """         A utility that returns...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `input_data_format`

Occurrences: 3

Context: ...ImageInput,         do_convert_rgb: bool,         input_data_format: ChannelDimension,         device: Optional[Union...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `longest_edge`

Occurrences: 10

Context: ...ng.BICUBIC     size = {"shortest_edge": 56 * 56, "longest_edge": 28 * 28 * 1280}     do_rescale = True     do_no...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `math`

Occurrences: 7

Context: ...sions and # limitations under the License. import math from typing import Optional, Union  import torch ...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `max_pixels`

Occurrences: 25

Context: ...int, factor: int = 28, min_pixels: int = 56 * 56, max_pixels: int = 14 * 14 * 4 * 1280 ):     """Rescales the ...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `merge_h`

Occurrences: 1

Context: ...ng.             # (batch, grid_t, grid_h, grid_w, merge_h, merge_w, channel, temp_patch_size, patch_h, patc...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `merge_size`

Occurrences: 12

Context: ...  patch_size = 14     temporal_patch_size = 1     merge_size = 1     min_pixels = None     max_pixels = None  ...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `merge_w`

Occurrences: 1

Context: ...       # (batch, grid_t, grid_h, grid_w, merge_h, merge_w, channel, temp_patch_size, patch_h, patch_w)     ...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `min_pixels`

Occurrences: 25

Context: ...e(     height: int, width: int, factor: int = 28, min_pixels: int = 56 * 56, max_pixels: int = 14 * 14 * 4 * 1...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...alid_kwargs = VideoLlama3ImageProcessorKwargs     model_input_names = [         "pixel_values",         "image_grid_t...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `patch_h`

Occurrences: 1

Context: ...id_w, merge_h, merge_w, channel, temp_patch_size, patch_h, patch_w)             patches = patches.permute(0...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `patch_size`

Occurrences: 15

Context: ...AGENET_STANDARD_STD     do_convert_rgb = True     patch_size = 14     temporal_patch_size = 1     merge_size =...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `patch_w`

Occurrences: 1

Context: ...ge_h, merge_w, channel, temp_patch_size, patch_h, patch_w)             patches = patches.permute(0, 1, 4, 7...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ...rocessorKwargs     model_input_names = [         "pixel_values",         "image_grid_thw",         "image_merge_...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `preprocess`

Occurrences: 2

Context: ...ax_pixels, **kwargs)      @auto_docstring     def preprocess(         self,         images: ImageInput,       ...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `processed_grids`

Occurrences: 5

Context: ...ng)         processed_images_grouped = {}         processed_grids = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `processed_images`

Occurrences: 2

Context: ... [[grid_t, grid_h, grid_w]] * batch_size          processed_images = reorder_images(processed_images_grouped, groupe...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         processed_images_grouped = {}         processed_grids = {}         for sha...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...,     PILImageResampling,     SizeDict, ) from ...processing_utils import Unpack from ...utils import TensorType, au...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `reorder_images`

Occurrences: 4

Context: ...rt BaseImageProcessorFast, group_images_by_shape, reorder_images from ...image_utils import (     IMAGENET_STANDAR...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ... rescale and normalize             patches = self.rescale_and_normalize(                 stacked_images, do_rescale, resc...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...polationMode"],         do_rescale: bool,         rescale_factor: float,         do_normalize: bool,         image...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `resized_height`

Occurrences: 6

Context: ...pe[-2:]             if do_resize:                 resized_height, resized_width = smart_resize(                   ...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `resized_images`

Occurrences: 2

Context: ...ed_images_grouped[shape] = stacked_images         resized_images = reorder_images(resized_images_grouped, grouped_...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `resized_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         resized_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `resized_width`

Occurrences: 6

Context: ...    if do_resize:                 resized_height, resized_width = smart_resize(                     height,      ...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...        disable_grouping: Optional[bool],         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `shortest_edge`

Occurrences: 10

Context: ...esample = PILImageResampling.BICUBIC     size = {"shortest_edge": 56 * 56, "longest_edge": 28 * 28 * 1280}     do...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `smart_resize`

Occurrences: 3

Context: ...ma_3 import VideoLlama3ImageProcessorKwargs   def smart_resize(     height: int, width: int, factor: int = 28, m...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `stacked_images`

Occurrences: 8

Context: ...   resized_images_grouped = {}         for shape, stacked_images in grouped_images.items():             height, wi...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `temp_patch_size`

Occurrences: 1

Context: ...rid_t, grid_h, grid_w, merge_h, merge_w, channel, temp_patch_size, patch_h, patch_w)             patches = patches....

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `temporal_patch_size`

Occurrences: 9

Context: ...    do_convert_rgb = True     patch_size = 14     temporal_patch_size = 1     merge_size = 1     min_pixels = None     ...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ... pixel_values, "image_grid_thw": image_grid_thw}, tensor_type=return_tensors         )      def get_number_of_i...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `torch`

Occurrences: 8

Context: ...t math from typing import Optional, Union  import torch import torch.nn.functional as F  from ...feature_...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...yping import Optional, Union  import torch import torch.nn.functional as F  from ...feature_extraction_utils import Bat...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...# limitations under the License. import math from typing import Optional, Union  import torch import torch...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...1     min_pixels = None     max_pixels = None     valid_kwargs = VideoLlama3ImageProcessorKwargs     model_input...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

### `w_bar`

Occurrences: 6

Context: ...)     h_bar = round(height / factor) * factor     w_bar = round(width / factor) * factor     if h_bar * w...

[View in documentation](image_processing_video_llama_3_fast.py_docs.md)

