# Keywords: processing_sam2.py

**File**: `src/transformers/models/sam2/processing_sam2.py`
**Keywords extracted**: 99

---

## Keyword Index

### `BatchEncoding`

Occurrences: 4

Context: ...essorMixin from ...tokenization_utils_base import BatchEncoding from ...utils import TensorType, is_torch_availab...

[View in documentation](processing_sam2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_sam2.py_docs.md)

### `ImageInput`

Occurrences: 5

Context: ...n  import numpy as np  from ...image_utils import ImageInput from ...processing_utils import ProcessorMixin fr...

[View in documentation](processing_sam2.py_docs.md)

### `NumPy`

Occurrences: 1

Context: ...ta]         elif isinstance(data, np.ndarray):  # NumPy array             if current_depth == expected_de...

[View in documentation](processing_sam2.py_docs.md)

### `Optional`

Occurrences: 10

Context: ..."""  from copy import deepcopy from typing import Optional, Union  import numpy as np  from ...image_utils i...

[View in documentation](processing_sam2.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...import ImageInput from ...processing_utils import ProcessorMixin from ...tokenization_utils_base import BatchEncod...

[View in documentation](processing_sam2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ray         if isinstance(data, torch.Tensor):  # PyTorch tensor             if current_depth == expected_d...

[View in documentation](processing_sam2.py_docs.md)

### `Sam2Processor`

Occurrences: 3

Context: ...port torch   @requires(backends=("torch",)) class Sam2Processor(ProcessorMixin):     r"""     Constructs a SAM2 p...

[View in documentation](processing_sam2.py_docs.md)

### `TensorType`

Occurrences: 3

Context: ...ls_base import BatchEncoding from ...utils import TensorType, is_torch_available, logging from ...utils.import...

