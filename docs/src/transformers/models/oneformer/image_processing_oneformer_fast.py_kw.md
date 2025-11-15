# Keywords: image_processing_oneformer_fast.py

**File**: `src/transformers/models/oneformer/image_processing_oneformer_fast.py`
**Keywords extracted**: 190

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... from ...image_processing_utils_fast import (     BaseImageProcessorFast,     BatchFeature,     get_max_height_width,     ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `BatchFeature`

Occurrences: 8

Context: ...ils_fast import (     BaseImageProcessorFast,     BatchFeature,     get_max_height_width,     group_images_by_sh...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `ChannelDimension`

Occurrences: 3

Context: ...GENET_DEFAULT_MEAN,     IMAGENET_DEFAULT_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     Size...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 SHI Labs and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `ImageInput`

Occurrences: 6

Context: ...  IMAGENET_DEFAULT_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     SizeDict, ) from ......

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 4

Context: ...    size=target_size,             interpolation=F.InterpolationMode.BILINEAR,         )[0]      current_segment_id = ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `MaskFormerForInstanceSegmentation`

Occurrences: 3

Context: ...or":         """         Converts the output of [`MaskFormerForInstanceSegmentation`] into semantic segmentation maps. Only supports ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `MaskFormerForInstanceSegmentationOutput`

Occurrences: 2

Context: ...ct]:         """         Converts the output of [`MaskFormerForInstanceSegmentationOutput`] into image panoptic segmentation         predic...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `MaskFormerImageProcessor`

Occurrences: 1

Context: ...ers.models.maskformer.image_processing_maskformer.MaskFormerImageProcessor.post_process_panoptic_segmentation     def post_p...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `OneFormer`

Occurrences: 1

Context: ...er the License. """Fast Image processor class for OneFormer."""  from typing import Optional, Union  import t...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `OneFormerForUniversalSegmentationOutput`

Occurrences: 3

Context: ...  ):         """         Converts the output of [`OneFormerForUniversalSegmentationOutput`] into image instance segmentation         predic...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `OneFormerImageProcessorFast`

Occurrences: 2

Context: ...lse (new_short, new_long)   @auto_docstring class OneFormerImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `OneFormerImageProcessorKwargs`

Occurrences: 5

Context: ...ogging, ) from .image_processing_oneformer import OneFormerImageProcessorKwargs, load_metadata, prepare_metadata   logger = loggi...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `Optional`

Occurrences: 34

Context: ...essor class for OneFormer."""  from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...semantic segmentation maps. Only supports         PyTorch.          Args:             outputs ([`MaskFormer...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `SizeDict`

Occurrences: 2

Context: ...sion,     ImageInput,     PILImageResampling,     SizeDict, ) from ...processing_utils import Unpack from .....

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `TensorType`

Occurrences: 6

Context: ...ng_utils import Unpack from ...utils import (     TensorType,     auto_docstring,     logging, ) from .image_p...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ...,     SizeDict, ) from ...processing_utils import Unpack from ...utils import (     TensorType,     auto_d...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ... used to binarize the masks.     Raises:         `ValueError`: Raised when the first dimension doesn't match i...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...el_values", "pixel_mask", "task_inputs"]      def __init__(self, **kwargs: Unpack[OneFormerImageProcessorKwa...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `_encode_inputs_fast`

Occurrences: 2

Context: ...ndex             )          encoded_inputs = self._encode_inputs_fast(             processed_images,             task_i...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `_pad_image_fast`

Occurrences: 2

Context: ...        )          return encoded_inputs      def _pad_image_fast(         self,         image: "torch.Tensor",    ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `_preprocess`

Occurrences: 2

Context: ...imension.FIRST,             )         return self._preprocess(images, task_inputs, segmentation_maps, instance_...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `_preprocess_image_like_inputs`

Occurrences: 1

Context: ...ntic_id,             **kwargs,         )      def _preprocess_image_like_inputs(         self,         images: ImageInput,       ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `all_labels`

Occurrences: 8

Context: ...ap == 0, ignore_index, segmentation_map - 1)      all_labels = torch.unique(segmentation_map)      if ignore_i...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `annotation_classes`

Occurrences: 9

Context: ..._annotations(self, label, num_class_obj):         annotation_classes = label["classes"]         annotation_masks = lab...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `annotation_masks`

Occurrences: 8

Context: ...    annotation_classes = label["classes"]         annotation_masks = label["masks"]          texts = ["a semantic ph...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `area_ratio`

Occurrences: 2

Context: ...nnected tiny segments     if mask_exists:         area_ratio = mask_k_area / original_area         if not area...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...Unpack from ...utils import (     TensorType,     auto_docstring,     logging, ) from .image_processing_oneformer ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `batch_size`

Occurrences: 21

Context: ...]]`, *optional*):                 List of length (batch_size), where each list item (`Tuple[int, int]]`) corre...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `binary_mask_to_rle`

Occurrences: 2

Context: ...t_height, :input_width] = 1     return mask   def binary_mask_to_rle(mask):     """     Converts given binary mask of ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `binary_masks`

