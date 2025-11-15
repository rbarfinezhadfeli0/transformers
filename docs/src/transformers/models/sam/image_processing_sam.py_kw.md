# Keywords: image_processing_sam.py

**File**: `src/transformers/models/sam/image_processing_sam.py`
**Keywords extracted**: 212

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 3

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transf...

[View in documentation](image_processing_sam.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import co...

[View in documentation](image_processing_sam.py_docs.md)

### `ChannelDimension`

Occurrences: 34

Context: ...GENET_DEFAULT_MEAN,     IMAGENET_DEFAULT_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     get_...

[View in documentation](image_processing_sam.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_sam.py_docs.md)

### `ImageInput`

Occurrences: 8

Context: ...  IMAGENET_DEFAULT_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     get_image_size,     ...

[View in documentation](image_processing_sam.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...cess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import (     TensorType,     filter...

[View in documentation](image_processing_sam.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...lts to `"pt"`):                 If `"pt"`, return PyTorch tensors.         Returns:             (`torch.Ten...

[View in documentation](image_processing_sam.py_docs.md)

### `SamImageProcessor`

Occurrences: 2

Context: ...r, int]     mask_pad_size: dict[str, int]   class SamImageProcessor(BaseImageProcessor):     r"""     Constructs a SA...

[View in documentation](image_processing_sam.py_docs.md)

### `SamImageProcessorKwargs`

Occurrences: 2

Context: ...ms  logger = logging.get_logger(__name__)   class SamImageProcessorKwargs(ImagesKwargs, total=False):     r"""     mask_siz...

[View in documentation](image_processing_sam.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ...ls import ImagesKwargs from ...utils import (     TensorType,     filter_out_non_signature_kwargs,     is_torc...

[View in documentation](image_processing_sam.py_docs.md)

### `TypeError`

Occurrences: 2

Context: ...ce(masks[i], torch.Tensor):                 raise TypeError("Input masks should be a list of `torch.tensors` ...

[View in documentation](image_processing_sam.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ... if "longest_edge" not in size:             raise ValueError(f"The `size` dictionary must contain the key `lon...

[View in documentation](image_processing_sam.py_docs.md)

### `__call__`

Occurrences: 3

Context: ...  return segmentation_map, original_size      def __call__(self, images, segmentation_maps=None, **kwargs): ...

[View in documentation](image_processing_sam.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...  valid_kwargs = SamImageProcessorKwargs      def __init__(         self,         do_resize: bool = True,   ...

[View in documentation](image_processing_sam.py_docs.md)

### `_batched_mask_to_box`

Occurrences: 2

Context: ... masks > mask_threshold         converted_boxes = _batched_mask_to_box(masks)          keep_mask = ~_is_box_near_crop_ed...

[View in documentation](image_processing_sam.py_docs.md)

### `_build_point_grid`

Occurrences: 2

Context: ...ctions / unions     return stability_scores   def _build_point_grid(n_per_side: int) -> np.ndarray:     """Generates ...

[View in documentation](image_processing_sam.py_docs.md)

### `_compute_stability_score_pt`

Occurrences: 2

Context: ...core_thresh > 0.0:             stability_scores = _compute_stability_score_pt(masks, mask_threshold, stability_score_offset)   ...

[View in documentation](image_processing_sam.py_docs.md)

### `_filter_masks_pt`

Occurrences: 2

Context: ...f return_tensors == "pt":             return self._filter_masks_pt(                 masks=masks,                 iou...

[View in documentation](image_processing_sam.py_docs.md)

### `_generate_crop_boxes`

Occurrences: 2

Context: ..., points_per_crop, cropped_images, input_labels = _generate_crop_boxes(             image,             target_size,     ...

[View in documentation](image_processing_sam.py_docs.md)

### `_generate_crop_images`

Occurrences: 2

Context: ..._size)      cropped_images, point_grid_per_crop = _generate_crop_images(         crop_boxes, image, points_grid, layer_id...

[View in documentation](image_processing_sam.py_docs.md)

### `_generate_per_layer_crops`

Occurrences: 2

Context: ...int_grid(n_points))      crop_boxes, layer_idxs = _generate_per_layer_crops(crop_n_layers, overlap_ratio, original_size)     ...

[View in documentation](image_processing_sam.py_docs.md)

### `_get_preprocess_shape`

Occurrences: 2

Context: ...s,         )         return padded_image      def _get_preprocess_shape(self, old_shape: tuple[int, int], longest_edge: i...

[View in documentation](image_processing_sam.py_docs.md)

### `_is_box_near_crop_edge`

Occurrences: 2

Context: ..._batched_mask_to_box(masks)          keep_mask = ~_is_box_near_crop_edge(             converted_boxes, cropped_box_image, ...

[View in documentation](image_processing_sam.py_docs.md)

### `_mask_to_rle_pytorch`

Occurrences: 2

Context: ...ry to run non-maximum suppression         masks = _mask_to_rle_pytorch(masks)          return masks, scores, converted_b...

[View in documentation](image_processing_sam.py_docs.md)

### `_normalize_coordinates`

Occurrences: 2

Context: ..., axis=-1).reshape(-1, 2)     return points   def _normalize_coordinates(     target_size: int, coords: np.ndarray, origin...

[View in documentation](image_processing_sam.py_docs.md)

### `_pad_masks`

Occurrences: 2

Context: ...xes = converted_boxes[keep_mask]          masks = _pad_masks(masks, cropped_box_image, original_height, origin...

[View in documentation](image_processing_sam.py_docs.md)

### `_post_process_masks_pt`

Occurrences: 2

Context: ...f return_tensors == "pt":             return self._post_process_masks_pt(                 masks=masks,                 ori...

[View in documentation](image_processing_sam.py_docs.md)

### `_postprocess_for_mg`

Occurrences: 2

Context: ...    if return_tensors == "pt":             return _postprocess_for_mg(all_masks, all_scores, all_boxes, crops_nms_thres...

[View in documentation](image_processing_sam.py_docs.md)

### `_preprocess`

Occurrences: 3

Context: ..._format,             **kwargs,         )      def _preprocess(         self,         image: ImageInput,        ...

[View in documentation](image_processing_sam.py_docs.md)

### `_preprocess_image`

Occurrences: 2

Context: ...       return image, reshaped_input_size      def _preprocess_image(         self,         image: ImageInput,        ...

[View in documentation](image_processing_sam.py_docs.md)

### `_preprocess_mask`

Occurrences: 2

Context: ...mage, original_size, reshaped_input_size      def _preprocess_mask(         self,         segmentation_map: ImageInp...

[View in documentation](image_processing_sam.py_docs.md)

### `_rle_to_mask`

Occurrences: 2

Context: ..., width], "counts": counts})     return out   def _rle_to_mask(rle: dict[str, Any]) -> np.ndarray:     """Comput...

[View in documentation](image_processing_sam.py_docs.md)

### `added_channel_dim`

Occurrences: 3

Context: ...       if segmentation_map.ndim == 2:             added_channel_dim = True             segmentation_map = segmentatio...

[View in documentation](image_processing_sam.py_docs.md)

### `align_corners`

Occurrences: 2

Context: ...ate(masks[i], target_image_size, mode="bilinear", align_corners=False)             interpolated_mask = interpolat...

[View in documentation](image_processing_sam.py_docs.md)

### `all_boxes`

Occurrences: 3

Context: ..._generation(         self, all_masks, all_scores, all_boxes, crops_nms_thresh, return_tensors="pt"     ):    ...

[View in documentation](image_processing_sam.py_docs.md)

### `all_masks`

Occurrences: 3

Context: ...f post_process_for_mask_generation(         self, all_masks, all_scores, all_boxes, crops_nms_thresh, return_...

[View in documentation](image_processing_sam.py_docs.md)

### `all_scores`

Occurrences: 3

Context: ...ess_for_mask_generation(         self, all_masks, all_scores, all_boxes, crops_nms_thresh, return_tensors="pt"...

[View in documentation](image_processing_sam.py_docs.md)

### `amg_crops_nms_thresh`

Occurrences: 3

Context: ...process_for_mg(rle_masks, iou_scores, mask_boxes, amg_crops_nms_thresh=0.7):     """     Perform NMS (Non Maximum Suppre...

[View in documentation](image_processing_sam.py_docs.md)

### `as_tensor`

Occurrences: 2

Context: ...the original image."""     crop_box_torch = torch.as_tensor(crop_box, dtype=torch.float, device=boxes.device)...

[View in documentation](image_processing_sam.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...          Batched masks from the mask_decoder in (batch_size, num_channels, height, width) format.            ...

[View in documentation](image_processing_sam.py_docs.md)

### `batched_nms`

Occurrences: 2

Context: ...vailable():     from torchvision.ops.boxes import batched_nms  logger = logging.get_logger(__name__)   class Sa...

[View in documentation](image_processing_sam.py_docs.md)

### `bottom_edges`

Occurrences: 3

Context: ...nge(height, device=in_height.device)[None, :]     bottom_edges, _ = torch.max(in_height_coords, dim=-1)     in_h...

[View in documentation](image_processing_sam.py_docs.md)

### `btw_idxs`

Occurrences: 2

Context: ...0, height * width]})             continue         btw_idxs = cur_idxs[1:] - cur_idxs[:-1]         counts = [...

[View in documentation](image_processing_sam.py_docs.md)

### `change_indices`

Occurrences: 3

Context: ...diff = input_mask[:, 1:] ^ input_mask[:, :-1]     change_indices = diff.nonzero()      # Encode run length     out...

[View in documentation](image_processing_sam.py_docs.md)

### `channel_dim`

Occurrences: 8

Context: ...input_height, input_width = get_image_size(image, channel_dim=input_data_format)          pad_width = output_wi...

[View in documentation](image_processing_sam.py_docs.md)

### `channels_first`

Occurrences: 5

Context: ...     The data format of the image. Can be either "channels_first" or "channels_last". If `None`, the              ...

[View in documentation](image_processing_sam.py_docs.md)

### `channels_last`

Occurrences: 5

Context: ... of the image. Can be either "channels_first" or "channels_last". If `None`, the                 `data_format` of...

[View in documentation](image_processing_sam.py_docs.md)

### `convert_to_rgb`

Occurrences: 2

Context: ...re, get_size_dict from ...image_transforms import convert_to_rgb, pad, resize, to_channel_dimension_format from .....

[View in documentation](image_processing_sam.py_docs.md)

### `converted_boxes`

Occurrences: 5

Context: ...ks         masks = masks > mask_threshold         converted_boxes = _batched_mask_to_box(masks)          keep_mask ...

[View in documentation](image_processing_sam.py_docs.md)

### `copy`

Occurrences: 2

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](image_processing_sam.py_docs.md)

### `crop_box`

Occurrences: 7

Context: ...es = []     total_points_per_crop = []     for i, crop_box in enumerate(crop_boxes):         left, top, righ...

[View in documentation](image_processing_sam.py_docs.md)

### `crop_box_torch`

Occurrences: 2

Context: ...but not at the edge of the original image."""     crop_box_torch = torch.as_tensor(crop_box, dtype=torch.float, de...

[View in documentation](image_processing_sam.py_docs.md)

### `crop_boxes`

Occurrences: 17

Context: ...`pt`, returns `torch.Tensor`.         """         crop_boxes, points_per_crop, cropped_images, input_labels = ...

[View in documentation](image_processing_sam.py_docs.md)

### `crop_height`

Occurrences: 3

Context: ...ide - 1) + im_width) / n_crops_per_side))         crop_height = int(math.ceil((overlap * (n_crops_per_side - 1)...

[View in documentation](image_processing_sam.py_docs.md)

### `crop_n_layers`

Occurrences: 10

Context: ...self,         image,         target_size,         crop_n_layers: int = 0,         overlap_ratio: float = 512 / 15...

[View in documentation](image_processing_sam.py_docs.md)

### `crop_n_points_downscale_factor`

Occurrences: 8

Context: ...     points_per_crop: Optional[int] = 32,         crop_n_points_downscale_factor: Optional[list[int]] = 1,         device: Optiona...

[View in documentation](image_processing_sam.py_docs.md)

### `crop_width`

Occurrences: 3

Context: ...o * short_side * (2 / n_crops_per_side))          crop_width = int(math.ceil((overlap * (n_crops_per_side - 1)...

[View in documentation](image_processing_sam.py_docs.md)

### `cropped_box_image`

Occurrences: 8

Context: ...       iou_scores,         original_size,         cropped_box_image,         pred_iou_thresh=0.88,         stability_...

[View in documentation](image_processing_sam.py_docs.md)

### `cropped_im`

Occurrences: 4

Context: ...channel_dim == ChannelDimension.LAST:             cropped_im = image[top:bottom, left:right, :]         else: ...

[View in documentation](image_processing_sam.py_docs.md)

### `cropped_im_size`

Occurrences: 2

Context: ...       cropped_images.append(cropped_im)          cropped_im_size = get_image_size(cropped_im, channel_dim)        ...

[View in documentation](image_processing_sam.py_docs.md)

### `cropped_images`

Occurrences: 8

Context: ...         """         crop_boxes, points_per_crop, cropped_images, input_labels = _generate_crop_boxes(            ...

[View in documentation](image_processing_sam.py_docs.md)

### `crops_n_layers`

Occurrences: 1

Context: ...rop_n_layers (`int`, *optional*):             If `crops_n_layers>0`, mask prediction will be run again on crops of...

[View in documentation](image_processing_sam.py_docs.md)

### `crops_nms_thresh`

Occurrences: 3

Context: ...(         self, all_masks, all_scores, all_boxes, crops_nms_thresh, return_tensors="pt"     ):         """         P...

[View in documentation](image_processing_sam.py_docs.md)

### `cur_idxs`

Occurrences: 6

Context: ... out = []     for i in range(batch_size):         cur_idxs = change_indices[change_indices[:, 0] == i, 1] + ...

[View in documentation](image_processing_sam.py_docs.md)

### `data_format`

Occurrences: 16

Context: ...darray,         pad_size: dict[str, int],         data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_sam.py_docs.md)

### `deepcopy`

Occurrences: 2

Context: ...r class for SAM."""  import math from copy import deepcopy from itertools import product from typing import ...

[View in documentation](image_processing_sam.py_docs.md)

### `default_to_square`

Occurrences: 8

Context: ...1024}         size = get_size_dict(max_size=size, default_to_square=False) if not isinstance(size, dict) else size   ...

[View in documentation](image_processing_sam.py_docs.md)

### `do_convert_rgb`

Occurrences: 15

Context: ...r in             the `preprocess` method.         do_convert_rgb (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_sam.py_docs.md)

### `do_normalize`

Occurrences: 25

Context: ...or` parameter in the `preprocess` method.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_sam.py_docs.md)

### `do_pad`

Occurrences: 26

Context: ...td` parameter in the `preprocess` method.         do_pad (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_sam.py_docs.md)

### `do_rescale`

Occurrences: 26

Context: ...r in the             `preprocess` method.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_sam.py_docs.md)

### `do_resize`

Occurrences: 26

Context: ...structs a SAM image processor.      Args:         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_sam.py_docs.md)

### `each`

Occurrences: 8

Context: ...t,int]]]`):                 The original sizes of each image before it was resized to the model's expect...

[View in documentation](image_processing_sam.py_docs.md)

### `empty_filter`

Occurrences: 2

Context: ....     # Replace these boxes with [0, 0, 0, 0]     empty_filter = (right_edges < left_edges) | (bottom_edges < to...

[View in documentation](image_processing_sam.py_docs.md)

### `expected_ndims`

Occurrences: 1

Context: ...aps = make_flat_list_of_images(segmentation_maps, expected_ndims=2)              if not valid_images(segmentation_...

[View in documentation](image_processing_sam.py_docs.md)

### `filter_masks`

Occurrences: 1

Context: ...s_per_crop, cropped_images, input_labels      def filter_masks(         self,         masks,         iou_scores,...

[View in documentation](image_processing_sam.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 2

Context: ...Kwargs from ...utils import (     TensorType,     filter_out_non_signature_kwargs,     is_torch_available,     is_torchvision_avail...

[View in documentation](image_processing_sam.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...i], np.ndarray):                 masks[i] = torch.from_numpy(masks[i])             elif not isinstance(masks[i...

[View in documentation](image_processing_sam.py_docs.md)

### `generate_crop_boxes`

Occurrences: 1

Context: ...all_scores, all_boxes, crops_nms_thresh)      def generate_crop_boxes(         self,         image,         target_size...

[View in documentation](image_processing_sam.py_docs.md)

### `get_image_size`

Occurrences: 8

Context: ...sion,     ImageInput,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scale...

[View in documentation](image_processing_sam.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...on.ops.boxes import batched_nms  logger = logging.get_logger(__name__)   class SamImageProcessorKwargs(ImagesK...

[View in documentation](image_processing_sam.py_docs.md)

### `get_size_dict`

Occurrences: 10

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import convert_to_rgb, p...

[View in documentation](image_processing_sam.py_docs.md)

### `i_layer`

Occurrences: 5

Context: ...s to run, where                 each layer has 2**i_layer number of image crops.             overlap_ratio ...

[View in documentation](image_processing_sam.py_docs.md)

### `im_height`

Occurrences: 5

Context: ...x     """     crop_boxes, layer_idxs = [], []     im_height, im_width = original_size     short_side = min(im...

[View in documentation](image_processing_sam.py_docs.md)

### `im_width`

Occurrences: 5

Context: ...   crop_boxes, layer_idxs = [], []     im_height, im_width = original_size     short_side = min(im_height, i...

[View in documentation](image_processing_sam.py_docs.md)

### `image_mean`

Occurrences: 23

Context: ...ze` parameter in the `preprocess` method.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_sam.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...Any, Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size...

[View in documentation](image_processing_sam.py_docs.md)

### `image_std`

Occurrences: 23

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_sam.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ageProcessor, BatchFeature, get_size_dict from ...image_transforms import convert_to_rgb, pad, resize, to_channel_di...

[View in documentation](image_processing_sam.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ... pad, resize, to_channel_dimension_format from ...image_utils import (     IMAGENET_DEFAULT_MEAN,     IMAGENET_...

[View in documentation](image_processing_sam.py_docs.md)

### `in_height`

Occurrences: 4

Context: ... = shape[-2:]      # Get top and bottom edges     in_height, _ = torch.max(masks, dim=-1)     in_height_coord...

[View in documentation](image_processing_sam.py_docs.md)

### `in_height_coords`

Occurrences: 5

Context: ...s     in_height, _ = torch.max(masks, dim=-1)     in_height_coords = in_height * torch.arange(height, device=in_heig...

[View in documentation](image_processing_sam.py_docs.md)

### `in_width`

Occurrences: 4

Context: ...ords, dim=-1)      # Get left and right edges     in_width, _ = torch.max(masks, dim=-2)     in_width_coords...

[View in documentation](image_processing_sam.py_docs.md)

### `in_width_coords`

Occurrences: 5

Context: ...es     in_width, _ = torch.max(masks, dim=-2)     in_width_coords = in_width * torch.arange(width, device=in_width....

[View in documentation](image_processing_sam.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 4

Context: ...,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](image_processing_sam.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...= to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format)          return image, origina...

[View in documentation](image_processing_sam.py_docs.md)

### `input_data_format`

Occurrences: 49

Context: ...nal[Union[str, ChannelDimension]] = None,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_sam.py_docs.md)

### `input_height`

Occurrences: 2

Context: ...h = pad_size["height"], pad_size["width"]         input_height, input_width = get_image_size(image, channel_dim=...

[View in documentation](image_processing_sam.py_docs.md)

### `input_labels`

Occurrences: 6

Context: ...     crop_boxes, points_per_crop, cropped_images, input_labels = _generate_crop_boxes(             image,       ...

[View in documentation](image_processing_sam.py_docs.md)

### `input_mask`

Occurrences: 8

Context: ...-2], 4)     return out   def _mask_to_rle_pytorch(input_mask: "torch.Tensor"):     """     Encodes masks the r...

[View in documentation](image_processing_sam.py_docs.md)

### `input_size`

Occurrences: 2

Context: ...e key `longest_edge`. Got {size.keys()}")         input_size = get_image_size(image, channel_dim=input_data_fo...

[View in documentation](image_processing_sam.py_docs.md)

### `input_width`

Occurrences: 2

Context: ...height"], pad_size["width"]         input_height, input_width = get_image_size(image, channel_dim=input_data_fo...

[View in documentation](image_processing_sam.py_docs.md)

### `interpolated_mask`

Occurrences: 8

Context: ....tensors` or a list of `np.ndarray`")             interpolated_mask = F.interpolate(masks[i], target_image_size, mode...

[View in documentation](image_processing_sam.py_docs.md)

### `iou_scores`

Occurrences: 22

Context: ...ilter_masks(         self,         masks,         iou_scores,         original_size,         cropped_box_image...

[View in documentation](image_processing_sam.py_docs.md)

### `iou_threshold`

Occurrences: 1

Context: ...   idxs=torch.zeros(mask_boxes.shape[0]),         iou_threshold=amg_crops_nms_thresh,     )      iou_scores = iou...

[View in documentation](image_processing_sam.py_docs.md)

### `is_bounding_box`

Occurrences: 3

Context: ...ords: np.ndarray, original_size: tuple[int, int], is_bounding_box=False ) -> np.ndarray:     """     Expects a nump...

[View in documentation](image_processing_sam.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...age_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_sam.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...sorType,     filter_out_non_signature_kwargs,     is_torch_available,     is_torchvision_available,     logging,     r...

[View in documentation](image_processing_sam.py_docs.md)

### `is_torchvision_available`

Occurrences: 2

Context: ...non_signature_kwargs,     is_torch_available,     is_torchvision_available,     logging,     requires_backends, )   if is_to...

[View in documentation](image_processing_sam.py_docs.md)

### `itertools`

Occurrences: 1

Context: ...M."""  import math from copy import deepcopy from itertools import product from typing import Any, Optional, ...

[View in documentation](image_processing_sam.py_docs.md)

### `keep_by_nms`

Occurrences: 4

Context: ... 0.7):                 NMS threshold.     """     keep_by_nms = batched_nms(         boxes=mask_boxes.float(), ...

[View in documentation](image_processing_sam.py_docs.md)

### `keep_mask`

Occurrences: 11

Context: ...ce)          batch_size = masks.shape[0]          keep_mask = torch.ones(batch_size, dtype=torch.bool, device...

[View in documentation](image_processing_sam.py_docs.md)

### `layer_idxs`

Occurrences: 8

Context: ...end(_build_point_grid(n_points))      crop_boxes, layer_idxs = _generate_per_layer_crops(crop_n_layers, overla...

[View in documentation](image_processing_sam.py_docs.md)

### `left_edges`

Occurrences: 3

Context: ...oords = in_width_coords + width * (~in_width)     left_edges, _ = torch.min(in_width_coords, dim=-1)      # If...

[View in documentation](image_processing_sam.py_docs.md)

### `logical_and`

Occurrences: 1

Context: ...:], atol=atol, rtol=0)     near_crop_edge = torch.logical_and(near_crop_edge, ~near_image_edge)     return torc...

[View in documentation](image_processing_sam.py_docs.md)

### `longest_edge`

Occurrences: 15

Context: ...dict[str, int]`, *optional*):         The size `{"longest_edge": int}` to resize the segmentation maps to.     m...

[View in documentation](image_processing_sam.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 3

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_sam.py_docs.md)

### `mask_boxes`

Occurrences: 7

Context: ...   def _postprocess_for_mg(rle_masks, iou_scores, mask_boxes, amg_crops_nms_thresh=0.7):     """     Perform N...

[View in documentation](image_processing_sam.py_docs.md)

### `mask_decoder`

Occurrences: 2

Context: ...array]]`):                 Batched masks from the mask_decoder in (batch_size, num_channels, height, width) form...

[View in documentation](image_processing_sam.py_docs.md)

### `mask_pad_size`

Occurrences: 27

Context: ...e": int}` to resize the segmentation maps to.     mask_pad_size (`dict[str, int]`, *optional*):         The size ...

[View in documentation](image_processing_sam.py_docs.md)

### `mask_size`

Occurrences: 29

Context: ...orKwargs(ImagesKwargs, total=False):     r"""     mask_size (`dict[str, int]`, *optional*):         The size ...

[View in documentation](image_processing_sam.py_docs.md)

### `mask_threshold`

Occurrences: 18

Context: ...inal_sizes,         reshaped_input_sizes,         mask_threshold=0.0,         binarize=True,         pad_size=None...

[View in documentation](image_processing_sam.py_docs.md)

### `math`

Occurrences: 3

Context: ...nse. """Image processor class for SAM."""  import math from copy import deepcopy from itertools import p...

[View in documentation](image_processing_sam.py_docs.md)

### `max_size`

Occurrences: 4

Context: ...longest_edge": 1024}         size = get_size_dict(max_size=size, default_to_square=False) if not isinstance(...

[View in documentation](image_processing_sam.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...Whether to convert the image to RGB.     """      model_input_names = ["pixel_values"]     valid_kwargs = SamImagePro...

[View in documentation](image_processing_sam.py_docs.md)

### `n_crops_per_side`

Occurrences: 8

Context: ...     for i_layer in range(crop_n_layers):         n_crops_per_side = 2 ** (i_layer + 1)         overlap = int(overla...

[View in documentation](image_processing_sam.py_docs.md)

### `n_per_side`

Occurrences: 5

Context: ...  return stability_scores   def _build_point_grid(n_per_side: int) -> np.ndarray:     """Generates a 2D grid o...

[View in documentation](image_processing_sam.py_docs.md)

### `n_points`

Occurrences: 2

Context: ...[]     for i in range(crop_n_layers + 1):         n_points = int(points_per_crop / (crop_n_points_downscale_...

[View in documentation](image_processing_sam.py_docs.md)

### `nb_mask`

Occurrences: 1

Context: ...        - masks (`torch.Tensor` of shape `(batch, nb_mask, height, width)`)     """     # torch.max below r...

[View in documentation](image_processing_sam.py_docs.md)

### `nb_masks`

Occurrences: 1

Context: ...             iou_scores (`torch.Tensor` of shape (nb_masks, 1)):                 iou_scores predicted by the...

[View in documentation](image_processing_sam.py_docs.md)

### `near_crop_edge`

Occurrences: 4

Context: ...eeze(1)     boxes = (boxes + offset).float()      near_crop_edge = torch.isclose(boxes, crop_box_torch[None, :], a...

[View in documentation](image_processing_sam.py_docs.md)

### `near_image_edge`

Occurrences: 2

Context: ..., crop_box_torch[None, :], atol=atol, rtol=0)     near_image_edge = torch.isclose(boxes, orig_box_torch[None, :], a...

[View in documentation](image_processing_sam.py_docs.md)

### `new_height`

Occurrences: 4

Context: ...arget_size * 1.0 / max(old_height, old_width)     new_height, new_width = old_height * scale, old_width * scal...

[View in documentation](image_processing_sam.py_docs.md)

### `new_width`

Occurrences: 4

Context: ... 1.0 / max(old_height, old_width)     new_height, new_width = old_height * scale, old_width * scale     new_w...

[View in documentation](image_processing_sam.py_docs.md)

### `normalized_points`

Occurrences: 2

Context: ...points_grid[layer_idxs[i]] * points_scale         normalized_points = _normalize_coordinates(target_size, points, ori...

[View in documentation](image_processing_sam.py_docs.md)

### `num_channels`

Occurrences: 13

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                 - `"chann...

[View in documentation](image_processing_sam.py_docs.md)

### `numpy`

Occurrences: 6

Context: ...t from typing import Any, Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_sam.py_docs.md)

### `old_height`

Occurrences: 4

Context: ...e size in (height, width)     format.     """     old_height, old_width = original_size      scale = target_si...

[View in documentation](image_processing_sam.py_docs.md)

### `old_shape`

Occurrences: 2

Context: ...padded_image      def _get_preprocess_shape(self, old_shape: tuple[int, int], longest_edge: int):         """...

[View in documentation](image_processing_sam.py_docs.md)

### `old_width`

Occurrences: 4

Context: ...eight, width)     format.     """     old_height, old_width = original_size      scale = target_size * 1.0 / ...

[View in documentation](image_processing_sam.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...r_crop, axes=(0, 2, 1, 3))      input_labels = np.ones_like(points_per_crop[:, :, :, 0], dtype=np.int64)     ...

[View in documentation](image_processing_sam.py_docs.md)

### `orig_box`

Occurrences: 2

Context: ...=0)   def _is_box_near_crop_edge(boxes, crop_box, orig_box, atol=20.0):     """Filter masks at the edge of a...

[View in documentation](image_processing_sam.py_docs.md)

### `orig_box_torch`

Occurrences: 2

Context: ..._box, dtype=torch.float, device=boxes.device)     orig_box_torch = torch.as_tensor(orig_box, dtype=torch.float, de...

[View in documentation](image_processing_sam.py_docs.md)

### `orig_height`

Occurrences: 3

Context: ...crop   def _pad_masks(masks, crop_box: list[int], orig_height: int, orig_width: int):     left, top, right, bot...

[View in documentation](image_processing_sam.py_docs.md)

### `orig_width`

Occurrences: 3

Context: ...sks(masks, crop_box: list[int], orig_height: int, orig_width: int):     left, top, right, bottom = crop_box   ...

[View in documentation](image_processing_sam.py_docs.md)

### `original_height`

Occurrences: 3

Context: ...       requires_backends(self, ["torch"])         original_height, original_width = original_size         iou_score...

[View in documentation](image_processing_sam.py_docs.md)

### `original_im_size`

Occurrences: 2

Context: ...ut images             assert all(                 original_im_size == original_mask_size                 for origina...

[View in documentation](image_processing_sam.py_docs.md)

### `original_mask_size`

Occurrences: 2

Context: ...  assert all(                 original_im_size == original_mask_size                 for original_im_size, original_ma...

[View in documentation](image_processing_sam.py_docs.md)

### `original_mask_sizes`

Occurrences: 2

Context: ..._maps is not None:             segmentation_maps, original_mask_sizes = zip(                 *(                     sel...

[View in documentation](image_processing_sam.py_docs.md)

### `original_size`

Occurrences: 24

Context: ... = infer_channel_dimension_format(image)          original_size = get_image_size(image, channel_dim=input_data_fo...

[View in documentation](image_processing_sam.py_docs.md)

### `original_sizes`

Occurrences: 14

Context: ...    resample=resample,         )          images, original_sizes, reshaped_input_sizes = zip(             *(      ...

[View in documentation](image_processing_sam.py_docs.md)

### `original_width`

Occurrences: 3

Context: ...ackends(self, ["torch"])         original_height, original_width = original_size         iou_scores = iou_scores.f...

[View in documentation](image_processing_sam.py_docs.md)

### `output_height`

Occurrences: 4

Context: ...rovided, it will be inferred.         """         output_height, output_width = pad_size["height"], pad_size["wid...

[View in documentation](image_processing_sam.py_docs.md)

### `output_masks`

Occurrences: 3

Context: ...put_sizes = reshaped_input_sizes.tolist()         output_masks = []         for i, original_size in enumerate(or...

[View in documentation](image_processing_sam.py_docs.md)

### `output_width`

Occurrences: 4

Context: ...l be inferred.         """         output_height, output_width = pad_size["height"], pad_size["width"]         i...

[View in documentation](image_processing_sam.py_docs.md)

### `overlap_ratio`

Occurrences: 8

Context: ...get_size,         crop_n_layers: int = 0,         overlap_ratio: float = 512 / 1500,         points_per_crop: Opt...

[View in documentation](image_processing_sam.py_docs.md)

### `pad_height`

Occurrences: 2

Context: ...   pad_width = output_width - input_width         pad_height = output_height - input_height          padded_im...

[View in documentation](image_processing_sam.py_docs.md)

### `pad_image`

Occurrences: 2

Context: ...    self.do_convert_rgb = do_convert_rgb      def pad_image(         self,         image: np.ndarray,        ...

[View in documentation](image_processing_sam.py_docs.md)

### `pad_size`

Occurrences: 53

Context: ...       Whether to pad the image to the specified `pad_size`. Can be overridden by the `do_pad` parameter in ...

[View in documentation](image_processing_sam.py_docs.md)

### `pad_width`

Occurrences: 2

Context: ...ze(image, channel_dim=input_data_format)          pad_width = output_width - input_width         pad_height =...

[View in documentation](image_processing_sam.py_docs.md)

### `pad_x`

Occurrences: 2

Context: ...return masks     # Coordinate transform masks     pad_x, pad_y = orig_width - (right - left), orig_height...

[View in documentation](image_processing_sam.py_docs.md)

### `pad_y`

Occurrences: 2

Context: ...masks     # Coordinate transform masks     pad_x, pad_y = orig_width - (right - left), orig_height - (bot...

[View in documentation](image_processing_sam.py_docs.md)

### `padded_image`

Occurrences: 2

Context: ...ad_height = output_height - input_height          padded_image = pad(             image,             ((0, pad_he...

[View in documentation](image_processing_sam.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ... image to RGB.     """      model_input_names = ["pixel_values"]     valid_kwargs = SamImageProcessorKwargs     ...

[View in documentation](image_processing_sam.py_docs.md)

### `point_grid_per_crop`

Occurrences: 2

Context: ...verlap_ratio, original_size)      cropped_images, point_grid_per_crop = _generate_crop_images(         crop_boxes, imag...

[View in documentation](image_processing_sam.py_docs.md)

### `points_grid`

Occurrences: 5

Context: ...e = get_image_size(image, input_data_format)      points_grid = []     for i in range(crop_n_layers + 1):      ...

[View in documentation](image_processing_sam.py_docs.md)

### `points_one_side`

Occurrences: 3

Context: ...]x[0,1]."""     offset = 1 / (2 * n_per_side)     points_one_side = np.linspace(offset, 1 - offset, n_per_side)    ...

[View in documentation](image_processing_sam.py_docs.md)

### `points_per_crop`

Occurrences: 15

Context: ...       overlap_ratio: float = 512 / 1500,         points_per_crop: Optional[int] = 32,         crop_n_points_downsc...

[View in documentation](image_processing_sam.py_docs.md)

### `points_scale`

Occurrences: 2

Context: ...= get_image_size(cropped_im, channel_dim)         points_scale = np.array(cropped_im_size)[None, ::-1]          ...

[View in documentation](image_processing_sam.py_docs.md)

### `points_x`

Occurrences: 2

Context: ...= np.linspace(offset, 1 - offset, n_per_side)     points_x = np.tile(points_one_side[None, :], (n_per_side, ...

[View in documentation](image_processing_sam.py_docs.md)

### `points_y`

Occurrences: 2

Context: ...le(points_one_side[None, :], (n_per_side, 1))     points_y = np.tile(points_one_side[:, None], (1, n_per_sid...

[View in documentation](image_processing_sam.py_docs.md)

### `post_process_for_mask_generation`

Occurrences: 1

Context: ...lated_mask)          return output_masks      def post_process_for_mask_generation(         self, all_masks, all_scores, all_boxes, ...

[View in documentation](image_processing_sam.py_docs.md)

### `post_process_masks`

Occurrences: 1

Context: ...e(data=data, tensor_type=return_tensors)      def post_process_masks(         self,         masks,         original_si...

[View in documentation](image_processing_sam.py_docs.md)

### `pred_iou_thresh`

Occurrences: 10

Context: ...original_size,         cropped_box_image,         pred_iou_thresh=0.88,         stability_score_thresh=0.95,       ...

[View in documentation](image_processing_sam.py_docs.md)

### `preprocess`

Occurrences: 18

Context: ... by the             `do_resize` parameter in the `preprocess` method.         size (`dict`, *optional*, defaul...

[View in documentation](image_processing_sam.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ges,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import (     Te...

[View in documentation](image_processing_sam.py_docs.md)

### `product`

Occurrences: 2

Context: ...h from copy import deepcopy from itertools import product from typing import Any, Optional, Union  import n...

[View in documentation](image_processing_sam.py_docs.md)

### `requires_backends`

Occurrences: 3

Context: ...e,     is_torchvision_available,     logging,     requires_backends, )   if is_torch_available():     import torch   ...

[View in documentation](image_processing_sam.py_docs.md)

### `rescale_factor`

Occurrences: 22

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by the             `do_rescal...

[View in documentation](image_processing_sam.py_docs.md)

### `reshaped_input_size`

Occurrences: 4

Context: ...ple, input_data_format=input_data_format)         reshaped_input_size = get_image_size(image, channel_dim=input_data_fo...

[View in documentation](image_processing_sam.py_docs.md)

### `reshaped_input_sizes`

Occurrences: 14

Context: ...ample,         )          images, original_sizes, reshaped_input_sizes = zip(             *(                 self._prepr...

[View in documentation](image_processing_sam.py_docs.md)

### `resize`

Occurrences: 10

Context: ...m ...image_transforms import convert_to_rgb, pad, resize, to_channel_dimension_format from ...image_utils ...

[View in documentation](image_processing_sam.py_docs.md)

### `return_tensors`

Occurrences: 17

Context: ...   do_convert_rgb: Optional[bool] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_sam.py_docs.md)

### `right_edges`

Occurrences: 3

Context: ...range(width, device=in_width.device)[None, :]     right_edges, _ = torch.max(in_width_coords, dim=-1)     in_wi...

[View in documentation](image_processing_sam.py_docs.md)

### `rle_masks`

Occurrences: 6

Context: ...shape to original shape   def _postprocess_for_mg(rle_masks, iou_scores, mask_boxes, amg_crops_nms_thresh=0.7...

[View in documentation](image_processing_sam.py_docs.md)

### `segmentation_map`

Occurrences: 16

Context: ...      def _preprocess_mask(         self,         segmentation_map: ImageInput,         do_resize: Optional[bool] = ...

[View in documentation](image_processing_sam.py_docs.md)

### `segmentation_maps`

Occurrences: 13

Context: ...ap, original_size      def __call__(self, images, segmentation_maps=None, **kwargs):         # Overrides the `__call_...

[View in documentation](image_processing_sam.py_docs.md)

### `short_side`

Occurrences: 2

Context: ...], []     im_height, im_width = original_size     short_side = min(im_height, im_width)      # Original image ...

[View in documentation](image_processing_sam.py_docs.md)

### `stability_score_offset`

Occurrences: 10

Context: ...re_thresh=0.95,         mask_threshold=0,         stability_score_offset=1,         return_tensors="pt",     ):         ""...

[View in documentation](image_processing_sam.py_docs.md)

### `stability_score_thresh`

Occurrences: 10

Context: ..._box_image,         pred_iou_thresh=0.88,         stability_score_thresh=0.95,         mask_threshold=0,         stability...

[View in documentation](image_processing_sam.py_docs.md)

### `stability_scores`

Occurrences: 4

Context: ...     if stability_score_thresh > 0.0:             stability_scores = _compute_stability_score_pt(masks, mask_thresho...

[View in documentation](image_processing_sam.py_docs.md)

### `such`

Occurrences: 1

Context: ..._call__` method of the `BaseImageProcessor` class such that the images and segmentation maps can both   ...

[View in documentation](image_processing_sam.py_docs.md)

### `target_image_size`

Occurrences: 2

Context: ...ad_size if pad_size is None else pad_size         target_image_size = (pad_size["height"], pad_size["width"])        ...

[View in documentation](image_processing_sam.py_docs.md)

### `target_size`

Occurrences: 10

Context: ..._crop_boxes(         self,         image,         target_size,         crop_n_layers: int = 0,         overlap_...

[View in documentation](image_processing_sam.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...tion_maps          return BatchFeature(data=data, tensor_type=return_tensors)      def post_process_masks(     ...

[View in documentation](image_processing_sam.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 2

Context: ...ge_transforms import convert_to_rgb, pad, resize, to_channel_dimension_format from ...image_utils import (     IMAGENET_DEFAULT...

[View in documentation](image_processing_sam.py_docs.md)

### `to_numpy_array`

Occurrences: 4

Context: ...s_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_sam.py_docs.md)

### `top_edges`

Occurrences: 3

Context: ...ds = in_height_coords + height * (~in_height)     top_edges, _ = torch.min(in_height_coords, dim=-1)      # G...

[View in documentation](image_processing_sam.py_docs.md)

### `torch`

Occurrences: 74

Context: ...backends, )   if is_torch_available():     import torch     import torch.nn.functional as F  if is_torchv...

[View in documentation](image_processing_sam.py_docs.md)

### `torch.nn.functional`

Occurrences: 2

Context: ...is_torch_available():     import torch     import torch.nn.functional as F  if is_torchvision_available():     from tor...

[View in documentation](image_processing_sam.py_docs.md)

### `torchvision.ops.boxes`

Occurrences: 1

Context: ...nal as F  if is_torchvision_available():     from torchvision.ops.boxes import batched_nms  logger = logging.get_logger(_...

[View in documentation](image_processing_sam.py_docs.md)

### `total_points_per_crop`

Occurrences: 3

Context: ... also passed.     """     cropped_images = []     total_points_per_crop = []     for i, crop_box in enumerate(crop_boxes)...

[View in documentation](image_processing_sam.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport deepcopy from itertools import product from typing import Any, Optional, Union  import numpy as np  ...

[View in documentation](image_processing_sam.py_docs.md)

### `valid_images`

Occurrences: 3

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...pro...

[View in documentation](image_processing_sam.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ..."""      model_input_names = ["pixel_values"]     valid_kwargs = SamImageProcessorKwargs      def __init__(     ...

[View in documentation](image_processing_sam.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_sam.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...le and is_scaled_image(image):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_sam.py_docs.md)

