# Keywords: image_processing_sam2_fast.py

**File**: `src/transformers/models/sam2/image_processing_sam2_fast.py`
**Keywords extracted**: 181

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ...e_dict from ...image_processing_utils_fast import BaseImageProcessorFast from ...image_utils import (     IMAGENET_DEFAULT...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `BatchFeature`

Occurrences: 4

Context: ...atched_nms  from ...image_processing_utils import BatchFeature, get_size_dict from ...image_processing_utils_fas...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `ChannelDimension`

Occurrences: 7

Context: ...GENET_DEFAULT_MEAN,     IMAGENET_DEFAULT_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     Size...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2025 The Meta AI Authors and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `ImageInput`

Occurrences: 6

Context: ...  IMAGENET_DEFAULT_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     SizeDict,     pil_to...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...lation_mapping, ) from ...processing_utils import ImagesKwargs, Unpack from ...utils import TensorType, auto_doc...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...s_thresh)      def pad_image(self):         raise NotImplementedError("No pad_image for SAM 2.")      def _preprocess( ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `Sam2FastImageProcessorKwargs`

Occurrences: 5

Context: .....utils import TensorType, auto_docstring   class Sam2FastImageProcessorKwargs(ImagesKwargs, total=False):     r"""     mask_siz...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `Sam2ImageProcessorFast`

Occurrences: 2

Context: ...es, rle_masks, mask_boxes   @auto_docstring class Sam2ImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `SizeDict`

Occurrences: 5

Context: ...sion,     ImageInput,     PILImageResampling,     SizeDict,     pil_torch_interpolation_mapping, ) from ...p...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ... import ImagesKwargs, Unpack from ...utils import TensorType, auto_docstring   class Sam2FastImageProcessorKwa...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `TypeError`

Occurrences: 2

Context: ...Checking PILImageResampling will fail with error `TypeError: isinstance() arg 2 must be a type or tuple of ty...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...""      if isinstance(image, list):         raise ValueError("Only one image is allowed for crop generation.")...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...pad_size = None     mask_pad_size = None      def __init__(self, **kwargs: Unpack[Sam2FastImageProcessorKwar...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `_apply_non_overlapping_constraints`

Occurrences: 2

Context: ...traints:                 interpolated_mask = self._apply_non_overlapping_constraints(interpolated_mask)             if binarize:      ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `_batched_mask_to_box`

Occurrences: 2

Context: ..., width], "counts": counts})     return out   def _batched_mask_to_box(masks: "torch.Tensor"):     """     Computes the ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `_build_point_grid`

Occurrences: 2

Context: ..._downscale_factor**i))         points_grid.append(_build_point_grid(n_points))      crop_boxes, layer_idxs = _generat...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `_compute_stability_score`

Occurrences: 3

Context: ... to.     """      mask_size: dict[str, int]   def _compute_stability_score(masks: "torch.Tensor", mask_threshold: float, sta...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `_further_process_kwargs`

Occurrences: 1

Context: ...gs]):         super().__init__(**kwargs)      def _further_process_kwargs(         self,         size: Optional[SizeDict] =...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `_generate_crop_boxes`

Occurrences: 2

Context: ...orch.nn.functional.pad(masks, pad, value=0)   def _generate_crop_boxes(     image,     target_size: int,  # Is it tuple ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `_generate_crop_images`

Occurrences: 2

Context: ..._size)      cropped_images, point_grid_per_crop = _generate_crop_images(         crop_boxes, image, points_grid, layer_id...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `_generate_per_layer_crops`

Occurrences: 2

Context: ...int_grid(n_points))      crop_boxes, layer_idxs = _generate_per_layer_crops(crop_n_layers, overlap_ratio, original_size)     ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `_is_box_near_crop_edge`

Occurrences: 2

Context: ... out.reshape(*shape[:-2], 4)     return out   def _is_box_near_crop_edge(boxes, crop_box, orig_box, atol=20.0):     """Fil...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `_mask_to_rle`

Occurrences: 2