Occurrences: 6

Context: ...els = all_labels[all_labels != ignore_index]      binary_masks = [(segmentation_map == i) for i in all_labels]  ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `check_segment_validity`

Occurrences: 2

Context: ...[to_keep], scores[to_keep], labels[to_keep]   def check_segment_validity(mask_labels, mask_probs, k, mask_threshold=0.5, o...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `class_id`

Occurrences: 16

Context: ...nd 1 denotes the target             segment_id or class_id.     Returns:         `List`: Run-length encoded ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `class_info_file`

Occurrences: 4

Context: ...lse     repo_path = "shi-labs/oneformer_demo"     class_info_file = None     num_text = None     num_labels = None ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `class_labels`

Occurrences: 4

Context: ...ot None:             mask_labels = []             class_labels = []             text_inputs = []             num...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `class_names`

Occurrences: 4

Context: ...      for i, cls_name in enumerate(self.metadata["class_names"]):             if num_class_obj[cls_name] > 0:  ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `class_queries_logits`

Occurrences: 15

Context: ...spond to a semantic class id.         """         class_queries_logits = outputs.class_queries_logits  # [batch_size, nu...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `cls_name`

Occurrences: 18

Context: ...  if class_id not in classes:                     cls_name = self.metadata[str(class_id.cpu().item())]      ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `compute_segments`

Occurrences: 3

Context: ...sts = False      return mask_exists, mask_k   def compute_segments(     mask_probs,     pred_scores,     pred_labels...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `constant_values`

Occurrences: 4

Context: ...r",         output_size: tuple[int, int],         constant_values: float = 0,     ) -> "torch.Tensor":         """ ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `convert_segmentation_map_to_binary_masks`

Occurrences: 2

Context: ...e(data=data, tensor_type=return_tensors)      def convert_segmentation_map_to_binary_masks(         self,         segmentation_map: "torch.T...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `convert_segmentation_map_to_binary_masks_fast`

Occurrences: 2

Context: ...gment_id      return segmentation, segments   def convert_segmentation_map_to_binary_masks_fast(     segmentation_map: "torch.Tensor",     instan...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `convert_segmentation_to_rle`

Occurrences: 2

Context: ...ns[1::2] -= runs[::2]     return list(runs)   def convert_segmentation_to_rle(segmentation):     """     Converts given segment...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ... {"shortest_edge": 800, "longest_edge": 1333}     crop_size = None     do_resize = True     do_rescale = True...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `current_segment_id`

Occurrences: 6

Context: ...n=F.InterpolationMode.BILINEAR,         )[0]      current_segment_id = 0      mask_probs *= pred_scores.view(-1, 1, 1)...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `default_to_square`

Occurrences: 4

Context: ...le[int]],     max_size: Optional[int] = None,     default_to_square: bool = True, ) -> tuple:     """     Computes th...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `disable_grouping`

Occurrences: 5

Context: ...        do_reduce_labels: Optional[bool],         disable_grouping: Optional[bool],         return_tensors: Optional...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `do_center_crop`

Occurrences: 1

Context: ...ormalize = True     default_to_square = False     do_center_crop = False     do_convert_rgb = True     rescale_fac...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `do_convert_rgb`

Occurrences: 5

Context: ..._to_square = False     do_center_crop = False     do_convert_rgb = True     rescale_factor = 1 / 255     ignore_in...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...ne     do_resize = True     do_rescale = True     do_normalize = True     default_to_square = False     do_cente...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `do_reduce_labels`

Occurrences: 16

Context: ...None,     ignore_index: Optional[int] = None,     do_reduce_labels: bool = False, ):     if do_reduce_labels and ign...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...33}     crop_size = None     do_resize = True     do_rescale = True     do_normalize = True     default_to_squ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `do_resize`

Occurrences: 4

Context: ...0, "longest_edge": 1333}     crop_size = None     do_resize = True     do_rescale = True     do_normalize = T...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `encoded_inputs`

