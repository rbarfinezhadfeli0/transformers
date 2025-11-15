# Keywords: processing_sam2_video.py

**File**: `src/transformers/models/sam2_video/processing_sam2_video.py`
**Keywords extracted**: 145

---

## Keyword Index

### `BatchEncoding`

Occurrences: 4

Context: ...essorMixin from ...tokenization_utils_base import BatchEncoding from ...utils import TensorType from ...utils.imp...

[View in documentation](processing_sam2_video.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2025 The Meta AI Authors and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](processing_sam2_video.py_docs.md)

### `ImageInput`

Occurrences: 5

Context: ...py as np import torch  from ...image_utils import ImageInput from ...processing_utils import ProcessorMixin fr...

[View in documentation](processing_sam2_video.py_docs.md)

### `NumPy`

Occurrences: 1

Context: ...ta]         elif isinstance(data, np.ndarray):  # NumPy array             if current_depth == expected_de...

[View in documentation](processing_sam2_video.py_docs.md)

### `Optional`

Occurrences: 23

Context: ...nse. from copy import deepcopy from typing import Optional, Union  import numpy as np import torch  from ......

[View in documentation](processing_sam2_video.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...import ImageInput from ...processing_utils import ProcessorMixin from ...tokenization_utils_base import BatchEncod...

[View in documentation](processing_sam2_video.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ray         if isinstance(data, torch.Tensor):  # PyTorch tensor             if current_depth == expected_d...

[View in documentation](processing_sam2_video.py_docs.md)

### `Sam2VideoInferenceSession`

Occurrences: 10

Context: ...mport VideoInput from .modeling_sam2_video import Sam2VideoInferenceSession   @requires(backends=("torch",)) class Sam2VideoP...

[View in documentation](processing_sam2_video.py_docs.md)

### `Sam2VideoProcessor`

Occurrences: 5

Context: ...nceSession   @requires(backends=("torch",)) class Sam2VideoProcessor(ProcessorMixin):     r"""     Constructs a SAM2 p...

[View in documentation](processing_sam2_video.py_docs.md)

### `TensorType`

Occurrences: 3

Context: ...ls_base import BatchEncoding from ...utils import TensorType from ...utils.import_utils import requires from ....

[View in documentation](processing_sam2_video.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...      return data         else:             raise TypeError(f"Unsupported data type: {type(data)}")      def ...

[View in documentation](processing_sam2_video.py_docs.md)

### `ValueError`

Occurrences: 17

Context: ...e=return_tensors)         else:             raise ValueError("Either images or original_sizes must be provided...

[View in documentation](processing_sam2_video.py_docs.md)

### `VideoInput`

Occurrences: 3

Context: ..._utils import requires from ...video_utils import VideoInput from .modeling_sam2_video import Sam2VideoInferen...

[View in documentation](processing_sam2_video.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...ee the docstring of     [`~Sam2ImageProcessorFast.__call__`] and [`~Sam2VideoProcessor.__call__`] for more i...

[View in documentation](processing_sam2_video.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...e used for padding input points.     """      def __init__(         self, image_processor, video_processor, ...

[View in documentation](processing_sam2_video.py_docs.md)

### `_convert_to_nested_list`

Occurrences: 6

Context: ...ds.reshape(-1, 4)          return coords      def _convert_to_nested_list(self, data, expected_depth, current_depth=0):    ...

[View in documentation](processing_sam2_video.py_docs.md)

### `_create_empty_nested_structure`

Occurrences: 4

Context: ..._level + 1 :]                     template = self._create_empty_nested_structure(template_dims, pad_value)                 else:  ...

[View in documentation](processing_sam2_video.py_docs.md)

### `_get_nested_dimensions`

Occurrences: 5

Context: ... not None:                 points_max_dims = self._get_nested_dimensions(processed_points)[:3]             if processed_la...

[View in documentation](processing_sam2_video.py_docs.md)

### `_get_nesting_level`

Occurrences: 3

Context: ...1:], pad_value) for _ in range(dims[0])]      def _get_nesting_level(self, input_list):         """         Get the ne...

[View in documentation](processing_sam2_video.py_docs.md)

### `_normalize_coordinates`

Occurrences: 2

Context: ...         return encoding_image_processor      def _normalize_coordinates(         self, target_size: int, coords: "torch.T...

[View in documentation](processing_sam2_video.py_docs.md)

### `_normalize_tensor_coordinates`

Occurrences: 3

Context: ...points, dtype=torch.float32)                 self._normalize_tensor_coordinates(final_points, original_sizes, preserve_padding=Tr...

[View in documentation](processing_sam2_video.py_docs.md)

### `_pad_nested_list`

Occurrences: 4

Context: ...is not None:                 padded_points = self._pad_nested_list(processed_points, points_max_dims + [2])         ...

[View in documentation](processing_sam2_video.py_docs.md)

### `_validate_single_input`

Occurrences: 4

Context: ...rdized format             processed_points = self._validate_single_input(                 input_points,                 ex...

[View in documentation](processing_sam2_video.py_docs.md)

### `add_inputs_to_inference_session`

Occurrences: 1

Context: ...      )         return inference_session      def add_inputs_to_inference_session(         self,         inference_session: Sam2Vid...

[View in documentation](processing_sam2_video.py_docs.md)

### `add_mask_inputs`

Occurrences: 1

Context: ...= mask_inputs_orig              inference_session.add_mask_inputs(obj_idx, frame_idx, mask_inputs)             infe...

[View in documentation](processing_sam2_video.py_docs.md)

### `add_point_inputs`

Occurrences: 1

Context: ...obj,             }              inference_session.add_point_inputs(obj_idx, frame_idx, point_inputs)             inf...

[View in documentation](processing_sam2_video.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...rget_size, self.target_size),                     align_corners=False,                     mode="bilinear",      ...

[View in documentation](processing_sam2_video.py_docs.md)

### `apply_non_overlapping_constraints`

Occurrences: 3

Context: ..._area=0.0,         max_sprinkle_area=0.0,         apply_non_overlapping_constraints=False,         **kwargs,     ):         """      ...