Context: ...ctions / unions     return stability_scores   def _mask_to_rle(input_mask: "torch.Tensor"):     """     Encodes ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `_normalize_coordinates`

Occurrences: 2

Context: ...xs[i]] * points_scale         normalized_points = _normalize_coordinates(target_size, points, original_size)         total...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `_pad_masks`

Occurrences: 2

Context: ...    return torch.any(near_crop_edge, dim=1)   def _pad_masks(masks, crop_box: list[int], orig_height: int, ori...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `_post_process_for_mask_generation`

Occurrences: 2

Context: ...ranspose(0, 1)  # Reshape to original shape   def _post_process_for_mask_generation(rle_masks, iou_scores, mask_boxes, amg_crops_nms_...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `_preprocess`

Occurrences: 4

Context: ...wargs = kwargs.copy()         pixel_values = self._preprocess(images, **images_kwargs)         reshaped_input_s...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `_preprocess_image_like_inputs`

Occurrences: 1

Context: ...ess(images, segmentation_maps, **kwargs)      def _preprocess_image_like_inputs(         self,         images: ImageInput,       ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `_rle_to_mask`

Occurrences: 2

Context: ... = coords.reshape(-1, 4)      return coords   def _rle_to_mask(rle: dict[str, Any]) -> torch.Tensor:     """Comp...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...rpolate(masks[i], original_size, mode="bilinear", align_corners=False)             if apply_non_overlapping_const...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `all_boxes`

Occurrences: 3

Context: ..._for_mask_generation(self, all_masks, all_scores, all_boxes, crops_nms_thresh):         """         Post proc...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `all_masks`

Occurrences: 3

Context: ...s      def post_process_for_mask_generation(self, all_masks, all_scores, all_boxes, crops_nms_thresh):       ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `all_scores`

Occurrences: 3

Context: ...post_process_for_mask_generation(self, all_masks, all_scores, all_boxes, crops_nms_thresh):         """       ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `amg_crops_nms_thresh`

Occurrences: 3

Context: ...ask_generation(rle_masks, iou_scores, mask_boxes, amg_crops_nms_thresh=0.7):     """     Perform NMS (Non Maximum Suppre...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `apply_non_overlapping_constraints`

Occurrences: 3

Context: ..._area=0.0,         max_sprinkle_area=0.0,         apply_non_overlapping_constraints=False,         **kwargs,     ):         """      ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `as_tensor`

Occurrences: 2

Context: ...the original image."""     crop_box_torch = torch.as_tensor(crop_box, dtype=torch.float, device=boxes.device)...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...esKwargs, Unpack from ...utils import TensorType, auto_docstring   class Sam2FastImageProcessorKwargs(ImagesKwargs...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `batch_obj_inds`

Occurrences: 3

Context: ...rgmax(pred_masks, dim=0, keepdim=True)         # "batch_obj_inds": object index of each object slice (along dim 0)...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ...in fortran order and flatten height and width     batch_size, height, width = input_mask.shape     input_mask ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `batched_nms`

Occurrences: 2

Context: ...functional as F from torchvision.ops.boxes import batched_nms  from ...image_processing_utils import BatchFeatu...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `bottom_edges`

Occurrences: 3

Context: ...nge(height, device=in_height.device)[None, :]     bottom_edges, _ = torch.max(in_height_coords, dim=-1)     in_h...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `btw_idxs`

Occurrences: 2

Context: ...0, height * width]})             continue         btw_idxs = cur_idxs[1:] - cur_idxs[:-1]         counts = [...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `change_indices`

Occurrences: 3

Context: ...diff = input_mask[:, 1:] ^ input_mask[:, :-1]     change_indices = diff.nonzero()      # Encode run length     out...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `converted_boxes`

Occurrences: 5

Context: ...ks         masks = masks > mask_threshold         converted_boxes = _batched_mask_to_box(masks)          keep_mask ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `copy`

Occurrences: 4

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `crop_box`

Occurrences: 7

Context: ...   return out   def _is_box_near_crop_edge(boxes, crop_box, orig_box, atol=20.0):     """Filter masks at the...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `crop_box_torch`

Occurrences: 2

