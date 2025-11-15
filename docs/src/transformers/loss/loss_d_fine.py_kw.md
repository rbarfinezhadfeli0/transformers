# Keywords: loss_d_fine.py

**File**: `src/transformers/loss/loss_d_fine.py`
**Keywords extracted**: 107

---

## Keyword Index

### `DFineForObjectDetectionLoss`

Occurrences: 1

Context: ...loss](outputs, targets, indices, num_boxes)   def DFineForObjectDetectionLoss(     logits,     labels,     device,     pred_box...

[View in documentation](loss_d_fine.py_docs.md)

### `DFineLoss`

Occurrences: 2

Context: ...ight_right.detach(), weight_left.detach()   class DFineLoss(RTDetrLoss):     """     This class computes the ...

[View in documentation](loss_d_fine.py_docs.md)

### `DetrHungarianMatcher`

Occurrences: 1

Context: ...vise class and box).      Args:         matcher (`DetrHungarianMatcher`):             Module able to compute a matching ...

[View in documentation](loss_d_fine.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](loss_d_fine.py_docs.md)

### `RTDetrHungarianMatcher`

Occurrences: 2

Context: ...etection import box_iou from .loss_rt_detr import RTDetrHungarianMatcher, RTDetrLoss   if is_vision_available():     from ...

[View in documentation](loss_d_fine.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...       if loss not in loss_map:             raise ValueError(f"Loss {loss} not supported")         return loss...

[View in documentation](loss_d_fine.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... the special no-object category.     """      def __init__(self, config):         super().__init__(config)  ...

[View in documentation](loss_d_fine.py_docs.md)

### `_set_aux_loss`

Occurrences: 2

Context: ..._transforms import center_to_corners_format   def _set_aux_loss(outputs_class, outputs_coord):     return [{"logi...

[View in documentation](loss_d_fine.py_docs.md)

### `_set_aux_loss2`

Occurrences: 3

Context: ... a, b in zip(outputs_class, outputs_coord)]   def _set_aux_loss2(     outputs_class, outputs_coord, outputs_corner...

[View in documentation](loss_d_fine.py_docs.md)

### `auxiliary_loss`

Occurrences: 1

Context: ...max=1)     auxiliary_outputs = None     if config.auxiliary_loss:         if denoising_meta_values is not None:   ...

[View in documentation](loss_d_fine.py_docs.md)

### `auxiliary_outputs`

Occurrences: 6

Context: ...pred_boxes"] = pred_boxes.clamp(min=0, max=1)     auxiliary_outputs = None     if config.auxiliary_loss:         if d...

[View in documentation](loss_d_fine.py_docs.md)

### `avg_factor`

Occurrences: 4

Context: ...right, weight_left, weight=None, reduction="sum", avg_factor=None     ):         dis_left = label.long()      ...

[View in documentation](loss_d_fine.py_docs.md)

### `batch_scale`

Occurrences: 3

Context: ...     ).sum(-1)                 )                  batch_scale = 1 / outputs["pred_boxes"].shape[0]  # it should...

[View in documentation](loss_d_fine.py_docs.md)

### `bbox2distance`

Occurrences: 2

