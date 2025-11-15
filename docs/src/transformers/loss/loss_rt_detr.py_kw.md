# Keywords: loss_rt_detr.py

**File**: `src/transformers/loss/loss_rt_detr.py`
**Keywords extracted**: 141

---

## Keyword Index

### `DetrHungarianMatcher`

Occurrences: 1

Context: ...vise class and box).      Args:         matcher (`DetrHungarianMatcher`):             Module able to compute a matching ...

[View in documentation](loss_rt_detr.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](loss_rt_detr.py_docs.md)

### `KeyError`

Occurrences: 6

Context: ...if "pred_boxes" not in outputs:             raise KeyError("No predicted boxes found in outputs")         if...

[View in documentation](loss_rt_detr.py_docs.md)

### `RTDetrForObjectDetectionLoss`

Occurrences: 1

Context: ...osses.update(l_dict)          return losses   def RTDetrForObjectDetectionLoss(     logits,     labels,     device,     pred_box...

[View in documentation](loss_rt_detr.py_docs.md)

### `RTDetrHungarianMatcher`

Occurrences: 2

Context: ..., b in zip(outputs_class, outputs_coord)]   class RTDetrHungarianMatcher(nn.Module):     """This class computes an assignm...

[View in documentation](loss_rt_detr.py_docs.md)

### `RTDetrLoss`

Occurrences: 2

Context: ... dtype=torch.int64)) for i, j in indices]   class RTDetrLoss(nn.Module):     """     This class computes the l...