Context: ...but not at the edge of the original image."""     crop_box_torch = torch.as_tensor(crop_box, dtype=torch.float, de...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `crop_boxes`

Occurrences: 17

Context: ...nts_grid.append(_build_point_grid(n_points))      crop_boxes, layer_idxs = _generate_per_layer_crops(crop_n_la...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `crop_height`

Occurrences: 3

Context: ...ide - 1) + im_width) / n_crops_per_side))         crop_height = int(math.ceil((overlap * (n_crops_per_side - 1)...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `crop_n_layers`

Occurrences: 10

Context: ...e,     target_size: int,  # Is it tuple here?     crop_n_layers: int = 0,     overlap_ratio: float = 512 / 1500, ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `crop_n_points_downscale_factor`

Occurrences: 8

Context: ...500,     points_per_crop: Optional[int] = 32,     crop_n_points_downscale_factor: Optional[list[int]] = 1, ) -> tuple[list[list[in...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `crop_width`

Occurrences: 3

Context: ...o * short_side * (2 / n_crops_per_side))          crop_width = int(math.ceil((overlap * (n_crops_per_side - 1)...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `cropped_box_image`

Occurrences: 4

Context: ...       iou_scores,         original_size,         cropped_box_image,         pred_iou_thresh=0.88,         stability_...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `cropped_im`

Occurrences: 3

Context: ...      left, top, right, bottom = crop_box         cropped_im = image[:, top:bottom, left:right]          cropp...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `cropped_im_size`

Occurrences: 2

Context: ...       cropped_images.append(cropped_im)          cropped_im_size = cropped_im.shape[-2:]         points_scale = to...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `cropped_images`

Occurrences: 10

Context: ...crop_n_layers, overlap_ratio, original_size)      cropped_images, point_grid_per_crop = _generate_crop_images(    ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `crops_n_layers`

Occurrences: 1

Context: ...rop_n_layers (`int`, *optional*):             If `crops_n_layers>0`, mask prediction will be run again on crops of...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `crops_nms_thresh`

Occurrences: 3

Context: ...eneration(self, all_masks, all_scores, all_boxes, crops_nms_thresh):         """         Post processes mask that ar...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `cur_idxs`

Occurrences: 6

Context: ... out = []     for i in range(batch_size):         cur_idxs = change_indices[change_indices[:, 0] == i, 1] + ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `data_format`

Occurrences: 5

Context: ...tional[Union[float, list[float]]] = None,         data_format: Optional[ChannelDimension] = None,         **kwa...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `deepcopy`

Occurrences: 2

Context: ...s under the License. import math from copy import deepcopy from itertools import product from typing import ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `default_to_square`

Occurrences: 3

Context: ...    mask_size: Optional[SizeDict] = None,         default_to_square: Optional[bool] = None,         image_mean: Optio...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `do_convert_rgb`

Occurrences: 5

Context: ...    do_rescale = True     do_normalize = True     do_convert_rgb = True      valid_kwargs = Sam2FastImageProcessor...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `do_normalize`

Occurrences: 2

Context: ...6}     do_resize = True     do_rescale = True     do_normalize = True     do_convert_rgb = True      valid_kwarg...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `do_pad`

Occurrences: 1

Context: ...ImageProcessorKwargs      # modular artefacts     do_pad = None     pad_size = None     mask_pad_size = No...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `do_rescale`

Occurrences: 2

Context: ...ght": 256, "width": 256}     do_resize = True     do_rescale = True     do_normalize = True     do_convert_rgb...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...    mask_size = {"height": 256, "width": 256}     do_resize = True     do_rescale = True     do_normalize = T...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `each`

Occurrences: 8

Context: ...ts the number of layers             to run, where each layer has 2**i_layer number of image crops.      ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `empty_filter`

Occurrences: 2

Context: ....     # Replace these boxes with [0, 0, 0, 0]     empty_filter = (right_edges < left_edges) | (bottom_edges < to...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `expected_ndims`

Occurrences: 1

Context: ...        images=segmentation_maps,                 expected_ndims=2,                 do_convert_rgb=False,         ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `filter_masks`

Occurrences: 1

