# Keywords: image_transforms.py

**File**: `src/transformers/image_transforms.py`
**Keywords extracted**: 147

---

## Keyword Index

### `ChannelDimension`

Occurrences: 58

Context: ...mport numpy as np  from .image_utils import (     ChannelDimension,     ImageInput,     get_channel_dimension_axis, ...

[View in documentation](image_transforms.py_docs.md)

### `Collection`

Occurrences: 7

Context: ...ns import defaultdict from collections.abc import Collection, Iterable from math import ceil from typing impor...

[View in documentation](image_transforms.py_docs.md)

### `ExplicitEnum`

Occurrences: 2

Context: ...er_channel_dimension_format, ) from .utils import ExplicitEnum, TensorType, is_torch_tensor from .utils.import_u...

[View in documentation](image_transforms.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](image_transforms.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ...m .image_utils import (     ChannelDimension,     ImageInput,     get_channel_dimension_axis,     get_image_si...

[View in documentation](image_transforms.py_docs.md)

### `Optional`

Occurrences: 22

Context: ...Iterable from math import ceil from typing import Optional, Union  import numpy as np  from .image_utils imp...

[View in documentation](image_transforms.py_docs.md)

### `PILImageResampling`

Occurrences: 4

Context: ...e():     import PIL      from .image_utils import PILImageResampling  if is_torch_available():     import torch   def ...

[View in documentation](image_transforms.py_docs.md)

### `PaddingMode`

Occurrences: 8

Context: ...)         id_map //= 256     return color   class PaddingMode(ExplicitEnum):     """     Enum class for the dif...

[View in documentation](image_transforms.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ...ension_format, ) from .utils import ExplicitEnum, TensorType, is_torch_tensor from .utils.import_utils import ...

[View in documentation](image_transforms.py_docs.md)

### `TypeError`

Occurrences: 4

Context: ... not isinstance(image, np.ndarray):         raise TypeError(f"Input image must be of type np.ndarray, got {ty...

[View in documentation](image_transforms.py_docs.md)

### `ValueError`

Occurrences: 15

Context: ...e = image.transpose(axes)     else:         raise ValueError(f"Unsupported channel dimension format: {channel_...

[View in documentation](image_transforms.py_docs.md)

### `_center_to_corners_format_numpy`

Occurrences: 2

Context: ...      dim=-1,     )     return bbox_corners   def _center_to_corners_format_numpy(bboxes_center: np.ndarray) -> np.ndarray:     cen...

[View in documentation](image_transforms.py_docs.md)

### `_center_to_corners_format_torch`

Occurrences: 2

Context: ...annelDimension.FIRST)      return new_image   def _center_to_corners_format_torch(bboxes_center: "torch.Tensor") -> "torch.Tensor":...

[View in documentation](image_transforms.py_docs.md)

### `_corners_to_center_format_numpy`

Occurrences: 2

Context: ...ght     ]     return torch.stack(b, dim=-1)   def _corners_to_center_format_numpy(bboxes_corners: np.ndarray) -> np.ndarray:     to...

[View in documentation](image_transforms.py_docs.md)

### `_corners_to_center_format_torch`

Occurrences: 2

Context: ...upported input type {type(bboxes_center)}")   def _corners_to_center_format_torch(bboxes_corners: "torch.Tensor") -> "torch.Tensor"...

[View in documentation](image_transforms.py_docs.md)

### `_expand_for_data_format`

Occurrences: 3

Context: ... = infer_channel_dimension_format(image)      def _expand_for_data_format(values):         """         Convert values to be...

[View in documentation](image_transforms.py_docs.md)

### `_group_images_by_shape`

Occurrences: 2

Context: ... // num_tiles_width,     )     return image   def _group_images_by_shape(nested_images, *paired_inputs, is_nested: bool = ...

[View in documentation](image_transforms.py_docs.md)

### `_iterate_items`

Occurrences: 4

Context: ...  result[i] = inner_list      return result   def _iterate_items(items, is_nested: bool):     """     Helper funct...

