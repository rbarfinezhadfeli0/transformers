# Keywords: loss_grounding_dino.py

**File**: `src/transformers/loss/loss_grounding_dino.py`
**Keywords extracted**: 86

---

## Keyword Index

### `DeformableDetr`

Occurrences: 1

Context: ...ar_sum_assignment   # Similar to the one used in `DeformableDetr` but we reduce with sum and normalize by num_boxe...

[View in documentation](loss_grounding_dino.py_docs.md)

### `FloatTensor`

Occurrences: 2

Context: ...ers/1708.02002.      Args:         inputs (`torch.FloatTensor` of arbitrary shape):             The predictions...

[View in documentation](loss_grounding_dino.py_docs.md)

### `GroundingDinoForObjectDetection`

Occurrences: 1

Context: ...:     """     This class computes the losses for `GroundingDinoForObjectDetection`. The process happens in two steps: 1) we     com...

[View in documentation](loss_grounding_dino.py_docs.md)

### `GroundingDinoForObjectDetectionLoss`

Occurrences: 1

Context: ...{"loss_ce": loss_ce}          return losses   def GroundingDinoForObjectDetectionLoss(     logits,     labels,     device,     pred_box...

[View in documentation](loss_grounding_dino.py_docs.md)

### `GroundingDinoHungarianMatcher`

Occurrences: 3

Context: ...* loss      return loss.sum() / num_boxes   class GroundingDinoHungarianMatcher(HungarianMatcher):     @torch.no_grad()     def f...

[View in documentation](loss_grounding_dino.py_docs.md)

### `GroundingDinoImageLoss`

Occurrences: 2

Context: ... dtype=torch.int64)) for i, j in indices]   class GroundingDinoImageLoss(ImageLoss):     """     This class computes the l...

[View in documentation](loss_grounding_dino.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](loss_grounding_dino.py_docs.md)

### `HungarianMatcher`

Occurrences: 2

Context: ..._available from .loss_for_object_detection import HungarianMatcher, ImageLoss, _set_aux_loss, generalized_box_iou   ...

[View in documentation](loss_grounding_dino.py_docs.md)

### `ImageLoss`

Occurrences: 2

Context: ...oss_for_object_detection import HungarianMatcher, ImageLoss, _set_aux_loss, generalized_box_iou   if is_scipy...

[View in documentation](loss_grounding_dino.py_docs.md)

### `KeyError`

Occurrences: 2

Context: ...    if "logits" not in outputs:             raise KeyError("No logits were found in the outputs")         if...

[View in documentation](loss_grounding_dino.py_docs.md)

### `RetinaNet`

Occurrences: 1

Context: ...    gamma: float = 2, ):     """     Loss used in RetinaNet for dense detection: https://huggingface.co/paper...

[View in documentation](loss_grounding_dino.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... a list of all available losses.     """      def __init__(self, matcher, focal_alpha, losses):         nn.M...

[View in documentation](loss_grounding_dino.py_docs.md)

### `_get_target_classes_one_hot`

Occurrences: 2