Context: ...s_per_crop, cropped_images, input_labels      def filter_masks(         self,         masks,         iou_scores,...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...i], np.ndarray):                 masks[i] = torch.from_numpy(masks[i])             elif not isinstance(masks[i...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `generate_crop_boxes`

Occurrences: 1

Context: ...a, tensor_type=kwargs["return_tensors"])      def generate_crop_boxes(         self,         image: "torch.Tensor",    ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `get_size_dict`

Occurrences: 3

Context: ...om ...image_processing_utils import BatchFeature, get_size_dict from ...image_processing_utils_fast import BaseIm...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `i_layer`

Occurrences: 5

Context: ...ayers             to run, where each layer has 2**i_layer number of image crops.         overlap_ratio (`in...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `im_height`

Occurrences: 5

Context: ...x     """     crop_boxes, layer_idxs = [], []     im_height, im_width = original_size     short_side = min(im...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `im_width`

Occurrences: 5

Context: ...   crop_boxes, layer_idxs = [], []     im_height, im_width = original_size     short_side = min(im_height, i...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `image_mean`

Occurrences: 7

Context: ...):     resample = PILImageResampling.BILINEAR     image_mean = IMAGENET_DEFAULT_MEAN     image_std = IMAGENET_...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...torchvision.ops.boxes import batched_nms  from ...image_processing_utils import BatchFeature, get_size_dict from ...image_...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ..._utils import BatchFeature, get_size_dict from ...image_processing_utils_fast import BaseImageProcessorFast from ...image_utils...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `image_std`

Occurrences: 7

Context: ...LINEAR     image_mean = IMAGENET_DEFAULT_MEAN     image_std = IMAGENET_DEFAULT_STD     size = {"height": 1024...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ..._utils_fast import BaseImageProcessorFast from ...image_utils import (     IMAGENET_DEFAULT_MEAN,     IMAGENET_...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `images_kwargs`

Occurrences: 2

Context: ... = [image.shape[-2:] for image in images]         images_kwargs = kwargs.copy()         pixel_values = self._prep...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `in_height`

Occurrences: 4

Context: ... = shape[-2:]      # Get top and bottom edges     in_height, _ = torch.max(masks, dim=-1)     in_height_coord...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `in_height_coords`

Occurrences: 5

Context: ...s     in_height, _ = torch.max(masks, dim=-1)     in_height_coords = in_height * torch.arange(height, device=in_heig...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `in_width`

Occurrences: 4

Context: ...ords, dim=-1)      # Get left and right edges     in_width, _ = torch.max(masks, dim=-2)     in_width_coords...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `in_width_coords`

Occurrences: 5

Context: ...es     in_width, _ = torch.max(masks, dim=-2)     in_width_coords = in_width * torch.arange(width, device=in_width....

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `input_data_format`

Occurrences: 7

Context: ...own by crop_n_points_downscale_factor**n.         input_data_format (`str` or `ChannelDimension`, *optional*):       ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `input_labels`

Occurrences: 6

Context: ...cropped_images = torch.stack(cropped_images)      input_labels = torch.ones_like(points_per_crop[:, :, :, 0], dt...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `input_mask`

Occurrences: 8

Context: ...ns     return stability_scores   def _mask_to_rle(input_mask: "torch.Tensor"):     """     Encodes masks the r...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `interpolated_mask`

Occurrences: 6

Context: ....tensors` or a list of `np.ndarray`")             interpolated_mask = F.interpolate(masks[i], original_size, mode="bi...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `iou_scores`

Occurrences: 18

Context: ... def _post_process_for_mask_generation(rle_masks, iou_scores, mask_boxes, amg_crops_nms_thresh=0.7):     """  ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `iou_threshold`

Occurrences: 1

Context: ...   idxs=torch.zeros(mask_boxes.shape[0]),         iou_threshold=amg_crops_nms_thresh,     )      iou_scores = iou...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `is_bounding_box`

Occurrences: 3

Context: ...ds: torch.Tensor, original_size: tuple[int, int], is_bounding_box=False ) -> torch.Tensor:     """     Expects a nu...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `itertools`

Occurrences: 1

Context: ...cense. import math from copy import deepcopy from itertools import product from typing import Any, Optional, ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `keep_by_nms`

Occurrences: 4

Context: ... 0.7):                 NMS threshold.     """     keep_by_nms = batched_nms(         boxes=mask_boxes.float(), ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `keep_mask`

Occurrences: 11

Context: ...ce)          batch_size = masks.shape[0]          keep_mask = torch.ones(batch_size, dtype=torch.bool, device...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `layer_idxs`

Occurrences: 8

Context: ...end(_build_point_grid(n_points))      crop_boxes, layer_idxs = _generate_per_layer_crops(crop_n_layers, overla...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `left_edges`

Occurrences: 3

Context: ...oords = in_width_coords + width * (~in_width)     left_edges, _ = torch.min(in_width_coords, dim=-1)      # If...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `logical_and`

Occurrences: 1

Context: ...:], atol=atol, rtol=0)     near_crop_edge = torch.logical_and(near_crop_edge, ~near_image_edge)     return torc...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `mask_boxes`

Occurrences: 7

Context: ...rocess_for_mask_generation(rle_masks, iou_scores, mask_boxes, amg_crops_nms_thresh=0.7):     """     Perform N...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `mask_decoder`

Occurrences: 1

Context: ...array]]`):                 Batched masks from the mask_decoder in (batch_size, num_channels, height, width) form...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `mask_pad_size`

Occurrences: 1

Context: ...tefacts     do_pad = None     pad_size = None     mask_pad_size = None      def __init__(self, **kwargs: Unpack[S...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `mask_size`

Occurrences: 11

Context: ...orKwargs(ImagesKwargs, total=False):     r"""     mask_size (`dict[str, int]`, *optional*):         The size ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `mask_threshold`

Occurrences: 10

Context: ...f _compute_stability_score(masks: "torch.Tensor", mask_threshold: float, stability_score_offset: int):     # One m...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `math`

Occurrences: 3

Context: ...sions and # limitations under the License. import math from copy import deepcopy from itertools import p...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `max_hole_area`

Occurrences: 2

Context: ...ask_threshold=0.0,         binarize=True,         max_hole_area=0.0,         max_sprinkle_area=0.0,         apply...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `max_obj_inds`

Occurrences: 3

Context: ...ks          device = pred_masks.device         # "max_obj_inds": object index of the object with the highest sco...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `max_sprinkle_area`

Occurrences: 2

Context: ...binarize=True,         max_hole_area=0.0,         max_sprinkle_area=0.0,         apply_non_overlapping_constraints=Fa...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `n_crops_per_side`

Occurrences: 8

Context: ...     for i_layer in range(crop_n_layers):         n_crops_per_side = 2 ** (i_layer + 1)         overlap = int(overla...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `n_per_side`

Occurrences: 5

Context: ...rn crop_boxes, layer_idxs   def _build_point_grid(n_per_side: int) -> torch.Tensor:     """Generates a 2D grid...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `n_points`

Occurrences: 2

Context: ...[]     for i in range(crop_n_layers + 1):         n_points = int(points_per_crop / (crop_n_points_downscale_...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `nb_mask`

Occurrences: 1

Context: ...        - masks (`torch.Tensor` of shape `(batch, nb_mask, height, width)`)     """     # torch.max below r...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `nb_masks`

Occurrences: 1

Context: ...             iou_scores (`torch.Tensor` of shape (nb_masks, 1)):                 iou_scores predicted by the...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `near_crop_edge`

Occurrences: 4

Context: ...eeze(1)     boxes = (boxes + offset).float()      near_crop_edge = torch.isclose(boxes, crop_box_torch[None, :], a...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `near_image_edge`

Occurrences: 2

Context: ..., crop_box_torch[None, :], atol=atol, rtol=0)     near_image_edge = torch.isclose(boxes, orig_box_torch[None, :], a...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `new_height`

Occurrences: 4

Context: ...arget_size * 1.0 / max(old_height, old_width)     new_height, new_width = old_height * scale, old_width * scal...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `new_width`

Occurrences: 4

Context: ... 1.0 / max(old_height, old_width)     new_height, new_width = old_height * scale, old_width * scale     new_w...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `normalized_points`

Occurrences: 2

Context: ...points_grid[layer_idxs[i]] * points_scale         normalized_points = _normalize_coordinates(target_size, points, ori...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `num_channels`

Occurrences: 2

Context: ...tched masks from the mask_decoder in (batch_size, num_channels, height, width) format.             original_size...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...t from typing import Any, Optional, Union  import numpy as np import torch import torch.nn.functional as ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `old_height`

Occurrences: 4

Context: ...e size in (height, width)     format.     """     old_height, old_width = original_size      scale = target_si...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `old_width`

Occurrences: 4

Context: ...eight, width)     format.     """     old_height, old_width = original_size      scale = target_size * 1.0 / ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...h.stack(cropped_images)      input_labels = torch.ones_like(points_per_crop[:, :, :, 0], dtype=torch.int64)  ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `orig_box`

Occurrences: 2

Context: ...out   def _is_box_near_crop_edge(boxes, crop_box, orig_box, atol=20.0):     """Filter masks at the edge of a...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `orig_box_torch`

Occurrences: 2

Context: ..._box, dtype=torch.float, device=boxes.device)     orig_box_torch = torch.as_tensor(orig_box, dtype=torch.float, de...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `orig_height`

Occurrences: 3

Context: ...m=1)   def _pad_masks(masks, crop_box: list[int], orig_height: int, orig_width: int):     left, top, right, bot...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `orig_width`

Occurrences: 3

Context: ...sks(masks, crop_box: list[int], orig_height: int, orig_width: int):     left, top, right, bottom = crop_box   ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `original_height`

Occurrences: 3

Context: ...ute_stability_score` method.          """         original_height, original_width = original_size         iou_score...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `original_size`

Occurrences: 15

Context: ...y one image is allowed for crop generation.")     original_size = image.shape[-2:]      points_grid = []     for ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `original_sizes`

Occurrences: 9

Context: ...nput_data_format, device=device         )         original_sizes = [image.shape[-2:] for image in images]         ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `original_width`

Occurrences: 3

Context: ...re` method.          """         original_height, original_width = original_size         iou_scores = iou_scores.f...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `output_masks`

