# Keywords: modular_mask2former.py

**File**: `src/transformers/models/mask2former/modular_mask2former.py`
**Keywords extracted**: 61

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modular_mask2former.py_docs.md)

### `Mask2FormerImageProcessorFast`

Occurrences: 2

Context: ...)   logger = logging.get_logger(__name__)   class Mask2FormerImageProcessorFast(MaskFormerImageProcessorFast):     def post_proce...

[View in documentation](modular_mask2former.py_docs.md)

### `MaskFormerImageProcessorFast`

Occurrences: 2

Context: ...askformer.image_processing_maskformer_fast import MaskFormerImageProcessorFast  from ...utils import (     TensorType,     loggi...

[View in documentation](modular_mask2former.py_docs.md)

### `Optional`

Occurrences: 7

Context: ...limitations under the License. from typing import Optional  import torch from torch import nn  from transfor...

[View in documentation](modular_mask2former.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...semantic segmentation maps. Only supports         PyTorch.          Args:             outputs ([`Mask2Forme...

[View in documentation](modular_mask2former.py_docs.md)

### `TensorType`

Occurrences: 3

Context: ...merImageProcessorFast  from ...utils import (     TensorType,     logging, ) from .image_processing_mask2forme...

[View in documentation](modular_mask2former.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ..._size != len(target_sizes):                 raise ValueError(                     "Make sure that you pass in ...

[View in documentation](modular_mask2former.py_docs.md)

### `align_corners`

Occurrences: 4

Context: ...queries_logits, size=(384, 384), mode="bilinear", align_corners=False         )          # Remove the null class ...

[View in documentation](modular_mask2former.py_docs.md)

### `batch_size`

Occurrences: 19

Context: ...]]`, *optional*):                 List of length (batch_size), where each list item (`Tuple[int, int]]`) corre...

[View in documentation](modular_mask2former.py_docs.md)

### `class_queries_logits`

Occurrences: 15

Context: ...spond to a semantic class id.         """         class_queries_logits = outputs.class_queries_logits  # [batch_size, nu...

[View in documentation](modular_mask2former.py_docs.md)

### `compute_segments`

Occurrences: 2

Context: ...) from .image_processing_mask2former import (     compute_segments,     convert_segmentation_to_rle,     remove_low_...

[View in documentation](modular_mask2former.py_docs.md)

### `convert_segmentation_to_rle`

Occurrences: 2

Context: ...ng_mask2former import (     compute_segments,     convert_segmentation_to_rle,     remove_low_and_no_objects, )   logger = logg...

[View in documentation](modular_mask2former.py_docs.md)

### `current_segment_id`

Occurrences: 4

Context: ...     instance_maps, segments = [], []             current_segment_id = 0             for j in range(num_queries):     ...

[View in documentation](modular_mask2former.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...  remove_low_and_no_objects, )   logger = logging.get_logger(__name__)   class Mask2FormerImageProcessorFast(M...

[View in documentation](modular_mask2former.py_docs.md)

### `image_processing_maskformer_fast`

Occurrences: 1

Context: ...ch import nn  from transformers.models.maskformer.image_processing_maskformer_fast import MaskFormerImageProcessorFast  from ...util...

[View in documentation](modular_mask2former.py_docs.md)

### `instance_maps`

Occurrences: 4

Context: ... mode="nearest"                 )[0]              instance_maps, segments = [], []             current_segment_id...

[View in documentation](modular_mask2former.py_docs.md)

### `label_id`

Occurrences: 4

Context: ...epresenting the `segment_id`.                 - **label_id** -- An integer representing the label / semantic...

[View in documentation](modular_mask2former.py_docs.md)

### `label_ids_to_fuse`

Occurrences: 8

Context: ...overlap_mask_area_threshold: float = 0.8,         label_ids_to_fuse: Optional[set[int]] = None,         target_sizes:...

[View in documentation](modular_mask2former.py_docs.md)

### `labels_per_image`

Occurrences: 2

Context: ...0, 1).topk(num_queries, sorted=False)             labels_per_image = labels[topk_indices]              topk_indices ...

[View in documentation](modular_mask2former.py_docs.md)

### `mask_cls`

Occurrences: 2

Context: ...  mask_pred = masks_queries_logits[i]             mask_cls = class_queries_logits[i]              scores = t...

[View in documentation](modular_mask2former.py_docs.md)

### `mask_pred`

Occurrences: 5

Context: ...range(class_queries_logits.shape[0]):             mask_pred = masks_queries_logits[i]             mask_cls = ...

[View in documentation](modular_mask2former.py_docs.md)

### `mask_probs`

Occurrences: 3

Context: ...els = class_queries_logits.shape[-1] - 1          mask_probs = masks_queries_logits.sigmoid()  # [batch_size, ...

[View in documentation](modular_mask2former.py_docs.md)

### `mask_probs_item`

Occurrences: 4

Context: ...          for i in range(batch_size):             mask_probs_item, pred_scores_item, pred_labels_item = remove_low_...

[View in documentation](modular_mask2former.py_docs.md)

### `mask_scores_per_image`

Occurrences: 2

Context: ...        # Calculate average mask prob             mask_scores_per_image = (mask_pred.sigmoid().flatten(1) * pred_masks.fl...

[View in documentation](modular_mask2former.py_docs.md)

### `mask_threshold`

Occurrences: 6

Context: ... outputs,         threshold: float = 0.5,         mask_threshold: float = 0.5,         overlap_mask_area_threshold...

[View in documentation](modular_mask2former.py_docs.md)

### `masks_classes`

Occurrences: 2

Context: ...     # Remove the null class `[..., :-1]`         masks_classes = class_queries_logits.softmax(dim=-1)[..., :-1] ...

[View in documentation](modular_mask2former.py_docs.md)

### `masks_probs`

Occurrences: 2

Context: ..._queries_logits.softmax(dim=-1)[..., :-1]         masks_probs = masks_queries_logits.sigmoid()  # [batch_size, ...

[View in documentation](modular_mask2former.py_docs.md)

### `masks_queries_logits`

Occurrences: 16

Context: ... [batch_size, num_queries, num_classes+1]         masks_queries_logits = outputs.masks_queries_logits  # [batch_size, nu...

[View in documentation](modular_mask2former.py_docs.md)

### `num_classes`

Occurrences: 7

Context: ...class_queries_logits  # [batch_size, num_queries, num_classes+1]         masks_queries_logits = outputs.masks_q...

[View in documentation](modular_mask2former.py_docs.md)

### `num_instances`

Occurrences: 1

Context: ...t to               `True`, or a tensor of shape `(num_instances, height, width)` if return_binary_maps is set to ...

[View in documentation](modular_mask2former.py_docs.md)

### `num_labels`

Occurrences: 2

Context: ...atch_size = class_queries_logits.shape[0]         num_labels = class_queries_logits.shape[-1] - 1          mas...

[View in documentation](modular_mask2former.py_docs.md)

### `num_queries`

Occurrences: 13

Context: ...ts = outputs.class_queries_logits  # [batch_size, num_queries, num_classes+1]         masks_queries_logits = ou...

[View in documentation](modular_mask2former.py_docs.md)

### `overlap_mask_area_threshold`

Occurrences: 6

Context: ...0.5,         mask_threshold: float = 0.5,         overlap_mask_area_threshold: float = 0.8,         target_sizes: Optional[list...

[View in documentation](modular_mask2former.py_docs.md)

### `post_process_instance_segmentation`

Occurrences: 1

Context: ...)]          return semantic_segmentation      def post_process_instance_segmentation(         self,         outputs,         threshold...

[View in documentation](modular_mask2former.py_docs.md)

### `post_process_panoptic_segmentation`

Occurrences: 1

Context: ...info": segments})         return results      def post_process_panoptic_segmentation(         self,         outputs,         threshold...

[View in documentation](modular_mask2former.py_docs.md)

### `post_process_semantic_segmentation`

Occurrences: 1

Context: ...cessorFast(MaskFormerImageProcessorFast):     def post_process_semantic_segmentation(         self, outputs, target_sizes: Optional[li...

[View in documentation](modular_mask2former.py_docs.md)

### `pred_classes`

Occurrences: 2

Context: ...res_per_image * mask_scores_per_image             pred_classes = labels_per_image              segmentation = to...

[View in documentation](modular_mask2former.py_docs.md)

### `pred_labels`

Occurrences: 3

Context: ...ry (batch_size, num_queries)         pred_scores, pred_labels = nn.functional.softmax(class_queries_logits, dim...

[View in documentation](modular_mask2former.py_docs.md)

### `pred_labels_item`

Occurrences: 2

Context: ...):             mask_probs_item, pred_scores_item, pred_labels_item = remove_low_and_no_objects(                 mask...

[View in documentation](modular_mask2former.py_docs.md)

### `pred_masks`

Occurrences: 8

Context: ...  mask_pred = mask_pred[topk_indices]             pred_masks = (mask_pred > 0).float()              # Calculat...

[View in documentation](modular_mask2former.py_docs.md)

### `pred_scores`

Occurrences: 5

Context: ...latten(1).sum(1) + 1e-6             )             pred_scores = scores_per_image * mask_scores_per_image       ...

[View in documentation](modular_mask2former.py_docs.md)

### `pred_scores_item`

Occurrences: 2

Context: ...n range(batch_size):             mask_probs_item, pred_scores_item, pred_labels_item = remove_low_and_no_objects(   ...

[View in documentation](modular_mask2former.py_docs.md)

### `remove_low_and_no_objects`

Occurrences: 2

Context: ...te_segments,     convert_segmentation_to_rle,     remove_low_and_no_objects, )   logger = logging.get_logger(__name__)   clas...

[View in documentation](modular_mask2former.py_docs.md)

### `resized_logits`

Occurrences: 2

Context: ...    for idx in range(batch_size):                 resized_logits = torch.nn.functional.interpolate(               ...

[View in documentation](modular_mask2former.py_docs.md)

### `return_binary_maps`

Occurrences: 7

Context: ..._coco_annotation: Optional[bool] = False,         return_binary_maps: Optional[bool] = False,     ) -> list[dict]:    ...

[View in documentation](modular_mask2former.py_docs.md)

### `return_coco_annotation`

Occurrences: 7

Context: ...: Optional[list[tuple[int, int]]] = None,         return_coco_annotation: Optional[bool] = False,         return_binary_ma...

[View in documentation](modular_mask2former.py_docs.md)

### `rounding_mode`

Occurrences: 1

Context: ...pk_indices = torch.div(topk_indices, num_classes, rounding_mode="floor")             mask_pred = mask_pred[topk_i...

[View in documentation](modular_mask2former.py_docs.md)

### `scores_per_image`

Occurrences: 2

Context: ...repeat(num_queries, 1).flatten(0, 1)              scores_per_image, topk_indices = scores.flatten(0, 1).topk(num_que...

[View in documentation](modular_mask2former.py_docs.md)

### `segment_id`

Occurrences: 9

Context: ... `(height, width)` where each pixel represents a `segment_id`, or               `List[List]` run-length encodi...

[View in documentation](modular_mask2former.py_docs.md)

### `segments_info`

Occurrences: 5

Context: ... mask if found above `threshold`.             - **segments_info** -- A dictionary that contains additional inform...

[View in documentation](modular_mask2former.py_docs.md)

### `semantic_map`

Occurrences: 2

Context: ...n_corners=False                 )                 semantic_map = resized_logits[0].argmax(dim=0)                ...

[View in documentation](modular_mask2former.py_docs.md)

### `semantic_segmentation`

Occurrences: 7

Context: ...ion of the logits"                 )              semantic_segmentation = []             for idx in range(batch_size):   ...

[View in documentation](modular_mask2former.py_docs.md)

### `target_size`

Occurrences: 3

Context: ...and segment information of batch item             target_size = target_sizes[i] if target_sizes is not None els...

[View in documentation](modular_mask2former.py_docs.md)

### `target_sizes`

Occurrences: 20

Context: ...ess_semantic_segmentation(         self, outputs, target_sizes: Optional[list[tuple[int, int]]] = None     ) -> ...

[View in documentation](modular_mask2former.py_docs.md)

### `topk_indices`

Occurrences: 5

Context: ..., 1).flatten(0, 1)              scores_per_image, topk_indices = scores.flatten(0, 1).topk(num_queries, sorted=F...

[View in documentation](modular_mask2former.py_docs.md)

### `torch`

Occurrences: 19

Context: ... the License. from typing import Optional  import torch from torch import nn  from transformers.models.ma...

[View in documentation](modular_mask2former.py_docs.md)

### `transformers.models.maskformer.image_processing_maskformer_fast`

Occurrences: 1

Context: ...Optional  import torch from torch import nn  from transformers.models.maskformer.image_processing_maskformer_fast import MaskFormerImageProcessorFast  from ...util...

[View in documentation](modular_mask2former.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import Optional  import torch from torch import n...

[View in documentation](modular_mask2former.py_docs.md)

### `was_fused`

Occurrences: 2

Context: ...d_classes[j].item(),                             "was_fused": False,                             "score": rou...

[View in documentation](modular_mask2former.py_docs.md)