[View in documentation](processing_sam2_video.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...          Batched masks from the mask_decoder in (batch_size, num_channels, height, width) format.            ...

[View in documentation](processing_sam2_video.py_docs.md)

### `box_coords`

Occurrences: 3

Context: ...ints=True instead)"                 )             box_coords = input_boxes.reshape(1, -1, 2, 2)             bo...

[View in documentation](processing_sam2_video.py_docs.md)

### `box_labels`

Occurrences: 2

Context: ...ds = input_boxes.reshape(1, -1, 2, 2)             box_labels = torch.tensor([2, 3], dtype=torch.int32).repeat(...

[View in documentation](processing_sam2_video.py_docs.md)

### `boxes_max_dims`

Occurrences: 2

Context: ...  if processed_boxes is not None:                 boxes_max_dims = self._get_nested_dimensions(processed_boxes)[:2...

[View in documentation](processing_sam2_video.py_docs.md)

### `clear_old_inputs`

Occurrences: 7

Context: ...l_size: Optional[tuple[int, int]] = None,         clear_old_inputs: bool = True,     ) -> Sam2VideoInferenceSession:...

[View in documentation](processing_sam2_video.py_docs.md)

### `clear_old_points`

Occurrences: 1

Context: ...y point prompt "                     "(please use clear_old_points=True instead)"                 )             box_...

[View in documentation](processing_sam2_video.py_docs.md)

### `coord_mask`

Occurrences: 2

Context: ...mask = tensor != self.point_pad_value             coord_mask = mask.all(dim=-1, keepdim=True)          for img...

[View in documentation](processing_sam2_video.py_docs.md)

### `copy`

Occurrences: 2

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](processing_sam2_video.py_docs.md)

### `current_depth`

Occurrences: 11

Context: ...onvert_to_nested_list(self, data, expected_depth, current_depth=0):         """         Recursively convert vario...

[View in documentation](processing_sam2_video.py_docs.md)

### `current_level`

Occurrences: 11

Context: ... _pad_nested_list(self, nested_list, target_dims, current_level=0, pad_value=None):         """         Recursive...

[View in documentation](processing_sam2_video.py_docs.md)

### `current_size`

Occurrences: 4

Context: ...nested_list]          # Pad current level         current_size = len(nested_list)         target_size = target_d...

[View in documentation](processing_sam2_video.py_docs.md)

### `deepcopy`

Occurrences: 4

Context: ...# limitations under the License. from copy import deepcopy from typing import Optional, Union  import numpy ...