Occurrences: 3

Context: ...cted components kernel for postprocessing         output_masks = []         for i, original_size in enumerate(or...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `overlap_ratio`

Occurrences: 8

Context: ...Is it tuple here?     crop_n_layers: int = 0,     overlap_ratio: float = 512 / 1500,     points_per_crop: Optiona...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `pad_image`

Occurrences: 2

Context: ...all_scores, all_boxes, crops_nms_thresh)      def pad_image(self):         raise NotImplementedError("No pad_...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `pad_size`

Occurrences: 1

Context: ...gs      # modular artefacts     do_pad = None     pad_size = None     mask_pad_size = None      def __init__...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `pad_x`

Occurrences: 2

Context: ...return masks     # Coordinate transform masks     pad_x, pad_y = orig_width - (right - left), orig_height...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `pad_y`

Occurrences: 2

Context: ...masks     # Coordinate transform masks     pad_x, pad_y = orig_width - (right - left), orig_height - (bot...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `param_name`

Occurrences: 1

Context: ...  mask_size = SizeDict(**get_size_dict(mask_size, param_name="mask_size"))         if isinstance(image_mean, l...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `pil_torch_interpolation_mapping`

Occurrences: 3

Context: ...eInput,     PILImageResampling,     SizeDict,     pil_torch_interpolation_mapping, ) from ...processing_utils import ImagesKwargs, ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ...es]         images_kwargs = kwargs.copy()         pixel_values = self._preprocess(images, **images_kwargs)      ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `point_grid_per_crop`