[View in documentation](image_transforms.py_docs.md)

### `_reconstruct_nested_structure`

Occurrences: 2

Context: ...paired_grouped_values, grouped_images_index   def _reconstruct_nested_structure(indices, processed_images):     """Helper functio...

[View in documentation](image_transforms.py_docs.md)

### `_rescale_for_pil_conversion`

Occurrences: 3

Context: ...dtype at the end      return rescaled_image   def _rescale_for_pil_conversion(image):     """     Detects whether or not the im...

[View in documentation](image_transforms.py_docs.md)

### `after_height`

Occurrences: 1

Context: ...of three formats:             - `((before_height, after_height), (before_width, after_width))` unique pad widths...

[View in documentation](image_transforms.py_docs.md)

### `after_width`

Occurrences: 1

Context: ...- `((before_height, after_height), (before_width, after_width))` unique pad widths for each axis.             -...

[View in documentation](image_transforms.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ...nto number of required tiles (width x height)     batch_size, num_channels, height, width = images.size()     ...

[View in documentation](image_transforms.py_docs.md)

### `bbox_corners`

Occurrences: 2

Context: ...r_y, width, height = bboxes_center.unbind(-1)     bbox_corners = torch.stack(         # top left x, top left y, ...

[View in documentation](image_transforms.py_docs.md)

### `bboxes_center`

Occurrences: 12

Context: ...n new_image   def _center_to_corners_format_torch(bboxes_center: "torch.Tensor") -> "torch.Tensor":     center_x,...

[View in documentation](image_transforms.py_docs.md)

### `bboxes_corners`

Occurrences: 12

Context: ..._x, center_y, width, height = bboxes_center.T     bboxes_corners = np.stack(         # top left x, top left y, bot...

[View in documentation](image_transforms.py_docs.md)

### `before_height`

Occurrences: 1

Context: ...es. Can be one of three formats:             - `((before_height, after_height), (before_width, after_width))` uni...

[View in documentation](image_transforms.py_docs.md)

### `before_width`

Occurrences: 1

Context: ...:             - `((before_height, after_height), (before_width, after_width))` unique pad widths for each axis. ...

[View in documentation](image_transforms.py_docs.md)

### `bottom_pad`

Occurrences: 2

Context: ...op_pad = ceil((new_height - orig_height) / 2)     bottom_pad = top_pad + orig_height     left_pad = ceil((new_...

[View in documentation](image_transforms.py_docs.md)

### `bottom_right_x`

Occurrences: 8

Context: ...rners of the box         (top_left_x, top_left_y, bottom_right_x, bottom_right_y)     """     # Function is used d...

[View in documentation](image_transforms.py_docs.md)

### `bottom_right_y`

Occurrences: 8

Context: ...         (top_left_x, top_left_y, bottom_right_x, bottom_right_y)     """     # Function is used during model forw...

[View in documentation](image_transforms.py_docs.md)

### `box_ops`

Occurrences: 1

Context: ...github.com/facebookresearch/detr/blob/master/util/box_ops.py def center_to_corners_format(bboxes_center: Te...

[View in documentation](image_transforms.py_docs.md)

### `ceil`

Occurrences: 3

Context: ....abc import Collection, Iterable from math import ceil from typing import Optional, Union  import numpy ...

[View in documentation](image_transforms.py_docs.md)

### `center`

Occurrences: 11

Context: ...Crops the `image` to the specified `size` using a center crop. Note that if the image is too small to be c...

[View in documentation](image_transforms.py_docs.md)

### `center_crop`

Occurrences: 2

Context: ...mat is not None else image     return image   def center_crop(     image: np.ndarray,     size: tuple[int, int]...

[View in documentation](image_transforms.py_docs.md)

### `center_to_corners_format`

Occurrences: 1

Context: ...bookresearch/detr/blob/master/util/box_ops.py def center_to_corners_format(bboxes_center: TensorType) -> TensorType:     """...

[View in documentation](image_transforms.py_docs.md)

### `center_x`

Occurrences: 8

Context: ...es_center: "torch.Tensor") -> "torch.Tensor":     center_x, center_y, width, height = bboxes_center.unbind(-...

[View in documentation](image_transforms.py_docs.md)

### `center_y`

Occurrences: 8

Context: ... "torch.Tensor") -> "torch.Tensor":     center_x, center_y, width, height = bboxes_center.unbind(-1)     bbo...

[View in documentation](image_transforms.py_docs.md)

### `channel_axis`

Occurrences: 2

Context: ...rmat = infer_channel_dimension_format(image)      channel_axis = get_channel_dimension_axis(image, input_data_fo...

[View in documentation](image_transforms.py_docs.md)

### `channel_dim`

Occurrences: 6

Context: ...nnel_dimension_format(     image: np.ndarray,     channel_dim: Union[ChannelDimension, str],     input_channel_...

[View in documentation](image_transforms.py_docs.md)

### `channels_first`

Occurrences: 4

Context: ... output image. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_transforms.py_docs.md)

### `channels_last`

Occurrences: 4

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_transforms.py_docs.md)

### `col_index`

Occurrences: 1

Context: ....      For nested structures, yields ((row_index, col_index), item).     For flat structures, yields (index, ...

[View in documentation](image_transforms.py_docs.md)

### `collections`

Occurrences: 2

Context: ...ssions and # limitations under the License.  from collections import defaultdict from collections.abc import Co...

[View in documentation](image_transforms.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...icense.  from collections import defaultdict from collections.abc import Collection, Iterable from math import ceil...

[View in documentation](image_transforms.py_docs.md)

### `constant_values`

Occurrences: 6

Context: ...    mode: PaddingMode = PaddingMode.CONSTANT,     constant_values: Union[float, Iterable[float]] = 0.0,     data_fo...

[View in documentation](image_transforms.py_docs.md)

### `convert_to_rgb`

Occurrences: 2

Context: ...array as input and return np.array as default def convert_to_rgb(image: ImageInput) -> ImageInput:     """     Con...

[View in documentation](image_transforms.py_docs.md)

### `corners`

Occurrences: 6

Context: ...    Converts bounding boxes from center format to corners format.      center format: contains the coordina...

[View in documentation](image_transforms.py_docs.md)

### `corners_to_center_format`

Occurrences: 1

Context: ...    axis=-1,     )     return bboxes_center   def corners_to_center_format(bboxes_corners: TensorType) -> TensorType:     ""...

[View in documentation](image_transforms.py_docs.md)

### `crop_height`

Occurrences: 6

Context: ...get_image_size(image, ChannelDimension.FIRST)     crop_height, crop_width = size     crop_height, crop_width = ...

[View in documentation](image_transforms.py_docs.md)

### `crop_width`

Occurrences: 6

Context: ...e(image, ChannelDimension.FIRST)     crop_height, crop_width = size     crop_height, crop_width = int(crop_hei...

[View in documentation](image_transforms.py_docs.md)

### `data_format`

Occurrences: 26

Context: ...ale(     image: np.ndarray,     scale: float,     data_format: Optional[ChannelDimension] = None,     dtype: np...

[View in documentation](image_transforms.py_docs.md)

### `default_to_square`

Occurrences: 6

Context: ...tuple[int, int], list[int], tuple[int, ...]],     default_to_square: bool = True,     max_size: Optional[int] = None,...

[View in documentation](image_transforms.py_docs.md)

### `defaultdict`

Occurrences: 4

Context: ...tions under the License.  from collections import defaultdict from collections.abc import Collection, Iterable ...

[View in documentation](image_transforms.py_docs.md)

### `disable_grouping`

Occurrences: 5

Context: ...ensor"], "torch.Tensor"],     *paired_inputs,     disable_grouping: Optional[bool],     is_nested: bool = False, ) -...

[View in documentation](image_transforms.py_docs.md)

### `do_rescale`

Occurrences: 15

Context: ....     """     if image.dtype == np.uint8:         do_rescale = False     elif np.allclose(image, image.astype(...

[View in documentation](image_transforms.py_docs.md)

### `expand_dims`

Occurrences: 1

Context: ... it back if necessary.         resized_image = np.expand_dims(resized_image, axis=-1) if resized_image.ndim == ...

[View in documentation](image_transforms.py_docs.md)

### `flip_channel_order`

Occurrences: 1

Context: ...age = image.convert("RGB")     return image   def flip_channel_order(     image: np.ndarray,     data_format: Optional...

[View in documentation](image_transforms.py_docs.md)

### `get_channel_dimension_axis`

Occurrences: 2

Context: ...mport (     ChannelDimension,     ImageInput,     get_channel_dimension_axis,     get_image_size,     infer_channel_dimension_...

[View in documentation](image_transforms.py_docs.md)

### `get_image_size`

Occurrences: 3

Context: ...  ImageInput,     get_channel_dimension_axis,     get_image_size,     infer_channel_dimension_format, ) from .util...

[View in documentation](image_transforms.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 1

Context: ...aab/torchvision/transforms/functional.py#L366 def get_resize_output_image_size(     input_image: np.ndarray,     size: Union[int...

[View in documentation](image_transforms.py_docs.md)

### `get_size_with_aspect_ratio`

Occurrences: 1

Context: ...PIL.Image.fromarray(image, mode=image_mode)   def get_size_with_aspect_ratio(image_size, size, max_size=None) -> tuple[int, in...

[View in documentation](image_transforms.py_docs.md)

### `group_images_by_shape`

Occurrences: 1

Context: ...enumerate(items):             yield i, item   def group_images_by_shape(     images: Union[list["torch.Tensor"], "torch.T...

[View in documentation](image_transforms.py_docs.md)

### `grouped_images`

Occurrences: 8

Context: ..., index) tuples for each paired input     """     grouped_images = defaultdict(list)     grouped_images_index = {}...

[View in documentation](image_transforms.py_docs.md)

### `grouped_images_index`

Occurrences: 11

Context: ...   """     grouped_images = defaultdict(list)     grouped_images_index = {}     paired_grouped_values = [defaultdict(lis...

[View in documentation](image_transforms.py_docs.md)

### `https`

Occurrences: 5

Context: ... # Logic adapted from torchvision resizing logic: https://github.com/pytorch/vision/blob/511924c1ced4ce04...

[View in documentation](image_transforms.py_docs.md)

### `id_map`

Occurrences: 6

Context: ... color[1] + 256 * 256 * color[2])   def id_to_rgb(id_map):     """     Converts unique ID to RGB color.   ...

[View in documentation](image_transforms.py_docs.md)

### `id_map_copy`

Occurrences: 3

Context: ...""     if isinstance(id_map, np.ndarray):         id_map_copy = id_map.copy()         rgb_shape = tuple(list(id...

[View in documentation](image_transforms.py_docs.md)

### `id_to_rgb`

Occurrences: 1

Context: ...0] + 256 * color[1] + 256 * 256 * color[2])   def id_to_rgb(id_map):     """     Converts unique ID to RGB co...

[View in documentation](image_transforms.py_docs.md)

### `image_mode`

Occurrences: 3

Context: ...sor"],     do_rescale: Optional[bool] = None,     image_mode: Optional[str] = None,     input_data_format: Opt...

[View in documentation](image_transforms.py_docs.md)

### `image_shape`

Occurrences: 2

Context: ...ht), int(crop_width)      # In case size is odd, (image_shape[0] + size[0]) // 2 won't give the proper result. ...

[View in documentation](image_transforms.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...mode=image_mode)   def get_size_with_aspect_ratio(image_size, size, max_size=None) -> tuple[int, int]:     """...

[View in documentation](image_transforms.py_docs.md)

### `image_utils`

Occurrences: 2

Context: ...import Optional, Union  import numpy as np  from .image_utils import (     ChannelDimension,     ImageInput,   ...

[View in documentation](image_transforms.py_docs.md)

### `images_list`

Occurrences: 2

Context: ...me shape     grouped_images = {shape: torch.stack(images_list, dim=0) for shape, images_list in grouped_images....

[View in documentation](image_transforms.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...icitEnum, TensorType, is_torch_tensor from .utils.import_utils import (     is_torch_available,     is_vision_av...

[View in documentation](image_transforms.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 7

Context: ...t_channel_dimension_axis,     get_image_size,     infer_channel_dimension_format, ) from .utils import ExplicitEnum, TensorType, i...

[View in documentation](image_transforms.py_docs.md)

### `inner_list`

Occurrences: 3

Context: ...nner_max_idx = max(nested_indices[i])             inner_list = [None] * (inner_max_idx + 1)             for j ...

[View in documentation](image_transforms.py_docs.md)

### `inner_max_idx`

Occurrences: 3

Context: ...+ 1):         if i in nested_indices:             inner_max_idx = max(nested_indices[i])             inner_list =...

[View in documentation](image_transforms.py_docs.md)

### `input_channel_dim`

Occurrences: 7

Context: ...   channel_dim: Union[ChannelDimension, str],     input_channel_dim: Optional[Union[ChannelDimension, str]] = None, )...

[View in documentation](image_transforms.py_docs.md)

### `input_data_format`

Occurrences: 45

Context: ...on] = None,     dtype: np.dtype = np.float32,     input_data_format: Optional[Union[str, ChannelDimension]] = None, )...

[View in documentation](image_transforms.py_docs.md)

### `input_image`

Occurrences: 3

Context: ...nal.py#L366 def get_resize_output_image_size(     input_image: np.ndarray,     size: Union[int, tuple[int, int]...

[View in documentation](image_transforms.py_docs.md)

### `is_nested`

Occurrences: 21

Context: ...up_images_by_shape(nested_images, *paired_inputs, is_nested: bool = False):     """     Helper function to fl...

[View in documentation](image_transforms.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...orch_tensor from .utils.import_utils import (     is_torch_available,     is_vision_available,     requires_backends, ...

[View in documentation](image_transforms.py_docs.md)

### `is_torch_tensor`

Occurrences: 4

Context: ...t, ) from .utils import ExplicitEnum, TensorType, is_torch_tensor from .utils.import_utils import (     is_torch_av...

[View in documentation](image_transforms.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...import_utils import (     is_torch_available,     is_vision_available,     requires_backends, )   if is_vision_availabl...

[View in documentation](image_transforms.py_docs.md)

### `left_pad`

Occurrences: 5

Context: ...) / 2)     bottom_pad = top_pad + orig_height     left_pad = ceil((new_width - orig_width) / 2)     right_pa...

[View in documentation](image_transforms.py_docs.md)

### `math`

Occurrences: 1

Context: ... collections.abc import Collection, Iterable from math import ceil from typing import Optional, Union  i...

[View in documentation](image_transforms.py_docs.md)

### `max_original_size`

Occurrences: 3

Context: ...iginal_size = float(min((height, width)))         max_original_size = float(max((height, width)))         if max_orig...

[View in documentation](image_transforms.py_docs.md)

### `max_outer_idx`

Occurrences: 3

Context: ...ucture."""     # Find the maximum outer index     max_outer_idx = max(idx[0] for idx in indices)      # Create th...

[View in documentation](image_transforms.py_docs.md)

### `max_size`

Occurrences: 19

Context: ... def get_size_with_aspect_ratio(image_size, size, max_size=None) -> tuple[int, int]:     """     Computes th...

[View in documentation](image_transforms.py_docs.md)

### `min_original_size`

Occurrences: 3

Context: ..._size = None     if max_size is not None:         min_original_size = float(min((height, width)))         max_origina...

[View in documentation](image_transforms.py_docs.md)

### `nested_images`

Occurrences: 6

Context: ...  )     return image   def _group_images_by_shape(nested_images, *paired_inputs, is_nested: bool = False):     ""...

[View in documentation](image_transforms.py_docs.md)

### `nested_indices`

Occurrences: 4

Context: ..._idx + 1)      # Group indices by outer index     nested_indices = defaultdict(list)     for i, j in indices:     ...

[View in documentation](image_transforms.py_docs.md)

### `new_height`

Occurrences: 4

Context: ...d to pad if the image is too small. Oh joy...     new_height = max(crop_height, orig_height)     new_width = m...

[View in documentation](image_transforms.py_docs.md)

### `new_image`

Occurrences: 7

Context: ... = image.shape[:-2] + (new_height, new_width)     new_image = np.zeros_like(image, shape=new_shape)      # If...

[View in documentation](image_transforms.py_docs.md)

### `new_long`

Occurrences: 6

Context: ...h)     requested_new_short = size      new_short, new_long = requested_new_short, int(requested_new_short * ...

[View in documentation](image_transforms.py_docs.md)

### `new_shape`

Occurrences: 2

Context: ...)     new_width = max(crop_width, orig_width)     new_shape = image.shape[:-2] + (new_height, new_width)     ...

[View in documentation](image_transforms.py_docs.md)

### `new_short`

Occurrences: 5

Context: ...eight, width)     requested_new_short = size      new_short, new_long = requested_new_short, int(requested_ne...

[View in documentation](image_transforms.py_docs.md)

### `new_width`

Occurrences: 4

Context: ...   new_height = max(crop_height, orig_height)     new_width = max(crop_width, orig_width)     new_shape = ima...

[View in documentation](image_transforms.py_docs.md)

### `normalize`

Occurrences: 2

Context: ...else resized_image     return resized_image   def normalize(     image: np.ndarray,     mean: Union[float, Co...

[View in documentation](image_transforms.py_docs.md)

### `normalized_images`

Occurrences: 2

Context: ...rmalize inputs to consistent nested structure     normalized_images = [nested_images] if not is_nested else nested_im...

[View in documentation](image_transforms.py_docs.md)

### `normalized_paired`

Occurrences: 3

Context: ...d_images] if not is_nested else nested_images     normalized_paired = []     for paired_input in paired_inputs:      ...

[View in documentation](image_transforms.py_docs.md)

### `num_channels`

Occurrences: 23

Context: ...s(image, input_data_format=input_data_format)     num_channels = image.shape[channel_axis]      # We cast to flo...

[View in documentation](image_transforms.py_docs.md)

### `num_tiles_height`

Occurrences: 5

Context: ...mage   def split_to_tiles(images: "torch.Tensor", num_tiles_height: int, num_tiles_width: int) -> "torch.Tensor":   ...

[View in documentation](image_transforms.py_docs.md)

### `num_tiles_width`

Occurrences: 5

Context: ...es(images: "torch.Tensor", num_tiles_height: int, num_tiles_width: int) -> "torch.Tensor":     # Split image into n...

[View in documentation](image_transforms.py_docs.md)

### `numpy`

Occurrences: 10

Context: ...t ceil from typing import Optional, Union  import numpy as np  from .image_utils import (     ChannelDime...

[View in documentation](image_transforms.py_docs.md)

### `orig_height`

Occurrences: 6

Context: ..., ChannelDimension.FIRST, input_data_format)      orig_height, orig_width = get_image_size(image, ChannelDimens...

[View in documentation](image_transforms.py_docs.md)

### `orig_width`

Occurrences: 6

Context: ...nsion.FIRST, input_data_format)      orig_height, orig_width = get_image_size(image, ChannelDimension.FIRST)  ...

[View in documentation](image_transforms.py_docs.md)

### `output_data_format`

Occurrences: 3

Context: ...ormat = infer_channel_dimension_format(image)     output_data_format = data_format if data_format is not None else inp...

[View in documentation](image_transforms.py_docs.md)

### `paired_grouped_values`

Occurrences: 5

Context: ...faultdict(list)     grouped_images_index = {}     paired_grouped_values = [defaultdict(list) for _ in paired_inputs]     ...

[View in documentation](image_transforms.py_docs.md)

### `paired_index`

Occurrences: 2

Context: ...ouped_images[shape].append(image)             for paired_index, paired_value in enumerate(paired_values):       ...

[View in documentation](image_transforms.py_docs.md)

### `paired_input`

Occurrences: 3

Context: ... nested_images     normalized_paired = []     for paired_input in paired_inputs:         normalized_paired.appen...

[View in documentation](image_transforms.py_docs.md)

### `paired_inputs`

Occurrences: 9

Context: ...mage   def _group_images_by_shape(nested_images, *paired_inputs, is_nested: bool = False):     """     Helper fun...

[View in documentation](image_transforms.py_docs.md)

### `paired_list`

Occurrences: 2

Context: ...item.unsqueeze(0) for key, item in _iterate_items(paired_list, is_nested)}                 for paired_list in p...

[View in documentation](image_transforms.py_docs.md)

### `paired_sublists`

Occurrences: 2

Context: ...ch image and group by shape     for i, (sublist, *paired_sublists) in enumerate(zip(normalized_images, *normalized_...

[View in documentation](image_transforms.py_docs.md)

### `paired_value`

Occurrences: 2

Context: ...hape].append(image)             for paired_index, paired_value in enumerate(paired_values):                 pair...

[View in documentation](image_transforms.py_docs.md)

### `paired_values`

Occurrences: 2

Context: ...es, *normalized_paired)):         for j, (image, *paired_values) in enumerate(zip(sublist, *paired_sublists)):   ...

[View in documentation](image_transforms.py_docs.md)

### `processed_images`

Occurrences: 6

Context: ...ndex   def _reconstruct_nested_structure(indices, processed_images):     """Helper function to reconstruct a single ...

[View in documentation](image_transforms.py_docs.md)

### `raw_size`

Occurrences: 7

Context: ... size.     """     height, width = image_size     raw_size = None     if max_size is not None:         min_o...

[View in documentation](image_transforms.py_docs.md)

### `reducing_gap`

Occurrences: 5

Context: ...ample: Optional["PILImageResampling"] = None,     reducing_gap: Optional[int] = None,     data_format: Optional[...

[View in documentation](image_transforms.py_docs.md)

### `reorder_images`

Occurrences: 1

Context: ...paired_grouped_values, grouped_images_index   def reorder_images(     processed_images: dict[tuple[int, int], "tor...

[View in documentation](image_transforms.py_docs.md)

### `requested_new_short`

Occurrences: 4

Context: ...ight) if width <= height else (height, width)     requested_new_short = size      new_short, new_long = requested_new_s...

[View in documentation](image_transforms.py_docs.md)

### `requires_backends`

Occurrences: 5

Context: ... is_torch_available,     is_vision_available,     requires_backends, )   if is_vision_available():     import PIL    ...

[View in documentation](image_transforms.py_docs.md)

### `rescale`

Occurrences: 6

Context: ...n format: {channel_dim}")      return image   def rescale(     image: np.ndarray,     scale: float,     dat...

[View in documentation](image_transforms.py_docs.md)

### `rescaled_image`

Occurrences: 6

Context: ...t be of type np.ndarray, got {type(image)}")      rescaled_image = image.astype(np.float64) * scale  # Numpy type ...

[View in documentation](image_transforms.py_docs.md)

### `resize`

Occurrences: 6

Context: ...ut_image (`np.ndarray`):             The image to resize.         size (`int` or `tuple[int, int]` or list...

[View in documentation](image_transforms.py_docs.md)

### `resized_image`

Occurrences: 13

Context: ... PIL images are in the format (width, height)     resized_image = image.resize((width, height), resample=resample...

[View in documentation](image_transforms.py_docs.md)

### `return_numpy`

Occurrences: 3

Context: ...ta_format: Optional[ChannelDimension] = None,     return_numpy: bool = True,     input_data_format: Optional[Uni...

[View in documentation](image_transforms.py_docs.md)

### `rgb_map`

Occurrences: 3

Context: ...b_shape = tuple(list(id_map.shape) + [3])         rgb_map = np.zeros(rgb_shape, dtype=np.uint8)         for...

[View in documentation](image_transforms.py_docs.md)

### `rgb_shape`

Occurrences: 2

Context: ...ray):         id_map_copy = id_map.copy()         rgb_shape = tuple(list(id_map.shape) + [3])         rgb_map...

[View in documentation](image_transforms.py_docs.md)

### `rgb_to_id`

Occurrences: 1

Context: ...18, Alexander Kirillov # All rights reserved. def rgb_to_id(color):     """     Converts RGB color to unique ...

[View in documentation](image_transforms.py_docs.md)

### `right_pad`

Occurrences: 2

Context: ...left_pad = ceil((new_width - orig_width) / 2)     right_pad = left_pad + orig_width     new_image[..., top_pa...

[View in documentation](image_transforms.py_docs.md)

### `row_index`

Occurrences: 1

Context: ...item) pairs.      For nested structures, yields ((row_index, col_index), item).     For flat structures, yiel...

[View in documentation](image_transforms.py_docs.md)

### `split_to_tiles`

Occurrences: 1

Context: ...nel_dim=input_data_format)     return image   def split_to_tiles(images: "torch.Tensor", num_tiles_height: int, nu...

[View in documentation](image_transforms.py_docs.md)

### `target_channel_dim`

Occurrences: 4

Context: ..._dim = infer_channel_dimension_format(image)      target_channel_dim = ChannelDimension(channel_dim)     if input_chan...

[View in documentation](image_transforms.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 10

Context: ...  if is_torch_available():     import torch   def to_channel_dimension_format(     image: np.ndarray,     channel_dim: Union[Ch...

[View in documentation](image_transforms.py_docs.md)

### `to_pil_image`

Occurrences: 3

Context: ... to uint8."         )     return do_rescale   def to_pil_image(     image: Union[np.ndarray, "PIL.Image.Image", ...

[View in documentation](image_transforms.py_docs.md)

### `top_left_x`

Occurrences: 8

Context: ...left and bottom-right corners of the box         (top_left_x, top_left_y, bottom_right_x, bottom_right_y)     ...

[View in documentation](image_transforms.py_docs.md)

### `top_left_y`

Occurrences: 8

Context: ...tom-right corners of the box         (top_left_x, top_left_y, bottom_right_x, bottom_right_y)     """     # Fu...

[View in documentation](image_transforms.py_docs.md)

### `top_pad`

Occurrences: 5

Context: ... If the image is too small, pad it with zeros     top_pad = ceil((new_height - orig_height) / 2)     bottom...

[View in documentation](image_transforms.py_docs.md)

### `torch`

Occurrences: 23

Context: ...geResampling  if is_torch_available():     import torch   def to_channel_dimension_format(     image: np....

[View in documentation](image_transforms.py_docs.md)

### `torchvision`

Occurrences: 4

Context: ...ight)      return (oh, ow)   # Logic adapted from torchvision resizing logic: https://github.com/pytorch/vision...

[View in documentation](image_transforms.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Collection, Iterable from math import ceil from typing import Optional, Union  import numpy as np  from ...

[View in documentation](image_transforms.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...:-2] + (new_height, new_width)     new_image = np.zeros_like(image, shape=new_shape)      # If the image is to...

[View in documentation](image_transforms.py_docs.md)

