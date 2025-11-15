# Keywords: image_processing_fuyu_fast.py

**File**: `src/transformers/models/fuyu/image_processing_fuyu_fast.py`
**Keywords extracted**: 132

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... from ...image_processing_utils_fast import (     BaseImageProcessorFast,     group_images_by_shape,     reorder_images, )...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `FuyuBatchFeature`

Occurrences: 5

Context: ...es_backends, ) from .image_processing_fuyu import FuyuBatchFeature, FuyuImagesKwargs, make_list_of_list_of_images   ...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `FuyuImageProcessorFast`

Occurrences: 2

Context: ...ging.get_logger(__name__)   @auto_docstring class FuyuImageProcessorFast(BaseImageProcessorFast):     do_resize = True    ...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `FuyuImagesKwargs`

Occurrences: 2

Context: ...m .image_processing_fuyu import FuyuBatchFeature, FuyuImagesKwargs, make_list_of_list_of_images   if is_torchvision_...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ...eorder_images, ) from ...image_utils import (     ImageInput,     PILImageResampling,     SizeDict, ) from ......

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 7

Context: ...ize: SizeDict,         interpolation: Optional["F.InterpolationMode"] = None,         antialias: bool = True,        ...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `Optional`

Occurrences: 14

Context: ...lass for Fuyu."""  import math from typing import Optional, Union  import torch  from ...image_processing_ut...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...  Convert an image into a tensor of patches using PyTorch's unfold operation.         Args:             ima...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `SizeDict`

Occurrences: 14

Context: ...ort (     ImageInput,     PILImageResampling,     SizeDict, ) from ...utils import (     TensorType,     aut...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...pling,     SizeDict, ) from ...utils import (     TensorType,     auto_docstring,     is_torchvision_available...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...age_height % patch_height != 0:             raise ValueError(f"{image_height=} must be divisible by {patch_hei...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `_further_process_kwargs`

Occurrences: 2

Context: ...per_subsequence,             }         )      def _further_process_kwargs(         self,         patch_size: Optional[dict[...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `_prepare_images_structure`

Occurrences: 1

Context: ...   ]     valid_kwargs = FuyuImagesKwargs      def _prepare_images_structure(         self,         images: ImageInput,       ...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...rpolation, antialias=antialias         )      def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `as_tuple`

Occurrences: 1

Context: ...       patches_inds = torch.nonzero(patches_mask, as_tuple=True)[0]                  indices_in_stream_per_b...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...ict, ) from ...utils import (     TensorType,     auto_docstring,     is_torchvision_available,     logging,     r...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `batch_image`

Occurrences: 6

Context: ... batched resizing         original_image_sizes = [batch_image[0].shape[-2:] for batch_image in images if batch_...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `batch_image_input_ids`

Occurrences: 4

Context: ...nce, including ones with no image present         batch_image_input_ids: list[list[torch.Tensor]] = []         for batch_...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `batch_image_patches`

Occurrences: 3

Context: ...    images: list[list[torch.Tensor]] = []         batch_image_patches: list[list[torch.Tensor]] = []         # Image in...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `batch_index`

Occurrences: 5

Context: ...ut_ids: list[list[torch.Tensor]] = []         for batch_index in range(image_input.shape[0]):             image...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `batch_size`

Occurrences: 7

Context: ...dth = patch_size.height, patch_size.width         batch_size, channels, _, _ = image.shape         # Use unfol...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `count_nonzero`

Occurrences: 1

Context: ...laceholder_id                 num_patches = torch.count_nonzero(patches_mask)                 indices = torch.ara...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `disable_grouping`

Occurrences: 7

Context: ...at],         padding_mode: Optional[str],         disable_grouping: Optional[bool],         return_tensors: Optional...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...ing_value = 1.0     padding_mode = "constant"     do_normalize = True     image_mean = 0.5     image_std = 0.5  ...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `do_pad`

Occurrences: 3

Context: ...0}     resample = PILImageResampling.BILINEAR     do_pad = True     padding_value = 1.0     padding_mode =...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...True     image_mean = 0.5     image_std = 0.5     do_rescale = True     rescale_factor = 1 / 255     model_inp...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `do_resize`

Occurrences: 4

Context: ...yuImageProcessorFast(BaseImageProcessorFast):     do_resize = True     size = {"height": 1080, "width": 1920}...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `expected_ndims`

Occurrences: 1

Context: ...        self,         images: ImageInput,         expected_ndims: int = 3,     ) -> ImageInput:         images = s...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `fetch_images`

Occurrences: 1

Context: ...t = 3,     ) -> ImageInput:         images = self.fetch_images(images)         return make_list_of_list_of_image...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...s,                 pad_size=size,                 fill_value=padding_value,                 padding_mode=paddi...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `full_like`

Occurrences: 2

Context: ...              indices_in_stream_per_batch = torch.full_like(subseq_image_input_ids, -1)                 indic...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `functional`

Occurrences: 1

Context: ...able():     from torchvision.transforms.v2 import functional as F   logger = logging.get_logger(__name__)   @a...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...orms.v2 import functional as F   logger = logging.get_logger(__name__)   @auto_docstring class FuyuImageProces...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `get_num_patches`

Occurrences: 2

Context: ...   tensor_type=return_tensors,         )      def get_num_patches(self, image_height: int, image_width: int, patch_...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `get_size_dict`

Occurrences: 2

Context: ...port torch  from ...image_processing_utils import get_size_dict from ...image_processing_utils_fast import (     ...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 3

Context: ...ils_fast import (     BaseImageProcessorFast,     group_images_by_shape,     reorder_images, ) from ...image_utils import...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `grouped_images`

Occurrences: 4

Context: ...for batch_image in images if batch_image]         grouped_images, grouped_images_index = group_images_by_shape(   ...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 4

Context: ...in images if batch_image]         grouped_images, grouped_images_index = group_images_by_shape(             images, disa...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `height_scale_factor`

Occurrences: 2

Context: ...al scale factor to fit within target size         height_scale_factor = target_height / image_height         width_scal...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `image_height`

Occurrences: 14

Context: ...ot None else F.InterpolationMode.BILINEAR         image_height, image_width = image.shape[-2:]         target_he...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `image_input`

Occurrences: 8

Context: ...rocess_with_tokenizer_info(         self,         image_input: torch.Tensor,         image_present: torch.Tenso...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `image_input_ids`

Occurrences: 6

Context: ... model_input_names = [         "images",         "image_input_ids",         "image_patches",         "image_patch_i...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...ing_mode = "constant"     do_normalize = True     image_mean = 0.5     image_std = 0.5     do_rescale = True  ...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `image_newline_id`

Occurrences: 3

Context: ...ensor,         image_placeholder_id: int,         image_newline_id: int,         variable_sized: bool,         patch...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `image_patch_indices_per_batch`

Occurrences: 5

Context: ...age_input_ids",         "image_patches",         "image_patch_indices_per_batch",         "image_patch_indices_per_subsequence", ...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `image_patch_indices_per_subsequence`

Occurrences: 5

Context: ...        "image_patch_indices_per_batch",         "image_patch_indices_per_subsequence",     ]     valid_kwargs = FuyuImagesKwargs      ...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `image_patches`

Occurrences: 5

Context: ...    "images",         "image_input_ids",         "image_patches",         "image_patch_indices_per_batch",       ...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `image_placeholder_id`

Occurrences: 4

Context: ...,         image_unpadded_w: torch.Tensor,         image_placeholder_id: int,         image_newline_id: int,         vari...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `image_present`

Occurrences: 3

Context: ... self,         image_input: torch.Tensor,         image_present: torch.Tensor,         image_unpadded_h: torch.Te...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `image_processing_fuyu`

Occurrences: 1

Context: ...able,     logging,     requires_backends, ) from .image_processing_fuyu import FuyuBatchFeature, FuyuImagesKwargs, make_l...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ing import Optional, Union  import torch  from ...image_processing_utils import get_size_dict from ...image_processing_uti...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...age_processing_utils import get_size_dict from ...image_processing_utils_fast import (     BaseImageProcessorFast,     group_im...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `image_scale_factors`

Occurrences: 3

Context: ...e_size[1]] for image_size in image_sizes]         image_scale_factors = [             [resized_size[0] / original_size[...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...f batch_image]         image_unpadded_heights = [[image_size[0]] for image_size in image_sizes]         image_...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `image_sizes`

Occurrences: 4

Context: ...d, grouped_images_index, is_nested=True)          image_sizes = [batch_image[0].shape[-2:] for batch_image in r...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...     do_normalize = True     image_mean = 0.5     image_std = 0.5     do_rescale = True     rescale_factor = ...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `image_unpadded_h`

Occurrences: 3

Context: ...sor,         image_present: torch.Tensor,         image_unpadded_h: torch.Tensor,         image_unpadded_w: torch.Te...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `image_unpadded_heights`

Occurrences: 3

Context: ...h_image in resized_images if batch_image]         image_unpadded_heights = [[image_size[0]] for image_size in image_sizes]...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `image_unpadded_w`

Occurrences: 3

Context: ...,         image_unpadded_h: torch.Tensor,         image_unpadded_w: torch.Tensor,         image_placeholder_id: int,...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `image_unpadded_widths`

Occurrences: 3

Context: ...e_size[0]] for image_size in image_sizes]         image_unpadded_widths = [[image_size[1]] for image_size in image_sizes]...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...up_images_by_shape,     reorder_images, ) from ...image_utils import (     ImageInput,     PILImageResampling, ...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `image_width`

Occurrences: 15

Context: ....InterpolationMode.BILINEAR         image_height, image_width = image.shape[-2:]         target_height, target_...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `index_offset`

Occurrences: 3

Context: ...e_input_ids in batch_image_input_ids:             index_offset = 0             per_batch_indices = []           ...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `indices_in_stream_per_batch`

Occurrences: 3

Context: ... -1 representing non-index tokens                 indices_in_stream_per_batch = torch.full_like(subseq_image_input_ids, -1)    ...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `indices_in_stream_per_subsequence`

Occurrences: 3

Context: ..._like(subseq_image_input_ids, -1)                 indices_in_stream_per_subsequence = torch.full_like(subseq_image_input_ids, -1)    ...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `is_nested`

Occurrences: 5

Context: ...       images, disable_grouping=disable_grouping, is_nested=True         )         resized_images_grouped = {...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `is_torchvision_available`

Occurrences: 2

Context: ... import (     TensorType,     auto_docstring,     is_torchvision_available,     logging,     requires_backends, ) from .imag...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `make_list_of_list_of_images`

Occurrences: 2

Context: ...g_fuyu import FuyuBatchFeature, FuyuImagesKwargs, make_list_of_list_of_images   if is_torchvision_available():     from torchvi...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `math`

Occurrences: 3

Context: ...""Fast Image processor class for Fuyu."""  import math from typing import Optional, Union  import torch ...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...o_rescale = True     rescale_factor = 1 / 255     model_input_names = [         "images",         "image_input_ids", ...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `new_h`

Occurrences: 3

Context: ... to floating point issues                         new_h = min(                             image_height, ...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `new_height`

Occurrences: 2

Context: ...height_scale_factor, width_scale_factor)          new_height = int(image_height * optimal_scale_factor)       ...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `new_w`

Occurrences: 3

Context: ...                        )                         new_w = min(                             image_width,  ...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `new_width`

Occurrences: 2

Context: ... int(image_height * optimal_scale_factor)         new_width = int(image_width * optimal_scale_factor)        ...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `newline_ids`

Occurrences: 2

Context: ...age_width // patch_width)                         newline_ids = torch.full(                             [tensor...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...h.Tensor` of shape [batch_size, subsequence_size, num_channels, height, width]):                 Tensor of image...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `num_images`

Occurrences: 1

Context: ...h.Tensor` of shape [batch_size, subsequence_size, num_images]):                 Tensor of 1s and 0s indicating...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `num_patches`

Occurrences: 9

Context: ...es_per_dim_w = image_width // patch_width         num_patches = num_patches_per_dim_h * num_patches_per_dim_w  ...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `num_patches_per_dim_h`

Occurrences: 2

Context: ...th=} must be divisible by {patch_width}")         num_patches_per_dim_h = image_height // patch_height         num_patche...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `num_patches_per_dim_w`

Occurrences: 2

Context: ..._per_dim_h = image_height // patch_height         num_patches_per_dim_w = image_width // patch_width         num_patches ...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `optimal_scale_factor`

Occurrences: 3

Context: ...scale_factor = target_width / image_width         optimal_scale_factor = min(height_scale_factor, width_scale_factor)   ...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `original_image_sizes`

Occurrences: 2

Context: ...Group images by size for batched resizing         original_image_sizes = [batch_image[0].shape[-2:] for batch_image in i...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `original_size`

Occurrences: 2

Context: ..._scale_factors = [             [resized_size[0] / original_size[0]]             for original_size, resized_size i...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `pad_size`

Occurrences: 1

Context: ...(                 resized_images,                 pad_size=size,                 fill_value=padding_value,  ...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `padding_mode`

Occurrences: 4

Context: ...EAR     do_pad = True     padding_value = 1.0     padding_mode = "constant"     do_normalize = True     image_me...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `padding_value`

Occurrences: 3

Context: ...PILImageResampling.BILINEAR     do_pad = True     padding_value = 1.0     padding_mode = "constant"     do_normal...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `param_name`

Occurrences: 1

Context: ...patch_size = SizeDict(**get_size_dict(patch_size, param_name="patch_size"))         kwargs["patch_size"] = pat...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `patch_h`

Occurrences: 1

Context: ...     # Reshape to [batch, num_patches, channels * patch_h * patch_w]         patches = patches.view(batch_s...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `patch_height`

Occurrences: 12

Context: ... patch_size = SizeDict(**self.patch_size)         patch_height, patch_width = patch_size.height, patch_size.widt...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `patch_size`

Occurrences: 34

Context: ...atches(self, image_height: int, image_width: int, patch_size: Optional[SizeDict] = None) -> int:         """  ...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `patch_w`

Occurrences: 1

Context: ...hape to [batch, num_patches, channels * patch_h * patch_w]         patches = patches.view(batch_size, chann...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `patch_width`

Occurrences: 13

Context: ...SizeDict(**self.patch_size)         patch_height, patch_width = patch_size.height, patch_size.width         if ...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `patches_inds`

Occurrences: 3

Context: ..._like(subseq_image_input_ids, -1)                 patches_inds = torch.nonzero(patches_mask, as_tuple=True)[0]  ...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `patches_mask`

Occurrences: 3

Context: ...       # Indices of image patches                 patches_mask = subseq_image_input_ids == image_placeholder_id ...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `patchify_image`

Occurrences: 2

Context: ...hes_per_dim_w         return num_patches      def patchify_image(self, image: torch.Tensor, patch_size: Optional[S...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `per_batch_indices`

Occurrences: 3

Context: ...put_ids:             index_offset = 0             per_batch_indices = []             per_subsequence_indices = []    ...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `per_subsequence_indices`

Occurrences: 3

Context: ... 0             per_batch_indices = []             per_subsequence_indices = []             for subseq_image_input_ids in sa...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `preprocess_with_tokenizer_info`

Occurrences: 1

Context: ...ht * patch_width)         return patches      def preprocess_with_tokenizer_info(         self,         image_input: torch.Tensor,...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `processed_images`

Occurrences: 2

Context: ...ed_images_grouped[shape] = stacked_images         processed_images = reorder_images(processed_images_grouped, groupe...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 3

Context: ...isable_grouping, is_nested=True         )         processed_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `reorder_images`

Occurrences: 3

Context: ...mageProcessorFast,     group_images_by_shape,     reorder_images, ) from ...image_utils import (     ImageInput,  ...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `requires_backends`

Occurrences: 3

Context: ...g,     is_torchvision_available,     logging,     requires_backends, ) from .image_processing_fuyu import FuyuBatchFe...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...e and normalize             stacked_images = self.rescale_and_normalize(                 stacked_images, do_rescale, resc...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `rescale_factor`

Occurrences: 3

Context: ...0.5     image_std = 0.5     do_rescale = True     rescale_factor = 1 / 255     model_input_names = [         "imag...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `resize`

Occurrences: 6

Context: ...turn make_list_of_list_of_images(images)      def resize(         self,         image: torch.Tensor,      ...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `resized_images`

Occurrences: 5

Context: ...ed_images_grouped[shape] = stacked_images         resized_images = reorder_images(resized_images_grouped, grouped_...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `resized_images_grouped`

Occurrences: 3

Context: ...isable_grouping, is_nested=True         )         resized_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `resized_size`

Occurrences: 2

Context: ...zes]         image_scale_factors = [             [resized_size[0] / original_size[0]]             for original_s...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...        disable_grouping: Optional[bool],         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `sample_image_input_ids`

Occurrences: 2

Context: ...uence: list[list[torch.Tensor]] = []          for sample_image_input_ids in batch_image_input_ids:             index_offse...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `stacked_images`

Occurrences: 8

Context: ...   resized_images_grouped = {}         for shape, stacked_images in grouped_images.items():             if do_resi...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `subseq_image_input_ids`

Occurrences: 6

Context: ...     per_subsequence_indices = []             for subseq_image_input_ids in sample_image_input_ids:                 # Indi...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `subseq_index`

Occurrences: 5

Context: ...[]             image_patches = []             for subseq_index in range(image_input.shape[1]):                 i...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `subsequence_size`

Occurrences: 4

Context: ...image_input (`torch.Tensor` of shape [batch_size, subsequence_size, num_channels, height, width]):                 T...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `target_height`

Occurrences: 3

Context: ...ge_height, image_width = image.shape[-2:]         target_height, target_width = size.height, size.width         #...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `target_width`

Occurrences: 3

Context: ...e_width = image.shape[-2:]         target_height, target_width = size.height, size.width         # Only resize i...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `tensor_of_image_ids`

Occurrences: 9

Context: ...ate tensor of placeholder IDs                     tensor_of_image_ids = torch.full(                         [num_patche...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...: image_scale_factors,             },             tensor_type=return_tensors,         )      def get_num_patche...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `torch`

Occurrences: 36

Context: ...t math from typing import Optional, Union  import torch  from ...image_processing_utils import get_size_d...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ..._images   if is_torchvision_available():     from torchvision.transforms.v2 import functional as F   logger = logging.get_log...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...orch.int64, device=subseq_image_input_ids.device).type_as(                     subseq_image_input_ids      ...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ge processor class for Fuyu."""  import math from typing import Optional, Union  import torch  from ...ima...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `unfolded_along_height`

Occurrences: 2

Context: ...e         # Use unfold to extract patches         unfolded_along_height = image.unfold(2, patch_height, patch_height)    ...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ... "image_patch_indices_per_subsequence",     ]     valid_kwargs = FuyuImagesKwargs      def _prepare_images_struc...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `variable_sized`

Occurrences: 4

Context: ...r_id: int,         image_newline_id: int,         variable_sized: bool,         patch_size: Optional[dict[str, int...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

### `width_scale_factor`

Occurrences: 2

Context: ...ale_factor = target_height / image_height         width_scale_factor = target_width / image_width         optimal_scal...

[View in documentation](image_processing_fuyu_fast.py_docs.md)