Occurrences: 8

Context: ...ed_segmentation_maps_index             )          encoded_inputs = self._encode_inputs_fast(             processed...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `expected_ndims`

Occurrences: 1

Context: ...        images=segmentation_maps,                 expected_ndims=2,                 do_convert_rgb=False,         ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `functional`

Occurrences: 3

Context: ...h import nn from torchvision.transforms.v2 import functional as F  from ...image_processing_utils_fast import ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `get_instance_annotations`

Occurrences: 2

Context: ...ks)         return classes, masks, texts      def get_instance_annotations(self, label, num_class_obj):         annotation_c...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...oad_metadata, prepare_metadata   logger = logging.get_logger(__name__)   def make_pixel_mask(image: "torch.Ten...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `get_max_height_width`

Occurrences: 2

Context: ...    BaseImageProcessorFast,     BatchFeature,     get_max_height_width,     group_images_by_shape,     reorder_images, )...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `get_oneformer_resize_output_image_size`

Occurrences: 1

Context: ...masks.float(),         labels.long(),     )   def get_oneformer_resize_output_image_size(     image: "torch.Tensor",     size: Union[int, ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `get_panoptic_annotations`

Occurrences: 2

Context: ...ks)         return classes, masks, texts      def get_panoptic_annotations(self, label, num_class_obj):         annotation_c...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `get_semantic_annotations`

Occurrences: 2

Context: ...educe_labels=do_reduce_labels,         )      def get_semantic_annotations(self, label, num_class_obj):         annotation_c...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 3

Context: ...,     BatchFeature,     get_max_height_width,     group_images_by_shape,     reorder_images, ) from ...image_utils import...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `grouped_images`

Occurrences: 2

Context: ...         **kwargs,     ) -> BatchFeature:         grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 2

Context: ...s,     ) -> BatchFeature:         grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `grouped_segmentation_maps`

Occurrences: 2

Context: ...    if segmentation_maps is not None:             grouped_segmentation_maps, grouped_segmentation_maps_index = group_images_b...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `grouped_segmentation_maps_index`

Occurrences: 2

Context: ... not None:             grouped_segmentation_maps, grouped_segmentation_maps_index = group_images_by_shape(                 segmenta...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `ignore_index`

Occurrences: 17

Context: ...semantic_id: Optional[dict[int, int]] = None,     ignore_index: Optional[int] = None,     do_reduce_labels: bool...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...):     resample = PILImageResampling.BILINEAR     image_mean = IMAGENET_DEFAULT_MEAN     image_std = IMAGENET_...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `image_processing_maskformer`

Occurrences: 1

Context: ...     # Copied from transformers.models.maskformer.image_processing_maskformer.MaskFormerImageProcessor.post_process_panoptic_se...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `image_processing_oneformer`

Occurrences: 1

Context: ...sorType,     auto_docstring,     logging, ) from .image_processing_oneformer import OneFormerImageProcessorKwargs, load_metada...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils_fast import (     BaseImageProcessorFast,     BatchFea...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...LINEAR     image_mean = IMAGENET_DEFAULT_MEAN     image_std = IMAGENET_DEFAULT_STD     size = {"shortest_edge...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...up_images_by_shape,     reorder_images, ) from ...image_utils import (     IMAGENET_DEFAULT_MEAN,     IMAGENET_...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `input_data_format`

Occurrences: 4

Context: ...nt, int]]],         do_convert_rgb: bool,         input_data_format: ChannelDimension,         device: Optional[Union...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `input_height`

Occurrences: 4

Context: ...            Output size of the mask.     """      input_height, input_width = image.shape[-2], image.shape[-1]  ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `input_width`

Occurrences: 4

Context: ...tput size of the mask.     """      input_height, input_width = image.shape[-2], image.shape[-1]     mask = tor...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `instance`

Occurrences: 16

Context: ...), device=segmentation_map.device)      # Convert instance ids to class ids     if instance_id_to_semantic_i...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `instance_id`

Occurrences: 3

Context: ...nce_id_to_semantic_id, list):                     instance_id = instance_id_to_semantic_id[idx]                ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `instance_id_to_semantic_id`

Occurrences: 18

