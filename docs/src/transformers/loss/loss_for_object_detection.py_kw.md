# Keywords: loss_for_object_detection.py

**File**: `src/transformers/loss/loss_for_object_detection.py`
**Keywords extracted**: 148

---

## Keyword Index

### `DetrForObjectDetection`

Occurrences: 1

Context: ...):     """     This class computes the losses for DetrForObjectDetection/DetrForSegmentation. The process happens in two s...

[View in documentation](loss_for_object_detection.py_docs.md)

### `DetrForSegmentation`

Occurrences: 1

Context: ...ss computes the losses for DetrForObjectDetection/DetrForSegmentation. The process happens in two steps: 1)     we comp...

[View in documentation](loss_for_object_detection.py_docs.md)

### `DetrHungarianMatcher`

Occurrences: 1

Context: ...ecomment-650269223"       Args:         matcher (`DetrHungarianMatcher`):             Module able to compute a matching ...

[View in documentation](loss_for_object_detection.py_docs.md)

### `FloatTensor`

Occurrences: 5

Context: ...ers/1708.02002.      Args:         inputs (`torch.FloatTensor` of arbitrary shape):             The predictions...

[View in documentation](loss_for_object_detection.py_docs.md)

### `ForObjectDetectionLoss`

Occurrences: 1

Context: ...  return loss, loss_dict, auxiliary_outputs   def ForObjectDetectionLoss(     logits, labels, device, pred_boxes, config, ...

[View in documentation](loss_for_object_detection.py_docs.md)

### `ForSegmentationLoss`

Occurrences: 1

Context: ...ip(outputs_class[:-1], outputs_coord[:-1])]   def ForSegmentationLoss(     logits, labels, device, pred_boxes, pred_mas...

[View in documentation](loss_for_object_detection.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](loss_for_object_detection.py_docs.md)

### `HungarianMatcher`

Occurrences: 3

Context: ...research/detr/blob/master/models/matcher.py class HungarianMatcher(nn.Module):     """     This class computes an as...

[View in documentation](loss_for_object_detection.py_docs.md)

### `ImageLoss`

Occurrences: 3

Context: ...ookresearch/detr/blob/master/models/detr.py class ImageLoss(nn.Module):     """     This class computes the l...

[View in documentation](loss_for_object_detection.py_docs.md)

### `KeyError`

Occurrences: 3

Context: ...    if "logits" not in outputs:             raise KeyError("No logits were found in the outputs")         so...

[View in documentation](loss_for_object_detection.py_docs.md)

### `NestedTensor`

Occurrences: 3

Context: ... max(maxes[index], item)     return maxes   class NestedTensor:     def __init__(self, tensors, mask: Optional[T...

[View in documentation](loss_for_object_detection.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...limitations under the License. from typing import Optional  import torch import torch.nn as nn from torch im...

[View in documentation](loss_for_object_detection.py_docs.md)

### `PartialState`

Occurrences: 3

Context: ...ccelerate_available():     from accelerate import PartialState     from accelerate.utils import reduce  if is_sc...

[View in documentation](loss_for_object_detection.py_docs.md)

### `RetinaNet`

Occurrences: 1

Context: ...0.25, gamma: float = 2):     """     Loss used in RetinaNet for dense detection: https://huggingface.co/paper...

[View in documentation](loss_for_object_detection.py_docs.md)

### `Tensor`

Occurrences: 11

Context: ...ort torch import torch.nn as nn from torch import Tensor  from ..utils import is_accelerate_available, is_...