[View in documentation](processing_sam2.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...      return data         else:             raise TypeError(f"Unsupported data type: {type(data)}")      def ...

[View in documentation](processing_sam2.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ...e=return_tensors)         else:             raise ValueError("Either images or original_sizes must be provided...

[View in documentation](processing_sam2.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...ee the docstring of     [`~Sam2ImageProcessorFast.__call__`] and [`~Sam2VideoProcessor.__call__`] for more i...

[View in documentation](processing_sam2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...e used for padding input points.     """      def __init__(self, image_processor, target_size: Optional[int]...

[View in documentation](processing_sam2.py_docs.md)

### `_convert_to_nested_list`

Occurrences: 6

Context: ...ds.reshape(-1, 4)          return coords      def _convert_to_nested_list(self, data, expected_depth, current_depth=0):    ...

[View in documentation](processing_sam2.py_docs.md)

### `_create_empty_nested_structure`

Occurrences: 4

Context: ..._level + 1 :]                     template = self._create_empty_nested_structure(template_dims, pad_value)                 else:  ...

[View in documentation](processing_sam2.py_docs.md)

### `_get_nested_dimensions`

Occurrences: 5

Context: ... not None:                 points_max_dims = self._get_nested_dimensions(processed_points)[:3]             if processed_la...

[View in documentation](processing_sam2.py_docs.md)

### `_get_nesting_level`

Occurrences: 3

Context: ...1:], pad_value) for _ in range(dims[0])]      def _get_nesting_level(self, input_list):         """         Get the ne...

[View in documentation](processing_sam2.py_docs.md)

### `_normalize_coordinates`

Occurrences: 2

Context: ...         return encoding_image_processor      def _normalize_coordinates(         self, target_size: int, coords: "torch.T...

[View in documentation](processing_sam2.py_docs.md)

### `_normalize_tensor_coordinates`

Occurrences: 3

Context: ...points, dtype=torch.float32)                 self._normalize_tensor_coordinates(final_points, original_sizes, preserve_padding=Tr...

[View in documentation](processing_sam2.py_docs.md)

### `_pad_nested_list`

Occurrences: 4

Context: ...is not None:                 padded_points = self._pad_nested_list(processed_points, points_max_dims + [2])         ...

[View in documentation](processing_sam2.py_docs.md)

### `_validate_single_input`

Occurrences: 4

Context: ...rdized format             processed_points = self._validate_single_input(                 input_points,                 ex...

[View in documentation](processing_sam2.py_docs.md)

### `apply_non_overlapping_constraints`

Occurrences: 3

Context: ..._area=0.0,         max_sprinkle_area=0.0,         apply_non_overlapping_constraints=False,         **kwargs,     ):         """      ...

[View in documentation](processing_sam2.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...          Batched masks from the mask_decoder in (batch_size, num_channels, height, width) format.            ...

[View in documentation](processing_sam2.py_docs.md)

### `boxes_max_dims`

Occurrences: 2

Context: ...  if processed_boxes is not None:                 boxes_max_dims = self._get_nested_dimensions(processed_boxes)[:2...

[View in documentation](processing_sam2.py_docs.md)

### `coord_mask`

Occurrences: 2

Context: ...mask = tensor != self.point_pad_value             coord_mask = mask.all(dim=-1, keepdim=True)          for img...

[View in documentation](processing_sam2.py_docs.md)

### `copy`

Occurrences: 2

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](processing_sam2.py_docs.md)

### `current_depth`

Occurrences: 11

Context: ...onvert_to_nested_list(self, data, expected_depth, current_depth=0):         """         Recursively convert vario...

[View in documentation](processing_sam2.py_docs.md)

### `current_level`

Occurrences: 11

Context: ... _pad_nested_list(self, nested_list, target_dims, current_level=0, pad_value=None):         """         Recursive...

[View in documentation](processing_sam2.py_docs.md)

### `current_size`

Occurrences: 4

Context: ...nested_list]          # Pad current level         current_size = len(nested_list)         target_size = target_d...

[View in documentation](processing_sam2.py_docs.md)

### `deepcopy`

Occurrences: 4

Context: ..." Processor class for SAM2. """  from copy import deepcopy from typing import Optional, Union  import numpy ...

[View in documentation](processing_sam2.py_docs.md)

### `encoding_image_processor`

Occurrences: 7

Context: ...   """         if images is not None:             encoding_image_processor = self.image_processor(                 images,  ...

[View in documentation](processing_sam2.py_docs.md)

### `expand_as`

Occurrences: 1

Context: ...] = torch.where(                         img_mask.expand_as(tensor[img_idx]), normalized_coords, tensor[img_i...

[View in documentation](processing_sam2.py_docs.md)

### `expected_coord_size`

Occurrences: 7

Context: ...point level, point coordinates]",                 expected_coord_size=2,             )             processed_labels = s...

[View in documentation](processing_sam2.py_docs.md)

### `expected_depth`

Occurrences: 19

Context: ...ut(                 input_points,                 expected_depth=4,                 input_name="points",          ...

[View in documentation](processing_sam2.py_docs.md)

### `expected_format`

Occurrences: 7

Context: ...             input_name="points",                 expected_format="[image level, object level, point level, point c...

[View in documentation](processing_sam2.py_docs.md)

### `final_boxes`

Occurrences: 3

Context: ...  if processed_boxes is not None:                 final_boxes = torch.tensor(processed_boxes, dtype=torch.float...

[View in documentation](processing_sam2.py_docs.md)

### `final_labels`

Occurrences: 2

Context: ...rocessed_labels, labels_max_dims)                 final_labels = torch.tensor(padded_labels, dtype=torch.int64) ...

[View in documentation](processing_sam2.py_docs.md)

### `final_points`

Occurrences: 3

Context: ...ed_points, points_max_dims + [2])                 final_points = torch.tensor(padded_points, dtype=torch.float32...

[View in documentation](processing_sam2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s.import_utils import requires   logger = logging.get_logger(__name__)  if is_torch_available():     import to...

[View in documentation](processing_sam2.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ...call__`] for more information.      Args:         image_processor (`Sam2ImageProcessorFast`):             An instan...

[View in documentation](processing_sam2.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_utils import ImageInput from ...processing_utils import...

[View in documentation](processing_sam2.py_docs.md)

### `img_boxes`

Occurrences: 2

Context: ...processed_boxes) >= 2:                 if any(len(img_boxes) < boxes_max_dims[1] for img_boxes in processed_b...

[View in documentation](processing_sam2.py_docs.md)

### `img_idx`

Occurrences: 10

Context: ...ask = mask.all(dim=-1, keepdim=True)          for img_idx in range(len(original_sizes)):             if img...

[View in documentation](processing_sam2.py_docs.md)

### `img_mask`

Occurrences: 2

Context: ...Only update non-padded values                     img_mask = coord_mask[img_idx]                     tensor[...

[View in documentation](processing_sam2.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...orType, is_torch_available, logging from ...utils.import_utils import requires   logger = logging.get_logger(__n...

[View in documentation](processing_sam2.py_docs.md)

### `input_boxes`

Occurrences: 6

Context: ...[list[list[int]]], torch.Tensor]] = None,         input_boxes: Optional[Union[list[list[list[float]]], torch.Te...

[View in documentation](processing_sam2.py_docs.md)

### `input_labels`

Occurrences: 6

Context: ...st[list[float]]]], torch.Tensor]] = None,         input_labels: Optional[Union[list[list[list[int]]], torch.Tens...

[View in documentation](processing_sam2.py_docs.md)

### `input_list`

Occurrences: 7

Context: ...range(dims[0])]      def _get_nesting_level(self, input_list):         """         Get the nesting level of a ...

[View in documentation](processing_sam2.py_docs.md)

### `input_name`

Occurrences: 8

Context: ...                expected_depth=4,                 input_name="points",                 expected_format="[image...

[View in documentation](processing_sam2.py_docs.md)

### `input_points`

Occurrences: 6

Context: ...tation_maps: Optional[ImageInput] = None,         input_points: Optional[Union[list[list[list[list[float]]]], to...

[View in documentation](processing_sam2.py_docs.md)

### `is_bounding_box`

Occurrences: 9

Context: ...e_tensor_coordinates(final_boxes, original_sizes, is_bounding_box=True)                 encoding_image_processor.up...

[View in documentation](processing_sam2.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...rt BatchEncoding from ...utils import TensorType, is_torch_available, logging from ...utils.import_utils import requir...

[View in documentation](processing_sam2.py_docs.md)

### `labels_max_dims`

Occurrences: 3

Context: ... if processed_labels is not None:                 labels_max_dims = self._get_nested_dimensions(processed_labels)[:...

[View in documentation](processing_sam2.py_docs.md)

### `mask_decoder`

Occurrences: 1

Context: ...array]]`):                 Batched masks from the mask_decoder in (batch_size, num_channels, height, width) form...

[View in documentation](processing_sam2.py_docs.md)

### `mask_threshold`

Occurrences: 3

Context: ...f,         masks,         original_sizes,         mask_threshold=0.0,         binarize=True,         max_hole_area...

[View in documentation](processing_sam2.py_docs.md)

### `max_dims`

Occurrences: 15

Context: ...    def _get_nested_dimensions(self, nested_list, max_dims=None):         """         Get the maximum dimens...

[View in documentation](processing_sam2.py_docs.md)

### `max_hole_area`

Occurrences: 3

Context: ...ask_threshold=0.0,         binarize=True,         max_hole_area=0.0,         max_sprinkle_area=0.0,         apply...

[View in documentation](processing_sam2.py_docs.md)

### `max_sprinkle_area`

Occurrences: 3

Context: ...binarize=True,         max_hole_area=0.0,         max_sprinkle_area=0.0,         apply_non_overlapping_constraints=Fa...

[View in documentation](processing_sam2.py_docs.md)

### `nested_list`

Occurrences: 22

Context: ...pe(data)}")      def _get_nested_dimensions(self, nested_list, max_dims=None):         """         Get the maxi...

[View in documentation](processing_sam2.py_docs.md)

### `new_h`

Occurrences: 2

Context: ... """         old_h, old_w = original_size         new_h, new_w = target_size, target_size         coords ...

[View in documentation](processing_sam2.py_docs.md)

### `new_w`

Occurrences: 2

Context: ...      old_h, old_w = original_size         new_h, new_w = target_size, target_size         coords = deepc...

[View in documentation](processing_sam2.py_docs.md)

### `normalized_coords`

Occurrences: 3

Context: ...nal_sizes) else original_sizes[0]                 normalized_coords = self._normalize_coordinates(                   ...

[View in documentation](processing_sam2.py_docs.md)

### `num_channels`

Occurrences: 2

Context: ...tched masks from the mask_decoder in (batch_size, num_channels, height, width) format.             original_size...

[View in documentation](processing_sam2.py_docs.md)

### `numpy`

Occurrences: 6

Context: ...epcopy from typing import Optional, Union  import numpy as np  from ...image_utils import ImageInput from...

[View in documentation](processing_sam2.py_docs.md)

### `old_h`

Occurrences: 2

Context: ...ordinates are bounding boxes.         """         old_h, old_w = original_size         new_h, new_w = tar...

[View in documentation](processing_sam2.py_docs.md)

### `old_w`

Occurrences: 2

Context: ...es are bounding boxes.         """         old_h, old_w = original_size         new_h, new_w = target_siz...

[View in documentation](processing_sam2.py_docs.md)

### `original_size`

Occurrences: 7

Context: ...re passing a single image, you must pass a single original_size."             )          # Process input points, ...

[View in documentation](processing_sam2.py_docs.md)

### `original_sizes`

Occurrences: 27

Context: ...ist[list[float]]], torch.Tensor]] = None,         original_sizes: Optional[Union[list[list[float]], torch.Tensor]]...

[View in documentation](processing_sam2.py_docs.md)

### `pad_value`

Occurrences: 15

Context: ...(self, nested_list, target_dims, current_level=0, pad_value=None):         """         Recursively pad a nest...

[View in documentation](processing_sam2.py_docs.md)

### `pad_values`

Occurrences: 1

Context: ...           # For coordinate level, create list of pad_values                     template = [pad_value] * targ...

[View in documentation](processing_sam2.py_docs.md)

### `padded_labels`

Occurrences: 2

Context: ... if processed_labels is not None:                 padded_labels = self._pad_nested_list(processed_labels, labels_...

[View in documentation](processing_sam2.py_docs.md)

### `padded_points`

Occurrences: 2

Context: ... if processed_points is not None:                 padded_points = self._pad_nested_list(processed_points, points_...

[View in documentation](processing_sam2.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...oding`] with the following fields:             - `pixel_values` (`torch.Tensor`): The processed image(s).       ...

[View in documentation](processing_sam2.py_docs.md)

### `point_pad_value`

Occurrences: 6

Context: ...size) to which the image will be resized.         point_pad_value (`int`, *optional*, defaults to -10):            ...

[View in documentation](processing_sam2.py_docs.md)

### `points_max_dims`

Occurrences: 3

Context: ... if processed_points is not None:                 points_max_dims = self._get_nested_dimensions(processed_points)[:...

[View in documentation](processing_sam2.py_docs.md)

### `post_process_masks`

Occurrences: 2

Context: ...     tensor[img_idx] = normalized_coords      def post_process_masks(         self,         masks,         original_si...

[View in documentation](processing_sam2.py_docs.md)

### `preserve_padding`

Occurrences: 5

Context: ..._tensor_coordinates(final_points, original_sizes, preserve_padding=True)                 encoding_image_processor.up...

[View in documentation](processing_sam2.py_docs.md)

### `processed_boxes`

Occurrences: 8

Context: ...t level, point level]",             )             processed_boxes = self._validate_single_input(                 in...

[View in documentation](processing_sam2.py_docs.md)

### `processed_labels`

Occurrences: 6

Context: ... expected_coord_size=2,             )             processed_labels = self._validate_single_input(                 in...

[View in documentation](processing_sam2.py_docs.md)

### `processed_points`

Occurrences: 6

Context: ...convert inputs to standardized format             processed_points = self._validate_single_input(                 in...

[View in documentation](processing_sam2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...np  from ...image_utils import ImageInput from ...processing_utils import ProcessorMixin from ...tokenization_utils_...

[View in documentation](processing_sam2.py_docs.md)

### `requires`

Occurrences: 2

Context: ...ilable, logging from ...utils.import_utils import requires   logger = logging.get_logger(__name__)  if is_to...

[View in documentation](processing_sam2.py_docs.md)

### `reshaped_input_sizes`

Occurrences: 1

Context: ... The original sizes of the images.             - `reshaped_input_sizes` (`torch.Tensor`): The reshaped input sizes of th...

[View in documentation](processing_sam2.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...list[list[float]], torch.Tensor]] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](processing_sam2.py_docs.md)

### `scratch`

Occurrences: 1

Context: ...)             else:                 # Create from scratch                 template_dims = target_dims[curre...

[View in documentation](processing_sam2.py_docs.md)

### `segmentation_maps`

Occurrences: 4

Context: ...     images: Optional[ImageInput] = None,         segmentation_maps: Optional[ImageInput] = None,         input_point...

[View in documentation](processing_sam2.py_docs.md)

### `sub_dims`

Occurrences: 3

Context: ...   if isinstance(item, list):                     sub_dims = self._get_nested_dimensions(item)              ...

[View in documentation](processing_sam2.py_docs.md)

### `target_dims`

Occurrences: 11

Context: ...dims      def _pad_nested_list(self, nested_list, target_dims, current_level=0, pad_value=None):         """   ...

[View in documentation](processing_sam2.py_docs.md)

### `target_size`

Occurrences: 16

Context: ...n instance of [`Sam2ImageProcessorFast`].         target_size (`int`, *optional*):             The target size ...

[View in documentation](processing_sam2.py_docs.md)

### `template_dims`

Occurrences: 4

Context: ...create empty nested structure                     template_dims = target_dims[current_level + 1 :]               ...

[View in documentation](processing_sam2.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...BatchEncoding({"original_sizes": original_sizes}, tensor_type=return_tensors)         else:             raise V...

[View in documentation](processing_sam2.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ......processing_utils import ProcessorMixin from ...tokenization_utils_base import BatchEncoding from ...utils import TensorT...

[View in documentation](processing_sam2.py_docs.md)

### `torch`

Occurrences: 36

Context: ...er(__name__)  if is_torch_available():     import torch   @requires(backends=("torch",)) class Sam2Proces...

[View in documentation](processing_sam2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ass for SAM2. """  from copy import deepcopy from typing import Optional, Union  import numpy as np  from ...

[View in documentation](processing_sam2.py_docs.md)

