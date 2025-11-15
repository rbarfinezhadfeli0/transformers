# Keywords: image_processing_fuyu.py

**File**: `src/transformers/models/fuyu/image_processing_fuyu.py`
**Keywords extracted**: 159

---

## Keyword Index

### `ArthurZucker`

Occurrences: 1

Context: ...dth"]          # TODO refer to https://github.com/ArthurZucker/transformers/blob/0f0a3fe5ca5697ee58faeb5b53f049a...

[View in documentation](image_processing_fuyu.py_docs.md)

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transf...

[View in documentation](image_processing_fuyu.py_docs.md)

### `BatchFeature`

Occurrences: 7

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import ( ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `ChannelDimension`

Occurrences: 25

Context: ...ension_format, ) from ...image_utils import (     ChannelDimension,     ImageInput,     PILImageResampling,     Size...

[View in documentation](image_processing_fuyu.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ...d issues with tokenizers casting `LongTensor` to `FloatTensor`         for k, v in self.items():             if...

[View in documentation](image_processing_fuyu.py_docs.md)

### `FuyuBatchFeature`

Occurrences: 4

Context: ...adding_value: float     padding_mode: str   class FuyuBatchFeature(BatchFeature):     """     BatchFeature class for...

[View in documentation](image_processing_fuyu.py_docs.md)

### `FuyuImageProcessor`

Occurrences: 2

Context: ... self.data = new_data         return self   class FuyuImageProcessor(BaseImageProcessor):     """     This class shoul...

[View in documentation](image_processing_fuyu.py_docs.md)

### `FuyuImagesKwargs`

Occurrences: 2

Context: ...images or a list of images or an image.")   class FuyuImagesKwargs(ImagesKwargs, total=False):     r"""     patch_si...

[View in documentation](image_processing_fuyu.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_fuyu.py_docs.md)

### `ImageInput`

Occurrences: 6

Context: ......image_utils import (     ChannelDimension,     ImageInput,     PILImageResampling,     SizeDict,     get_im...

[View in documentation](image_processing_fuyu.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...cess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import (     TensorType,     filter...

[View in documentation](image_processing_fuyu.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ... tensors to avoid issues with tokenizers casting `LongTensor` to `FloatTensor`         for k, v in self.items(...

[View in documentation](image_processing_fuyu.py_docs.md)

### `Optional`

Occurrences: 27

Context: ...lass for Fuyu."""  import math from typing import Optional, Union  import numpy as np  from ...image_process...

[View in documentation](image_processing_fuyu.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ues to device by calling `v.to(*args, **kwargs)` (PyTorch only). This should support casting in         dif...

[View in documentation](image_processing_fuyu.py_docs.md)

### `SizeDict`

Occurrences: 2

Context: ...sion,     ImageInput,     PILImageResampling,     SizeDict,     get_image_size,     infer_channel_dimension_...

[View in documentation](image_processing_fuyu.py_docs.md)

### `TensorType`

Occurrences: 8

Context: ...ls import ImagesKwargs from ...utils import (     TensorType,     filter_out_non_signature_kwargs,     is_torc...

[View in documentation](image_processing_fuyu.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ..._of_images(image) for image in images]      raise ValueError("images must be a list of list of images or a lis...

[View in documentation](image_processing_fuyu.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...   ]     valid_kwargs = FuyuImagesKwargs      def __init__(         self,         do_resize: bool = True,   ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `_convert_tensor`

Occurrences: 2

Context: ..._tensor_fns(tensor_type=tensor_type)          def _convert_tensor(elem):             if is_tensor(elem):           ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `_safe_convert_tensor`

Occurrences: 4

Context: ...m             return as_tensor(elem)          def _safe_convert_tensor(elem):             try:                 return _c...

[View in documentation](image_processing_fuyu.py_docs.md)

### `as_tensor`

Occurrences: 2

Context: ...None:             return self          is_tensor, as_tensor = self._get_is_as_tensor_fns(tensor_type=tensor_t...

[View in documentation](image_processing_fuyu.py_docs.md)

### `as_tuple`

Occurrences: 1

Context: ...       patches_inds = torch.nonzero(patches_mask, as_tuple=True)[0]                  indices_in_stream_per_b...

[View in documentation](image_processing_fuyu.py_docs.md)

### `batch_image_input_ids`

Occurrences: 4

Context: ...ce, including ones with no image present.         batch_image_input_ids: list[list[torch.Tensor]] = []         for batch_...

[View in documentation](image_processing_fuyu.py_docs.md)

### `batch_image_patches`

Occurrences: 3

Context: ...    images: list[list[torch.Tensor]] = []         batch_image_patches: list[list[torch.Tensor]] = []         # Image in...

[View in documentation](image_processing_fuyu.py_docs.md)

### `batch_images`

Occurrences: 17

Context: ...a single sample are not yet supported.")          batch_images = make_list_of_list_of_images(images)          va...

[View in documentation](image_processing_fuyu.py_docs.md)

### `batch_index`

Occurrences: 5

Context: ...ut_ids: list[list[torch.Tensor]] = []         for batch_index in range(image_input.shape[0]):             image...

[View in documentation](image_processing_fuyu.py_docs.md)

### `batch_size`

Occurrences: 7

Context: ...s faster but does not handle non-squares          batch_size, channels, _, _ = image.shape         unfolded_al...

[View in documentation](image_processing_fuyu.py_docs.md)

### `channel_dim`

Occurrences: 2

Context: ...e_sizes = [             get_image_size(images[0], channel_dim=input_data_format) for images in batch_images if ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `channels_first`

Occurrences: 4

Context: ...image is used. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_fuyu.py_docs.md)

### `channels_last`

Occurrences: 4

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_fuyu.py_docs.md)

### `constant_values`

Occurrences: 4

Context: ...tr, int],         mode: str = "constant",         constant_values: float = 1.0,         data_format: Optional[Union...

[View in documentation](image_processing_fuyu.py_docs.md)

### `convert_to_tensors`

Occurrences: 1

Context: ...of tensors and lists of tensors.     """      def convert_to_tensors(self, tensor_type: Optional[Union[str, TensorType...

[View in documentation](image_processing_fuyu.py_docs.md)

### `count_nonzero`

Occurrences: 1

Context: ...laceholder_id                 num_patches = torch.count_nonzero(patches_mask)                 indices = torch.ara...

[View in documentation](image_processing_fuyu.py_docs.md)

### `data_format`

Occurrences: 12

Context: ...Resampling = PILImageResampling.BILINEAR,         data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `do_normalize`

Occurrences: 14

Context: ...dding mode to use when padding the image.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `do_pad`

Occurrences: 12

Context: ...image e.g. `PILImageResampling.BILINEAR`.         do_pad (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `do_rescale`

Occurrences: 21

Context: ...iation to use when normalizing the image.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `do_resize`

Occurrences: 14

Context: ...e inserted in a token stream.       Args:         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 2

Context: ...Kwargs from ...utils import (     TensorType,     filter_out_non_signature_kwargs,     is_torch_available,     is_torch_device,    ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `first_image_in_list`

Occurrences: 3

Context: ...irst batch contains no images. See #36682         first_image_in_list = [images for images in batch_images if images][0...

[View in documentation](image_processing_fuyu.py_docs.md)

### `full_like`

Occurrences: 2

Context: ...              indices_in_stream_per_batch = torch.full_like(subseq_image_input_ids, -1)                 indic...

[View in documentation](image_processing_fuyu.py_docs.md)

### `get_image_size`

Occurrences: 5

Context: ...eInput,     PILImageResampling,     SizeDict,     get_image_size,     infer_channel_dimension_format,     is_scale...

[View in documentation](image_processing_fuyu.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._available():     import torch   logger = logging.get_logger(__name__)   def make_list_of_list_of_images(     ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `get_num_patches`

Occurrences: 2

Context: ...e(data=data, tensor_type=return_tensors)      def get_num_patches(self, image_height: int, image_width: int, patch_...

[View in documentation](image_processing_fuyu.py_docs.md)

### `get_size_dict`

Occurrences: 2

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     pad,     re...

[View in documentation](image_processing_fuyu.py_docs.md)

### `height_scale_factor`

Occurrences: 2

Context: ... target_height:             return image          height_scale_factor = target_height / image_height         width_scal...

[View in documentation](image_processing_fuyu.py_docs.md)

### `image_height`

Occurrences: 16

Context: ....ndarray`: The resized image.         """         image_height, image_width = get_image_size(image, input_data_f...

[View in documentation](image_processing_fuyu.py_docs.md)

### `image_input`

Occurrences: 8

Context: ...rocess_with_tokenizer_info(         self,         image_input: "torch.Tensor",         image_present: "torch.Te...

[View in documentation](image_processing_fuyu.py_docs.md)

### `image_input_ids`

Occurrences: 6

Context: ... model_input_names = [         "images",         "image_input_ids",         "image_patches",         "image_patch_i...

[View in documentation](image_processing_fuyu.py_docs.md)

### `image_mean`

Occurrences: 14

Context: ...          Whether to normalize the image.         image_mean (`float`, *optional*, defaults to 0.5):          ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `image_newline_id`

Occurrences: 3

Context: ...nsor",         image_placeholder_id: int,         image_newline_id: int,         variable_sized: bool,         patch...

[View in documentation](image_processing_fuyu.py_docs.md)

### `image_patch_indices_per_batch`

Occurrences: 5

Context: ...age_input_ids",         "image_patches",         "image_patch_indices_per_batch",         "image_patch_indices_per_subsequence", ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `image_patch_indices_per_subsequence`

Occurrences: 5

Context: ...        "image_patch_indices_per_batch",         "image_patch_indices_per_subsequence",     ]     valid_kwargs = FuyuImagesKwargs      ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `image_patch_input_indices`

Occurrences: 1

Context: ...e_patches.append(image_patches)          # Create image_patch_input_indices, where non-negative values correspond to image pa...

[View in documentation](image_processing_fuyu.py_docs.md)

### `image_patches`

Occurrences: 5

Context: ...    "images",         "image_input_ids",         "image_patches",         "image_patch_indices_per_batch",       ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `image_placeholder_id`

Occurrences: 4

Context: ...        image_unpadded_w: "torch.Tensor",         image_placeholder_id: int,         image_newline_id: int,         vari...

[View in documentation](image_processing_fuyu.py_docs.md)

### `image_present`

Occurrences: 3

Context: ...elf,         image_input: "torch.Tensor",         image_present: "torch.Tensor",         image_unpadded_h: "torch...

[View in documentation](image_processing_fuyu.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size...

[View in documentation](image_processing_fuyu.py_docs.md)

### `image_scale_factors`

Occurrences: 3

Context: ...         # scale_h is the same as scale_w         image_scale_factors = [             [resized_size[0] / original_size[...

[View in documentation](image_processing_fuyu.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...ges if images]         image_unpadded_heights = [[image_size[0]] for image_size in image_sizes]         image_...

[View in documentation](image_processing_fuyu.py_docs.md)

### `image_sizes`

Occurrences: 4

Context: ...for images in batch_images             ]          image_sizes = [get_image_size(images[0], channel_dim=input_da...

[View in documentation](image_processing_fuyu.py_docs.md)

### `image_std`

Occurrences: 14

Context: ...e mean to use when normalizing the image.         image_std (`float`, *optional*, defaults to 0.5):          ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     pad,     resize,     to_channel_dime...

[View in documentation](image_processing_fuyu.py_docs.md)

### `image_unpadded_h`

Occurrences: 3

Context: ...",         image_present: "torch.Tensor",         image_unpadded_h: "torch.Tensor",         image_unpadded_w: "torch...

[View in documentation](image_processing_fuyu.py_docs.md)

### `image_unpadded_heights`

Occurrences: 3

Context: ...at) for images in batch_images if images]         image_unpadded_heights = [[image_size[0]] for image_size in image_sizes]...

[View in documentation](image_processing_fuyu.py_docs.md)

### `image_unpadded_w`

Occurrences: 3

Context: ...        image_unpadded_h: "torch.Tensor",         image_unpadded_w: "torch.Tensor",         image_placeholder_id: in...

[View in documentation](image_processing_fuyu.py_docs.md)

### `image_unpadded_widths`

Occurrences: 3

Context: ...e_size[0]] for image_size in image_sizes]         image_unpadded_widths = [[image_size[1]] for image_size in image_sizes]...

[View in documentation](image_processing_fuyu.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...esize,     to_channel_dimension_format, ) from ...image_utils import (     ChannelDimension,     ImageInput,   ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `image_width`

Occurrences: 17

Context: ... resized image.         """         image_height, image_width = get_image_size(image, input_data_format)       ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `images_list`

Occurrences: 1

Context: ...      # NOTE: we can't slice the first image with images_list[0][0] if the first batch contains no images. See ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `img_h`

Occurrences: 1

Context: ...ch         dimensions. The image output is always img_h, img_w of (1080, 1920)          Then, it patches ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `img_w`

Occurrences: 1

Context: ...    dimensions. The image output is always img_h, img_w of (1080, 1920)          Then, it patches up thes...

[View in documentation](image_processing_fuyu.py_docs.md)

### `index_offset`

Occurrences: 3

Context: ...e_input_ids in batch_image_input_ids:             index_offset = 0             per_batch_indices = []           ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `indices_in_stream_per_batch`

Occurrences: 3

Context: ...-1 representing non-index tokens.                 indices_in_stream_per_batch = torch.full_like(subseq_image_input_ids, -1)    ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `indices_in_stream_per_subsequence`

Occurrences: 3

Context: ..._like(subseq_image_input_ids, -1)                 indices_in_stream_per_subsequence = torch.full_like(subseq_image_input_ids, -1)    ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 2

Context: ...Resampling,     SizeDict,     get_image_size,     infer_channel_dimension_format,     is_scaled_image,     is_valid_image,     mak...

[View in documentation](image_processing_fuyu.py_docs.md)

### `input_data_format`

Occurrences: 25

Context: ...nal[Union[str, ChannelDimension]] = None,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `is_floating_point`

Occurrences: 1

Context: ...eck if v is a floating point             if torch.is_floating_point(elem):                 # cast and send to device ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...age_size,     infer_channel_dimension_format,     is_scaled_image,     is_valid_image,     make_list_of_images,    ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `is_tensor`

Occurrences: 2

Context: ...or_type is None:             return self          is_tensor, as_tensor = self._get_is_as_tensor_fns(tensor_ty...

[View in documentation](image_processing_fuyu.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...sorType,     filter_out_non_signature_kwargs,     is_torch_available,     is_torch_device,     is_torch_dtype,     log...

[View in documentation](image_processing_fuyu.py_docs.md)

### `is_torch_device`

Occurrences: 2

Context: ...non_signature_kwargs,     is_torch_available,     is_torch_device,     is_torch_dtype,     logging,     requires_ba...

[View in documentation](image_processing_fuyu.py_docs.md)

### `is_torch_dtype`

Occurrences: 2

Context: ...     is_torch_available,     is_torch_device,     is_torch_dtype,     logging,     requires_backends, )   if is_to...

[View in documentation](image_processing_fuyu.py_docs.md)

### `is_valid_image`

Occurrences: 2

Context: ...hannel_dimension_format,     is_scaled_image,     is_valid_image,     make_list_of_images,     to_numpy_array,    ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `make_list_of_images`

Occurrences: 2

Context: ...mat,     is_scaled_image,     is_valid_image,     make_list_of_images,     to_numpy_array,     validate_preprocess_argu...

[View in documentation](image_processing_fuyu.py_docs.md)

### `make_list_of_list_of_images`

Occurrences: 2

Context: ...rch   logger = logging.get_logger(__name__)   def make_list_of_list_of_images(     images: Union[list[list[ImageInput]], list[I...

[View in documentation](image_processing_fuyu.py_docs.md)

### `math`

Occurrences: 4

Context: ...se. """Image processor class for Fuyu."""  import math from typing import Optional, Union  import numpy ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ... specifying the size of the patches.     """      model_input_names = [         "images",         "image_input_ids", ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `modeling_vit_mae`

Occurrences: 1

Context: ...b53f049af720b5e98/src/transformers/models/vit_mae/modeling_vit_mae.py#L871         # torch implementation is faster ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `new_data`

Occurrences: 5

Context: ...ds(self, ["torch"])         import torch          new_data = {}         device = kwargs.get("device")       ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `new_h`

Occurrences: 3

Context: ...r(300).cuda() / 30) == 11                         new_h = min(                             image_height, ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `new_height`

Occurrences: 2

Context: ...height_scale_factor, width_scale_factor)          new_height = int(image_height * optimal_scale_factor)       ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `new_v`

Occurrences: 3

Context: ...Data structure is a list of lists                 new_v = []                 for elems in v:             ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `new_w`

Occurrences: 3

Context: ...                        )                         new_w = min(                             image_width,  ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `new_width`

Occurrences: 2

Context: ... int(image_height * optimal_scale_factor)         new_width = int(image_width * optimal_scale_factor)        ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `newline_ids`

Occurrences: 2

Context: ...age_width // patch_width)                         newline_ids = torch.full(                             [tensor...

[View in documentation](image_processing_fuyu.py_docs.md)

### `num_channels`

Occurrences: 9

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                 - `"chann...

[View in documentation](image_processing_fuyu.py_docs.md)

### `num_images`

Occurrences: 1

Context: ...h.Tensor` of shape [batch_size, subsequence_size, num_images]):                 Tensor of 1s and 0s indicating...

[View in documentation](image_processing_fuyu.py_docs.md)

### `num_patches`

Occurrences: 8

Context: ...es_per_dim_w = image_width // patch_width         num_patches = num_patches_per_dim_h * num_patches_per_dim_w  ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `num_patches_per_dim_h`

Occurrences: 2

Context: ...h=} must be divisible by {patch_width}")          num_patches_per_dim_h = image_height // patch_height         num_patche...

[View in documentation](image_processing_fuyu.py_docs.md)

### `num_patches_per_dim_w`

Occurrences: 2

Context: ..._per_dim_h = image_height // patch_height         num_patches_per_dim_w = image_width // patch_width         num_patches ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...t math from typing import Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_fuyu.py_docs.md)

### `optimal_scale_factor`

Occurrences: 3

Context: ...scale_factor = target_width / image_width         optimal_scale_factor = min(height_scale_factor, width_scale_factor)   ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `original_image_sizes`

Occurrences: 2

Context: ...el_dimension_format(first_image_in_list)          original_image_sizes = [             get_image_size(images[0], channel...

[View in documentation](image_processing_fuyu.py_docs.md)

### `original_size`

Occurrences: 2

Context: ..._scale_factors = [             [resized_size[0] / original_size[0]]             for original_size, resized_size i...

[View in documentation](image_processing_fuyu.py_docs.md)

### `overflowing_values`

Occurrences: 1

Context: ...  except:  # noqa E722                 if key == "overflowing_values":                     raise ValueError("Unable to...

[View in documentation](image_processing_fuyu.py_docs.md)

### `pad_image`

Occurrences: 2

Context: ...s,         )         return scaled_image      def pad_image(         self,         image: np.ndarray,        ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `padded_image`

Occurrences: 2

Context: ...adding_right = target_width - image_width         padded_image = pad(             image,             padding=((p...

[View in documentation](image_processing_fuyu.py_docs.md)

### `padding_bottom`

Occurrences: 2

Context: ... padding_top = 0         padding_left = 0         padding_bottom = target_height - image_height         padding_ri...

[View in documentation](image_processing_fuyu.py_docs.md)

### `padding_left`

Occurrences: 2

Context: ..."], size["width"]         padding_top = 0         padding_left = 0         padding_bottom = target_height - imag...

[View in documentation](image_processing_fuyu.py_docs.md)

### `padding_mode`

Occurrences: 14

Context: ....0):         The value to pad the image with.     padding_mode (`str`, *optional*, defaults to "constant"):     ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `padding_right`

Occurrences: 2

Context: ...ing_bottom = target_height - image_height         padding_right = target_width - image_width         padded_image...

[View in documentation](image_processing_fuyu.py_docs.md)

### `padding_top`

Occurrences: 2

Context: ...get_width = size["height"], size["width"]         padding_top = 0         padding_left = 0         padding_bott...

[View in documentation](image_processing_fuyu.py_docs.md)

### `padding_value`

Occurrences: 14

Context: ...h": int}` specifying the size of the patches.     padding_value (`float`, *optional*, defaults to 1.0):         T...

[View in documentation](image_processing_fuyu.py_docs.md)

### `patch_height`

Occurrences: 12

Context: ...tch_size is not None else self.patch_size         patch_height, patch_width = self.patch_size["height"], self.pa...

[View in documentation](image_processing_fuyu.py_docs.md)

### `patch_size`

Occurrences: 41

Context: ...esKwargs(ImagesKwargs, total=False):     r"""     patch_size (`dict[str, int]`, *optional*, defaults to `{"hei...

[View in documentation](image_processing_fuyu.py_docs.md)

### `patch_width`

Occurrences: 13

Context: ...t None else self.patch_size         patch_height, patch_width = self.patch_size["height"], self.patch_size["wid...

[View in documentation](image_processing_fuyu.py_docs.md)

### `patches_inds`

Occurrences: 3

Context: ..._like(subseq_image_input_ids, -1)                 patches_inds = torch.nonzero(patches_mask, as_tuple=True)[0]  ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `patches_mask`

Occurrences: 3

Context: ...      # Indices of image patches.                 patches_mask = subseq_image_input_ids == image_placeholder_id ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `patchify_image`

Occurrences: 3

Context: ...       Then, it patches up these images using the patchify_image function.      - Creating Image Input IDs:       ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `per_batch_indices`

Occurrences: 3

Context: ...put_ids:             index_offset = 0             per_batch_indices = []             per_subsequence_indices = []    ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `per_subsequence_indices`

Occurrences: 3

Context: ... 0             per_batch_indices = []             per_subsequence_indices = []             for subseq_image_input_ids in sa...

[View in documentation](image_processing_fuyu.py_docs.md)

### `preprocess`

Occurrences: 3

Context: ...e      @filter_out_non_signature_kwargs()     def preprocess(         self,         images,         do_resize:...

[View in documentation](image_processing_fuyu.py_docs.md)

### `preprocess_with_tokenizer_info`

Occurrences: 1

Context: ...ht * patch_width)         return patches      def preprocess_with_tokenizer_info(         self,         image_input: "torch.Tensor...

[View in documentation](image_processing_fuyu.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ray,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import (     Te...

[View in documentation](image_processing_fuyu.py_docs.md)

### `requires_backends`

Occurrences: 4

Context: ...orch_device,     is_torch_dtype,     logging,     requires_backends, )   if is_torch_available():     import torch   ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `rescale_factor`

Occurrences: 18

Context: ...            Whether to rescale the image.         rescale_factor (`float`, *optional*, defaults to `1 / 255`):    ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `resize`

Occurrences: 7

Context: ...ct from ...image_transforms import (     pad,     resize,     to_channel_dimension_format, ) from ...image...

[View in documentation](image_processing_fuyu.py_docs.md)

### `resized_size`

Occurrences: 2

Context: ...le_w         image_scale_factors = [             [resized_size[0] / original_size[0]]             for original_s...

[View in documentation](image_processing_fuyu.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...nal[Union[str, ChannelDimension]] = None,         return_tensors: Optional[TensorType] = None,     ):         """ ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `sample_image_input_ids`

Occurrences: 2

Context: ...uence: list[list[torch.Tensor]] = []          for sample_image_input_ids in batch_image_input_ids:             index_offse...

[View in documentation](image_processing_fuyu.py_docs.md)

### `scale_h`

Occurrences: 1

Context: ...ize[1]] for image_size in image_sizes]          # scale_h is the same as scale_w         image_scale_factor...

[View in documentation](image_processing_fuyu.py_docs.md)

### `scale_w`

Occurrences: 1

Context: ...in image_sizes]          # scale_h is the same as scale_w         image_scale_factors = [             [resi...

[View in documentation](image_processing_fuyu.py_docs.md)

### `scaled_image`

Occurrences: 2

Context: ... int(image_width * optimal_scale_factor)          scaled_image = resize(             image=image,             si...

[View in documentation](image_processing_fuyu.py_docs.md)

### `should`

Occurrences: 7

Context: ...            The type of tensors to use. If `str`, should be one of the values of the enum [`~utils.TensorT...

[View in documentation](image_processing_fuyu.py_docs.md)

### `subseq_image_input_ids`

Occurrences: 6

Context: ...     per_subsequence_indices = []             for subseq_image_input_ids in sample_image_input_ids:                 # Indi...

[View in documentation](image_processing_fuyu.py_docs.md)

### `subseq_index`

Occurrences: 5

Context: ...[]             image_patches = []             for subseq_index in range(image_input.shape[1]):                 i...

[View in documentation](image_processing_fuyu.py_docs.md)

### `subsequence_size`

Occurrences: 4

Context: ...image_input (`torch.Tensor` of shape [batch_size, subsequence_size, num_channels, height, width]):                 T...

[View in documentation](image_processing_fuyu.py_docs.md)

### `target_height`

Occurrences: 5

Context: ... get_image_size(image, input_data_format)         target_height, target_width = size["height"], size["width"]    ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `target_width`

Occurrences: 5

Context: ...(image, input_data_format)         target_height, target_width = size["height"], size["width"]          if image...

[View in documentation](image_processing_fuyu.py_docs.md)

### `tensor_of_image_ids`

Occurrences: 9

Context: ...ght, image_width=image_width)                     tensor_of_image_ids = torch.full(                         [num_patche...

[View in documentation](image_processing_fuyu.py_docs.md)

### `tensor_type`

Occurrences: 6

Context: ...ensors.     """      def convert_to_tensors(self, tensor_type: Optional[Union[str, TensorType]] = None):       ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 2

Context: ...mage_transforms import (     pad,     resize,     to_channel_dimension_format, ) from ...image_utils import (     ChannelDimens...

[View in documentation](image_processing_fuyu.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...     is_valid_image,     make_list_of_images,     to_numpy_array,     validate_preprocess_arguments, ) from ...pro...

[View in documentation](image_processing_fuyu.py_docs.md)

### `torch`

Occurrences: 38

Context: ...backends, )   if is_torch_available():     import torch   logger = logging.get_logger(__name__)   def mak...

[View in documentation](image_processing_fuyu.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...orch.int64, device=subseq_image_input_ids.device).type_as(                     subseq_image_input_ids      ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ge processor class for Fuyu."""  import math from typing import Optional, Union  import numpy as np  from ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `unfolded_along_height`

Occurrences: 2

Context: ... batch_size, channels, _, _ = image.shape         unfolded_along_height = image.unfold(2, patch_height, patch_height)    ...

[View in documentation](image_processing_fuyu.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ... "image_patch_indices_per_subsequence",     ]     valid_kwargs = FuyuImagesKwargs      def __init__(         sel...

[View in documentation](image_processing_fuyu.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...     make_list_of_images,     to_numpy_array,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_fuyu.py_docs.md)

### `variable_sized`

Occurrences: 4

Context: ...r_id: int,         image_newline_id: int,         variable_sized: bool,         patch_size: Optional[dict[str, int...

[View in documentation](image_processing_fuyu.py_docs.md)

### `vit_mae`

Occurrences: 1

Context: ...e58faeb5b53f049af720b5e98/src/transformers/models/vit_mae/modeling_vit_mae.py#L871         # torch implemen...

[View in documentation](image_processing_fuyu.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...ed_image(first_image_in_list):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_fuyu.py_docs.md)

### `width_scale_factor`

Occurrences: 2

Context: ...ale_factor = target_height / image_height         width_scale_factor = target_width / image_width         optimal_scal...

[View in documentation](image_processing_fuyu.py_docs.md)