[View in documentation](loss_for_object_detection.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...       if loss not in loss_map:             raise ValueError(f"Loss {loss} not supported")         return loss...

[View in documentation](loss_for_object_detection.py_docs.md)

### `__init__`

Occurrences: 5

Context: ... a list of all available losses.     """      def __init__(self, matcher, num_classes, eos_coef, losses):   ...

[View in documentation](loss_for_object_detection.py_docs.md)

### `__repr__`

Occurrences: 1

Context: ...:         return self.tensors, self.mask      def __repr__(self):         return str(self.tensors)   def nes...

[View in documentation](loss_for_object_detection.py_docs.md)

### `_get_source_permutation_idx`

Occurrences: 4

Context: ...ce_logits = outputs["logits"]          idx = self._get_source_permutation_idx(indices)         target_classes_o = torch.cat([t[...

[View in documentation](loss_for_object_detection.py_docs.md)

### `_get_target_permutation_idx`

Occurrences: 2

Context: ...ermutation_idx(indices)         target_idx = self._get_target_permutation_idx(indices)         source_masks = outputs["pred_mas...

[View in documentation](loss_for_object_detection.py_docs.md)

### `_max_by_axis`

Occurrences: 2

Context: ...okresearch/detr/blob/master/util/misc.py#L306 def _max_by_axis(the_list):     # type: (list[list[int]]) -> list[...

[View in documentation](loss_for_object_detection.py_docs.md)

### `_set_aux_loss`

Occurrences: 3

Context: ...ebookresearch/detr/blob/master/models/detr.py def _set_aux_loss(outputs_class, outputs_coord):     return [{"logi...

[View in documentation](loss_for_object_detection.py_docs.md)

### `_upcast`

Occurrences: 2

Context: ...okresearch/detr/blob/master/util/box_ops.py   def _upcast(t: Tensor) -> Tensor:     # Protects from numeric...

[View in documentation](loss_for_object_detection.py_docs.md)

### `accelerate`

Occurrences: 2

Context: ...backends   if is_accelerate_available():     from accelerate import PartialState     from accelerate.utils imp...

[View in documentation](loss_for_object_detection.py_docs.md)

### `accelerate.utils`

Occurrences: 1

Context: ...     from accelerate import PartialState     from accelerate.utils import reduce  if is_scipy_available():     from ...

[View in documentation](loss_for_object_detection.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...], size=target_masks.shape[-2:], mode="bilinear", align_corners=False         )         source_masks = source_mas...

[View in documentation](loss_for_object_detection.py_docs.md)

### `alpha_t`

Occurrences: 2

Context: ... ((1 - p_t) ** gamma)      if alpha >= 0:         alpha_t = alpha * targets + (1 - alpha) * (1 - targets)  ...

[View in documentation](loss_for_object_detection.py_docs.md)

### `as_tensor`

Occurrences: 4

Context: ...ce = logits.device         target_lengths = torch.as_tensor([len(v["class_labels"]) for v in targets], device...

[View in documentation](loss_for_object_detection.py_docs.md)

### `aux_weight_dict`

Occurrences: 6

Context: ...coefficient     if config.auxiliary_loss:         aux_weight_dict = {}         for i in range(config.decoder_layers...

[View in documentation](loss_for_object_detection.py_docs.md)

### `auxiliary_loss`

Occurrences: 4

Context: ...masks      auxiliary_outputs = None     if config.auxiliary_loss:         auxiliary_outputs = _set_aux_loss(output...

[View in documentation](loss_for_object_detection.py_docs.md)

### `auxiliary_outputs`

Occurrences: 16

Context: ..._aux = {k: v for k, v in outputs.items() if k != "auxiliary_outputs"}          # Retrieve the matching between the ou...

[View in documentation](loss_for_object_detection.py_docs.md)

### `batch_idx`

Occurrences: 4

Context: ...  # permute predictions following indices         batch_idx = torch.cat([torch.full_like(source, i) for i, (s...

[View in documentation](loss_for_object_detection.py_docs.md)

### `batch_shape`

Occurrences: 3

Context: ...[list(img.shape) for img in tensor_list])         batch_shape = [len(tensor_list)] + max_size         batch_siz...

[View in documentation](loss_for_object_detection.py_docs.md)

### `batch_size`

Occurrences: 11

Context: ...        List of dicts, such that `len(targets) == batch_size`. The expected keys in each dict depends on the  ...

[View in documentation](loss_for_object_detection.py_docs.md)

### `bbox_cost`

Occurrences: 12

Context: ...lassification error in the matching cost.         bbox_cost:             The relative weight of the L1 error ...

[View in documentation](loss_for_object_detection.py_docs.md)

### `bbox_loss_coefficient`

Occurrences: 2

Context: ... weight_dict = {"loss_ce": 1, "loss_bbox": config.bbox_loss_coefficient}     weight_dict["loss_giou"] = config.giou_loss_...

[View in documentation](loss_for_object_detection.py_docs.md)

### `binary_cross_entropy_with_logits`

Occurrences: 1

Context: ...ob = inputs.sigmoid()     ce_loss = nn.functional.binary_cross_entropy_with_logits(inputs, targets, reduction="none")     # add modu...

[View in documentation](loss_for_object_detection.py_docs.md)

### `bottom_right`

Occurrences: 2

Context: ...torch.min(boxes1[:, None, :2], boxes2[:, :2])     bottom_right = torch.max(boxes1[:, None, 2:], boxes2[:, 2:])  ...

[View in documentation](loss_for_object_detection.py_docs.md)

### `box_area`

Occurrences: 3

Context: ... in (torch.int32, torch.int64) else t.int()   def box_area(boxes: Tensor) -> Tensor:     """     Computes th...

[View in documentation](loss_for_object_detection.py_docs.md)

### `box_iou`

Occurrences: 2

Context: ...ied from torchvision to also return the union def box_iou(boxes1, boxes2):     area1 = box_area(boxes1)    ...

[View in documentation](loss_for_object_detection.py_docs.md)

### `box_ops`

Occurrences: 1

Context: ...github.com/facebookresearch/detr/blob/master/util/box_ops.py   def _upcast(t: Tensor) -> Tensor:     # Prot...

[View in documentation](loss_for_object_detection.py_docs.md)

### `card_err`

Occurrences: 2

Context: ...rgmax(-1) != logits.shape[-1] - 1).sum(1)         card_err = nn.functional.l1_loss(card_pred.float(), target...

[View in documentation](loss_for_object_detection.py_docs.md)

### `card_pred`

Occurrences: 2

Context: ...NOT "no-object" (which is the last class)         card_pred = (logits.argmax(-1) != logits.shape[-1] - 1).sum...

[View in documentation](loss_for_object_detection.py_docs.md)

### `cardinality_error`

Occurrences: 1

Context: ...oat(), target_lengths.float())         losses = {"cardinality_error": card_err}         return losses      def loss_b...