Context: ...s_fast(     segmentation_map: "torch.Tensor",     instance_id_to_semantic_id: Optional[dict[int, int]] = None,     ignore_inde...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `is_demo`

Occurrences: 4

Context: ...uts,         task_type: str = "instance",         is_demo: bool = True,         threshold: float = 0.5,    ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `label_id`

Occurrences: 5

Context: ...   "id": current_segment_id,                     "label_id": pred_class,                     "was_fused": sh...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `label_ids_to_fuse`

Occurrences: 11

Context: ...    overlap_mask_area_threshold: float = 0.8,     label_ids_to_fuse: Optional[set[int]] = None,     target_size: Opti...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `labels_per_image`

Occurrences: 10

Context: ...0, 1).topk(num_queries, sorted=False)             labels_per_image = labels[topk_indices]              topk_indices ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `load_metadata`

Occurrences: 2

Context: ...g_oneformer import OneFormerImageProcessorKwargs, load_metadata, prepare_metadata   logger = logging.get_logger(_...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `longest_edge`

Occurrences: 1

Context: ...ET_DEFAULT_STD     size = {"shortest_edge": 800, "longest_edge": 1333}     crop_size = None     do_resize = True...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `make_pixel_mask`

Occurrences: 1

Context: ...ata   logger = logging.get_logger(__name__)   def make_pixel_mask(image: "torch.Tensor", output_size: tuple[int, in...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `mask_exists`

Occurrences: 6

Context: ...rea = (mask_probs[k] >= mask_threshold).sum()     mask_exists = mask_k_area > 0 and original_area > 0      # El...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `mask_k`

Occurrences: 5

Context: ...   # Get the mask associated with the k class     mask_k = mask_labels == k     mask_k_area = mask_k.sum()...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `mask_k_area`

Occurrences: 3

Context: ...ith the k class     mask_k = mask_labels == k     mask_k_area = mask_k.sum()      # Compute the area of all the...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `mask_labels`

Occurrences: 8

Context: ...ep], labels[to_keep]   def check_segment_validity(mask_labels, mask_probs, k, mask_threshold=0.5, overlap_mask_...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `mask_pred`

Occurrences: 10

Context: ...num_classes, rounding_mode="floor")             # mask_pred = mask_pred.unsqueeze(1).repeat(1, self.sem_seg_h...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `mask_probs`

Occurrences: 14

Context: ...o_keep]   def check_segment_validity(mask_labels, mask_probs, k, mask_threshold=0.5, overlap_mask_area_thresho...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `mask_probs_item`

Occurrences: 4

Context: ...          for i in range(batch_size):             mask_probs_item, pred_scores_item, pred_labels_item = remove_low_...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `mask_threshold`

Occurrences: 11

Context: ...heck_segment_validity(mask_labels, mask_probs, k, mask_threshold=0.5, overlap_mask_area_threshold=0.8):     # Get ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `masks_classes`

Occurrences: 2

Context: ...     # Remove the null class `[..., :-1]`         masks_classes = class_queries_logits.softmax(dim=-1)[..., :-1] ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `masks_probs`

Occurrences: 2

Context: ..._queries_logits.softmax(dim=-1)[..., :-1]         masks_probs = masks_queries_logits.sigmoid()  # [batch_size, ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `masks_queries_logits`

Occurrences: 10

Context: ... [batch_size, num_queries, num_classes+1]         masks_queries_logits = outputs.masks_queries_logits  # [batch_size, nu...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `max_size`

Occurrences: 9

Context: ...int, tuple[int, int], list[int], tuple[int]],     max_size: Optional[int] = None,     default_to_square: boo...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ... valid_kwargs = OneFormerImageProcessorKwargs     model_input_names = ["pixel_values", "pixel_mask", "task_inputs"]  ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `new_long`

Occurrences: 6

Context: ...h)     requested_new_short = size      new_short, new_long = requested_new_short, int(requested_new_short * ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `new_short`

Occurrences: 5

Context: ...eight, width)     requested_new_short = size      new_short, new_long = requested_new_short, int(requested_ne...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `num_class_obj`

Occurrences: 16

Context: ... )      def get_semantic_annotations(self, label, num_class_obj):         annotation_classes = label["classes"]  ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `num_classes`

Occurrences: 8

Context: ...class_queries_logits  # [batch_size, num_queries, num_classes+1]         masks_queries_logits = outputs.masks_q...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `num_labels`

Occurrences: 5