Occurrences: 2

Context: ...verlap_ratio, original_size)      cropped_images, point_grid_per_crop = _generate_crop_images(         crop_boxes, imag...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `points_grid`

Occurrences: 5

Context: ...tion.")     original_size = image.shape[-2:]      points_grid = []     for i in range(crop_n_layers + 1):      ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `points_one_side`

Occurrences: 3

Context: ...]x[0,1]."""     offset = 1 / (2 * n_per_side)     points_one_side = torch.linspace(offset, 1 - offset, n_per_side) ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `points_per_crop`

Occurrences: 15

Context: ...t = 0,     overlap_ratio: float = 512 / 1500,     points_per_crop: Optional[int] = 32,     crop_n_points_downscale_...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `points_scale`

Occurrences: 2

Context: ...  cropped_im_size = cropped_im.shape[-2:]         points_scale = torch.tensor(cropped_im_size).flip(dims=(0,)).u...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `points_x`

Occurrences: 2

Context: ...orch.linspace(offset, 1 - offset, n_per_side)     points_x = torch.tile(points_one_side[None, :], (n_per_sid...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `points_y`

Occurrences: 2

Context: ...le(points_one_side[None, :], (n_per_side, 1))     points_y = torch.tile(points_one_side[:, None], (1, n_per_...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `post_process_for_mask_generation`

Occurrences: 1

Context: ...lated_mask)          return output_masks      def post_process_for_mask_generation(self, all_masks, all_scores, all_boxes, crops_nms...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `post_process_masks`

Occurrences: 1

Context: ...   return masks, scores, converted_boxes      def post_process_masks(         self,         masks,         original_si...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `pred_iou_thresh`

Occurrences: 5

Context: ...original_size,         cropped_box_image,         pred_iou_thresh=0.88,         stability_score_thresh=0.95,       ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `pred_masks`

Occurrences: 12

Context: ...     def _apply_non_overlapping_constraints(self, pred_masks: torch.Tensor) -> torch.Tensor:         """      ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `preprocess`