[View in documentation](loss_for_object_detection.py_docs.md)

### `cast_mask`

Occurrences: 3

Context: ...elf.mask         if mask is not None:             cast_mask = mask.to(device)         else:             cast_...

[View in documentation](loss_for_object_detection.py_docs.md)

### `cast_tensor`

Occurrences: 2

Context: ...lf.mask = mask      def to(self, device):         cast_tensor = self.tensors.to(device)         mask = self.mas...

[View in documentation](loss_for_object_detection.py_docs.md)

### `ce_loss`

Occurrences: 2

Context: ...ss tensor     """     prob = inputs.sigmoid()     ce_loss = nn.functional.binary_cross_entropy_with_logits(...

[View in documentation](loss_for_object_detection.py_docs.md)

### `center_to_corners_format`

Occurrences: 5

Context: ...():     from transformers.image_transforms import center_to_corners_format   def dice_loss(inputs, targets, num_boxes):     ...

[View in documentation](loss_for_object_detection.py_docs.md)

### `center_x`

Occurrences: 1

Context: ... The target boxes         are expected in format (center_x, center_y, w, h), normalized by the image size.  ...

[View in documentation](loss_for_object_detection.py_docs.md)

### `center_y`

Occurrences: 1

Context: ...t boxes         are expected in format (center_x, center_y, w, h), normalized by the image size.         """...

[View in documentation](loss_for_object_detection.py_docs.md)

### `class_cost`

Occurrences: 12

Context: ... thus treated as non-objects).      Args:         class_cost:             The relative weight of the classific...

[View in documentation](loss_for_object_detection.py_docs.md)

### `class_labels`

Occurrences: 6