Context: ...cts(masks, scores, labels, object_mask_threshold, num_labels):     """     Binarize the given masks using `obj...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `num_queries`

Occurrences: 16

Context: ...(`torch.Tensor`):             A tensor of shape `(num_queries, height, width)`.         scores (`torch.Tensor`)...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `num_text`

Occurrences: 4

Context: ...bs/oneformer_demo"     class_info_file = None     num_text = None     num_labels = None     valid_kwargs = O...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `object_mask_threshold`

Occurrences: 5

Context: ... remove_low_and_no_objects(masks, scores, labels, object_mask_threshold, num_labels):     """     Binarize the given mask...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `oneformer_demo`

Occurrences: 1

Context: ...o_reduce_labels = False     repo_path = "shi-labs/oneformer_demo"     class_info_file = None     num_text = None  ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `original_area`

Occurrences: 3

Context: ... Compute the area of all the stuff in query k     original_area = (mask_probs[k] >= mask_threshold).sum()     mas...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `output_height`

Occurrences: 2

Context: ...ut_width = image.shape[1], image.shape[2]         output_height, output_width = output_size          pad_bottom =...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `output_size`

Occurrences: 7

Context: ...e__)   def make_pixel_mask(image: "torch.Tensor", output_size: tuple[int, int]) -> "torch.Tensor":     """     ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `output_width`

Occurrences: 2

Context: ...e.shape[1], image.shape[2]         output_height, output_width = output_size          pad_bottom = output_height...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `overlap_mask_area_threshold`

Occurrences: 11

Context: ...y(mask_labels, mask_probs, k, mask_threshold=0.5, overlap_mask_area_threshold=0.8):     # Get the mask associated with the k cl...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `pad_bottom`

Occurrences: 2

Context: ...utput_height, output_width = output_size          pad_bottom = output_height - input_height         pad_right ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `pad_right`

Occurrences: 2

Context: ...pad_bottom = output_height - input_height         pad_right = output_width - input_width          padded_imag...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `pad_size`

Occurrences: 2

Context: ...:             task_inputs = ["panoptic"]          pad_size = get_max_height_width(pixel_values_list)        ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `padded_image`

Occurrences: 2

Context: ...  pad_right = output_width - input_width          padded_image = F.pad(image, padding=[0, 0, pad_right, pad_bott...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `padded_images`

Occurrences: 4

Context: ...ad(images, return_mask=return_pixel_mask)         padded_images = outputs[0] if return_pixel_mask else outputs   ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `padded_masks`

Occurrences: 4

Context: ...o max size using torch operations                 padded_masks = [                     self._pad_image_fast(imag...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `pixel_mask`

Occurrences: 2

Context: ...rKwargs     model_input_names = ["pixel_values", "pixel_mask", "task_inputs"]      def __init__(self, **kwargs...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `pixel_masks`

Occurrences: 4

Context: ...puts[0] if return_pixel_mask else outputs         pixel_masks = outputs[1] if return_pixel_mask else None      ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...merImageProcessorKwargs     model_input_names = ["pixel_values", "pixel_mask", "task_inputs"]      def __init__(...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `pixel_values_list`

Occurrences: 3

Context: ...   def _encode_inputs_fast(         self,         pixel_values_list: list["torch.Tensor"],         task_inputs: Optio...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `post_process_instance_segmentation`

Occurrences: 1

Context: ...)]          return semantic_segmentation      def post_process_instance_segmentation(         self,         outputs,         task_type...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `post_process_panoptic_segmentation`

Occurrences: 2

Context: ...ge_processing_maskformer.MaskFormerImageProcessor.post_process_panoptic_segmentation     def post_process_panoptic_segmentation(      ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `post_process_semantic_segmentation`

Occurrences: 1

Context: ...sk_inputs]         return encoded_inputs      def post_process_semantic_segmentation(         self, outputs, target_sizes: Optional[li...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `pred_class`

Occurrences: 6

Context: ...    for k in range(pred_labels.shape[0]):         pred_class = pred_labels[k].item()         should_fuse = pre...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `pred_labels`

Occurrences: 6

Context: ...te_segments(     mask_probs,     pred_scores,     pred_labels,     mask_threshold: float = 0.5,     overlap_mas...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `pred_labels_item`

Occurrences: 2

Context: ...):             mask_probs_item, pred_scores_item, pred_labels_item = remove_low_and_no_objects(                 mask...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `pred_scores`

Occurrences: 6

Context: ...ask_k   def compute_segments(     mask_probs,     pred_scores,     pred_labels,     mask_threshold: float = 0.5...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `pred_scores_item`

Occurrences: 2

Context: ...n range(batch_size):             mask_probs_item, pred_scores_item, pred_labels_item = remove_low_and_no_objects(   ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `prepare_metadata`

Occurrences: 2

Context: ...ort OneFormerImageProcessorKwargs, load_metadata, prepare_metadata   logger = logging.get_logger(__name__)   def mak...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `preprocess`

Occurrences: 2

Context: ...lf.class_info_file))      @auto_docstring     def preprocess(         self,         images: ImageInput,       ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `processed_images`

Occurrences: 2

Context: ...ed_images_grouped[shape] = stacked_images         processed_images = reorder_images(processed_images_grouped, groupe...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 3

Context: ...ages, disable_grouping=disable_grouping)          processed_images_grouped = {}          for shape, stacked_images in groupe...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `processed_segmentation_maps`

Occurrences: 3

Context: ...ed_images_grouped, grouped_images_index)          processed_segmentation_maps = None         if segmentation_maps is not None: ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `processed_segmentation_maps_grouped`

Occurrences: 3

Context: ...ouping=disable_grouping             )             processed_segmentation_maps_grouped = {}             for shape, stacked_segmentation_...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...,     PILImageResampling,     SizeDict, ) from ...processing_utils import Unpack from ...utils import (     TensorTy...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `remove_low_and_no_objects`

Occurrences: 2

Context: ...ppend(rle)      return run_length_encodings   def remove_low_and_no_objects(masks, scores, labels, object_mask_threshold, num...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `reorder_images`

Occurrences: 3

Context: ..._max_height_width,     group_images_by_shape,     reorder_images, ) from ...image_utils import (     IMAGENET_DEFA...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `repo_path`

Occurrences: 2

Context: ...ore_index = None     do_reduce_labels = False     repo_path = "shi-labs/oneformer_demo"     class_info_file =...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `requested_new_short`

Occurrences: 4

Context: ...ight) if width <= height else (height, width)     requested_new_short = size      new_short, new_long = requested_new_s...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...=interpolation)             stacked_images = self.rescale_and_normalize(                 stacked_images, do_rescale, resc...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `rescale_factor`

Occurrences: 3

Context: ...center_crop = False     do_convert_rgb = True     rescale_factor = 1 / 255     ignore_index = None     do_reduce_l...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `resized_logits`

Occurrences: 2

Context: ...    for idx in range(batch_size):                 resized_logits = F.resize(                     segmentation[idx]...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `return_coco_annotation`

Occurrences: 3

Context: ...: Optional[list[tuple[int, int]]] = None,         return_coco_annotation: Optional[bool] = False,     ):         """      ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `return_mask`

