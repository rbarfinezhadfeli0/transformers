# Keywords: image_processing_idefics2_fast.py

**File**: `src/transformers/models/idefics2/image_processing_idefics2_fast.py`
**Keywords extracted**: 92

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... from ...image_processing_utils_fast import (     BaseImageProcessorFast,     BatchFeature,     SizeDict,     group_images...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `BatchFeature`

Occurrences: 4

Context: ...ils_fast import (     BaseImageProcessorFast,     BatchFeature,     SizeDict,     group_images_by_shape,     reo...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `Idefics2ImageProcessorFast`

Occurrences: 2

Context: ...idth] = 1     return mask   @auto_docstring class Idefics2ImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `Idefics2ImageProcessorKwargs`

Occurrences: 3

Context: ...e, logging from .image_processing_idefics2 import Idefics2ImageProcessorKwargs, convert_to_rgb   if is_torchvision_available(): ...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `ImageInput`

Occurrences: 6

Context: ...NET_STANDARD_MEAN,     IMAGENET_STANDARD_STD,     ImageInput,     PILImageResampling,     make_nested_list_of_...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 3

Context: ...ensor, size: SizeDict, interpolation: Optional["F.InterpolationMode"] = None, **kwargs     ) -> torch.Tensor:        ...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `Optional`

Occurrences: 9

Context: ...mitations under the License.   from typing import Optional, Union  import torch  from ...image_processing_ut...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `SizeDict`

Occurrences: 5