Context: ...on loss (NLL) targets dicts must contain the key "class_labels" containing a tensor of dim         [nb_target_bo...

[View in documentation](loss_for_object_detection.py_docs.md)

### `computes`

Occurrences: 2

Context: ...lass ImageLoss(nn.Module):     """     This class computes the losses for DetrForObjectDetection/DetrForSegm...

[View in documentation](loss_for_object_detection.py_docs.md)

### `cost_matrix`

Occurrences: 4

Context: ...arget_bbox))          # Final cost matrix         cost_matrix = self.bbox_cost * bbox_cost + self.class_cost * ...

[View in documentation](loss_for_object_detection.py_docs.md)

### `cross_entropy`

Occurrences: 1

Context: ...target_classes_o          loss_ce = nn.functional.cross_entropy(source_logits.transpose(1, 2), target_classes, se...

[View in documentation](loss_for_object_detection.py_docs.md)

### `decoder_layers`

Occurrences: 2

Context: ...ux_weight_dict = {}         for i in range(config.decoder_layers - 1):             aux_weight_dict.update({k + f"_...

[View in documentation](loss_for_object_detection.py_docs.md)

### `decompose`

Occurrences: 2

Context: ...ks, valid = nested_tensor_from_tensor_list(masks).decompose()         target_masks = target_masks.to(source_m...

[View in documentation](loss_for_object_detection.py_docs.md)

### `dice_loss`

Occurrences: 2

Context: ..._transforms import center_to_corners_format   def dice_loss(inputs, targets, num_boxes):     """     Compute ...

[View in documentation](loss_for_object_detection.py_docs.md)

### `dice_loss_coefficient`

Occurrences: 1

Context: ...coefficient     weight_dict["loss_dice"] = config.dice_loss_coefficient     if config.auxiliary_loss:         aux_weight_...

[View in documentation](loss_for_object_detection.py_docs.md)

### `empty_weight`

Occurrences: 5

Context: ...f = eos_coef         self.losses = losses         empty_weight = torch.ones(self.num_classes + 1)         empty_...

[View in documentation](loss_for_object_detection.py_docs.md)

### `eos_coef`

Occurrences: 7

Context: ... omitting the special no-object category.         eos_coef (`float`):             Relative classification we...

[View in documentation](loss_for_object_detection.py_docs.md)

### `eos_coefficient`

Occurrences: 2

Context: ...lasses=config.num_labels,         eos_coef=config.eos_coefficient,         losses=losses,     )     criterion.to(de...

[View in documentation](loss_for_object_detection.py_docs.md)

### `forward`

Occurrences: 2

Context: ...s](outputs, targets, indices, num_boxes)      def forward(self, outputs, targets):         """         This...

[View in documentation](loss_for_object_detection.py_docs.md)

### `full_like`

Occurrences: 2

Context: ...wing indices         batch_idx = torch.cat([torch.full_like(source, i) for i, (source, _) in enumerate(indice...

[View in documentation](loss_for_object_detection.py_docs.md)

### `generalized_box_iou`

Occurrences: 3

Context: ...          loss_giou = 1 - torch.diag(             generalized_box_iou(center_to_corners_format(source_boxes), center_to...

[View in documentation](loss_for_object_detection.py_docs.md)

### `get_loss`

Occurrences: 4

Context: ...       List of all the losses to be applied. See `get_loss` for a list of all available losses.     """     ...

[View in documentation](loss_for_object_detection.py_docs.md)

### `giou_cost`

Occurrences: 12

Context: ...ing box coordinates in the matching cost.         giou_cost:             The relative weight of the giou loss...

[View in documentation](loss_for_object_detection.py_docs.md)

### `giou_loss_coefficient`

Occurrences: 2

Context: ...oefficient}     weight_dict["loss_giou"] = config.giou_loss_coefficient     weight_dict["loss_mask"] = config.mask_loss_c...

[View in documentation](loss_for_object_detection.py_docs.md)

### `https`

Occurrences: 8

Context: ..."     Loss used in RetinaNet for dense detection: https://huggingface.co/papers/1708.02002.      Args:   ...

