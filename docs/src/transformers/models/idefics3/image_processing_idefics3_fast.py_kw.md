# Keywords: image_processing_idefics3_fast.py

**File**: `src/transformers/models/idefics3/image_processing_idefics3_fast.py`
**Keywords extracted**: 119

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... from ...image_processing_utils_fast import (     BaseImageProcessorFast,     BatchFeature,     SizeDict,     group_images...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `BatchFeature`

Occurrences: 4

Context: ...ils_fast import (     BaseImageProcessorFast,     BatchFeature,     SizeDict,     group_images_by_shape,     reo...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `Idefics3ImageProcessorFast`

Occurrences: 2

Context: ...idth] = 1     return mask   @auto_docstring class Idefics3ImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `Idefics3ImageProcessorKwargs`

Occurrences: 3

Context: ...e, logging from .image_processing_idefics3 import Idefics3ImageProcessorKwargs   if is_torchvision_available():     from torchvi...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `ImageInput`

Occurrences: 4

Context: ...NET_STANDARD_MEAN,     IMAGENET_STANDARD_STD,     ImageInput,     PILImageResampling,     make_nested_list_of_...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 19

Context: ...ize: SizeDict,         interpolation: Optional["F.InterpolationMode"] = None,         antialias: bool = True,        ...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `Optional`

Occurrences: 16

Context: ...der the License.   import math from typing import Optional, Union  import torch  from ...image_processing_ut...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `SizeDict`

Occurrences: 6

Context: ...    BaseImageProcessorFast,     BatchFeature,     SizeDict,     group_images_by_shape,     reorder_images, )...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TensorType, auto_docstring, is_torchvision_available, loggin...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...list_of_images, ) from ...processing_utils import Unpack from ...utils import TensorType, auto_docstring, ...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...ight, size.width)         else:             raise ValueError("size must be a dictionary with key 'longest_edge...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `_prepare_images_structure`

Occurrences: 1

Context: ...id_kwargs = Idefics3ImageProcessorKwargs      def _prepare_images_structure(self, images: ImageInput, expected_ndims: int = 3...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...urn super().preprocess(images, **kwargs)      def _preprocess(         self,         images: list[list["torch.T...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `_resize_output_size_rescale_to_max_len`

Occurrences: 3

Context: ...= 4096  # 4k resolution as absolute maximum   def _resize_output_size_rescale_to_max_len(     height: int, width: int, min_len: Optional[i...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `_resize_output_size_scale_below_upper_bound`

Occurrences: 3

Context: ...ax(width, min_len)     return height, width   def _resize_output_size_scale_below_upper_bound(     height: int, width: int, max_len: Optional[d...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `aspect_ratio`

Occurrences: 12

Context: ...eight, width) if max_len is None else max_len     aspect_ratio = width / height      if width >= height:        ...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...ls import Unpack from ...utils import TensorType, auto_docstring, is_torchvision_available, logging from .image_pr...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ... `InterpolationMode.BICUBIC`.         """         batch_size, num_channels, height, width = images.size()     ...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `cols_grouped`

Occurrences: 3

Context: ...itting:             rows_grouped = {}             cols_grouped = {}             for shape, stacked_images in gro...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `disable_grouping`

Occurrences: 7

Context: ...     return_row_col_info: Optional[bool],         disable_grouping: Optional[bool],         return_tensors: Optional...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `do_convert_rgb`

Occurrences: 1

Context: ...    do_rescale = True     do_normalize = True     do_convert_rgb = True     do_image_splitting = True     do_pad =...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `do_image_splitting`

Occurrences: 7

Context: ...do_normalize = True     do_convert_rgb = True     do_image_splitting = True     do_pad = True     return_row_col_info ...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...4}     do_resize = True     do_rescale = True     do_normalize = True     do_convert_rgb = True     do_image_spl...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `do_pad`

Occurrences: 4

Context: ...vert_rgb = True     do_image_splitting = True     do_pad = True     return_row_col_info = False     valid_...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ... = {"longest_edge": 364}     do_resize = True     do_rescale = True     do_normalize = True     do_convert_rgb...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `do_resize`

Occurrences: 4

Context: ...4}     max_image_size = {"longest_edge": 364}     do_resize = True     do_rescale = True     do_normalize = T...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `encoder_dict`

Occurrences: 4

Context: ...  return encoding      def to_dict(self):         encoder_dict = super().to_dict()         encoder_dict.pop("_va...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `expected_ndims`

Occurrences: 3

Context: ...repare_images_structure(self, images: ImageInput, expected_ndims: int = 3) -> ImageInput:         """         Prep...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `functional`

Occurrences: 1

Context: ...ailable():     from torchvision.transforms import functional as F   logger = logging.get_logger(__name__)  MAX...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...nsforms import functional as F   logger = logging.get_logger(__name__)  MAX_IMAGE_SIZE = 4096  # 4k resolution...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `get_max_height_width`

Occurrences: 2

Context: ...en=MAX_IMAGE_SIZE)     return height, width   def get_max_height_width(images_list: list[list["torch.Tensor"]]) -> tuple...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `get_number_of_image_patches`

Occurrences: 1

Context: ...info", None)         return encoder_dict      def get_number_of_image_patches(self, height: int, width: int, images_kwargs=None...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 2

Context: ...th = max(width, 1)     return height, width   def get_resize_output_image_size(     image,     resolution_max_side: int, ) -> tu...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `global_image_height`

Occurrences: 2

Context: ...image_size, for cpu memory efficiency             global_image_height, global_image_width = max_height, max_width      ...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `global_image_width`

Occurrences: 2

Context: ...emory efficiency             global_image_height, global_image_width = max_height, max_width             images = self...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `group_images`

Occurrences: 2

Context: ...y nested list to a nested list             for i, group_images in enumerate(processed_images):                 p...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 4

Context: ...rocessorFast,     BatchFeature,     SizeDict,     group_images_by_shape,     reorder_images, ) from ...image_utils import...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `grouped_images`

Occurrences: 7

Context: ...tch of images for the model.         """          grouped_images, grouped_images_index = group_images_by_shape(   ...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 9

Context: ...r the model.         """          grouped_images, grouped_images_index = group_images_by_shape(             images, is_n...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `height_dim`

Occurrences: 2

Context: ...m_channels, height, width = images.size()         height_dim, width_dim = 2, 3          max_height = max_width...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...t):     resample = PILImageResampling.LANCZOS     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...ing import Optional, Union  import torch  from ...image_processing_utils_fast import (     BaseImageProcessorFast,     BatchFea...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `image_size`

Occurrences: 2

Context: ..._size)`         sub-images of the same size each (image_size, image_size). Typically, 364x364.         3) Retu...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `image_sizes`

Occurrences: 4

Context: ...d width across all images in a batch.     """     image_sizes = []     for images in images_list:         for i...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...NCZOS     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET_STANDARD_STD     size = {"longest_edge...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...up_images_by_shape,     reorder_images, ) from ...image_utils import (     IMAGENET_STANDARD_MEAN,     IMAGENET...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `images_kwargs`

Occurrences: 5

Context: ...r_of_image_patches(self, height: int, width: int, images_kwargs=None):         """         A utility that returns...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `images_list`

Occurrences: 2

Context: ...  return height, width   def get_max_height_width(images_list: list[list["torch.Tensor"]]) -> tuple[int, int]: ...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `input_height`

Occurrences: 2

Context: ...             Output size of the mask.     """     input_height, input_width = image.size()[-2:]     mask = torch...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `input_width`

Occurrences: 2

Context: ...utput size of the mask.     """     input_height, input_width = image.size()[-2:]     mask = torch.zeros(output...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `is_nested`

Occurrences: 9

Context: ...ndex = group_images_by_shape(             images, is_nested=True, disable_grouping=disable_grouping         )...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `is_torchvision_available`

Occurrences: 2

Context: ... from ...utils import TensorType, auto_docstring, is_torchvision_available, logging from .image_processing_idefics3 import I...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `longest_edge`

Occurrences: 20

Context: ...   image_std = IMAGENET_STANDARD_STD     size = {"longest_edge": 4 * 364}     max_image_size = {"longest_edge": ...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `make_nested_list_of_images`

Occurrences: 2

Context: ..._STD,     ImageInput,     PILImageResampling,     make_nested_list_of_images, ) from ...processing_utils import Unpack from .....

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `make_pixel_mask`

Occurrences: 1

Context: ...e_sizes)     return (max_height, max_width)   def make_pixel_mask(image: "torch.Tensor", output_size: tuple[int, in...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `math`

Occurrences: 13

Context: ...ons and # limitations under the License.   import math from typing import Optional, Union  import torch ...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `max_height`

Occurrences: 16

Context: ...       image_sizes.append(image.size()[-2:])      max_height = max(size[0] for size in image_sizes)     max_wi...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `max_image_size`

Occurrences: 30

Context: ...DARD_STD     size = {"longest_edge": 4 * 364}     max_image_size = {"longest_edge": 364}     do_resize = True     ...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `max_len`

Occurrences: 21

Context: ...ght: int, width: int, min_len: Optional[int] = 1, max_len: Optional[int] = None ) -> tuple[int, int]:     "...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `max_num_images`

Occurrences: 3

Context: ...           # Get max images per batch             max_num_images = max(len(images_) for images_ in processed_image...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `max_size`

Occurrences: 2

Context: ...will be concatenated with the patches, resized to max_size.             interpolation (`InterpolationMode`, ...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `max_width`

Occurrences: 16

Context: ...height = max(size[0] for size in image_sizes)     max_width = max(size[1] for size in image_sizes)     return...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `min_len`

Occurrences: 5

Context: ..._rescale_to_max_len(     height: int, width: int, min_len: Optional[int] = 1, max_len: Optional[int] = None...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `n_frames`

Occurrences: 1

Context: ...mute(0, 2, 1, 3, 4)             )  # batch_size x n_frames x num_channels x height x width              # Fo...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `new_size`

Occurrences: 2

Context: ...coder_max_size) * vision_encoder_max_size         new_size = SizeDict(height=height, width=width)         re...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `num_channels`

Occurrences: 3

Context: ...ionMode.BICUBIC`.         """         batch_size, num_channels, height, width = images.size()         height_dim...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `num_cols`

Occurrences: 4

Context: ...ze", self.size)          num_patches = num_rows = num_cols = 1         if do_image_splitting:             he...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `num_patches`

Occurrences: 3

Context: ...e = images_kwargs.get("size", self.size)          num_patches = num_rows = num_cols = 1         if do_image_spl...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `num_rows`

Occurrences: 4

Context: ...rgs.get("size", self.size)          num_patches = num_rows = num_cols = 1         if do_image_splitting:    ...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `num_splits_h`

Occurrences: 5

Context: ...     # Calculate the number of splits             num_splits_h = math.ceil(height / max_height)             num_...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `num_splits_w`

Occurrences: 5

Context: ...ts_h = math.ceil(height / max_height)             num_splits_w = math.ceil(width / max_width)              # Spl...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `original_size`

Occurrences: 7

Context: ...   return_pixel_mask: bool = True,     ):         original_size = image.shape[-2:]         padding_bottom = padde...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `output_size`

Occurrences: 3

Context: ...dth)   def make_pixel_mask(image: "torch.Tensor", output_size: tuple[int, int]) -> "torch.Tensor":     """     ...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `padded_size`

Occurrences: 5

Context: ...       self,         image: torch.Tensor,         padded_size: tuple[int, int],         fill: int = 0,         ...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `padding_bottom`

Occurrences: 3

Context: ...         original_size = image.shape[-2:]         padding_bottom = padded_size[0] - original_size[0]         paddi...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `padding_mode`

Occurrences: 1

Context: ...         image = F.pad(image, padding, fill=fill, padding_mode="constant")          # Make a pixel mask for the ...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `padding_right`

Occurrences: 3

Context: ...ottom = padded_size[0] - original_size[0]         padding_right = padded_size[1] - original_size[1]          if p...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `pixel_attention_mask`

Occurrences: 1

Context: ...       data = {"pixel_values": processed_images, "pixel_attention_mask": pixel_attention_masks}         elif return_tens...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `pixel_attention_masks`

Occurrences: 3

Context: ...ed_images[0][0].device,             )             pixel_attention_masks = torch.zeros(                 len(processed_imag...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `pixel_mask`

Occurrences: 4

Context: ...es a valid pixel and 0 indicates padding.         pixel_mask = None         if return_pixel_mask:             ...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ...s_padded          if do_pad:             data = {"pixel_values": processed_images, "pixel_attention_mask": pixel...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `preprocess`

Occurrences: 2

Context: ...rn image, pixel_mask      @auto_docstring     def preprocess(self, images: ImageInput, **kwargs: Unpack[Idefic...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `processed_images`

Occurrences: 20

Context: ...           cols_grouped[shape] = cols             processed_images = reorder_images(split_images_grouped, grouped_im...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 3

Context: ...sable_grouping=disable_grouping         )         processed_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `processed_images_padded`

Occurrences: 3

Context: ...t_max_height_width(processed_images)              processed_images_padded = torch.zeros(                 len(processed_imag...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...mpling,     make_nested_list_of_images, ) from ...processing_utils import Unpack from ...utils import TensorType, au...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `reorder_images`

Occurrences: 7

Context: ...ure,     SizeDict,     group_images_by_shape,     reorder_images, ) from ...image_utils import (     IMAGENET_STAN...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...e and normalize             stacked_images = self.rescale_and_normalize(                 stacked_images, do_rescale, resc...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...polationMode"],         do_rescale: bool,         rescale_factor: float,         do_normalize: bool,         image...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `resize`

Occurrences: 12

Context: ...     image (`torch.Tensor`):             Image to resize.         resolution_max_side (`int`):            ...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `resize_for_vision_encoder`

Occurrences: 2

Context: ...eturn frames, num_splits_h, num_splits_w      def resize_for_vision_encoder(         self,         image: torch.Tensor,      ...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `resized_height`

Occurrences: 5

Context: ... * max_image_size["longest_edge"]                 resized_height = int(width / aspect_ratio)                 resiz...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `resized_images`

Occurrences: 2

Context: ...ed_images_grouped[shape] = stacked_images         resized_images = reorder_images(resized_images_grouped, grouped_...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `resized_images_grouped`

Occurrences: 3

Context: ...sable_grouping=disable_grouping         )         resized_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `resized_width`

Occurrences: 5

Context: ...              if width >= height:                 resized_width = math.ceil(width / max_image_size["longest_edge"...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `resolution_max_side`

Occurrences: 4

Context: ... def get_resize_output_image_size(     image,     resolution_max_side: int, ) -> tuple[int, int]:     """     Get the o...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `return_pixel_mask`

Occurrences: 2

Context: ...: tuple[int, int],         fill: int = 0,         return_pixel_mask: bool = True,     ):         original_size = imag...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `return_row_col_info`

Occurrences: 4

Context: ...  do_image_splitting = True     do_pad = True     return_row_col_info = False     valid_kwargs = Idefics3ImageProcessor...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...        disable_grouping: Optional[bool],         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `rows_grouped`

Occurrences: 3

Context: ...d = {}         if do_image_splitting:             rows_grouped = {}             cols_grouped = {}             fo...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `split_images`

Occurrences: 2

Context: ...tion=interpolation, antialias=antialias)      def split_images(         self,         images: torch.Tensor,     ...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `split_images_grouped`

Occurrences: 5

Context: ...sable_grouping=disable_grouping         )         split_images_grouped = {}         if do_image_splitting:             r...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `stacked_images`

Occurrences: 18

Context: ...   resized_images_grouped = {}         for shape, stacked_images in grouped_images.items():             if do_resi...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...images         encoding = BatchFeature(data=data, tensor_type=return_tensors)          if return_row_col_info: ...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...["cols"] = cols          return encoding      def to_dict(self):         encoder_dict = super().to_dict()  ...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `torch`

Occurrences: 24

Context: ...t math from typing import Optional, Union  import torch  from ...image_processing_utils_fast import (    ...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `torchvision.transforms`

Occurrences: 1

Context: ...rKwargs   if is_torchvision_available():     from torchvision.transforms import functional as F   logger = logging.get_log...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...limitations under the License.   import math from typing import Optional, Union  import torch  from ...ima...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...do_pad = True     return_row_col_info = False     valid_kwargs = Idefics3ImageProcessorKwargs      def _prepare_...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `vision_encoder_max_size`

Occurrences: 11

Context: ...       self,         image: torch.Tensor,         vision_encoder_max_size: int,         interpolation: Optional["F.Interpol...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...= F.InterpolationMode.LANCZOS:             logger.warning_once(                 "You have used fast image proces...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `width_dim`

Occurrences: 2

Context: ...height, width = images.size()         height_dim, width_dim = 2, 3          max_height = max_width = max_imag...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...return_pixel_mask:             pixel_mask = torch.zeros_like(image[..., 0, :, :], dtype=torch.int64)          ...

[View in documentation](image_processing_idefics3_fast.py_docs.md)