Context: ...  return indices, weight_right, weight_left   def bbox2distance(points, bbox, max_num_bins, reg_scale, up, eps=0....

[View in documentation](loss_d_fine.py_docs.md)

### `box_iou`

Occurrences: 2

Context: ..._available from .loss_for_object_detection import box_iou from .loss_rt_detr import RTDetrHungarianMatcher,...

[View in documentation](loss_d_fine.py_docs.md)

### `center_to_corners_format`

Occurrences: 4

Context: ...():     from transformers.image_transforms import center_to_corners_format   def _set_aux_loss(outputs_class, outputs_coord)...

[View in documentation](loss_d_fine.py_docs.md)

### `closest_left_indices`

Occurrences: 2

Context: ...ze(0) - gt.unsqueeze(1)     mask = diffs <= 0     closest_left_indices = torch.sum(mask, dim=1) - 1      # Calculate the...

[View in documentation](loss_d_fine.py_docs.md)

### `computes`

Occurrences: 1

Context: ...ass DFineLoss(RTDetrLoss):     """     This class computes the losses for D-FINE. The process happens in two...

[View in documentation](loss_d_fine.py_docs.md)

### `cross_entropy`

Occurrences: 2

Context: ...       dis_right = dis_left + 1          loss = F.cross_entropy(pred, dis_left, reduction="none") * weight_left.r...

[View in documentation](loss_d_fine.py_docs.md)

### `denoising_meta_values`

Occurrences: 8

Context: ...c_topk_logits=None,     enc_topk_bboxes=None,     denoising_meta_values=None,     predicted_corners=None,     initial_ref...

[View in documentation](loss_d_fine.py_docs.md)

### `dis_left`

Occurrences: 3

Context: ..., reduction="sum", avg_factor=None     ):         dis_left = label.long()         dis_right = dis_left + 1  ...

[View in documentation](loss_d_fine.py_docs.md)

### `dis_right`

Occurrences: 2

Context: ...ne     ):         dis_left = label.long()         dis_right = dis_left + 1          loss = F.cross_entropy(pr...

[View in documentation](loss_d_fine.py_docs.md)

### `dn_auxiliary_outputs`

Occurrences: 3

Context: ....clamp(min=0, max=1)])             )              dn_auxiliary_outputs = _set_aux_loss2(                 dn_out_class.tr...

[View in documentation](loss_d_fine.py_docs.md)

### `dn_num_split`

Occurrences: 4

Context: ...coord.clamp(min=0, max=1), denoising_meta_values["dn_num_split"], dim=2             )             dn_out_class, ...

[View in documentation](loss_d_fine.py_docs.md)

### `dn_out_class`

Occurrences: 3

Context: ...["dn_num_split"], dim=2             )             dn_out_class, outputs_class = torch.split(outputs_class, denoi...

[View in documentation](loss_d_fine.py_docs.md)

### `dn_out_coord`

Occurrences: 2

Context: ...if denoising_meta_values is not None:             dn_out_coord, outputs_coord = torch.split(                 out...

[View in documentation](loss_d_fine.py_docs.md)

### `dn_out_corners`

Occurrences: 3

Context: ...g_meta_values["dn_num_split"], dim=2)             dn_out_corners, out_corners = torch.split(predicted_corners, den...

[View in documentation](loss_d_fine.py_docs.md)

### `dn_out_refs`

Occurrences: 2

Context: ...g_meta_values["dn_num_split"], dim=2)             dn_out_refs, out_refs = torch.split(initial_reference_points,...

[View in documentation](loss_d_fine.py_docs.md)

### `enc_topk_bboxes`

Occurrences: 2

Context: ...outputs_coord=None,     enc_topk_logits=None,     enc_topk_bboxes=None,     denoising_meta_values=None,     predict...

[View in documentation](loss_d_fine.py_docs.md)

### `enc_topk_logits`

Occurrences: 2

Context: ...  outputs_class=None,     outputs_coord=None,     enc_topk_logits=None,     enc_topk_bboxes=None,     denoising_met...

[View in documentation](loss_d_fine.py_docs.md)

### `eos_coef`

Occurrences: 1

Context: ...ter gamma used to compute the focal loss.         eos_coef (`float`):             Relative classification we...

[View in documentation](loss_d_fine.py_docs.md)

### `fgl_targets`

Occurrences: 2

Context: ...       with torch.no_grad():                 self.fgl_targets = bbox2distance(                     ref_points, ...

[View in documentation](loss_d_fine.py_docs.md)

### `four_lens`

Occurrences: 6

Context: ....., 3] / reg_scale + 1e-16) - 0.5 * reg_scale     four_lens = torch.stack([left, top, right, bottom], -1)    ...

[View in documentation](loss_d_fine.py_docs.md)

### `function_values`

Occurrences: 4

Context: ... shape (N, ).     """     gt = gt.reshape(-1)     function_values = weighting_function(max_num_bins, up, reg_scale)...

[View in documentation](loss_d_fine.py_docs.md)

### `get_loss`

Occurrences: 2

Context: ...       List of all the losses to be applied. See `get_loss` for a list of all available losses.         alph...

[View in documentation](loss_d_fine.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...  if is_vision_available():     from transformers.image_transforms import center_to_corners_format   def _set_aux_lo...

[View in documentation](loss_d_fine.py_docs.md)

### `initial_reference_points`

Occurrences: 2

Context: ...meta_values=None,     predicted_corners=None,     initial_reference_points=None,     **kwargs, ):     criterion = DFineLoss(...

[View in documentation](loss_d_fine.py_docs.md)

### `invalid_idx_mask_neg`

Occurrences: 4

Context: ...x_mask]      # Invalid weights (out of range)     invalid_idx_mask_neg = indices < 0     weight_right[invalid_idx_mask_n...

[View in documentation](loss_d_fine.py_docs.md)

### `invalid_idx_mask_pos`

Occurrences: 4

Context: ... 1.0     indices[invalid_idx_mask_neg] = 0.0      invalid_idx_mask_pos = indices >= max_num_bins     weight_right[invali...

[View in documentation](loss_d_fine.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ort torch.nn.functional as F  from ..utils import is_vision_available from .loss_for_object_detection import box_iou fr...

[View in documentation](loss_d_fine.py_docs.md)

### `left_diffs`

Occurrences: 3

Context: ..._values = function_values[valid_indices + 1]      left_diffs = torch.abs(gt[valid_idx_mask] - left_values)    ...

[View in documentation](loss_d_fine.py_docs.md)

### `left_values`

Occurrences: 4

Context: ...upper_bound1 + 1) ** (2 / (max_num_bins - 2))     left_values = [-((step) ** i) + 1 for i in range(max_num_bins...

[View in documentation](loss_d_fine.py_docs.md)

### `log_softmax`

Occurrences: 1

Context: ...(reduction="none")(                             F.log_softmax(pred_corners / T, dim=1),                        ...

[View in documentation](loss_d_fine.py_docs.md)

### `loss_bbox`

Occurrences: 1

Context: ... "loss_vfl": config.weight_loss_vfl,             "loss_bbox": config.weight_loss_bbox,             "loss_giou...

[View in documentation](loss_d_fine.py_docs.md)

### `loss_boxes`

Occurrences: 1

Context: ...ocal": self.loss_local,             "boxes": self.loss_boxes,             "focal": self.loss_labels_focal,    ...

[View in documentation](loss_d_fine.py_docs.md)

### `loss_cardinality`

Occurrences: 1

Context: ...     loss_map = {             "cardinality": self.loss_cardinality,             "local": self.loss_local,           ...

[View in documentation](loss_d_fine.py_docs.md)

### `loss_ddf`

Occurrences: 3

Context: ... "loss_fgl": config.weight_loss_fgl,             "loss_ddf": config.weight_loss_ddf,         }         self....

[View in documentation](loss_d_fine.py_docs.md)

### `loss_dict`

Occurrences: 3

Context: ...oising_meta_values"] = denoising_meta_values      loss_dict = criterion(outputs_loss, labels)      loss = sum...

[View in documentation](loss_d_fine.py_docs.md)

### `loss_fgl`

Occurrences: 2

Context: ...loss_giou": config.weight_loss_giou,             "loss_fgl": config.weight_loss_fgl,             "loss_ddf":...

[View in documentation](loss_d_fine.py_docs.md)

### `loss_for_object_detection`

Occurrences: 1

Context: ... F  from ..utils import is_vision_available from .loss_for_object_detection import box_iou from .loss_rt_detr import RTDetrHu...

[View in documentation](loss_d_fine.py_docs.md)

### `loss_giou`

Occurrences: 1

Context: ...loss_bbox": config.weight_loss_bbox,             "loss_giou": config.weight_loss_giou,             "loss_fgl"...

[View in documentation](loss_d_fine.py_docs.md)

### `loss_labels_focal`

Occurrences: 1

Context: ...oxes": self.loss_boxes,             "focal": self.loss_labels_focal,             "vfl": self.loss_labels_vfl,        ...

[View in documentation](loss_d_fine.py_docs.md)

### `loss_labels_vfl`

Occurrences: 1

Context: ...: self.loss_labels_focal,             "vfl": self.loss_labels_vfl,         }         if loss not in loss_map:      ...

[View in documentation](loss_d_fine.py_docs.md)

### `loss_local`

Occurrences: 2

Context: ...  loss = loss.sum()          return loss      def loss_local(self, outputs, targets, indices, num_boxes, T=5):...

[View in documentation](loss_d_fine.py_docs.md)

### `loss_map`

Occurrences: 3

Context: ...s, outputs, targets, indices, num_boxes):         loss_map = {             "cardinality": self.loss_cardinal...

[View in documentation](loss_d_fine.py_docs.md)

### `loss_match_local`

Occurrences: 3

Context: ...at(1, 1, 4).reshape(-1).detach()                  loss_match_local = (                     weight_targets_local     ...

[View in documentation](loss_d_fine.py_docs.md)

### `loss_rt_detr`

Occurrences: 1

Context: ...m .loss_for_object_detection import box_iou from .loss_rt_detr import RTDetrHungarianMatcher, RTDetrLoss   if is...

[View in documentation](loss_d_fine.py_docs.md)

### `loss_vfl`

Occurrences: 1

Context: ...um_bins         self.weight_dict = {             "loss_vfl": config.weight_loss_vfl,             "loss_bbox"...

[View in documentation](loss_d_fine.py_docs.md)

### `max_num_bins`

Occurrences: 24

Context: ...ners, outputs_ref)     ]   def weighting_function(max_num_bins: int, up: torch.Tensor, reg_scale: int) -> torch....

[View in documentation](loss_d_fine.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...ref_points"][idx].detach()             with torch.no_grad():                 self.fgl_targets = bbox2distan...

[View in documentation](loss_d_fine.py_docs.md)

### `num_boxes`

Occurrences: 4

Context: ...  def loss_local(self, outputs, targets, indices, num_boxes, T=5):         """Compute Fine-Grained Localizati...

[View in documentation](loss_d_fine.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ...weight applied to the no-object category.         num_classes (`int`):             Number of object categories,...

[View in documentation](loss_d_fine.py_docs.md)

### `num_neg`

Occurrences: 3

Context: ...uld be refined                 self.num_pos, self.num_neg = (                     (mask.sum() * batch_scale...

[View in documentation](loss_d_fine.py_docs.md)

### `num_pos`

Occurrences: 3

Context: ...e[0]  # it should be refined                 self.num_pos, self.num_neg = (                     (mask.sum()...

[View in documentation](loss_d_fine.py_docs.md)

### `out_corners`

Occurrences: 3

Context: ...n_num_split"], dim=2)             dn_out_corners, out_corners = torch.split(predicted_corners, denoising_meta_v...

[View in documentation](loss_d_fine.py_docs.md)

### `out_refs`

Occurrences: 2

Context: ...["dn_num_split"], dim=2)             dn_out_refs, out_refs = torch.split(initial_reference_points, denoising...

[View in documentation](loss_d_fine.py_docs.md)

### `outputs_class`

Occurrences: 9

Context: ...port center_to_corners_format   def _set_aux_loss(outputs_class, outputs_coord):     return [{"logits": a, "pred_...

[View in documentation](loss_d_fine.py_docs.md)

### `outputs_coord`

Occurrences: 8

Context: ...corners_format   def _set_aux_loss(outputs_class, outputs_coord):     return [{"logits": a, "pred_boxes": b} for ...

[View in documentation](loss_d_fine.py_docs.md)

### `outputs_corners`

Occurrences: 2

Context: ..._set_aux_loss2(     outputs_class, outputs_coord, outputs_corners, outputs_ref, teacher_corners=None, teacher_logit...

[View in documentation](loss_d_fine.py_docs.md)

### `outputs_loss`

Occurrences: 8

Context: ...mpute the losses, based on outputs and labels     outputs_loss = {}     outputs_loss["logits"] = logits     outp...

[View in documentation](loss_d_fine.py_docs.md)

### `outputs_ref`

Occurrences: 2

Context: ...   outputs_class, outputs_coord, outputs_corners, outputs_ref, teacher_corners=None, teacher_logits=None ):    ...

[View in documentation](loss_d_fine.py_docs.md)

### `pred_boxes`

Occurrences: 7

Context: ...class, outputs_coord):     return [{"logits": a, "pred_boxes": b} for a, b in zip(outputs_class, outputs_coord...

[View in documentation](loss_d_fine.py_docs.md)

### `pred_corners`

Occurrences: 10

Context: ...ts": a,             "pred_boxes": b,             "pred_corners": c,             "ref_points": d,             "te...

[View in documentation](loss_d_fine.py_docs.md)

### `predicted_corners`

Occurrences: 2

Context: ..._bboxes=None,     denoising_meta_values=None,     predicted_corners=None,     initial_reference_points=None,     **kw...

[View in documentation](loss_d_fine.py_docs.md)

### `ref_points`

Occurrences: 4

Context: ...": b,             "pred_corners": c,             "ref_points": d,             "teacher_corners": teacher_corne...

[View in documentation](loss_d_fine.py_docs.md)

### `reg_scale`

Occurrences: 23

Context: ...ing_function(max_num_bins: int, up: torch.Tensor, reg_scale: int) -> torch.Tensor:     """     Generates the ...

[View in documentation](loss_d_fine.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...self.up = nn.Parameter(torch.tensor([config.up]), requires_grad=False)      def unimodal_distribution_focal_loss(...

[View in documentation](loss_d_fine.py_docs.md)

### `reshape_as`

Occurrences: 1

Context: ...                 weight_targets_local[idx] = ious.reshape_as(weight_targets_local[idx]).to(weight_targets_loca...

[View in documentation](loss_d_fine.py_docs.md)

### `right_diffs`

Occurrences: 2

Context: ...= torch.abs(gt[valid_idx_mask] - left_values)     right_diffs = torch.abs(right_values - gt[valid_idx_mask])   ...

[View in documentation](loss_d_fine.py_docs.md)

### `right_values`

Occurrences: 4

Context: ...for i in range(max_num_bins // 2 - 1, 0, -1)]     right_values = [(step) ** i - 1 for i in range(1, max_num_bins...

[View in documentation](loss_d_fine.py_docs.md)

### `target_boxes`

Occurrences: 3

Context: ...._get_source_permutation_idx(indices)             target_boxes = torch.cat([t["boxes"][i] for t, (_, i) in zip(t...

[View in documentation](loss_d_fine.py_docs.md)

### `target_corners`

Occurrences: 5

Context: ...          self.up,                 )              target_corners, weight_right, weight_left = self.fgl_targets    ...

[View in documentation](loss_d_fine.py_docs.md)

### `teacher_corners`

Occurrences: 4

Context: ...ass, outputs_coord, outputs_corners, outputs_ref, teacher_corners=None, teacher_logits=None ):     return [        ...

[View in documentation](loss_d_fine.py_docs.md)

### `teacher_logits`

Occurrences: 4

Context: ...tputs_corners, outputs_ref, teacher_corners=None, teacher_logits=None ):     return [         {             "logit...

[View in documentation](loss_d_fine.py_docs.md)

### `torch`

Occurrences: 26

Context: ...ons and # limitations under the License.   import torch import torch.nn as nn import torch.nn.functional ...

[View in documentation](loss_d_fine.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...itations under the License.   import torch import torch.nn as nn import torch.nn.functional as F  from ..uti...

[View in documentation](loss_d_fine.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...ense.   import torch import torch.nn as nn import torch.nn.functional as F  from ..utils import is_vision_available fro...

[View in documentation](loss_d_fine.py_docs.md)

### `transformers.image_transforms`

Occurrences: 1

Context: ..., RTDetrLoss   if is_vision_available():     from transformers.image_transforms import center_to_corners_format   def _set_aux_lo...

[View in documentation](loss_d_fine.py_docs.md)

### `translate_gt`

Occurrences: 2

Context: ...es = torch.cat(values, 0)     return values   def translate_gt(gt: torch.Tensor, max_num_bins: int, reg_scale: i...

[View in documentation](loss_d_fine.py_docs.md)

### `unimodal_distribution_focal_loss`

Occurrences: 2

Context: ...ensor([config.up]), requires_grad=False)      def unimodal_distribution_focal_loss(         self, pred, label, weight_right, weight_...

[View in documentation](loss_d_fine.py_docs.md)

### `valid_idx_mask`

Occurrences: 7

Context: ...     weight_left = torch.zeros_like(indices)      valid_idx_mask = (indices >= 0) & (indices < max_num_bins)     v...

[View in documentation](loss_d_fine.py_docs.md)

### `valid_indices`

Occurrences: 3

Context: ...k = (indices >= 0) & (indices < max_num_bins)     valid_indices = indices[valid_idx_mask].long()      # Obtain di...

[View in documentation](loss_d_fine.py_docs.md)

### `weight_dict`

Occurrences: 2

Context: ...a matching between targets and proposals.         weight_dict (`Dict`):             Dictionary relating each lo...

[View in documentation](loss_d_fine.py_docs.md)

### `weight_left`

Occurrences: 12

Context: ...gned to the right bin, shape (N, ).             - weight_left (Tensor): Weight assigned to the left bin, shape ...

[View in documentation](loss_d_fine.py_docs.md)

### `weight_loss_bbox`

Occurrences: 2

Context: ...d in DFineConf as             `weight_loss_vfl`, `weight_loss_bbox`, `weight_loss_giou`, `weight_loss_fgl`, `weight_...

[View in documentation](loss_d_fine.py_docs.md)

### `weight_loss_ddf`

Occurrences: 2

Context: ...ss_bbox`, `weight_loss_giou`, `weight_loss_fgl`, `weight_loss_ddf`         losses (`list[str]`):             List o...

[View in documentation](loss_d_fine.py_docs.md)

### `weight_loss_fgl`

Occurrences: 2

Context: ...ss_vfl`, `weight_loss_bbox`, `weight_loss_giou`, `weight_loss_fgl`, `weight_loss_ddf`         losses (`list[str]`):...

[View in documentation](loss_d_fine.py_docs.md)

### `weight_loss_giou`

Occurrences: 2

Context: ...          `weight_loss_vfl`, `weight_loss_bbox`, `weight_loss_giou`, `weight_loss_fgl`, `weight_loss_ddf`         lo...

[View in documentation](loss_d_fine.py_docs.md)

### `weight_loss_vfl`

Occurrences: 2

Context: ...osses are configured in DFineConf as             `weight_loss_vfl`, `weight_loss_bbox`, `weight_loss_giou`, `weight...

[View in documentation](loss_d_fine.py_docs.md)

### `weight_right`

Occurrences: 13

Context: ...sest to each GT value, shape (N, ).             - weight_right (Tensor): Weight assigned to the right bin, shape...

[View in documentation](loss_d_fine.py_docs.md)

### `weight_targets`

Occurrences: 2

Context: ...    0                 ]             )             weight_targets = ious.unsqueeze(-1).repeat(1, 1, 4).reshape(-1)....

[View in documentation](loss_d_fine.py_docs.md)

### `weight_targets_local`

Occurrences: 8

Context: ...rners.sum() * 0             else:                 weight_targets_local = outputs["teacher_logits"].sigmoid().max(dim=-1)...

[View in documentation](loss_d_fine.py_docs.md)

### `weighting_function`

Occurrences: 2

Context: ..._coord, outputs_corners, outputs_ref)     ]   def weighting_function(max_num_bins: int, up: torch.Tensor, reg_scale: i...

[View in documentation](loss_d_fine.py_docs.md)

### `zeros_like`

Occurrences: 4

Context: ...  values = [-upper_bound2] + left_values + [torch.zeros_like(up[0][None])] + right_values + [upper_bound2]    ...

[View in documentation](loss_d_fine.py_docs.md)

