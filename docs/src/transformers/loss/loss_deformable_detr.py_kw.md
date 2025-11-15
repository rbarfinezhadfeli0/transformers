# Keywords: loss_deformable_detr.py

**File**: `src/transformers/loss/loss_deformable_detr.py`
**Keywords extracted**: 67

---

## Keyword Index

### `DeformableDetrForObjectDetectionLoss`

Occurrences: 1

Context: ...  return loss, loss_dict, auxiliary_outputs   def DeformableDetrForObjectDetectionLoss(     logits, labels, device, pred_boxes, config, ...

[View in documentation](loss_deformable_detr.py_docs.md)

### `DeformableDetrForSegmentationLoss`

Occurrences: 1

Context: ...{"loss_ce": loss_ce}          return losses   def DeformableDetrForSegmentationLoss(     logits, labels, device, pred_boxes, pred_mas...

[View in documentation](loss_deformable_detr.py_docs.md)

### `DeformableDetrHungarianMatcher`

Occurrences: 2

Context: ...ipy.optimize import linear_sum_assignment   class DeformableDetrHungarianMatcher(HungarianMatcher):     @torch.no_grad()     def f...

[View in documentation](loss_deformable_detr.py_docs.md)

### `DeformableDetrImageLoss`

Occurrences: 3

Context: ... dtype=torch.int64)) for i, j in indices]   class DeformableDetrImageLoss(ImageLoss):     def __init__(self, matcher, num_c...

[View in documentation](loss_deformable_detr.py_docs.md)

### `HungarianMatcher`

Occurrences: 3

Context: ...able from .loss_for_object_detection import (     HungarianMatcher,     ImageLoss,     _set_aux_loss,     generalize...

[View in documentation](loss_deformable_detr.py_docs.md)

### `ImageLoss`

Occurrences: 2

Context: ...ject_detection import (     HungarianMatcher,     ImageLoss,     _set_aux_loss,     generalized_box_iou,     ...

[View in documentation](loss_deformable_detr.py_docs.md)

### `KeyError`

Occurrences: 1

Context: ...    if "logits" not in outputs:             raise KeyError("No logits were found in the outputs")         so...

[View in documentation](loss_deformable_detr.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...class DeformableDetrImageLoss(ImageLoss):     def __init__(self, matcher, num_classes, focal_alpha, losses):...

[View in documentation](loss_deformable_detr.py_docs.md)

### `as_tensor`

Occurrences: 2

Context: ..._matrix.split(sizes, -1))]         return [(torch.as_tensor(i, dtype=torch.int64), torch.as_tensor(j, dtype=t...

[View in documentation](loss_deformable_detr.py_docs.md)

### `aux_weight_dict`

Occurrences: 6

Context: ...coefficient     if config.auxiliary_loss:         aux_weight_dict = {}         for i in range(config.decoder_layers...

[View in documentation](loss_deformable_detr.py_docs.md)

### `auxiliary_loss`

Occurrences: 4

Context: ...masks      auxiliary_outputs = None     if config.auxiliary_loss:         auxiliary_outputs = _set_aux_loss(output...

[View in documentation](loss_deformable_detr.py_docs.md)

### `auxiliary_outputs`

Occurrences: 10

Context: ...     outputs_loss["pred_masks"] = pred_masks      auxiliary_outputs = None     if config.auxiliary_loss:         auxi...

[View in documentation](loss_deformable_detr.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ...ass_cost uses alpha and gamma         """         batch_size, num_queries = outputs["logits"].shape[:2]       ...

[View in documentation](loss_deformable_detr.py_docs.md)

### `bbox_cost`

Occurrences: 7

Context: ...      # Compute the L1 cost between boxes         bbox_cost = torch.cdist(out_bbox, target_bbox, p=1)        ...

[View in documentation](loss_deformable_detr.py_docs.md)

### `bbox_loss_coefficient`

Occurrences: 2

Context: ... weight_dict = {"loss_ce": 1, "loss_bbox": config.bbox_loss_coefficient}     weight_dict["loss_giou"] = config.giou_loss_...

[View in documentation](loss_deformable_detr.py_docs.md)

### `center_to_corners_format`

Occurrences: 3

Context: ...rt torch.nn as nn  from ..image_transforms import center_to_corners_format from ..utils import is_scipy_available from .loss...

[View in documentation](loss_deformable_detr.py_docs.md)

### `class_cost`

Occurrences: 8

Context: ...tten(0, 1).sigmoid() instead of softmax         - class_cost uses alpha and gamma         """         batch_si...

[View in documentation](loss_deformable_detr.py_docs.md)

### `class_labels`

Occurrences: 3

Context: ...bels and boxes         target_ids = torch.cat([v["class_labels"] for v in targets])         target_bbox = torch....

[View in documentation](loss_deformable_detr.py_docs.md)

### `cost_matrix`

Occurrences: 4

Context: ...arget_bbox))          # Final cost matrix         cost_matrix = self.bbox_cost * bbox_cost + self.class_cost * ...

[View in documentation](loss_deformable_detr.py_docs.md)

### `decoder_layers`

Occurrences: 2

Context: ...ux_weight_dict = {}         for i in range(config.decoder_layers - 1):             aux_weight_dict.update({k + f"_...

[View in documentation](loss_deformable_detr.py_docs.md)

### `dice_loss_coefficient`

Occurrences: 1

Context: ...coefficient     weight_dict["loss_dice"] = config.dice_loss_coefficient     if config.auxiliary_loss:         aux_weight_...

[View in documentation](loss_deformable_detr.py_docs.md)

### `focal_alpha`

Occurrences: 8

Context: ...ss):     def __init__(self, matcher, num_classes, focal_alpha, losses):         nn.Module.__init__(self)       ...

[View in documentation](loss_deformable_detr.py_docs.md)

### `forward`

Occurrences: 1

Context: ...r(HungarianMatcher):     @torch.no_grad()     def forward(self, outputs, targets):         """         Diff...

[View in documentation](loss_deformable_detr.py_docs.md)

### `generalized_box_iou`

Occurrences: 2

Context: ...ianMatcher,     ImageLoss,     _set_aux_loss,     generalized_box_iou,     sigmoid_focal_loss, )   if is_scipy_availabl...

[View in documentation](loss_deformable_detr.py_docs.md)

### `giou_cost`

Occurrences: 7

Context: ...    # Compute the giou cost between boxes         giou_cost = -generalized_box_iou(center_to_corners_format(o...

[View in documentation](loss_deformable_detr.py_docs.md)

### `giou_loss_coefficient`

Occurrences: 2

Context: ...oefficient}     weight_dict["loss_giou"] = config.giou_loss_coefficient     weight_dict["loss_mask"] = config.mask_loss_c...

[View in documentation](loss_deformable_detr.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...import torch import torch.nn as nn  from ..image_transforms import center_to_corners_format from ..utils impo...

[View in documentation](loss_deformable_detr.py_docs.md)

### `is_scipy_available`

Occurrences: 2

Context: ...port center_to_corners_format from ..utils import is_scipy_available from .loss_for_object_detection import (     Hung...

[View in documentation](loss_deformable_detr.py_docs.md)

### `linear_sum_assignment`

Occurrences: 2

Context: ...scipy_available():     from scipy.optimize import linear_sum_assignment   class DeformableDetrHungarianMatcher(HungarianM...

[View in documentation](loss_deformable_detr.py_docs.md)

### `loss_bbox`

Occurrences: 2

Context: ... various losses     weight_dict = {"loss_ce": 1, "loss_bbox": config.bbox_loss_coefficient}     weight_dict["...

[View in documentation](loss_deformable_detr.py_docs.md)

### `loss_ce`

Occurrences: 5

Context: ...onehot = target_classes_onehot[:, :, :-1]         loss_ce = (             sigmoid_focal_loss(source_logits,...

[View in documentation](loss_deformable_detr.py_docs.md)

### `loss_dice`

Occurrences: 1

Context: ...] = config.mask_loss_coefficient     weight_dict["loss_dice"] = config.dice_loss_coefficient     if config.au...

[View in documentation](loss_deformable_detr.py_docs.md)

### `loss_dict`

Occurrences: 8

Context: ...oss["auxiliary_outputs"] = auxiliary_outputs      loss_dict = criterion(outputs_loss, labels)     # Fourth: c...

[View in documentation](loss_deformable_detr.py_docs.md)

### `loss_for_object_detection`

Occurrences: 1

Context: ...rmat from ..utils import is_scipy_available from .loss_for_object_detection import (     HungarianMatcher,     ImageLoss,    ...

[View in documentation](loss_deformable_detr.py_docs.md)

### `loss_giou`

Occurrences: 2

Context: ...": config.bbox_loss_coefficient}     weight_dict["loss_giou"] = config.giou_loss_coefficient     weight_dict[...

[View in documentation](loss_deformable_detr.py_docs.md)

### `loss_labels`

Occurrences: 1

Context: ...h was part of the original implementation     def loss_labels(self, outputs, targets, indices, num_boxes):     ...

[View in documentation](loss_deformable_detr.py_docs.md)

### `loss_mask`

Occurrences: 1

Context: ...] = config.giou_loss_coefficient     weight_dict["loss_mask"] = config.mask_loss_coefficient     weight_dict[...

[View in documentation](loss_deformable_detr.py_docs.md)

### `mask_loss_coefficient`

Occurrences: 1

Context: ...coefficient     weight_dict["loss_mask"] = config.mask_loss_coefficient     weight_dict["loss_dice"] = config.dice_loss_c...

[View in documentation](loss_deformable_detr.py_docs.md)

### `nb_target_boxes`

Occurrences: 1

Context: ...class_labels" containing a tensor         of dim [nb_target_boxes]         """         if "logits" not in outputs: ...

[View in documentation](loss_deformable_detr.py_docs.md)

### `neg_cost_class`

Occurrences: 2

Context: ...         alpha = 0.25         gamma = 2.0         neg_cost_class = (1 - alpha) * (out_prob**gamma) * (-(1 - out_pr...

[View in documentation](loss_deformable_detr.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...etrHungarianMatcher(HungarianMatcher):     @torch.no_grad()     def forward(self, outputs, targets):       ...

[View in documentation](loss_deformable_detr.py_docs.md)

### `num_boxes`

Occurrences: 2

Context: ... def loss_labels(self, outputs, targets, indices, num_boxes):         """         Classification loss (Binary...

[View in documentation](loss_deformable_detr.py_docs.md)

### `num_classes`

Occurrences: 7

Context: ...ten(0, 1).sigmoid()  # [batch_size * num_queries, num_classes]         out_bbox = outputs["pred_boxes"].flatten...

[View in documentation](loss_deformable_detr.py_docs.md)

### `num_labels`

Occurrences: 2

Context: ...      matcher=matcher,         num_classes=config.num_labels,         focal_alpha=config.focal_alpha,         ...

[View in documentation](loss_deformable_detr.py_docs.md)

### `num_queries`

Occurrences: 4

Context: ...s alpha and gamma         """         batch_size, num_queries = outputs["logits"].shape[:2]          # We flatt...

[View in documentation](loss_deformable_detr.py_docs.md)

### `out_bbox`

Occurrences: 3

Context: ...# [batch_size * num_queries, num_classes]         out_bbox = outputs["pred_boxes"].flatten(0, 1)  # [batch_s...

[View in documentation](loss_deformable_detr.py_docs.md)

### `out_prob`

Occurrences: 6

Context: ...gets):         """         Differences:         - out_prob = outputs["logits"].flatten(0, 1).sigmoid() inste...

[View in documentation](loss_deformable_detr.py_docs.md)

### `outputs_class`

Occurrences: 4

Context: ..., labels, device, pred_boxes, pred_masks, config, outputs_class=None, outputs_coord=None, **kwargs ):     # First...

[View in documentation](loss_deformable_detr.py_docs.md)

### `outputs_coord`

Occurrences: 4

Context: ...ed_boxes, pred_masks, config, outputs_class=None, outputs_coord=None, **kwargs ):     # First: create the matcher...

[View in documentation](loss_deformable_detr.py_docs.md)

### `outputs_loss`

Occurrences: 11

Context: ...mpute the losses, based on outputs and labels     outputs_loss = {}     outputs_loss["logits"] = logits     outp...

[View in documentation](loss_deformable_detr.py_docs.md)

### `pos_cost_class`

Occurrences: 2

Context: ...**gamma) * (-(1 - out_prob + 1e-8).log())         pos_cost_class = alpha * ((1 - out_prob) ** gamma) * (-(out_prob...

[View in documentation](loss_deformable_detr.py_docs.md)

### `pred_boxes`

Occurrences: 7

Context: ...queries, num_classes]         out_bbox = outputs["pred_boxes"].flatten(0, 1)  # [batch_size * num_queries, 4] ...

[View in documentation](loss_deformable_detr.py_docs.md)

### `pred_masks`

Occurrences: 3

Context: ...tionLoss(     logits, labels, device, pred_boxes, pred_masks, config, outputs_class=None, outputs_coord=None, ...

[View in documentation](loss_deformable_detr.py_docs.md)

### `scipy.optimize`

Occurrences: 1

Context: ...focal_loss, )   if is_scipy_available():     from scipy.optimize import linear_sum_assignment   class DeformableDe...

[View in documentation](loss_deformable_detr.py_docs.md)

### `sigmoid_focal_loss`

Occurrences: 2

Context: ...,     _set_aux_loss,     generalized_box_iou,     sigmoid_focal_loss, )   if is_scipy_available():     from scipy.opti...

[View in documentation](loss_deformable_detr.py_docs.md)

### `source_logits`

Occurrences: 11

Context: ...or("No logits were found in the outputs")         source_logits = outputs["logits"]          idx = self._get_sour...

[View in documentation](loss_deformable_detr.py_docs.md)

### `target_bbox`

Occurrences: 3

Context: ...cat([v["class_labels"] for v in targets])         target_bbox = torch.cat([v["boxes"] for v in targets])       ...

[View in documentation](loss_deformable_detr.py_docs.md)

### `target_classes`

Occurrences: 3

Context: ... for t, (_, J) in zip(targets, indices)])         target_classes = torch.full(             source_logits.shape[:2]...

[View in documentation](loss_deformable_detr.py_docs.md)

### `target_classes_o`

Occurrences: 2

Context: ...self._get_source_permutation_idx(indices)         target_classes_o = torch.cat([t["class_labels"][J] for t, (_, J) i...

[View in documentation](loss_deformable_detr.py_docs.md)

### `target_classes_onehot`

Occurrences: 5

Context: ...  target_classes[idx] = target_classes_o          target_classes_onehot = torch.zeros(             [source_logits.shape[0...

[View in documentation](loss_deformable_detr.py_docs.md)

### `target_ids`

Occurrences: 3

Context: ...# Also concat the target labels and boxes         target_ids = torch.cat([v["class_labels"] for v in targets])...

[View in documentation](loss_deformable_detr.py_docs.md)

### `torch`

Occurrences: 14

Context: ...import torch import torch.nn as nn  from ..image_transforms im...

[View in documentation](loss_deformable_detr.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...import torch import torch.nn as nn  from ..image_transforms import center_to_c...

[View in documentation](loss_deformable_detr.py_docs.md)

### `weight_dict`

Occurrences: 14

Context: ...loss, as a weighted sum of the various losses     weight_dict = {"loss_ce": 1, "loss_bbox": config.bbox_loss_co...

[View in documentation](loss_deformable_detr.py_docs.md)