Occurrences: 1

Context: ...        """         outputs = super().pad(images, return_mask=return_pixel_mask)         padded_images = output...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `return_pixel_mask`

Occurrences: 7

Context: ...lf,         images: list["torch.Tensor"],         return_pixel_mask: bool = True,         return_tensors: Optional[Un...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `return_tensors`

Occurrences: 10

Context: ...        disable_grouping: Optional[bool],         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `rounding_mode`

Occurrences: 1

Context: ...pk_indices = torch.div(topk_indices, num_classes, rounding_mode="floor")             # mask_pred = mask_pred.unsq...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `run_length_encodings`

Occurrences: 3

Context: ...    segment_ids = torch.unique(segmentation)      run_length_encodings = []     for idx in segment_ids:         mask = t...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `scores_per_image`

Occurrences: 9

Context: ...peat(num_queries, 1).flatten(0, 1)              # scores_per_image, topk_indices = scores.flatten(0, 1).topk(self.nu...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `segment_id`

Occurrences: 11

Context: ...s background and 1 denotes the target             segment_id or class_id.     Returns:         `List`: Run-len...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `segment_ids`

Occurrences: 2

Context: ...gth encoding of a segment / class id.     """     segment_ids = torch.unique(segmentation)      run_length_enco...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `segment_score`

Occurrences: 2

Context: ...entation[mask_k] = current_segment_id             segment_score = round(pred_scores[k].item(), 6)             seg...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `segmentation_map`

Occurrences: 14

