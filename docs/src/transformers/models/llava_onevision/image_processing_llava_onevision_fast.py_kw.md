# Keywords: image_processing_llava_onevision_fast.py

**File**: `src/transformers/models/llava_onevision/image_processing_llava_onevision_fast.py`
**Keywords extracted**: 116

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... from ...image_processing_utils_fast import (     BaseImageProcessorFast,     divide_to_patches,     group_images_by_shape...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `BatchFeature`

Occurrences: 4

Context: ...ional as F  from ...image_processing_utils import BatchFeature, get_patch_output_size, select_best_resolution fr...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `ChannelDimension`

Occurrences: 9

Context: ... (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     Size...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2024 the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...N,     OPENAI_CLIP_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     SizeDict,     get_im...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 5

Context: ...rget_resolution: tuple,         interpolation: "F.InterpolationMode",         input_data_format: ChannelDimension,   ...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `LlavaImageProcessorFast`

Occurrences: 1

Context: ...sformers.models.llava.image_processing_llava_fast.LlavaImageProcessorFast.pad_to_square     def pad_to_square(         self...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `LlavaOnevisionImageProcessorFast`

Occurrences: 2

Context: ...isionImageProcessorKwargs   @auto_docstring class LlavaOnevisionImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `LlavaOnevisionImageProcessorKwargs`

Occurrences: 4

Context: ...ing from .image_processing_llava_onevision import LlavaOnevisionImageProcessorKwargs   @auto_docstring class LlavaOnevisionImageProces...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `NumPy`

Occurrences: 1

Context: ...urns:             list["torch.Tensor"]: A list of NumPy arrays containing the processed image patches.   ...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...imitations under the License.  from typing import Optional, Union  import torch from torchvision.transforms....

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `SizeDict`

Occurrences: 4

Context: ...sion,     ImageInput,     PILImageResampling,     SizeDict,     get_image_size, ) from ...processing_utils i...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TensorType, auto_docstring from .image_processing_llava_onev...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...instance(grid_pinpoints, list):             raise TypeError("grid_pinpoints must be a list of possible resolu...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...get_image_size, ) from ...processing_utils import Unpack from ...utils import TensorType, auto_docstring f...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...kground_color) != num_channels:             raise ValueError(                 f"background_color must have no ...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ues", "image_sizes", "batch_num_images"]      def __init__(self, **kwargs: Unpack[LlavaOnevisionImageProcess...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `_get_image_patches`

Occurrences: 2

Context: ...ng=padding)          return padded_image      def _get_image_patches(         self,         image: "torch.Tensor",    ...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `_get_padding_size`

Occurrences: 2

Context: ...         )          return resized_image      def _get_padding_size(self, original_resolution: tuple, target_resoluti...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `_pad_for_batching`

Occurrences: 2

Context: ... + patches          return image_patches      def _pad_for_batching(         self,         pixel_values: list["torch....

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `_pad_for_patching`

Occurrences: 2

Context: ..., paste_y, paste_x + r_x, paste_y + r_y]      def _pad_for_patching(         self, image: "torch.Tensor", target_reso...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...s         ]          return pixel_values      def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `_resize_for_patching`

Occurrences: 2

Context: ...cess(images, batch_num_images, **kwargs)      def _resize_for_patching(         self,         image: "torch.Tensor",    ...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...ls import Unpack from ...utils import TensorType, auto_docstring from .image_processing_llava_onevision import Lla...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `background_color`

Occurrences: 9

Context: ....pad_to_square(                     images=image, background_color=tuple(int(x * 255) for x in self.image_mean)     ...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `batch_num_images`

Occurrences: 9

Context: ...el_input_names = ["pixel_values", "image_sizes", "batch_num_images"]      def __init__(self, **kwargs: Unpack[LlavaO...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ...n array of pixel values of each images of shape (`batch_size`, `num_patches`, `image_in_3D`)          Returns:...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `best_resolution`

Occurrences: 3

Context: ...mage, channel_dim=ChannelDimension.FIRST)         best_resolution = select_best_resolution(image_size, possible_res...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...                     stacked_image_patches = self.center_crop(stacked_image_patches, crop_size)                ...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `channel_dim`

Occurrences: 1

Context: ...oints          image_size = get_image_size(image, channel_dim=ChannelDimension.FIRST)         best_resolution =...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `crop_size`

Occurrences: 6

Context: ..., "width": 384}     default_to_square = False     crop_size = None     do_resize = True     do_center_crop = ...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `default_to_square`

Occurrences: 1

Context: ..._STD     size = {"height": 384, "width": 384}     default_to_square = False     crop_size = None     do_resize = True...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `disable_grouping`

Occurrences: 3

Context: ...oat, list[float]]],         do_pad: bool,         disable_grouping: Optional[bool],         return_tensors: Optional...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `divide_to_patches`

Occurrences: 2

Context: ...ils_fast import (     BaseImageProcessorFast,     divide_to_patches,     group_images_by_shape,     reorder_images, )...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `do_center_crop`

Occurrences: 3

Context: ...lse     crop_size = None     do_resize = True     do_center_crop = None     do_rescale = True     do_normalize = T...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `do_convert_rgb`

Occurrences: 1

Context: ...    do_rescale = True     do_normalize = True     do_convert_rgb = True     do_pad = True     image_grid_pinpoints...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...  do_center_crop = None     do_rescale = True     do_normalize = True     do_convert_rgb = True     do_pad = Tru...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `do_pad`

Occurrences: 3

Context: ...do_normalize = True     do_convert_rgb = True     do_pad = True     image_grid_pinpoints = [[384, 384], [3...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...   do_resize = True     do_center_crop = None     do_rescale = True     do_normalize = True     do_convert_rgb...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `do_resize`

Occurrences: 3

Context: ...efault_to_square = False     crop_size = None     do_resize = True     do_center_crop = None     do_rescale =...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `functional`

Occurrences: 2

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils import Batch...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `get_image_size`

Occurrences: 4

Context: ...eInput,     PILImageResampling,     SizeDict,     get_image_size, ) from ...processing_utils import Unpack from .....

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `get_patch_output_size`

Occurrences: 3

Context: ...om ...image_processing_utils import BatchFeature, get_patch_output_size, select_best_resolution from ...image_processing_...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `grid_pinpoints`

Occurrences: 5

Context: ...     self,         image: "torch.Tensor",         grid_pinpoints,         size: tuple,         patch_size: int,   ...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 2

Context: ...aseImageProcessorFast,     divide_to_patches,     group_images_by_shape,     reorder_images, ) from ...image_utils import...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `grouped_image_patches`

Occurrences: 2

Context: ... processed_image_patches_grouped = {}             grouped_image_patches, grouped_image_patches_index = group_images_by_sh...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `grouped_image_patches_index`

Occurrences: 2

Context: ...s_grouped = {}             grouped_image_patches, grouped_image_patches_index = group_images_by_shape(                 image_pa...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `image_grid_pinpoints`

Occurrences: 3

Context: ...e     do_convert_rgb = True     do_pad = True     image_grid_pinpoints = [[384, 384], [384, 768], [384, 1152], [384, 153...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `image_mean`

Occurrences: 4

Context: ...t):     resample = PILImageResampling.BICUBIC     image_mean = OPENAI_CLIP_MEAN     image_std = OPENAI_CLIP_ST...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `image_patches`

Occurrences: 5

Context: ... size=size, interpolation=interpolation)          image_patches = [resized_original_image] + patches          ret...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `image_processing_llava_fast`

Occurrences: 1

Context: ...   )      # Copied from transformers.models.llava.image_processing_llava_fast.LlavaImageProcessorFast.pad_to_square     def pad...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `image_processing_llava_onevision`

Occurrences: 1

Context: ... ...utils import TensorType, auto_docstring from .image_processing_llava_onevision import LlavaOnevisionImageProcessorKwargs   @auto...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils import BatchFeature, get_patch_output_size, selec...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...patch_output_size, select_best_resolution from ...image_processing_utils_fast import (     BaseImageProcessorFast,     divide_t...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `image_size`

Occurrences: 2

Context: ...   possible_resolutions = grid_pinpoints          image_size = get_image_size(image, channel_dim=ChannelDimens...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `image_sizes`

Occurrences: 5

Context: ...rKwargs     model_input_names = ["pixel_values", "image_sizes", "batch_num_images"]      def __init__(self, **k...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...ing.BICUBIC     image_mean = OPENAI_CLIP_MEAN     image_std = OPENAI_CLIP_STD     size = {"height": 384, "wid...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...up_images_by_shape,     reorder_images, ) from ...image_utils import (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_ST...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `input_data_format`

Occurrences: 7

Context: ...    interpolation: "F.InterpolationMode",         input_data_format: ChannelDimension,     ) -> "torch.Tensor":      ...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `llava_onevision`

Occurrences: 1

Context: ...omatically generated from src/transformers/models/llava_onevision/modular_llava_onevision.py. #               Do NO...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `max_dim`

Occurrences: 5

Context: ...ch the number of channels"             )          max_dim = max(height, width)         paste_x_left = (max_...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `max_patch`

Occurrences: 2

Context: ....Tensor`]: The padded images.         """         max_patch = max(len(x) for x in pixel_values)         pixel...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...d_kwargs = LlavaOnevisionImageProcessorKwargs     model_input_names = ["pixel_values", "image_sizes", "batch_num_imag...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `modular_llava_onevision`

Occurrences: 2

Context: ...ated from src/transformers/models/llava_onevision/modular_llava_onevision.py. #               Do NOT edit this file manuall...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `need_patching`

Occurrences: 2

Context: ...# only single image patching is supported         need_patching = [n == 1 for n in batch_num_images for _ in rang...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `new_height`

Occurrences: 2

Context: ...The resized and padded image.         """         new_height, new_width = get_patch_output_size(image, target_...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `new_resolution`

Occurrences: 2

Context: ...ile maintaining aspect ratio.         """         new_resolution = get_patch_output_size(image, target_resolution,...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...and padded image.         """         new_height, new_width = get_patch_output_size(image, target_resolution,...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...ight == width:             return images          num_channels = images.shape[1] if len(images.shape) == 4 else ...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `num_of_patches`

Occurrences: 1

Context: ...Tensor"]:         """         Pads images on the `num_of_patches` dimension with zeros to form a batch of same num...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `num_patches`

Occurrences: 1

Context: ...el values of each images of shape (`batch_size`, `num_patches`, `image_in_3D`)          Returns:             li...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `original_height`

Occurrences: 2

Context: ...lution: tuple, target_resolution: tuple):         original_height, original_width = original_resolution         tar...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `original_resolution`

Occurrences: 2

Context: ...rn resized_image      def _get_padding_size(self, original_resolution: tuple, target_resolution: tuple):         origin...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `original_width`

Occurrences: 2

Context: ...rget_resolution: tuple):         original_height, original_width = original_resolution         target_height, targ...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `pad_to_square`

Occurrences: 3

Context: ...        else:                 padded_image = self.pad_to_square(                     images=image, background_col...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `padded_image`

Occurrences: 6

Context: ..._size(new_resolution, target_resolution)          padded_image = F.pad(image, padding=padding)          return p...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `padded_images`

Occurrences: 2

Context: ...y_right = max_dim - height - paste_y_left         padded_images = F.pad(             images, padding=[paste_x_lef...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `paste_x`

Occurrences: 3

Context: ..._height, target_width = target_resolution         paste_x, r_x = divmod(target_width - original_width, 2)  ...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `paste_x_left`

Occurrences: 3

Context: ...  )          max_dim = max(height, width)         paste_x_left = (max_dim - width) // 2         paste_y_left = (...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `paste_x_right`

Occurrences: 2

Context: ...   paste_y_left = (max_dim - height) // 2         paste_x_right = max_dim - width - paste_x_left         paste_y_...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `paste_y`

Occurrences: 3

Context: ... divmod(target_width - original_width, 2)         paste_y, r_y = divmod(target_height - original_height, 2)...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `paste_y_left`

Occurrences: 3

Context: ...    paste_x_left = (max_dim - width) // 2         paste_y_left = (max_dim - height) // 2         paste_x_right =...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `paste_y_right`

Occurrences: 2

Context: ..._x_right = max_dim - width - paste_x_left         paste_y_right = max_dim - height - paste_y_left         padded_...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `patch_size`

Occurrences: 9

Context: ...     grid_pinpoints,         size: tuple,         patch_size: int,         interpolation: "F.InterpolationMode...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `pixel_values`

Occurrences: 8

Context: ...ionImageProcessorKwargs     model_input_names = ["pixel_values", "image_sizes", "batch_num_images"]      def __i...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `possible_resolutions`

Occurrences: 2

Context: ...ust be a list of possible resolutions.")          possible_resolutions = grid_pinpoints          image_size = get_image_...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `preprocess`

Occurrences: 2

Context: ...).__init__(**kwargs)      @auto_docstring     def preprocess(self, images: ImageInput, **kwargs: Unpack[LlavaO...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `processed_image_patches`

Occurrences: 5

Context: ...rouped[shape] = stacked_image_patches             processed_image_patches = reorder_images(processed_image_patches_grouped,...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `processed_image_patches_grouped`

Occurrences: 3

Context: ...images by size for batched processing             processed_image_patches_grouped = {}             grouped_image_patches, grouped_i...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `processed_images`

Occurrences: 8

Context: ...         **kwargs,     ) -> BatchFeature:         processed_images = []         image_sizes = []          # only sin...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ling,     SizeDict,     get_image_size, ) from ...processing_utils import Unpack from ...utils import TensorType, au...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `reorder_images`

Occurrences: 2

Context: ...divide_to_patches,     group_images_by_shape,     reorder_images, ) from ...image_utils import (     OPENAI_CLIP_M...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...lize                 stacked_image_patches = self.rescale_and_normalize(                     stacked_image_patches, do_re...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...size: SizeDict,         do_rescale: bool,         rescale_factor: float,         do_normalize: bool,         image...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `resized_image`

Occurrences: 4

Context: ..._data_format)          # Resize the image         resized_image = self.resize(             image=image,          ...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `resized_original_image`

Occurrences: 2

Context: ...ches(padded_image, patch_size=patch_size)         resized_original_image = F.resize(image, size=size, interpolation=interp...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...        disable_grouping: Optional[bool],         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `select_best_resolution`

Occurrences: 2

Context: ...utils import BatchFeature, get_patch_output_size, select_best_resolution from ...image_processing_utils_fast import (     ...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `shortest_edge`

Occurrences: 3

Context: ...dth)         else:             size_tuple = (size.shortest_edge, size.shortest_edge)          # Determine the pat...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `size_tuple`

Occurrences: 3

Context: ... size and size.height and size.width:             size_tuple = (size.height, size.width)         else:        ...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `stacked_image_patches`

Occurrences: 8

Context: ...ble_grouping             )             for shape, stacked_image_patches in grouped_image_patches.items():                ...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `target_height`

Occurrences: 2

Context: ...ght, original_width = original_resolution         target_height, target_width = target_resolution         paste_x...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `target_resolution`

Occurrences: 8

Context: ...     self,         image: "torch.Tensor",         target_resolution: tuple,         interpolation: "F.InterpolationMo...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `target_width`

Occurrences: 2

Context: ...idth = original_resolution         target_height, target_width = target_resolution         paste_x, r_x = divmod...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...batch_num_images": batch_num_images},             tensor_type=return_tensors,         )      # Copied from tran...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `torch`

Occurrences: 22

Context: ...ense.  from typing import Optional, Union  import torch from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ... typing import Optional, Union  import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `transformers.models.llava.image_processing_llava_fast.LlavaImageProcessorFast.pad_to_square`

Occurrences: 1

Context: ...type=return_tensors,         )      # Copied from transformers.models.llava.image_processing_llava_fast.LlavaImageProcessorFast.pad_to_square     def pad_to_square(         self,         imag...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional, Union  import torch from torchvi...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...36], [2304, 1920], [2304, 2304]]  # fmt: skip     valid_kwargs = LlavaOnevisionImageProcessorKwargs     model_in...

[View in documentation](image_processing_llava_onevision_fast.py_docs.md)