Occurrences: 3

Context: ...       return kwargs      @auto_docstring     def preprocess(         self,         images: ImageInput,       ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `processed_segmentation_maps`

Occurrences: 4

Context: ...    if segmentation_maps is not None:             processed_segmentation_maps = self._prepare_image_like_inputs(               ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...t,     pil_torch_interpolation_mapping, ) from ...processing_utils import ImagesKwargs, Unpack from ...utils import ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `product`

Occurrences: 2

Context: ...h from copy import deepcopy from itertools import product from typing import Any, Optional, Union  import n...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `reshaped_input_sizes`

Occurrences: 3

Context: ...self._preprocess(images, **images_kwargs)         reshaped_input_sizes = [image.shape[-2:] for image in images]         ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...eturn BatchFeature(data=data, tensor_type=kwargs["return_tensors"])      def generate_crop_boxes(         self,   ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `right_edges`

Occurrences: 3

Context: ...range(width, device=in_width.device)[None, :]     right_edges, _ = torch.max(in_width_coords, dim=-1)     in_wi...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `rle_masks`

Occurrences: 6

Context: ...nal shape   def _post_process_for_mask_generation(rle_masks, iou_scores, mask_boxes, amg_crops_nms_thresh=0.7...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `segmentation_maps`

Occurrences: 6

Context: ...        self,         images: ImageInput,         segmentation_maps: Optional[ImageInput] = None,         **kwargs: U...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `segmentation_maps_kwargs`

Occurrences: 4

Context: ...hannelDimension.FIRST,             )              segmentation_maps_kwargs = kwargs.copy()             segmentation_maps_kwa...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `short_side`

Occurrences: 2

Context: ...], []     im_height, im_width = original_size     short_side = min(im_height, im_width)      # Original image ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `stability_score_offset`

Occurrences: 6

Context: ...ore(masks: "torch.Tensor", mask_threshold: float, stability_score_offset: int):     # One mask is always contained inside ...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `stability_score_thresh`

Occurrences: 5

Context: ..._box_image,         pred_iou_thresh=0.88,         stability_score_thresh=0.95,         mask_threshold=0,         stability...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `stability_scores`

Occurrences: 4

Context: ...dtype=torch.int16).sum(-1, dtype=torch.int32)     stability_scores = intersections / unions     return stability_sco...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `target_size`

Occurrences: 10

Context: ...lue=0)   def _generate_crop_boxes(     image,     target_size: int,  # Is it tuple here?     crop_n_layers: int...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...ch.int64)          return BatchFeature(data=data, tensor_type=kwargs["return_tensors"])      def generate_crop_...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `top_edges`

Occurrences: 3

Context: ...ds = in_height_coords + height * (~in_height)     top_edges, _ = torch.min(in_height_coords, dim=-1)      # G...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `torch`

Occurrences: 87

Context: ...t Any, Optional, Union  import numpy as np import torch import torch.nn.functional as F from torchvision....

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `torch.nn.functional`

Occurrences: 2

Context: ...al, Union  import numpy as np import torch import torch.nn.functional as F from torchvision.ops.boxes import batched_nm...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `torchvision.ops.boxes`

Occurrences: 1

Context: ...import torch import torch.nn.functional as F from torchvision.ops.boxes import batched_nms  from ...image_processing_util...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `total_points_per_crop`

Occurrences: 3

Context: ... also passed.     """     cropped_images = []     total_points_per_crop = []     for i, crop_box in enumerate(crop_boxes)...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport deepcopy from itertools import product from typing import Any, Optional, Union  import numpy as np i...

[View in documentation](image_processing_sam2_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...o_normalize = True     do_convert_rgb = True      valid_kwargs = Sam2FastImageProcessorKwargs      # modular art...

[View in documentation](image_processing_sam2_fast.py_docs.md)