Context: ...onvert_segmentation_map_to_binary_masks_fast(     segmentation_map: "torch.Tensor",     instance_id_to_semantic_id: ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `segmentation_maps`

Occurrences: 15

Context: ... task_inputs: Optional[list[str]] = None,         segmentation_maps: Optional[ImageInput] = None,         instance_id...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `segments_info`

Occurrences: 6

Context: ...rresponding `target_sizes` entry.             - **segments_info** -- A dictionary that contains additional inform...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `sem_seg_head`

Occurrences: 1

Context: ...mask_pred = mask_pred.unsqueeze(1).repeat(1, self.sem_seg_head.num_classes, 1).flatten(0, 1)             mask_pr...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `semantic_map`

Occurrences: 2

Context: ...nMode.BILINEAR,                 )                 semantic_map = resized_logits[0].argmax(dim=0)                ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `semantic_segmentation`

Occurrences: 7

Context: ...ion of the logits"                 )              semantic_segmentation = []             for idx in range(batch_size):   ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `shortest_edge`

Occurrences: 1

Context: ...    image_std = IMAGENET_DEFAULT_STD     size = {"shortest_edge": 800, "longest_edge": 1333}     crop_size = None...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `should_fuse`

Occurrences: 3

Context: ...       pred_class = pred_labels[k].item()         should_fuse = pred_class in label_ids_to_fuse          mask_e...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `stacked_images`

Occurrences: 6

Context: ...processed_images_grouped = {}          for shape, stacked_images in grouped_images.items():             if do_resi...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `stacked_segmentation_maps`

Occurrences: 4

Context: ...entation_maps_grouped = {}             for shape, stacked_segmentation_maps in grouped_segmentation_maps.items():            ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `stuff_memory_list`

Occurrences: 4

Context: ...ls = mask_probs.argmax(0)  # [height, width]      stuff_memory_list: dict[str, int] = {}     for k in range(pred_labe...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `target_size`

Occurrences: 12

Context: ...label_ids_to_fuse: Optional[set[int]] = None,     target_size: Optional[tuple[int, int]] = None, ):     height ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `target_sizes`

Occurrences: 23

Context: ...ess_semantic_segmentation(         self, outputs, target_sizes: Optional[list[tuple[int, int]]] = None     ) -> ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `task_input`

Occurrences: 2

Context: ...  encoded_inputs["task_inputs"] = [f"the task is {task_input}" for task_input in task_inputs]         return e...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `task_inputs`

Occurrences: 14

Context: ...del_input_names = ["pixel_values", "pixel_mask", "task_inputs"]      def __init__(self, **kwargs: Unpack[OneFor...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `task_type`

Occurrences: 5

Context: ...mentation(         self,         outputs,         task_type: str = "instance",         is_demo: bool = True, ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...xel_masks          return BatchFeature(data=data, tensor_type=return_tensors)      def convert_segmentation_map...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `text_inputs`

Occurrences: 4

Context: ...ls = []             class_labels = []             text_inputs = []             num_class_obj = dict.fromkeys(se...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `thing_ids`

Occurrences: 3

Context: ...s[idx]              if class_id in self.metadata["thing_ids"]:                 if not torch.all(mask == 0):  ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `to_keep`

Occurrences: 4

Context: ...cores and labels must have the same shape!")      to_keep = labels.ne(num_labels) & (scores > object_mask_t...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `topk_indices`

Occurrences: 6

Context: ...1).flatten(0, 1)              # scores_per_image, topk_indices = scores.flatten(0, 1).topk(self.num_queries, sor...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `torch`

Occurrences: 68

Context: ...r."""  from typing import Optional, Union  import torch from torch import nn from torchvision.transforms....

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `transformers.models.maskformer.image_processing_maskformer.MaskFormerImageProcessor.post_process_panoptic_segmentation`

Occurrences: 1

Context: ...ments})         return results      # Copied from transformers.models.maskformer.image_processing_maskformer.MaskFormerImageProcessor.post_process_panoptic_segmentation     def post_process_panoptic_segmentation(      ...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ast Image processor class for OneFormer."""  from typing import Optional, Union  import torch from torch i...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...one     num_text = None     num_labels = None     valid_kwargs = OneFormerImageProcessorKwargs     model_input_n...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `was_fused`

Occurrences: 3

Context: ...     "label_id": pred_class,                     "was_fused": should_fuse,                     "score": segme...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ..._type == "panoptic":                 keep = torch.zeros_like(scores_per_image).bool()                 for j, l...

[View in documentation](image_processing_oneformer_fast.py_docs.md)