Context: ...    BaseImageProcessorFast,     BatchFeature,     SizeDict,     group_images_by_shape,     reorder_images, )...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TensorType, auto_docstring, is_torchvision_available, loggin...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...list_of_images, ) from ...processing_utils import Unpack from ...utils import TensorType, auto_docstring, ...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...ight, size.width)         else:             raise ValueError("Size must contain 'height' and 'width' keys or '...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `_prepare_images_structure`

Occurrences: 1

Context: ...polation, **kwargs)         return image      def _prepare_images_structure(self, images: ImageInput, expected_ndims: int = 3...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...urn super().preprocess(images, **kwargs)      def _preprocess(         self,         images: list[list["torch.T...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `aspect_ratio`

Occurrences: 3

Context: ...shortest_edge     max_len = size.longest_edge     aspect_ratio = width / height      if width >= height and widt...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...ls import Unpack from ...utils import TensorType, auto_docstring, is_torchvision_available, logging from .image_pr...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `batch_split_images`

Occurrences: 5

Context: ...th // 2         mid_height = height // 2          batch_split_images = [             images[..., :mid_height, :mid_wid...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `convert_to_rgb`

Occurrences: 3

Context: ...ing_idefics2 import Idefics2ImageProcessorKwargs, convert_to_rgb   if is_torchvision_available():     from torchvi...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `disable_grouping`

Occurrences: 7

Context: ...      do_image_splitting: Optional[bool],         disable_grouping: Optional[bool],         return_tensors: Optional...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `do_convert_rgb`

Occurrences: 1

Context: ...rue     do_normalize = True     do_pad = True     do_convert_rgb = True     do_image_splitting = False     size = ...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `do_image_splitting`

Occurrences: 4

Context: ...e     do_pad = True     do_convert_rgb = True     do_image_splitting = False     size = {"shortest_edge": 378, "longes...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...TD     do_resize = True     do_rescale = True     do_normalize = True     do_pad = True     do_convert_rgb = Tru...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `do_pad`

Occurrences: 4

Context: ...    do_rescale = True     do_normalize = True     do_pad = True     do_convert_rgb = True     do_image_spl...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ... = IMAGENET_STANDARD_STD     do_resize = True     do_rescale = True     do_normalize = True     do_pad = True ...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `do_resize`

Occurrences: 4

Context: ...RD_MEAN     image_std = IMAGENET_STANDARD_STD     do_resize = True     do_rescale = True     do_normalize = T...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `expected_ndims`

Occurrences: 3

Context: ...repare_images_structure(self, images: ImageInput, expected_ndims: int = 3) -> ImageInput:         """         Prep...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `functional`

Occurrences: 2

Context: ...ailable():     from torchvision.transforms import functional as F   logger = logging.get_logger(__name__)   de...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...nsforms import functional as F   logger = logging.get_logger(__name__)   def get_resize_output_image_size(imag...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `get_max_height_width`

Occurrences: 2

Context: ...ax(width, min_len)     return height, width   def get_max_height_width(images_list: list[list["torch.Tensor"]]) -> tuple...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 2

Context: ...s F   logger = logging.get_logger(__name__)   def get_resize_output_image_size(image: "torch.Tensor", size: SizeDict) -> tuple[i...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `group_images`

Occurrences: 2

Context: ...y nested list to a nested list             for i, group_images in enumerate(split_images):                 split...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 4

Context: ...rocessorFast,     BatchFeature,     SizeDict,     group_images_by_shape,     reorder_images, ) from ...image_utils import...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `grouped_images`

Occurrences: 6

Context: ...atch of images for the model.         """         grouped_images, grouped_images_index = group_images_by_shape(   ...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 6

Context: ...or the model.         """         grouped_images, grouped_images_index = group_images_by_shape(             images, is_n...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...):     resample = PILImageResampling.BILINEAR     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...ing import Optional, Union  import torch  from ...image_processing_utils_fast import (     BaseImageProcessorFast,     BatchFea...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `image_sizes`

Occurrences: 4

Context: ...d width across all images in a batch.     """     image_sizes = []     for images in images_list:         for i...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...INEAR     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET_STANDARD_STD     do_resize = True     ...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...up_images_by_shape,     reorder_images, ) from ...image_utils import (     IMAGENET_STANDARD_MEAN,     IMAGENET...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `images_list`

Occurrences: 2

Context: ...  return height, width   def get_max_height_width(images_list: list[list["torch.Tensor"]]) -> tuple[int, int]: ...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `input_height`

Occurrences: 2

Context: ...             Output size of the mask.     """     input_height, input_width = image.size()[-2:]     mask = torch...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `input_width`

Occurrences: 2

Context: ...utput size of the mask.     """     input_height, input_width = image.size()[-2:]     mask = torch.zeros(output...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `is_nested`

Occurrences: 6

Context: ...ndex = group_images_by_shape(             images, is_nested=True, disable_grouping=disable_grouping         )...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `is_torchvision_available`

Occurrences: 2

Context: ... from ...utils import TensorType, auto_docstring, is_torchvision_available, logging from .image_processing_idefics2 import I...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `longest_edge`

Occurrences: 5

Context: ...ut image containing the keys "shortest_edge" and "longest_edge".      Returns:         The output size of the im...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `make_nested_list_of_images`

Occurrences: 2

Context: ..._STD,     ImageInput,     PILImageResampling,     make_nested_list_of_images, ) from ...processing_utils import Unpack from .....

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `make_pixel_mask`

Occurrences: 1

Context: ...e_sizes)     return (max_height, max_width)   def make_pixel_mask(image: "torch.Tensor", output_size: tuple[int, in...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `max_height`

Occurrences: 6

Context: ...       image_sizes.append(image.size()[-2:])      max_height = max(size[0] for size in image_sizes)     max_wi...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `max_len`

Occurrences: 5

Context: ...size()[-2:]      min_len = size.shortest_edge     max_len = size.longest_edge     aspect_ratio = width / he...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `max_num_images`

Occurrences: 3

Context: ...           # Get max images per batch             max_num_images = max(len(images_) for images_ in processed_image...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `max_width`

Occurrences: 6

Context: ...height = max(size[0] for size in image_sizes)     max_width = max(size[1] for size in image_sizes)     return...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `mid_height`

Occurrences: 5

Context: ...ze()[-2:]          mid_width = width // 2         mid_height = height // 2          batch_split_images = [    ...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `mid_width`

Occurrences: 5

Context: ...      height, width = images.size()[-2:]          mid_width = width // 2         mid_height = height // 2    ...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `min_len`

Occurrences: 3

Context: ...   """     height, width = image.size()[-2:]      min_len = size.shortest_edge     max_len = size.longest_e...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...= {"shortest_edge": 378, "longest_edge": 980}     model_input_names = ["pixel_values", "pixel_attention_mask"]     va...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `new_size`

Occurrences: 3

Context: ....shortest_edge and size.longest_edge:             new_size = get_resize_output_image_size(image, size)      ...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `original_size`

Occurrences: 7

Context: ...the corresponding pixel mask.         """         original_size = image.shape[-2:]         padding_bottom = padde...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `output_size`

Occurrences: 3

Context: ...dth)   def make_pixel_mask(image: "torch.Tensor", output_size: tuple[int, int]) -> "torch.Tensor":     """     ...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `padded_size`

Occurrences: 6

Context: ...    def pad(         self, image: "torch.Tensor", padded_size: tuple[int, int], fill: int = 0     ) -> tuple["t...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `padding_bottom`

Occurrences: 3

Context: ...         original_size = image.shape[-2:]         padding_bottom = padded_size[0] - original_size[0]         paddi...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `padding_mode`

Occurrences: 1

Context: ...         image = F.pad(image, padding, fill=fill, padding_mode="constant")          # Create pixel mask to match...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `padding_right`

Occurrences: 3

Context: ...ottom = padded_size[0] - original_size[0]         padding_right = padded_size[1] - original_size[1]          if p...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `pixel_attention_mask`

Occurrences: 2

Context: ...": 980}     model_input_names = ["pixel_values", "pixel_attention_mask"]     valid_kwargs = Idefics2ImageProcessorKwargs...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `pixel_attention_masks`

Occurrences: 3

Context: ...ed_images[0][0].device,             )             pixel_attention_masks = torch.zeros(                 len(processed_imag...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `pixel_mask`

Occurrences: 3

Context: ...xel mask to match the slow implementation         pixel_mask = torch.zeros(padded_size, dtype=torch.int64, dev...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ...8, "longest_edge": 980}     model_input_names = ["pixel_values", "pixel_attention_mask"]     valid_kwargs = Idef...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `preprocess`

Occurrences: 2

Context: ...rn image, pixel_mask      @auto_docstring     def preprocess(self, images: ImageInput, **kwargs: Unpack[Idefic...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `processed_images`

Occurrences: 13

Context: ...ed_images_grouped[shape] = stacked_images         processed_images = reorder_images(processed_images_grouped, groupe...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 3

Context: ...sable_grouping=disable_grouping         )         processed_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `processed_images_padded`

Occurrences: 3

Context: ...t_max_height_width(processed_images)              processed_images_padded = torch.zeros(                 len(processed_imag...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...mpling,     make_nested_list_of_images, ) from ...processing_utils import Unpack from ...utils import TensorType, au...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `reorder_images`

Occurrences: 4

Context: ...ure,     SizeDict,     group_images_by_shape,     reorder_images, ) from ...image_utils import (     IMAGENET_STAN...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...e and normalize             stacked_images = self.rescale_and_normalize(                 stacked_images, do_rescale, resc...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...polationMode"],         do_rescale: bool,         rescale_factor: float,         do_normalize: bool,         image...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `resize`

Occurrences: 6

Context: ...     image (`torch.Tensor`):             Image to resize.         size (`SizeDict`):             Size of t...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `resized_images`

Occurrences: 2

Context: ...ed_images_grouped[shape] = stacked_images         resized_images = reorder_images(resized_images_grouped, grouped_...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `resized_images_grouped`

Occurrences: 3

Context: ...sable_grouping=disable_grouping         )         resized_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...        disable_grouping: Optional[bool],         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `shortest_edge`

Occurrences: 5

Context: ...    Size of the output image containing the keys "shortest_edge" and "longest_edge".      Returns:         The ou...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `split_images`

Occurrences: 6

Context: ...s(images, expected_ndims=expected_ndims)      def split_images(         self,         images: "torch.Tensor",   ...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `split_images_grouped`

Occurrences: 3

Context: ...sable_grouping=disable_grouping         )         split_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `stacked_images`

Occurrences: 12

Context: ...     split_images_grouped = {}         for shape, stacked_images in grouped_images.items():             if do_imag...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...d_images}          return BatchFeature(data=data, tensor_type=return_tensors)   __all__ = ["Idefics2ImageProces...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `torch`

Occurrences: 23

Context: ...nse.   from typing import Optional, Union  import torch  from ...image_processing_utils_fast import (    ...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `torchvision.transforms`

Occurrences: 1

Context: ..._to_rgb   if is_torchvision_available():     from torchvision.transforms import functional as F   logger = logging.get_log...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...sions and # limitations under the License.   from typing import Optional, Union  import torch  from ...ima...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...es = ["pixel_values", "pixel_attention_mask"]     valid_kwargs = Idefics2ImageProcessorKwargs      def convert_t...

[View in documentation](image_processing_idefics2_fast.py_docs.md)