[View in documentation](processing_sam2_video.py_docs.md)

### `encoded_inputs`

Occurrences: 4

Context: ..._height, inference_session.video_width]]          encoded_inputs = self(             input_points=input_points,   ...

[View in documentation](processing_sam2_video.py_docs.md)

### `encoding_image_processor`

Occurrences: 7

Context: ...   """         if images is not None:             encoding_image_processor = self.image_processor(                 images,  ...

[View in documentation](processing_sam2_video.py_docs.md)

### `existing_points`

Occurrences: 4

Context: ...         if not clear_old_inputs:                 existing_points = inference_session.point_inputs_per_obj[obj_idx]...

[View in documentation](processing_sam2_video.py_docs.md)

### `expand_as`

Occurrences: 1

Context: ...] = torch.where(                         img_mask.expand_as(tensor[img_idx]), normalized_coords, tensor[img_i...

[View in documentation](processing_sam2_video.py_docs.md)

### `expected_coord_size`

Occurrences: 7

Context: ...point level, point coordinates]",                 expected_coord_size=2,             )             processed_labels = s...

[View in documentation](processing_sam2_video.py_docs.md)

### `expected_depth`

Occurrences: 19

Context: ...ut(                 input_points,                 expected_depth=4,                 input_name="points",          ...

[View in documentation](processing_sam2_video.py_docs.md)

### `expected_format`

Occurrences: 7

Context: ...             input_name="points",                 expected_format="[image level, object level, point level, point c...

[View in documentation](processing_sam2_video.py_docs.md)

### `final_boxes`

Occurrences: 3

Context: ...  if processed_boxes is not None:                 final_boxes = torch.tensor(processed_boxes, dtype=torch.float...

[View in documentation](processing_sam2_video.py_docs.md)

### `final_labels`

Occurrences: 2

Context: ...rocessed_labels, labels_max_dims)                 final_labels = torch.tensor(padded_labels, dtype=torch.int64) ...

[View in documentation](processing_sam2_video.py_docs.md)

### `final_points`

Occurrences: 3

Context: ...ed_points, points_max_dims + [2])                 final_points = torch.tensor(padded_points, dtype=torch.float32...

[View in documentation](processing_sam2_video.py_docs.md)

### `frame_idx`

Occurrences: 13

Context: ...rence_session: Sam2VideoInferenceSession,         frame_idx: int,         obj_ids: Union[list[int], int],    ...

[View in documentation](processing_sam2_video.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ...call__`] for more information.      Args:         image_processor (`Sam2ImageProcessorFast`):             An instan...

[View in documentation](processing_sam2_video.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ..., Union  import numpy as np import torch  from ...image_utils import ImageInput from ...processing_utils import...

[View in documentation](processing_sam2_video.py_docs.md)

### `img_boxes`

Occurrences: 2

Context: ...processed_boxes) >= 2:                 if any(len(img_boxes) < boxes_max_dims[1] for img_boxes in processed_b...

[View in documentation](processing_sam2_video.py_docs.md)

### `img_idx`

Occurrences: 10

Context: ...ask = mask.all(dim=-1, keepdim=True)          for img_idx in range(len(original_sizes)):             if img...

[View in documentation](processing_sam2_video.py_docs.md)

### `img_mask`

Occurrences: 2

Context: ...Only update non-padded values                     img_mask = coord_mask[img_idx]                     tensor[...

[View in documentation](processing_sam2_video.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...ing from ...utils import TensorType from ...utils.import_utils import requires from ...video_utils import VideoI...

[View in documentation](processing_sam2_video.py_docs.md)

### `inference_device`

Occurrences: 8

Context: ...      video: Optional[VideoInput] = None,         inference_device: Union[str, "torch.device"] = "cpu",         infe...

[View in documentation](processing_sam2_video.py_docs.md)

### `inference_session`

Occurrences: 26

Context: ...th = processed_video.original_sizes[0][1]         inference_session = Sam2VideoInferenceSession(             video=pi...

[View in documentation](processing_sam2_video.py_docs.md)

### `inference_state_device`

Occurrences: 7

Context: ...vice: Union[str, "torch.device"] = "cpu",         inference_state_device: Optional[Union[str, "torch.device"]] = None,    ...

[View in documentation](processing_sam2_video.py_docs.md)

### `init_video_session`

Occurrences: 1

Context: ...traints,             **kwargs,         )      def init_video_session(         self,         video: Optional[VideoInput...

[View in documentation](processing_sam2_video.py_docs.md)

### `input_boxes`

Occurrences: 22

Context: ...[list[list[int]]], torch.Tensor]] = None,         input_boxes: Optional[Union[list[list[list[float]]], torch.Te...

[View in documentation](processing_sam2_video.py_docs.md)

### `input_labels`

Occurrences: 23

Context: ...st[list[float]]]], torch.Tensor]] = None,         input_labels: Optional[Union[list[list[list[int]]], torch.Tens...

[View in documentation](processing_sam2_video.py_docs.md)

### `input_labels_for_obj`

Occurrences: 5

Context: ...put_points[:, idx, :, :].unsqueeze(1)             input_labels_for_obj = input_labels[:, idx, :].unsqueeze(1)           ...

[View in documentation](processing_sam2_video.py_docs.md)

### `input_list`

Occurrences: 7

Context: ...range(dims[0])]      def _get_nesting_level(self, input_list):         """         Get the nesting level of a ...

[View in documentation](processing_sam2_video.py_docs.md)

### `input_masks`

Occurrences: 14

Context: ...ist[list[float]]], torch.Tensor]] = None,         input_masks: Optional[Union[np.ndarray, torch.Tensor, list[np...

[View in documentation](processing_sam2_video.py_docs.md)

### `input_name`

Occurrences: 8

Context: ...                expected_depth=4,                 input_name="points",                 expected_format="[image...

[View in documentation](processing_sam2_video.py_docs.md)

### `input_points`

Occurrences: 25

Context: ...tation_maps: Optional[ImageInput] = None,         input_points: Optional[Union[list[list[list[list[float]]]], to...

[View in documentation](processing_sam2_video.py_docs.md)

### `input_points_for_obj`

Occurrences: 5

Context: ...ference_session.obj_id_to_idx(obj_id)             input_points_for_obj = input_points[:, idx, :, :].unsqueeze(1)        ...

[View in documentation](processing_sam2_video.py_docs.md)

### `is_bounding_box`

Occurrences: 9

Context: ...e_tensor_coordinates(final_boxes, original_sizes, is_bounding_box=True)                 encoding_image_processor.up...

[View in documentation](processing_sam2_video.py_docs.md)

### `labels_max_dims`

Occurrences: 3

Context: ... if processed_labels is not None:                 labels_max_dims = self._get_nested_dimensions(processed_labels)[:...

[View in documentation](processing_sam2_video.py_docs.md)

### `mask_decoder`

Occurrences: 1

Context: ...array]]`):                 Batched masks from the mask_decoder in (batch_size, num_channels, height, width) form...

[View in documentation](processing_sam2_video.py_docs.md)

### `mask_inputs`

Occurrences: 5

Context: ...ze or mask_W != self.target_size:                 mask_inputs = torch.nn.functional.interpolate(               ...

[View in documentation](processing_sam2_video.py_docs.md)

### `mask_inputs_orig`

Occurrences: 5

Context: ...     mask_H, mask_W = mask.shape[-2:]             mask_inputs_orig = mask.to(device)             mask_inputs_orig = ...

[View in documentation](processing_sam2_video.py_docs.md)

### `mask_threshold`

Occurrences: 3

Context: ...f,         masks,         original_sizes,         mask_threshold=0.0,         binarize=True,         max_hole_area...

[View in documentation](processing_sam2_video.py_docs.md)

### `max_dims`

Occurrences: 15

Context: ...    def _get_nested_dimensions(self, nested_list, max_dims=None):         """         Get the maximum dimens...

[View in documentation](processing_sam2_video.py_docs.md)

### `max_hole_area`

Occurrences: 3

Context: ...ask_threshold=0.0,         binarize=True,         max_hole_area=0.0,         max_sprinkle_area=0.0,         apply...

[View in documentation](processing_sam2_video.py_docs.md)

### `max_sprinkle_area`

Occurrences: 3

Context: ...binarize=True,         max_hole_area=0.0,         max_sprinkle_area=0.0,         apply_non_overlapping_constraints=Fa...

[View in documentation](processing_sam2_video.py_docs.md)

### `max_vision_features_cache_size`

Occurrences: 4

Context: ...ional[Union[str, "torch.device"]] = None,         max_vision_features_cache_size: int = 1,         dtype: torch.dtype = torch.floa...

[View in documentation](processing_sam2_video.py_docs.md)

### `nb_dim`

Occurrences: 5

Context: ... torch.tensor(mask, dtype=torch.bool)             nb_dim = mask.dim()             if nb_dim > 4 or nb_dim ...

[View in documentation](processing_sam2_video.py_docs.md)

### `nested_list`

Occurrences: 22

Context: ...pe(data)}")      def _get_nested_dimensions(self, nested_list, max_dims=None):         """         Get the maxi...

[View in documentation](processing_sam2_video.py_docs.md)

### `new_h`

Occurrences: 2

Context: ... """         old_h, old_w = original_size         new_h, new_w = target_size, target_size         coords ...

[View in documentation](processing_sam2_video.py_docs.md)

### `new_w`

Occurrences: 2

Context: ...      old_h, old_w = original_size         new_h, new_w = target_size, target_size         coords = deepc...

[View in documentation](processing_sam2_video.py_docs.md)

### `normalized_coords`

Occurrences: 3

Context: ...nal_sizes) else original_sizes[0]                 normalized_coords = self._normalize_coordinates(                   ...

[View in documentation](processing_sam2_video.py_docs.md)

### `num_channels`

Occurrences: 2

Context: ...tched masks from the mask_decoder in (batch_size, num_channels, height, width) format.             original_size...

[View in documentation](processing_sam2_video.py_docs.md)

### `numpy`

Occurrences: 6

Context: ...epcopy from typing import Optional, Union  import numpy as np import torch  from ...image_utils import Im...

[View in documentation](processing_sam2_video.py_docs.md)

### `obj_id`

Occurrences: 4

Context: ...t([box_labels, input_labels], dim=2)          for obj_id, idx in zip(obj_ids, range(len(obj_ids))):       ...

[View in documentation](processing_sam2_video.py_docs.md)

### `obj_id_to_idx`

Occurrences: 2

Context: ...j_ids))):             obj_idx = inference_session.obj_id_to_idx(obj_id)             input_points_for_obj = input_...

[View in documentation](processing_sam2_video.py_docs.md)

### `obj_ids`

Occurrences: 26

Context: ...InferenceSession,         frame_idx: int,         obj_ids: Union[list[int], int],         input_points: Opt...

[View in documentation](processing_sam2_video.py_docs.md)

### `obj_idx`

Occurrences: 7

Context: ...in zip(obj_ids, range(len(obj_ids))):             obj_idx = inference_session.obj_id_to_idx(obj_id)        ...

[View in documentation](processing_sam2_video.py_docs.md)

### `obj_with_new_inputs`

Occurrences: 2

Context: ... Clear any mask inputs          inference_session.obj_with_new_inputs = obj_ids      def process_new_mask_for_video_fra...

[View in documentation](processing_sam2_video.py_docs.md)

### `old_h`

Occurrences: 2

Context: ...ordinates are bounding boxes.         """         old_h, old_w = original_size         new_h, new_w = tar...

[View in documentation](processing_sam2_video.py_docs.md)

### `old_w`

Occurrences: 2

Context: ...es are bounding boxes.         """         old_h, old_w = original_size         new_h, new_w = target_siz...

[View in documentation](processing_sam2_video.py_docs.md)

### `original_size`

Occurrences: 16

Context: ...re passing a single image, you must pass a single original_size."             )          # Process input points, ...

[View in documentation](processing_sam2_video.py_docs.md)

### `original_sizes`

Occurrences: 32

Context: ...ist[list[float]]], torch.Tensor]] = None,         original_sizes: Optional[Union[list[list[float]], torch.Tensor]]...

[View in documentation](processing_sam2_video.py_docs.md)

### `pad_value`

Occurrences: 15

Context: ...(self, nested_list, target_dims, current_level=0, pad_value=None):         """         Recursively pad a nest...

[View in documentation](processing_sam2_video.py_docs.md)

### `pad_values`

Occurrences: 1

Context: ...           # For coordinate level, create list of pad_values                     template = [pad_value] * targ...

[View in documentation](processing_sam2_video.py_docs.md)

### `padded_labels`

Occurrences: 2

Context: ... if processed_labels is not None:                 padded_labels = self._pad_nested_list(processed_labels, labels_...

[View in documentation](processing_sam2_video.py_docs.md)

### `padded_points`

Occurrences: 2

Context: ... if processed_points is not None:                 padded_points = self._pad_nested_list(processed_points, points_...

[View in documentation](processing_sam2_video.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...oding`] with the following fields:             - `pixel_values` (`torch.Tensor`): The processed image(s).       ...

[View in documentation](processing_sam2_video.py_docs.md)

### `pixel_values_video`

Occurrences: 3

Context: ..._device is not None else inference_device         pixel_values_video = None         video_height = None         video_...

[View in documentation](processing_sam2_video.py_docs.md)

### `pixel_values_videos`

Occurrences: 1

Context: ...             pixel_values_video = processed_video.pixel_values_videos[0]             video_height = processed_video.ori...

[View in documentation](processing_sam2_video.py_docs.md)

### `point_coords`

Occurrences: 2

Context: ...ch.cat(                         [existing_points["point_coords"].to(input_points_for_obj.device), input_points_f...

[View in documentation](processing_sam2_video.py_docs.md)

### `point_inputs`

Occurrences: 2

Context: ...for_obj], dim=2                     )             point_inputs = {                 "point_coords": input_points_...

[View in documentation](processing_sam2_video.py_docs.md)

### `point_inputs_per_obj`

Occurrences: 1

Context: ...              existing_points = inference_session.point_inputs_per_obj[obj_idx].get(frame_idx, None)                 if ...

[View in documentation](processing_sam2_video.py_docs.md)

### `point_labels`

Occurrences: 2

Context: ...ch.cat(                         [existing_points["point_labels"].to(input_labels_for_obj.device), input_labels_f...

[View in documentation](processing_sam2_video.py_docs.md)

### `point_pad_value`

Occurrences: 6

Context: ...size) to which the image will be resized.         point_pad_value (`int`, *optional*, defaults to -10):            ...

[View in documentation](processing_sam2_video.py_docs.md)

### `points_max_dims`

Occurrences: 3

Context: ... if processed_points is not None:                 points_max_dims = self._get_nested_dimensions(processed_points)[:...

[View in documentation](processing_sam2_video.py_docs.md)

### `post_process_masks`

Occurrences: 2

Context: ...     tensor[img_idx] = normalized_coords      def post_process_masks(         self,         masks,         original_si...

[View in documentation](processing_sam2_video.py_docs.md)

### `preserve_padding`

Occurrences: 5

Context: ..._tensor_coordinates(final_points, original_sizes, preserve_padding=True)                 encoding_image_processor.up...

[View in documentation](processing_sam2_video.py_docs.md)

### `process_new_mask_for_video_frame`

Occurrences: 2

Context: ... input_masks is not None:             return self.process_new_mask_for_video_frame(inference_session, frame_idx, obj_ids, input_mask...

[View in documentation](processing_sam2_video.py_docs.md)

### `process_new_points_or_boxes_for_video_frame`

Occurrences: 2

Context: ...nput_masks)         else:             return self.process_new_points_or_boxes_for_video_frame(                 inference_session,              ...

[View in documentation](processing_sam2_video.py_docs.md)

### `processed_boxes`

Occurrences: 8

Context: ...t level, point level]",             )             processed_boxes = self._validate_single_input(                 in...

[View in documentation](processing_sam2_video.py_docs.md)

### `processed_labels`

Occurrences: 6

Context: ... expected_coord_size=2,             )             processed_labels = self._validate_single_input(                 in...

[View in documentation](processing_sam2_video.py_docs.md)

### `processed_points`

Occurrences: 6

Context: ...convert inputs to standardized format             processed_points = self._validate_single_input(                 in...

[View in documentation](processing_sam2_video.py_docs.md)

### `processed_video`

Occurrences: 4

Context: ... = None         if video is not None:             processed_video = self.video_processor(videos=video, device=proce...

[View in documentation](processing_sam2_video.py_docs.md)

### `processing_device`

Occurrences: 6

Context: ...ional[Union[str, "torch.device"]] = None,         processing_device: Optional[Union[str, "torch.device"]] = None,    ...

[View in documentation](processing_sam2_video.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ch  from ...image_utils import ImageInput from ...processing_utils import ProcessorMixin from ...tokenization_utils_...

[View in documentation](processing_sam2_video.py_docs.md)

### `remove_mask_inputs`

Occurrences: 1

Context: ..._idx, point_inputs)             inference_session.remove_mask_inputs(obj_idx, frame_idx)  # Clear any mask inputs     ...

[View in documentation](processing_sam2_video.py_docs.md)

### `remove_point_inputs`

Occurrences: 1

Context: ...e_idx, mask_inputs)             inference_session.remove_point_inputs(obj_idx, frame_idx)  # Clear any point inputs    ...

[View in documentation](processing_sam2_video.py_docs.md)

### `requires`

Occurrences: 2

Context: ...port TensorType from ...utils.import_utils import requires from ...video_utils import VideoInput from .model...

[View in documentation](processing_sam2_video.py_docs.md)

### `reshaped_input_sizes`

Occurrences: 1

Context: ... The original sizes of the images.             - `reshaped_input_sizes` (`torch.Tensor`): The reshaped input sizes of th...

[View in documentation](processing_sam2_video.py_docs.md)

### `return_tensors`

Occurrences: 7

Context: ...list[list[float]], torch.Tensor]] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](processing_sam2_video.py_docs.md)

### `scratch`

Occurrences: 1

Context: ...)             else:                 # Create from scratch                 template_dims = target_dims[curre...

[View in documentation](processing_sam2_video.py_docs.md)

### `segmentation_maps`

Occurrences: 4

Context: ...     images: Optional[ImageInput] = None,         segmentation_maps: Optional[ImageInput] = None,         input_point...

[View in documentation](processing_sam2_video.py_docs.md)

### `sub_dims`

Occurrences: 3

Context: ...   if isinstance(item, list):                     sub_dims = self._get_nested_dimensions(item)              ...

[View in documentation](processing_sam2_video.py_docs.md)

### `target_dims`

Occurrences: 11

Context: ...dims      def _pad_nested_list(self, nested_list, target_dims, current_level=0, pad_value=None):         """   ...

[View in documentation](processing_sam2_video.py_docs.md)

### `target_size`

Occurrences: 20

Context: ... instance of [`Sam2VideoVideoProcessor`].         target_size (`int`, *optional*):             The target size ...

[View in documentation](processing_sam2_video.py_docs.md)

### `template_dims`

Occurrences: 4

Context: ...create empty nested structure                     template_dims = target_dims[current_level + 1 :]               ...

[View in documentation](processing_sam2_video.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...BatchEncoding({"original_sizes": original_sizes}, tensor_type=return_tensors)         else:             raise V...

[View in documentation](processing_sam2_video.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ......processing_utils import ProcessorMixin from ...tokenization_utils_base import BatchEncoding from ...utils import TensorT...

[View in documentation](processing_sam2_video.py_docs.md)

### `torch`

Occurrences: 83

Context: ...import Optional, Union  import numpy as np import torch  from ...image_utils import ImageInput from ...pr...

[View in documentation](processing_sam2_video.py_docs.md)

### `typing`

Occurrences: 1

Context: ...under the License. from copy import deepcopy from typing import Optional, Union  import numpy as np import...

[View in documentation](processing_sam2_video.py_docs.md)

### `video_height`

Occurrences: 7

Context: ..._device         pixel_values_video = None         video_height = None         video_width = None         if vide...

[View in documentation](processing_sam2_video.py_docs.md)

### `video_processor`

Occurrences: 4

Context: ...n instance of [`Sam2ImageProcessorFast`].         video_processor (`Sam2VideoVideoProcessor`):             An insta...

[View in documentation](processing_sam2_video.py_docs.md)

### `video_storage_device`

Occurrences: 8

Context: ...ional[Union[str, "torch.device"]] = None,         video_storage_device: Optional[Union[str, "torch.device"]] = None,    ...

[View in documentation](processing_sam2_video.py_docs.md)

### `video_utils`

Occurrences: 1

Context: ...rom ...utils.import_utils import requires from ...video_utils import VideoInput from .modeling_sam2_video impor...

[View in documentation](processing_sam2_video.py_docs.md)

### `video_width`

Occurrences: 7

Context: ..._video = None         video_height = None         video_width = None         if video is not None:             ...

[View in documentation](processing_sam2_video.py_docs.md)