Context: ...focal_alpha         self.losses = losses      def _get_target_classes_one_hot(self, outputs, targets, indices):         """    ...

[View in documentation](loss_grounding_dino.py_docs.md)

### `alpha_t`

Occurrences: 2

Context: ... ((1 - p_t) ** gamma)      if alpha >= 0:         alpha_t = alpha * targets + (1 - alpha) * (1 - targets)  ...

[View in documentation](loss_grounding_dino.py_docs.md)

### `as_tensor`

Occurrences: 2

Context: ..._matrix.split(sizes, -1))]         return [(torch.as_tensor(i, dtype=torch.int64), torch.as_tensor(j, dtype=t...

[View in documentation](loss_grounding_dino.py_docs.md)

### `aux_output`

Occurrences: 3

Context: ...ux_loss(outputs_class, outputs_coord)         for aux_output in auxiliary_outputs:             aux_output["lab...

[View in documentation](loss_grounding_dino.py_docs.md)

### `aux_weight_dict`

Occurrences: 3

Context: ...ight_dict)      if config.auxiliary_loss:         aux_weight_dict = {}         for i in range(config.decoder_layers...

[View in documentation](loss_grounding_dino.py_docs.md)

### `auxiliary_loss`

Occurrences: 2

Context: ..._mask      auxiliary_outputs = None     if config.auxiliary_loss:         auxiliary_outputs = _set_aux_loss(output...

[View in documentation](loss_grounding_dino.py_docs.md)

### `auxiliary_outputs`

Occurrences: 6

Context: ...ps     outputs_loss["text_mask"] = text_mask      auxiliary_outputs = None     if config.auxiliary_loss:         auxi...

[View in documentation](loss_grounding_dino.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...tries:                 * "logits": Tensor of dim [batch_size, num_queries, num_classes] with the classificatio...

[View in documentation](loss_grounding_dino.py_docs.md)

### `bbox_cost`

Occurrences: 5

Context: ...      # Compute the L1 cost between boxes         bbox_cost = torch.cdist(out_bbox, target_bbox, p=1)        ...

[View in documentation](loss_grounding_dino.py_docs.md)

### `bbox_loss_coefficient`

Occurrences: 1

Context: ...      "loss_ce": 2.0,         "loss_bbox": config.bbox_loss_coefficient,         "loss_giou": config.giou_loss_coefficien...

[View in documentation](loss_grounding_dino.py_docs.md)

### `binary_cross_entropy_with_logits`

Occurrences: 1

Context: ...ob = inputs.sigmoid()     ce_loss = nn.functional.binary_cross_entropy_with_logits(inputs, targets, reduction="none")     # add modu...

[View in documentation](loss_grounding_dino.py_docs.md)

### `ce_loss`

Occurrences: 2

Context: ...ss tensor     """     prob = inputs.sigmoid()     ce_loss = nn.functional.binary_cross_entropy_with_logits(...

[View in documentation](loss_grounding_dino.py_docs.md)

### `center_to_corners_format`

Occurrences: 3

Context: ...rt torch.nn as nn  from ..image_transforms import center_to_corners_format from ..utils import is_scipy_available from .loss...

[View in documentation](loss_grounding_dino.py_docs.md)

### `class_cost`

Occurrences: 5

Context: ...pos and neg cost in the appropriate index         class_cost = (pos_cost_class - neg_cost_class) @ label_maps....

[View in documentation](loss_grounding_dino.py_docs.md)

### `class_labels`

Occurrences: 8

Context: ...h target is a dict containing:                 * "class_labels": Tensor of dim [num_target_boxes] (where num_tar...

[View in documentation](loss_grounding_dino.py_docs.md)

### `computes`

Occurrences: 1

Context: ...gDinoImageLoss(ImageLoss):     """     This class computes the losses for `GroundingDinoForObjectDetection`....

[View in documentation](loss_grounding_dino.py_docs.md)

### `cost_matrix`

Occurrences: 4

Context: ...arget_bbox))          # Final cost matrix         cost_matrix = self.bbox_cost * bbox_cost + self.class_cost * ...

[View in documentation](loss_grounding_dino.py_docs.md)

### `decoder_layers`

Occurrences: 1

Context: ...ux_weight_dict = {}         for i in range(config.decoder_layers - 1):             aux_weight_dict.update({k + f"_...

[View in documentation](loss_grounding_dino.py_docs.md)

### `enc_weight_dict`

Occurrences: 2

Context: ...fficient,     }      if config.two_stage:         enc_weight_dict = {k + "_enc": v for k, v in weight_dict.items()}...

[View in documentation](loss_grounding_dino.py_docs.md)

### `encoder_logits`

Occurrences: 2

Context: ...  outputs_class=None,     outputs_coord=None,     encoder_logits=None,     encoder_pred_boxes=None, ):     # First...

[View in documentation](loss_grounding_dino.py_docs.md)

### `encoder_loss_dict`

Occurrences: 4

Context: ...        "text_mask": text_mask,         }         encoder_loss_dict = criterion(encoder_outputs_loss, labels)        ...

[View in documentation](loss_grounding_dino.py_docs.md)

### `encoder_outputs_loss`

Occurrences: 2

Context: ...s_loss, labels)      if config.two_stage:         encoder_outputs_loss = {             "logits": encoder_logits,        ...

[View in documentation](loss_grounding_dino.py_docs.md)

### `encoder_pred_boxes`

Occurrences: 2

Context: ... outputs_coord=None,     encoder_logits=None,     encoder_pred_boxes=None, ):     # First: create the matcher     matc...

[View in documentation](loss_grounding_dino.py_docs.md)

### `focal_alpha`

Occurrences: 7

Context: ...a matching between targets and proposals.         focal_alpha (`float`):             Alpha parameter in focal l...

[View in documentation](loss_grounding_dino.py_docs.md)

### `forward`

Occurrences: 1

Context: ...r(HungarianMatcher):     @torch.no_grad()     def forward(self, outputs, targets):         """         Args...

[View in documentation](loss_grounding_dino.py_docs.md)

### `generalized_box_iou`

Occurrences: 2

Context: ...mport HungarianMatcher, ImageLoss, _set_aux_loss, generalized_box_iou   if is_scipy_available():     from scipy.optimiz...

[View in documentation](loss_grounding_dino.py_docs.md)

### `get_loss`

Occurrences: 1

Context: ...       List of all the losses to be applied. See `get_loss` for a list of all available losses.     """     ...

[View in documentation](loss_grounding_dino.py_docs.md)

### `giou_cost`

Occurrences: 5

Context: ...    # Compute the giou cost between boxes         giou_cost = -generalized_box_iou(center_to_corners_format(o...

[View in documentation](loss_grounding_dino.py_docs.md)

### `giou_loss_coefficient`

Occurrences: 1

Context: ...box_loss_coefficient,         "loss_giou": config.giou_loss_coefficient,     }      if config.two_stage:         enc_weig...

[View in documentation](loss_grounding_dino.py_docs.md)

### `hidden_dim`

Occurrences: 2

Context: ...abel_maps": Tuple of tensors of dim [num_classes, hidden_dim].             targets (`list[dict]`):            ...

[View in documentation](loss_grounding_dino.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...cense. import torch import torch.nn as nn  from ..image_transforms import center_to_corners_format from ..utils impo...

[View in documentation](loss_grounding_dino.py_docs.md)

### `index_i`

Occurrences: 3

Context: ... list of size `batch_size`, containing tuples of (index_i, index_j) where:             - index_i is the ind...

[View in documentation](loss_grounding_dino.py_docs.md)

### `index_j`

Occurrences: 3

Context: ...size `batch_size`, containing tuples of (index_i, index_j) where:             - index_i is the indices of t...

[View in documentation](loss_grounding_dino.py_docs.md)

### `is_scipy_available`

Occurrences: 2

Context: ...port center_to_corners_format from ..utils import is_scipy_available from .loss_for_object_detection import HungarianM...

[View in documentation](loss_grounding_dino.py_docs.md)

### `label_map`

Occurrences: 2

Context: ... concatenate them         label_maps = torch.cat([label_map[target["class_labels"]] for label_map, target in ...

[View in documentation](loss_grounding_dino.py_docs.md)

### `label_maps`

Occurrences: 20

Context: ...the predicted box coordinates.                 * "label_maps": Tuple of tensors of dim [num_classes, hidden_di...

[View in documentation](loss_grounding_dino.py_docs.md)

### `labels`

Occurrences: 7

Context: ...      objects in the target) containing the class labels                 * "boxes": Tensor of dim [num_tar...

[View in documentation](loss_grounding_dino.py_docs.md)

### `linear_sum_assignment`

Occurrences: 2

Context: ...scipy_available():     from scipy.optimize import linear_sum_assignment   # Similar to the one used in `DeformableDetr` b...

[View in documentation](loss_grounding_dino.py_docs.md)

### `loss_bbox`

Occurrences: 1

Context: ... weight_dict = {         "loss_ce": 2.0,         "loss_bbox": config.bbox_loss_coefficient,         "loss_gio...

[View in documentation](loss_grounding_dino.py_docs.md)

### `loss_ce`

Occurrences: 4

Context: ...es_onehot = target_classes_onehot.float()         loss_ce = sigmoid_focal_loss(             inputs=source_l...

[View in documentation](loss_grounding_dino.py_docs.md)

### `loss_dict`

Occurrences: 5

Context: ...oss["auxiliary_outputs"] = auxiliary_outputs      loss_dict = criterion(outputs_loss, labels)      if config....

[View in documentation](loss_grounding_dino.py_docs.md)

### `loss_for_object_detection`

Occurrences: 1

Context: ...rmat from ..utils import is_scipy_available from .loss_for_object_detection import HungarianMatcher, ImageLoss, _set_aux_loss...

[View in documentation](loss_grounding_dino.py_docs.md)

### `loss_giou`

Occurrences: 1

Context: ...oss_bbox": config.bbox_loss_coefficient,         "loss_giou": config.giou_loss_coefficient,     }      if con...

[View in documentation](loss_grounding_dino.py_docs.md)

### `loss_labels`

Occurrences: 1

Context: ...g)          return target_classes_onehot      def loss_labels(self, outputs, targets, indices, num_boxes):     ...

[View in documentation](loss_grounding_dino.py_docs.md)

### `masked_select`

Occurrences: 2

Context: ...t only valid logits         source_logits = torch.masked_select(source_logits, text_mask)         target_classes_...

[View in documentation](loss_grounding_dino.py_docs.md)

### `nb_target_boxes`

Occurrences: 1

Context: ...class_labels" containing a tensor         of dim [nb_target_boxes]         """         if "logits" not in outputs: ...

[View in documentation](loss_grounding_dino.py_docs.md)

### `neg_cost_class`

Occurrences: 2

Context: ...         alpha = 0.25         gamma = 2.0         neg_cost_class = (1 - alpha) * (out_prob**gamma) * (-(1 - out_pr...

[View in documentation](loss_grounding_dino.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...inoHungarianMatcher(HungarianMatcher):     @torch.no_grad()     def forward(self, outputs, targets):       ...

[View in documentation](loss_grounding_dino.py_docs.md)

### `num_boxes`

Occurrences: 7

Context: ...ableDetr` but we reduce with sum and normalize by num_boxes # instead of mean. def sigmoid_focal_loss(     in...

[View in documentation](loss_grounding_dino.py_docs.md)

### `num_classes`

Occurrences: 2

Context: ..."logits": Tensor of dim [batch_size, num_queries, num_classes] with the classification logits                 *...

[View in documentation](loss_grounding_dino.py_docs.md)

### `num_queries`

Occurrences: 7

Context: ...           * "logits": Tensor of dim [batch_size, num_queries, num_classes] with the classification logits     ...

[View in documentation](loss_grounding_dino.py_docs.md)

### `num_target_boxes`

Occurrences: 4

Context: ...                 * "class_labels": Tensor of dim [num_target_boxes] (where num_target_boxes is the number of        ...

[View in documentation](loss_grounding_dino.py_docs.md)

### `one_hot`

Occurrences: 1

Context: ...ts, targets, indices):         """         Create one_hot based on the matching indices         """        ...

[View in documentation](loss_grounding_dino.py_docs.md)

### `out_bbox`

Occurrences: 3

Context: ... # [batch_size * num_queries, hidden_dim]         out_bbox = outputs["pred_boxes"].flatten(0, 1)  # [batch_s...

[View in documentation](loss_grounding_dino.py_docs.md)

### `out_prob`

Occurrences: 5

Context: ...n to compute the cost matrices in a batch         out_prob = outputs["logits"].flatten(0, 1).sigmoid()  # [b...

[View in documentation](loss_grounding_dino.py_docs.md)

### `outputs_class`

Occurrences: 2

Context: ...s,     config,     label_maps,     text_mask,     outputs_class=None,     outputs_coord=None,     encoder_logits=...

[View in documentation](loss_grounding_dino.py_docs.md)

### `outputs_coord`

Occurrences: 2

Context: ..._maps,     text_mask,     outputs_class=None,     outputs_coord=None,     encoder_logits=None,     encoder_pred_b...

[View in documentation](loss_grounding_dino.py_docs.md)

### `outputs_loss`

Occurrences: 7

Context: ...mpute the losses, based on outputs and labels     outputs_loss = {}     outputs_loss["logits"] = logits     outp...

[View in documentation](loss_grounding_dino.py_docs.md)

### `pos_cost_class`

Occurrences: 2

Context: ...**gamma) * (-(1 - out_prob + 1e-8).log())         pos_cost_class = alpha * ((1 - out_prob) ** gamma) * (-(out_prob...

[View in documentation](loss_grounding_dino.py_docs.md)

### `pred_boxes`

Occurrences: 6

Context: ...with the classification logits                 * "pred_boxes": Tensor of dim [batch_size, num_queries, 4] with...

[View in documentation](loss_grounding_dino.py_docs.md)

### `scipy.optimize`

Occurrences: 1

Context: ...lized_box_iou   if is_scipy_available():     from scipy.optimize import linear_sum_assignment   # Similar to the o...

[View in documentation](loss_grounding_dino.py_docs.md)

### `sigmoid_focal_loss`

Occurrences: 2

Context: ...and normalize by num_boxes # instead of mean. def sigmoid_focal_loss(     inputs: torch.Tensor,     targets: torch.Ten...

[View in documentation](loss_grounding_dino.py_docs.md)

### `source_logits`

Occurrences: 4

Context: ...lasses_one_hot(outputs, targets, indices)         source_logits = outputs["logits"]         text_mask = outputs["...

[View in documentation](loss_grounding_dino.py_docs.md)

### `target_bbox`

Occurrences: 3

Context: ...# Also concat the target labels and boxes         target_bbox = torch.cat([v["boxes"] for v in targets])       ...

[View in documentation](loss_grounding_dino.py_docs.md)

### `target_classes_onehot`

Occurrences: 9

Context: ...self._get_source_permutation_idx(indices)         target_classes_onehot = torch.zeros_like(logits, device=logits.device, ...

[View in documentation](loss_grounding_dino.py_docs.md)

### `text_mask`

Occurrences: 13

Context: ...No logits were found in the outputs")         if "text_mask" not in outputs:             raise KeyError("No t...

[View in documentation](loss_grounding_dino.py_docs.md)

### `torch`

Occurrences: 21

Context: ...sions and # limitations under the License. import torch import torch.nn as nn  from ..image_transforms im...

[View in documentation](loss_grounding_dino.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...imitations under the License. import torch import torch.nn as nn  from ..image_transforms import center_to_c...

[View in documentation](loss_grounding_dino.py_docs.md)

### `two_stage`

Occurrences: 2

Context: ... = criterion(outputs_loss, labels)      if config.two_stage:         encoder_outputs_loss = {             "lo...

[View in documentation](loss_grounding_dino.py_docs.md)

### `weight_dict`

Occurrences: 7

Context: ...loss, as a weighted sum of the various losses     weight_dict = {         "loss_ce": 2.0,         "loss_bbox": ...

[View in documentation](loss_grounding_dino.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...dx(indices)         target_classes_onehot = torch.zeros_like(logits, device=logits.device, dtype=torch.long)  ...

[View in documentation](loss_grounding_dino.py_docs.md)