[View in documentation](loss_rt_detr.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...ox_cost == self.giou_cost == 0:             raise ValueError("All costs of the Matcher can't be 0")      @torc...

[View in documentation](loss_rt_detr.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...gs:         config: RTDetrConfig     """      def __init__(self, config):         super().__init__()        ...

[View in documentation](loss_rt_detr.py_docs.md)

### `_get_source_permutation_idx`

Occurrences: 7

Context: ...cted logits found in outputs")         idx = self._get_source_permutation_idx(indices)          src_boxes = outputs["pred_boxes...

[View in documentation](loss_rt_detr.py_docs.md)

### `_get_target_permutation_idx`

Occurrences: 2

Context: ...ermutation_idx(indices)         target_idx = self._get_target_permutation_idx(indices)         source_masks = outputs["pred_mas...

[View in documentation](loss_rt_detr.py_docs.md)

### `_set_aux_loss`

Occurrences: 4

Context: ...not slicing the last element like in DETR one def _set_aux_loss(outputs_class, outputs_coord):     return [{"logi...

[View in documentation](loss_rt_detr.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...], size=target_masks.shape[-2:], mode="bilinear", align_corners=False         )         source_masks = source_mas...

[View in documentation](loss_rt_detr.py_docs.md)

### `as_tensor`

Occurrences: 4

Context: ...matrix.split(sizes, -1))]          return [(torch.as_tensor(i, dtype=torch.int64), torch.as_tensor(j, dtype=t...

[View in documentation](loss_rt_detr.py_docs.md)

### `auxiliary_loss`

Occurrences: 1

Context: ...uts_loss["pred_boxes"] = pred_boxes     if config.auxiliary_loss:         if denoising_meta_values is not None:   ...

[View in documentation](loss_rt_detr.py_docs.md)

### `auxiliary_outputs`

Occurrences: 14

Context: ...thout_aux = {k: v for k, v in outputs.items() if "auxiliary_outputs" not in k}          # Retrieve the matching betwe...

[View in documentation](loss_rt_detr.py_docs.md)

### `batch_idx`

Occurrences: 4

Context: ...  # permute predictions following indices         batch_idx = torch.cat([torch.full_like(source, i) for i, (s...

[View in documentation](loss_rt_detr.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ...ntries:                  "logits": Tensor of dim [batch_size, num_queries, num_classes] with the classificatio...

[View in documentation](loss_rt_detr.py_docs.md)

### `bbox_cost`

Occurrences: 5

Context: ...ass_cost = config.matcher_class_cost         self.bbox_cost = config.matcher_bbox_cost         self.giou_cost...

[View in documentation](loss_rt_detr.py_docs.md)

### `binary_cross_entropy_with_logits`

Occurrences: 2

Context: ...) * (1 - target) + target_score          loss = F.binary_cross_entropy_with_logits(src_logits, target_score, weight=weight, reductio...

[View in documentation](loss_rt_detr.py_docs.md)

### `box_iou`

Occurrences: 2

Context: ...ends from .loss_for_object_detection import (     box_iou,     dice_loss,     generalized_box_iou,     nest...

[View in documentation](loss_rt_detr.py_docs.md)

### `card_err`

Occurrences: 2

Context: ...rgmax(-1) != logits.shape[-1] - 1).sum(1)         card_err = nn.functional.l1_loss(card_pred.float(), target...

[View in documentation](loss_rt_detr.py_docs.md)

### `card_pred`

Occurrences: 2

Context: ...NOT "no-object" (which is the last class)         card_pred = (logits.argmax(-1) != logits.shape[-1] - 1).sum...

[View in documentation](loss_rt_detr.py_docs.md)

### `cardinality_error`

Occurrences: 1

Context: ...oat(), target_lengths.float())         losses = {"cardinality_error": card_err}         return losses      def loss_b...

[View in documentation](loss_rt_detr.py_docs.md)

### `center_to_corners_format`

Occurrences: 7

Context: ...():     from transformers.image_transforms import center_to_corners_format   # different for RT-DETR: not slicing the last e...

[View in documentation](loss_rt_detr.py_docs.md)

### `center_x`

Occurrences: 1

Context: ... The target boxes are expected in         format (center_x, center_y, w, h), normalized by the image size.  ...

[View in documentation](loss_rt_detr.py_docs.md)

### `center_y`

Occurrences: 1

Context: ...t boxes are expected in         format (center_x, center_y, w, h), normalized by the image size.         """...

[View in documentation](loss_rt_detr.py_docs.md)

### `class_cost`

Occurrences: 6

Context: ... requires_backends(self, ["scipy"])          self.class_cost = config.matcher_class_cost         self.bbox_cos...

[View in documentation](loss_rt_detr.py_docs.md)

### `class_labels`

Occurrences: 11

Context: ...ch target is a dict containing:                  "class_labels": Tensor of dim [num_target_boxes] (where num_tar...

[View in documentation](loss_rt_detr.py_docs.md)

### `class_weight`

Occurrences: 1

Context: ...(src_logits.transpose(1, 2), target_classes, self.class_weight)         losses = {"loss_ce": loss_ce}         re...

[View in documentation](loss_rt_detr.py_docs.md)

### `computes`

Occurrences: 2

Context: ...etrHungarianMatcher(nn.Module):     """This class computes an assignment between the targets and the predict...

[View in documentation](loss_rt_detr.py_docs.md)

### `cost_matrix`

Occurrences: 4

Context: ...)         # Compute the final cost matrix         cost_matrix = self.bbox_cost * bbox_cost + self.class_cost * ...

[View in documentation](loss_rt_detr.py_docs.md)

### `cross_entropy`

Occurrences: 1

Context: ...x] = target_classes_original          loss_ce = F.cross_entropy(src_logits.transpose(1, 2), target_classes, self....

[View in documentation](loss_rt_detr.py_docs.md)

### `denoising_meta_values`

Occurrences: 12

Context: ...dn_auxiliary_outputs" in outputs:             if "denoising_meta_values" not in outputs:                 raise ValueError...

[View in documentation](loss_rt_detr.py_docs.md)

### `dice_loss`

Occurrences: 2

Context: ...ss_for_object_detection import (     box_iou,     dice_loss,     generalized_box_iou,     nested_tensor_from_...

[View in documentation](loss_rt_detr.py_docs.md)

### `dn_auxiliary_outputs`

Occurrences: 3

Context: ...e of cdn auxiliary losses. For rtdetr         if "dn_auxiliary_outputs" in outputs:             if "denoising_meta_value...

[View in documentation](loss_rt_detr.py_docs.md)

### `dn_match_indices`

Occurrences: 4

Context: ...vice = targets[0]["class_labels"].device          dn_match_indices = []         for i, num_gt in enumerate(num_gts):...

[View in documentation](loss_rt_detr.py_docs.md)

### `dn_meta`

Occurrences: 3

Context: ...    @staticmethod     def get_cdn_matched_indices(dn_meta, targets):         dn_positive_idx, dn_num_group ...

[View in documentation](loss_rt_detr.py_docs.md)

### `dn_num_group`

Occurrences: 4

Context: ...dices(dn_meta, targets):         dn_positive_idx, dn_num_group = dn_meta["dn_positive_idx"], dn_meta["dn_num_gro...

[View in documentation](loss_rt_detr.py_docs.md)

### `dn_num_split`

Occurrences: 2

Context: ...torch.split(outputs_coord, denoising_meta_values["dn_num_split"], dim=2)             dn_out_class, outputs_class...

[View in documentation](loss_rt_detr.py_docs.md)

### `dn_out_class`

Occurrences: 2

Context: ...g_meta_values["dn_num_split"], dim=2)             dn_out_class, outputs_class = torch.split(outputs_class, denoi...

[View in documentation](loss_rt_detr.py_docs.md)

### `dn_out_coord`

Occurrences: 2

Context: ...if denoising_meta_values is not None:             dn_out_coord, outputs_coord = torch.split(outputs_coord, denoi...

[View in documentation](loss_rt_detr.py_docs.md)

### `dn_positive_idx`

Occurrences: 4

Context: ...et_cdn_matched_indices(dn_meta, targets):         dn_positive_idx, dn_num_group = dn_meta["dn_positive_idx"], dn_me...

[View in documentation](loss_rt_detr.py_docs.md)

### `else`

Occurrences: 2

Context: ...ss_cost = pos_cost_class - neg_cost_class         else:             out_prob = outputs["logits"].flatten...

[View in documentation](loss_rt_detr.py_docs.md)

### `empty_weight`

Occurrences: 4

Context: ...   self.eos_coef = config.eos_coefficient         empty_weight = torch.ones(config.num_labels + 1)         empty...

[View in documentation](loss_rt_detr.py_docs.md)

### `enc_topk_bboxes`

Occurrences: 2

Context: ...outputs_coord=None,     enc_topk_logits=None,     enc_topk_bboxes=None,     denoising_meta_values=None,     **kwarg...

[View in documentation](loss_rt_detr.py_docs.md)

### `enc_topk_logits`

Occurrences: 2

Context: ...  outputs_class=None,     outputs_coord=None,     enc_topk_logits=None,     enc_topk_bboxes=None,     denoising_met...

[View in documentation](loss_rt_detr.py_docs.md)

### `eos_coef`

Occurrences: 3

Context: ...ter gamma used to compute the focal loss.         eos_coef (`float`):             Relative classification we...

[View in documentation](loss_rt_detr.py_docs.md)

### `eos_coefficient`

Occurrences: 1

Context: ...= ["vfl", "boxes"]         self.eos_coef = config.eos_coefficient         empty_weight = torch.ones(config.num_labe...

[View in documentation](loss_rt_detr.py_docs.md)

### `focal_loss_alpha`

Occurrences: 1

Context: ...eight", empty_weight)         self.alpha = config.focal_loss_alpha         self.gamma = config.focal_loss_gamma     ...

[View in documentation](loss_rt_detr.py_docs.md)

### `focal_loss_gamma`

Occurrences: 1

Context: ...nfig.focal_loss_alpha         self.gamma = config.focal_loss_gamma      def loss_labels_vfl(self, outputs, targets, ...

[View in documentation](loss_rt_detr.py_docs.md)

### `forward`

Occurrences: 2

Context: ...atcher can't be 0")      @torch.no_grad()     def forward(self, outputs, targets):         """Performs the ...

[View in documentation](loss_rt_detr.py_docs.md)

### `full_like`

Occurrences: 2

Context: ...wing indices         batch_idx = torch.cat([torch.full_like(source, i) for i, (source, _) in enumerate(indice...

[View in documentation](loss_rt_detr.py_docs.md)

### `generalized_box_iou`

Occurrences: 3

Context: ...etection import (     box_iou,     dice_loss,     generalized_box_iou,     nested_tensor_from_tensor_list,     sigmoid_...

[View in documentation](loss_rt_detr.py_docs.md)

### `get_cdn_matched_indices`

Occurrences: 2

Context: ...s, indices, num_boxes)      @staticmethod     def get_cdn_matched_indices(dn_meta, targets):         dn_positive_idx, dn_nu...

[View in documentation](loss_rt_detr.py_docs.md)

### `get_loss`

Occurrences: 5

Context: ...       List of all the losses to be applied. See `get_loss` for a list of all available losses.         alph...

[View in documentation](loss_rt_detr.py_docs.md)

### `giou_cost`

Occurrences: 5

Context: ...bbox_cost = config.matcher_bbox_cost         self.giou_cost = config.matcher_giou_cost          self.use_foca...

[View in documentation](loss_rt_detr.py_docs.md)

### `gt_idx`

Occurrences: 5

Context: ..._gts):             if num_gt > 0:                 gt_idx = torch.arange(num_gt, dtype=torch.int64, device=...

[View in documentation](loss_rt_detr.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...  if is_vision_available():     from transformers.image_transforms import center_to_corners_format   # different for...

[View in documentation](loss_rt_detr.py_docs.md)

### `index_i`

Occurrences: 3

Context: ... A list of size batch_size, containing tuples of (index_i, index_j) where:                 - index_i is the...

[View in documentation](loss_rt_detr.py_docs.md)

### `index_j`

Occurrences: 3

Context: ...f size batch_size, containing tuples of (index_i, index_j) where:                 - index_i is the indices ...

[View in documentation](loss_rt_detr.py_docs.md)

### `is_scipy_available`

Occurrences: 2

Context: ...ort torch.nn.functional as F  from ..utils import is_scipy_available, is_vision_available, requires_backends from .los...

[View in documentation](loss_rt_detr.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...nal as F  from ..utils import is_scipy_available, is_vision_available, requires_backends from .loss_for_object_detectio...

[View in documentation](loss_rt_detr.py_docs.md)

### `l_dict`

Occurrences: 19

Context: ...= {}         for loss in self.losses:             l_dict = self.get_loss(loss, outputs, targets, indices, ...

[View in documentation](loss_rt_detr.py_docs.md)

### `labels`

Occurrences: 6

Context: ...      objects in the target) containing the class labels                  "boxes": Tensor of dim [num_targ...

[View in documentation](loss_rt_detr.py_docs.md)

### `linear_sum_assignment`

Occurrences: 2

Context: ...scipy_available():     from scipy.optimize import linear_sum_assignment   if is_vision_available():     from transformers...

[View in documentation](loss_rt_detr.py_docs.md)

### `loss_bbox`

Occurrences: 4

Context: ... "loss_vfl": config.weight_loss_vfl,             "loss_bbox": config.weight_loss_bbox,             "loss_giou...

[View in documentation](loss_rt_detr.py_docs.md)

### `loss_bce`

Occurrences: 1

Context: ... src_logits.shape[1] / num_boxes         return {"loss_bce": loss}      def _get_source_permutation_idx(self...

[View in documentation](loss_rt_detr.py_docs.md)

### `loss_boxes`

Occurrences: 2

Context: ..._error": card_err}         return losses      def loss_boxes(self, outputs, targets, indices, num_boxes):     ...

[View in documentation](loss_rt_detr.py_docs.md)

### `loss_cardinality`

Occurrences: 2

Context: ...      return losses      @torch.no_grad()     def loss_cardinality(self, outputs, targets, indices, num_boxes):     ...

[View in documentation](loss_rt_detr.py_docs.md)

### `loss_ce`

Occurrences: 3

Context: ...t_classes[idx] = target_classes_original          loss_ce = F.cross_entropy(src_logits.transpose(1, 2), tar...

[View in documentation](loss_rt_detr.py_docs.md)

### `loss_dice`

Occurrences: 1

Context: ...rce_masks, target_masks, num_boxes),             "loss_dice": dice_loss(source_masks, target_masks, num_boxes...

[View in documentation](loss_rt_detr.py_docs.md)

### `loss_dict`

Occurrences: 3

Context: ...oising_meta_values"] = denoising_meta_values      loss_dict = criterion(outputs_loss, labels)      loss = sum...

[View in documentation](loss_rt_detr.py_docs.md)

### `loss_focal`

Occurrences: 1

Context: ... src_logits.shape[1] / num_boxes         return {"loss_focal": loss}      def get_loss(self, loss, outputs, ta...

[View in documentation](loss_rt_detr.py_docs.md)

### `loss_for_object_detection`

Occurrences: 1

Context: ...ble, is_vision_available, requires_backends from .loss_for_object_detection import (     box_iou,     dice_loss,     generali...

[View in documentation](loss_rt_detr.py_docs.md)

### `loss_giou`

Occurrences: 4

Context: ...loss_bbox": config.weight_loss_bbox,             "loss_giou": config.weight_loss_giou,         }         self...

[View in documentation](loss_rt_detr.py_docs.md)

### `loss_labels`

Occurrences: 2

Context: ..._boxes         return {"loss_vfl": loss}      def loss_labels(self, outputs, targets, indices, num_boxes, log=T...

[View in documentation](loss_rt_detr.py_docs.md)

### `loss_labels_bce`

Occurrences: 2

Context: ..._boxes),         }         return losses      def loss_labels_bce(self, outputs, targets, indices, num_boxes, log=T...

[View in documentation](loss_rt_detr.py_docs.md)

### `loss_labels_focal`

Occurrences: 2

Context: ...s])         return batch_idx, target_idx      def loss_labels_focal(self, outputs, targets, indices, num_boxes, log=T...

[View in documentation](loss_rt_detr.py_docs.md)

### `loss_labels_vfl`

Occurrences: 2

Context: ...    self.gamma = config.focal_loss_gamma      def loss_labels_vfl(self, outputs, targets, indices, num_boxes, log=T...

[View in documentation](loss_rt_detr.py_docs.md)

### `loss_map`

Occurrences: 3

Context: ...s, outputs, targets, indices, num_boxes):         loss_map = {             "labels": self.loss_labels,      ...

[View in documentation](loss_rt_detr.py_docs.md)

### `loss_mask`

Occurrences: 1

Context: ...urce_masks.shape)         losses = {             "loss_mask": sigmoid_focal_loss(source_masks, target_masks, ...

[View in documentation](loss_rt_detr.py_docs.md)

### `loss_masks`

Occurrences: 2

Context: ....sum() / num_boxes         return losses      def loss_masks(self, outputs, targets, indices, num_boxes):     ...

[View in documentation](loss_rt_detr.py_docs.md)

### `loss_vfl`

Occurrences: 2

Context: ..._labels         self.weight_dict = {             "loss_vfl": config.weight_loss_vfl,             "loss_bbox"...

[View in documentation](loss_rt_detr.py_docs.md)

### `matcher_alpha`

Occurrences: 1

Context: ...config.use_focal_loss         self.alpha = config.matcher_alpha         self.gamma = config.matcher_gamma        ...

[View in documentation](loss_rt_detr.py_docs.md)

### `matcher_bbox_cost`

Occurrences: 1

Context: ...atcher_class_cost         self.bbox_cost = config.matcher_bbox_cost         self.giou_cost = config.matcher_giou_cost...

[View in documentation](loss_rt_detr.py_docs.md)

### `matcher_class_cost`

Occurrences: 1

Context: ...elf, ["scipy"])          self.class_cost = config.matcher_class_cost         self.bbox_cost = config.matcher_bbox_cost...

[View in documentation](loss_rt_detr.py_docs.md)

### `matcher_gamma`

Occurrences: 1

Context: ... config.matcher_alpha         self.gamma = config.matcher_gamma          if self.class_cost == self.bbox_cost == ...

[View in documentation](loss_rt_detr.py_docs.md)

### `matcher_giou_cost`

Occurrences: 1

Context: ...matcher_bbox_cost         self.giou_cost = config.matcher_giou_cost          self.use_focal_loss = config.use_focal_l...

[View in documentation](loss_rt_detr.py_docs.md)

### `nb_target_boxes`

Occurrences: 3

Context: ...he key "class_labels" containing a tensor of dim [nb_target_boxes]         """         if "logits" not in outputs: ...

[View in documentation](loss_rt_detr.py_docs.md)

### `neg_cost_class`

Occurrences: 2

Context: ...   out_prob = out_prob[:, target_ids]             neg_cost_class = (1 - self.alpha) * (out_prob**self.gamma) * (-(...

[View in documentation](loss_rt_detr.py_docs.md)

### `nested_tensor_from_tensor_list`

Occurrences: 2

Context: ..._iou,     dice_loss,     generalized_box_iou,     nested_tensor_from_tensor_list,     sigmoid_focal_loss, )   if is_scipy_availabl...

[View in documentation](loss_rt_detr.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...All costs of the Matcher can't be 0")      @torch.no_grad()     def forward(self, outputs, targets):       ...

[View in documentation](loss_rt_detr.py_docs.md)

### `no_object`

Occurrences: 1

Context: ...efficiency reasons, the targets don't include the no_object. Because of this, in general, there are more     ...

[View in documentation](loss_rt_detr.py_docs.md)

### `num_boxes`

Occurrences: 26

Context: ... loss_labels_vfl(self, outputs, targets, indices, num_boxes, log=True):         if "pred_boxes" not in output...

[View in documentation](loss_rt_detr.py_docs.md)

### `num_classes`

Occurrences: 14

Context: ..."logits": Tensor of dim [batch_size, num_queries, num_classes] with the classification logits                  ...

[View in documentation](loss_rt_detr.py_docs.md)

### `num_gt`

Occurrences: 3

Context: ...ice          dn_match_indices = []         for i, num_gt in enumerate(num_gts):             if num_gt > 0:...

[View in documentation](loss_rt_detr.py_docs.md)

### `num_gts`

Occurrences: 2

Context: ...n_positive_idx"], dn_meta["dn_num_group"]         num_gts = [len(t["class_labels"]) for t in targets]      ...

[View in documentation](loss_rt_detr.py_docs.md)

### `num_labels`

Occurrences: 2

Context: ...Matcher(config)         self.num_classes = config.num_labels         self.weight_dict = {             "loss_vf...

[View in documentation](loss_rt_detr.py_docs.md)

### `num_queries`

Occurrences: 7

Context: ...             "logits": Tensor of dim [batch_size, num_queries, num_classes] with the classification logits     ...

[View in documentation](loss_rt_detr.py_docs.md)

### `num_target_boxes`

Occurrences: 4

Context: ...:                  "class_labels": Tensor of dim [num_target_boxes] (where num_target_boxes is the number of ground-...

[View in documentation](loss_rt_detr.py_docs.md)

### `one_hot`

Occurrences: 3

Context: ...idx] = target_classes_original         target = F.one_hot(target_classes, num_classes=self.num_classes + 1)...

[View in documentation](loss_rt_detr.py_docs.md)

### `out_bbox`

Occurrences: 3

Context: ...n to compute the cost matrices in a batch         out_bbox = outputs["pred_boxes"].flatten(0, 1)  # [batch_s...

[View in documentation](loss_rt_detr.py_docs.md)

### `out_prob`

Occurrences: 9

Context: ...tted.         if self.use_focal_loss:             out_prob = F.sigmoid(outputs["logits"].flatten(0, 1))     ...

[View in documentation](loss_rt_detr.py_docs.md)

### `outputs_class`

Occurrences: 6

Context: ...e last element like in DETR one def _set_aux_loss(outputs_class, outputs_coord):     return [{"logits": a, "pred_...

[View in documentation](loss_rt_detr.py_docs.md)

### `outputs_coord`

Occurrences: 6

Context: ...like in DETR one def _set_aux_loss(outputs_class, outputs_coord):     return [{"logits": a, "pred_boxes": b} for ...

[View in documentation](loss_rt_detr.py_docs.md)

### `outputs_loss`

Occurrences: 8

Context: ...mpute the losses, based on outputs and labels     outputs_loss = {}     outputs_loss["logits"] = logits     outp...

[View in documentation](loss_rt_detr.py_docs.md)

### `outputs_without_aux`

Occurrences: 2

Context: ... applied, see each loss' doc.         """         outputs_without_aux = {k: v for k, v in outputs.items() if "auxiliary...

[View in documentation](loss_rt_detr.py_docs.md)

### `pos_cost_class`

Occurrences: 2

Context: ...mma) * (-(1 - out_prob + 1e-8).log())             pos_cost_class = self.alpha * ((1 - out_prob) ** self.gamma) * (...

[View in documentation](loss_rt_detr.py_docs.md)

### `pred_boxes`

Occurrences: 10

Context: ...class, outputs_coord):     return [{"logits": a, "pred_boxes": b} for a, b in zip(outputs_class, outputs_coord...

[View in documentation](loss_rt_detr.py_docs.md)

### `pred_masks`

Occurrences: 2

Context: ... [nb_target_boxes, h, w].         """         if "pred_masks" not in outputs:             raise KeyError("No p...

[View in documentation](loss_rt_detr.py_docs.md)

### `pred_score`

Occurrences: 2

Context: ...et_score_original.unsqueeze(-1) * target          pred_score = F.sigmoid(src_logits.detach())         weight =...

[View in documentation](loss_rt_detr.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...    empty_weight[-1] = self.eos_coef         self.register_buffer("empty_weight", empty_weight)         self.alpha ...

[View in documentation](loss_rt_detr.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...s import is_scipy_available, is_vision_available, requires_backends from .loss_for_object_detection import (     box_...

[View in documentation](loss_rt_detr.py_docs.md)

### `scipy.optimize`

Occurrences: 1

Context: ...focal_loss, )   if is_scipy_available():     from scipy.optimize import linear_sum_assignment   if is_vision_avail...

[View in documentation](loss_rt_detr.py_docs.md)

### `sigmoid_focal_loss`

Occurrences: 3

Context: ..._box_iou,     nested_tensor_from_tensor_list,     sigmoid_focal_loss, )   if is_scipy_available():     from scipy.opti...

[View in documentation](loss_rt_detr.py_docs.md)

### `source_idx`

Occurrences: 4

Context: ...r("No predicted masks found in outputs")          source_idx = self._get_source_permutation_idx(indices)      ...

[View in documentation](loss_rt_detr.py_docs.md)

### `source_masks`

Occurrences: 11

Context: ...self._get_target_permutation_idx(indices)         source_masks = outputs["pred_masks"]         source_masks = so...

[View in documentation](loss_rt_detr.py_docs.md)

### `src_boxes`

Occurrences: 5

Context: ...elf._get_source_permutation_idx(indices)          src_boxes = outputs["pred_boxes"][idx]         target_boxes...

[View in documentation](loss_rt_detr.py_docs.md)

### `src_logits`

Occurrences: 21

Context: ..._boxes))         ious = torch.diag(ious)          src_logits = outputs["logits"]         target_classes_origin...

[View in documentation](loss_rt_detr.py_docs.md)

### `target_bbox`

Occurrences: 3

Context: ...cat([v["class_labels"] for v in targets])         target_bbox = torch.cat([v["boxes"] for v in targets])       ...

[View in documentation](loss_rt_detr.py_docs.md)

### `target_boxes`

Occurrences: 5

Context: ...   src_boxes = outputs["pred_boxes"][idx]         target_boxes = torch.cat([_target["boxes"][i] for _target, (_,...

[View in documentation](loss_rt_detr.py_docs.md)

### `target_classes`

Occurrences: 13

Context: ...target, (_, i) in zip(targets, indices)])         target_classes = torch.full(             src_logits.shape[:2], s...

[View in documentation](loss_rt_detr.py_docs.md)

### `target_classes_original`

Occurrences: 8

Context: ...)          src_logits = outputs["logits"]         target_classes_original = torch.cat([_target["class_labels"][i] for _targ...

[View in documentation](loss_rt_detr.py_docs.md)

### `target_ids`

Occurrences: 3

Context: ...# Also concat the target labels and boxes         target_ids = torch.cat([v["class_labels"] for v in targets])...

[View in documentation](loss_rt_detr.py_docs.md)

### `target_idx`

Occurrences: 4

Context: ...self._get_source_permutation_idx(indices)         target_idx = self._get_target_permutation_idx(indices)      ...

[View in documentation](loss_rt_detr.py_docs.md)

### `target_lengths`

Occurrences: 2

Context: ...["logits"]         device = logits.device         target_lengths = torch.as_tensor([len(v["class_labels"]) for v i...

[View in documentation](loss_rt_detr.py_docs.md)

### `target_masks`

Occurrences: 12

Context: ...    masks = [t["masks"] for t in targets]         target_masks, valid = nested_tensor_from_tensor_list(masks).de...

[View in documentation](loss_rt_detr.py_docs.md)

### `target_score`

Occurrences: 3

Context: ...x] = ious.to(target_score_original.dtype)         target_score = target_score_original.unsqueeze(-1) * target   ...

[View in documentation](loss_rt_detr.py_docs.md)

### `target_score_original`

Occurrences: 4

Context: ..._classes=self.num_classes + 1)[..., :-1]          target_score_original = torch.zeros_like(target_classes, dtype=src_logi...

[View in documentation](loss_rt_detr.py_docs.md)

### `torch`

Occurrences: 48

Context: ...ions and # limitations under the License.  import torch import torch.nn as nn import torch.nn.functional ...

[View in documentation](loss_rt_detr.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...mitations under the License.  import torch import torch.nn as nn import torch.nn.functional as F  from ..uti...

[View in documentation](loss_rt_detr.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...cense.  import torch import torch.nn as nn import torch.nn.functional as F  from ..utils import is_scipy_available, is_...

[View in documentation](loss_rt_detr.py_docs.md)

### `transformers.image_transforms`

Occurrences: 1

Context: ...m_assignment   if is_vision_available():     from transformers.image_transforms import center_to_corners_format   # different for...

[View in documentation](loss_rt_detr.py_docs.md)

### `use_focal_loss`

Occurrences: 3

Context: ...iou_cost = config.matcher_giou_cost          self.use_focal_loss = config.use_focal_loss         self.alpha = conf...

[View in documentation](loss_rt_detr.py_docs.md)

### `weight_dict`

Occurrences: 8

Context: ...a matching between targets and proposals.         weight_dict (`Dict`):             Dictionary relating each lo...

[View in documentation](loss_rt_detr.py_docs.md)

### `weight_loss_bbox`

Occurrences: 2

Context: ... in RTDetrConf as             `weight_loss_vfl`, `weight_loss_bbox`, `weight_loss_giou`         losses (`list[str]`)...

[View in documentation](loss_rt_detr.py_docs.md)

### `weight_loss_giou`

Occurrences: 2

Context: ...          `weight_loss_vfl`, `weight_loss_bbox`, `weight_loss_giou`         losses (`list[str]`):             List o...

[View in documentation](loss_rt_detr.py_docs.md)

### `weight_loss_vfl`

Occurrences: 2

Context: ...sses are configured in RTDetrConf as             `weight_loss_vfl`, `weight_loss_bbox`, `weight_loss_giou`         ...

[View in documentation](loss_rt_detr.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...[..., :-1]          target_score_original = torch.zeros_like(target_classes, dtype=src_logits.dtype)         t...

[View in documentation](loss_rt_detr.py_docs.md)