[View in documentation](loss_for_object_detection.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...  if is_vision_available():     from transformers.image_transforms import center_to_corners_format   def dice_loss(i...

[View in documentation](loss_for_object_detection.py_docs.md)

### `index_i`

Occurrences: 3

Context: ... list of size `batch_size`, containing tuples of (index_i, index_j) where:             - index_i is the ind...

[View in documentation](loss_for_object_detection.py_docs.md)

### `index_j`

Occurrences: 3

Context: ...size `batch_size`, containing tuples of (index_i, index_j) where:             - index_i is the indices of t...

[View in documentation](loss_for_object_detection.py_docs.md)

### `is_accelerate_available`

Occurrences: 3

Context: ... nn from torch import Tensor  from ..utils import is_accelerate_available, is_scipy_available, is_vision_available, require...

[View in documentation](loss_for_object_detection.py_docs.md)

### `is_floating_point`

Occurrences: 1

Context: ... upcasting to the equivalent higher type     if t.is_floating_point():         return t if t.dtype in (torch.float32,...

[View in documentation](loss_for_object_detection.py_docs.md)

### `is_scipy_available`

Occurrences: 2

Context: ...sor  from ..utils import is_accelerate_available, is_scipy_available, is_vision_available, requires_backends   if is_a...

[View in documentation](loss_for_object_detection.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...port is_accelerate_available, is_scipy_available, is_vision_available, requires_backends   if is_accelerate_available()...

[View in documentation](loss_for_object_detection.py_docs.md)

### `l_dict`

Occurrences: 4

Context: ...                     continue                     l_dict = self.get_loss(loss, auxiliary_outputs, targets,...

[View in documentation](loss_for_object_detection.py_docs.md)

### `labels`

Occurrences: 11

Context: ...es, num_boxes):         loss_map = {             "labels": self.loss_labels,             "cardinality": se...

[View in documentation](loss_for_object_detection.py_docs.md)

### `left_top`

Occurrences: 2

Context: ...ox_area(boxes1)     area2 = box_area(boxes2)      left_top = torch.max(boxes1[:, None, :2], boxes2[:, :2])  ...

[View in documentation](loss_for_object_detection.py_docs.md)

### `linear_sum_assignment`

Occurrences: 2

Context: ...scipy_available():     from scipy.optimize import linear_sum_assignment   if is_vision_available():     from transformers...

[View in documentation](loss_for_object_detection.py_docs.md)

### `loss_bbox`

Occurrences: 5

Context: ...(_, i) in zip(targets, indices)], dim=0)          loss_bbox = nn.functional.l1_loss(source_boxes, target_boxe...

[View in documentation](loss_for_object_detection.py_docs.md)

### `loss_boxes`

Occurrences: 2

Context: ..._error": card_err}         return losses      def loss_boxes(self, outputs, targets, indices, num_boxes):     ...

[View in documentation](loss_for_object_detection.py_docs.md)

### `loss_cardinality`

Occurrences: 2

Context: ...      return losses      @torch.no_grad()     def loss_cardinality(self, outputs, targets, indices, num_boxes):     ...

[View in documentation](loss_for_object_detection.py_docs.md)

### `loss_ce`

Occurrences: 5

Context: ...  target_classes[idx] = target_classes_o          loss_ce = nn.functional.cross_entropy(source_logits.trans...

[View in documentation](loss_for_object_detection.py_docs.md)

### `loss_dice`

Occurrences: 2

Context: ...rce_masks, target_masks, num_boxes),             "loss_dice": dice_loss(source_masks, target_masks, num_boxes...

[View in documentation](loss_for_object_detection.py_docs.md)

### `loss_dict`

Occurrences: 8

Context: ...oss["auxiliary_outputs"] = auxiliary_outputs      loss_dict = criterion(outputs_loss, labels)     # Fourth: c...

[View in documentation](loss_for_object_detection.py_docs.md)

### `loss_giou`

Occurrences: 5

Context: ...oss_bbox"] = loss_bbox.sum() / num_boxes          loss_giou = 1 - torch.diag(             generalized_box_iou...

[View in documentation](loss_for_object_detection.py_docs.md)

### `loss_labels`

Occurrences: 2

Context: ...h was part of the original implementation     def loss_labels(self, outputs, targets, indices, num_boxes):     ...

[View in documentation](loss_for_object_detection.py_docs.md)

### `loss_map`

Occurrences: 3

Context: ...s, outputs, targets, indices, num_boxes):         loss_map = {             "labels": self.loss_labels,      ...

[View in documentation](loss_for_object_detection.py_docs.md)

### `loss_mask`

Occurrences: 2

Context: ...urce_masks.shape)         losses = {             "loss_mask": sigmoid_focal_loss(source_masks, target_masks, ...

[View in documentation](loss_for_object_detection.py_docs.md)

### `loss_masks`

Occurrences: 2

Context: ....sum() / num_boxes         return losses      def loss_masks(self, outputs, targets, indices, num_boxes):     ...

[View in documentation](loss_for_object_detection.py_docs.md)

### `mask_loss_coefficient`

Occurrences: 1

Context: ...coefficient     weight_dict["loss_mask"] = config.mask_loss_coefficient     weight_dict["loss_dice"] = config.dice_loss_c...

[View in documentation](loss_for_object_detection.py_docs.md)

### `max_obj_id`

Occurrences: 4

Context: ...is somewhat misleading. It indeed corresponds to `max_obj_id` + 1, where `max_obj_id` is     the maximum id fo...

[View in documentation](loss_for_object_detection.py_docs.md)

### `max_size`

Occurrences: 2

Context: ...ensor]):     if tensor_list[0].ndim == 3:         max_size = _max_by_axis([list(img.shape) for img in tensor...

[View in documentation](loss_for_object_detection.py_docs.md)

### `nb_target_boxes`

Occurrences: 3

Context: ...class_labels" containing a tensor of dim         [nb_target_boxes]         """         if "logits" not in outputs: ...

[View in documentation](loss_for_object_detection.py_docs.md)

### `nested_tensor_from_tensor_list`

Occurrences: 2

Context: ... to padding in loss         target_masks, valid = nested_tensor_from_tensor_list(masks).decompose()         target_masks = target_...

[View in documentation](loss_for_object_detection.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ..._ce": loss_ce}          return losses      @torch.no_grad()     def loss_cardinality(self, outputs, targets...

[View in documentation](loss_for_object_detection.py_docs.md)

### `no_object`

Occurrences: 1

Context: ...efficiency reasons, the targets don't include the no_object. Because of this, in general, there are more     ...

[View in documentation](loss_for_object_detection.py_docs.md)

### `num_boxes`

Occurrences: 23

Context: ...o_corners_format   def dice_loss(inputs, targets, num_boxes):     """     Compute the DICE loss, similar to g...

[View in documentation](loss_for_object_detection.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...[len(tensor_list)] + max_size         batch_size, num_channels, height, width = batch_shape         dtype = tens...

[View in documentation](loss_for_object_detection.py_docs.md)

### `num_classes`

Occurrences: 14

Context: ...on (supervise class and box).      A note on the `num_classes` argument (copied from original repo in detr.py):...

[View in documentation](loss_for_object_detection.py_docs.md)

### `num_labels`

Occurrences: 2

Context: ...      matcher=matcher,         num_classes=config.num_labels,         eos_coef=config.eos_coefficient,        ...

[View in documentation](loss_for_object_detection.py_docs.md)

### `num_processes`

Occurrences: 1

Context: ...oxes)                 world_size = PartialState().num_processes         num_boxes = torch.clamp(num_boxes / world...

[View in documentation](loss_for_object_detection.py_docs.md)

### `num_queries`

Occurrences: 7

Context: ...           * "logits": Tensor of dim [batch_size, num_queries, num_classes] with the classification logits     ...

[View in documentation](loss_for_object_detection.py_docs.md)

### `num_target_boxes`

Occurrences: 4

Context: ...                 * "class_labels": Tensor of dim [num_target_boxes] (where num_target_boxes is the number of        ...

[View in documentation](loss_for_object_detection.py_docs.md)

### `number_of_boxes`

Occurrences: 1

Context: ...gs:         boxes (`torch.FloatTensor` of shape `(number_of_boxes, 4)`):             Boxes for which the area will ...

[View in documentation](loss_for_object_detection.py_docs.md)

### `numerical`

Occurrences: 1

Context: ..._upcast(t: Tensor) -> Tensor:     # Protects from numerical overflows in multiplications by upcasting to the ...

[View in documentation](loss_for_object_detection.py_docs.md)

### `original`

Occurrences: 2

Context: ...A note on the `num_classes` argument (copied from original repo in detr.py): "the naming of the `num_classes...

[View in documentation](loss_for_object_detection.py_docs.md)

### `out_bbox`

Occurrences: 3

Context: ...# [batch_size * num_queries, num_classes]         out_bbox = outputs["pred_boxes"].flatten(0, 1)  # [batch_s...

[View in documentation](loss_for_object_detection.py_docs.md)

### `out_prob`

Occurrences: 2

Context: ...n to compute the cost matrices in a batch         out_prob = outputs["logits"].flatten(0, 1).softmax(-1)  # ...

[View in documentation](loss_for_object_detection.py_docs.md)

### `outputs_class`

Occurrences: 6

Context: ...detr/blob/master/models/detr.py def _set_aux_loss(outputs_class, outputs_coord):     return [{"logits": a, "pred_...

[View in documentation](loss_for_object_detection.py_docs.md)

### `outputs_coord`

Occurrences: 6

Context: ...r/models/detr.py def _set_aux_loss(outputs_class, outputs_coord):     return [{"logits": a, "pred_boxes": b} for ...

[View in documentation](loss_for_object_detection.py_docs.md)

### `outputs_loss`

Occurrences: 11

Context: ...mpute the losses, based on outputs and labels     outputs_loss = {}     outputs_loss["logits"] = logits     outp...

[View in documentation](loss_for_object_detection.py_docs.md)

### `outputs_without_aux`

Occurrences: 2

Context: ... applied, see each loss' doc.         """         outputs_without_aux = {k: v for k, v in outputs.items() if k != "auxi...

[View in documentation](loss_for_object_detection.py_docs.md)

### `pad_img`

Occurrences: 2

Context: ...dtype=torch.bool, device=device)         for img, pad_img, m in zip(tensor_list, tensor, mask):            ...

[View in documentation](loss_for_object_detection.py_docs.md)

### `pred_boxes`

Occurrences: 11

Context: ...alized by the image size.         """         if "pred_boxes" not in outputs:             raise KeyError("No p...

[View in documentation](loss_for_object_detection.py_docs.md)

### `pred_masks`

Occurrences: 5

Context: ... [nb_target_boxes, h, w].         """         if "pred_masks" not in outputs:             raise KeyError("No p...

[View in documentation](loss_for_object_detection.py_docs.md)

### `reduce`

Occurrences: 2

Context: ...ort PartialState     from accelerate.utils import reduce  if is_scipy_available():     from scipy.optimize...

[View in documentation](loss_for_object_detection.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...    empty_weight[-1] = self.eos_coef         self.register_buffer("empty_weight", empty_weight)      # removed logg...

[View in documentation](loss_for_object_detection.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...ailable, is_scipy_available, is_vision_available, requires_backends   if is_accelerate_available():     from accelera...

[View in documentation](loss_for_object_detection.py_docs.md)

### `right_bottom`

Occurrences: 2

Context: ...oxes1[:, None, :2], boxes2[:, :2])  # [N,M,2]     right_bottom = torch.min(boxes1[:, None, 2:], boxes2[:, 2:])  ...

[View in documentation](loss_for_object_detection.py_docs.md)

### `scipy.optimize`

Occurrences: 1

Context: ... import reduce  if is_scipy_available():     from scipy.optimize import linear_sum_assignment   if is_vision_avail...

[View in documentation](loss_for_object_detection.py_docs.md)

### `sigmoid_focal_loss`

Occurrences: 2

Context: ...ator + 1)     return loss.sum() / num_boxes   def sigmoid_focal_loss(inputs, targets, num_boxes, alpha: float = 0.25, ...

[View in documentation](loss_for_object_detection.py_docs.md)

### `source_boxes`

Occurrences: 3

Context: ...self._get_source_permutation_idx(indices)         source_boxes = outputs["pred_boxes"][idx]         target_boxes...

[View in documentation](loss_for_object_detection.py_docs.md)

### `source_idx`

Occurrences: 4

Context: ...r("No predicted masks found in outputs")          source_idx = self._get_source_permutation_idx(indices)      ...

[View in documentation](loss_for_object_detection.py_docs.md)

### `source_logits`

Occurrences: 4

Context: ...or("No logits were found in the outputs")         source_logits = outputs["logits"]          idx = self._get_sour...

[View in documentation](loss_for_object_detection.py_docs.md)

### `source_masks`

Occurrences: 11

Context: ...self._get_target_permutation_idx(indices)         source_masks = outputs["pred_masks"]         source_masks = so...

[View in documentation](loss_for_object_detection.py_docs.md)

### `target_bbox`

Occurrences: 3

Context: ...cat([v["class_labels"] for v in targets])         target_bbox = torch.cat([v["boxes"] for v in targets])       ...

[View in documentation](loss_for_object_detection.py_docs.md)

### `target_boxes`

Occurrences: 3

Context: ...source_boxes = outputs["pred_boxes"][idx]         target_boxes = torch.cat([t["boxes"][i] for t, (_, i) in zip(t...

[View in documentation](loss_for_object_detection.py_docs.md)

### `target_classes`

Occurrences: 3

Context: ... for t, (_, J) in zip(targets, indices)])         target_classes = torch.full(             source_logits.shape[:2]...

[View in documentation](loss_for_object_detection.py_docs.md)

### `target_classes_o`

Occurrences: 2

Context: ...self._get_source_permutation_idx(indices)         target_classes_o = torch.cat([t["class_labels"][J] for t, (_, J) i...

[View in documentation](loss_for_object_detection.py_docs.md)

### `target_ids`

Occurrences: 2

Context: ...# Also concat the target labels and boxes         target_ids = torch.cat([v["class_labels"] for v in targets])...

[View in documentation](loss_for_object_detection.py_docs.md)

### `target_idx`

Occurrences: 4

Context: ...self._get_source_permutation_idx(indices)         target_idx = self._get_target_permutation_idx(indices)      ...

[View in documentation](loss_for_object_detection.py_docs.md)

### `target_lengths`

Occurrences: 2

Context: ...["logits"]         device = logits.device         target_lengths = torch.as_tensor([len(v["class_labels"]) for v i...

[View in documentation](loss_for_object_detection.py_docs.md)

### `target_masks`

Occurrences: 12

Context: ...mask invalid areas due to padding in loss         target_masks, valid = nested_tensor_from_tensor_list(masks).de...

[View in documentation](loss_for_object_detection.py_docs.md)

### `tensor_list`

Occurrences: 7

Context: ...elf.tensors)   def nested_tensor_from_tensor_list(tensor_list: list[Tensor]):     if tensor_list[0].ndim == 3: ...

[View in documentation](loss_for_object_detection.py_docs.md)

### `the_list`

Occurrences: 3

Context: ...tr/blob/master/util/misc.py#L306 def _max_by_axis(the_list):     # type: (list[list[int]]) -> list[int]     ...

[View in documentation](loss_for_object_detection.py_docs.md)

### `top_left`

Occurrences: 2

Context: ...}")     iou, union = box_iou(boxes1, boxes2)      top_left = torch.min(boxes1[:, None, :2], boxes2[:, :2])  ...

[View in documentation](loss_for_object_detection.py_docs.md)

### `torch`

Occurrences: 44

Context: ... the License. from typing import Optional  import torch import torch.nn as nn from torch import Tensor  f...

[View in documentation](loss_for_object_detection.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ... from typing import Optional  import torch import torch.nn as nn from torch import Tensor  from ..utils impo...

[View in documentation](loss_for_object_detection.py_docs.md)

### `torchvision`

Occurrences: 1

Context: ...) * (boxes[:, 3] - boxes[:, 1])   # modified from torchvision to also return the union def box_iou(boxes1, boxe...

[View in documentation](loss_for_object_detection.py_docs.md)

### `transformers.image_transforms`

Occurrences: 1

Context: ...m_assignment   if is_vision_available():     from transformers.image_transforms import center_to_corners_format   def dice_loss(i...

[View in documentation](loss_for_object_detection.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import Optional  import torch import torch.nn as ...

[View in documentation](loss_for_object_detection.py_docs.md)

### `weight_dict`

Occurrences: 14

Context: ...loss, as a weighted sum of the various losses     weight_dict = {"loss_ce": 1, "loss_bbox": config.bbox_loss_co...

[View in documentation](loss_for_object_detection.py_docs.md)

### `width_height`

Occurrences: 6

Context: ...xes1[:, None, 2:], boxes2[:, 2:])  # [N,M,2]      width_height = (right_bottom - left_top).clamp(min=0)  # [N,M,...

[View in documentation](loss_for_object_detection.py_docs.md)

### `with`

Occurrences: 8

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](loss_for_object_detection.py_docs.md)

### `world_size`

Occurrences: 3

Context: ...vice=next(iter(outputs.values())).device)         world_size = 1         if is_accelerate_available():        ...

[View in documentation](loss_for_object_detection.py_docs.md)

