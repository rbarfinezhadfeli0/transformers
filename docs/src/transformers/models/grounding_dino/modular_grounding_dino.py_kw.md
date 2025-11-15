# Keywords: modular_grounding_dino.py

**File**: `src/transformers/models/grounding_dino/modular_grounding_dino.py`
**Keywords extracted**: 45

---

## Keyword Index

### `DetrImageProcessorFast`

Occurrences: 2

Context: ...ers.models.detr.image_processing_detr_fast import DetrImageProcessorFast  from ...image_transforms import center_to_corner...

[View in documentation](modular_grounding_dino.py_docs.md)

### `GroundingDinoForObjectDetection`

Occurrences: 1

Context: ...         """         Converts the raw output of [`GroundingDinoForObjectDetection`] into final bounding boxes in (top_left_x, top_l...

[View in documentation](modular_grounding_dino.py_docs.md)

### `GroundingDinoImageProcessorFast`

Occurrences: 2

Context: ...s = boxes * scale_factor     return boxes   class GroundingDinoImageProcessorFast(DetrImageProcessorFast):     def post_process_obj...

[View in documentation](modular_grounding_dino.py_docs.md)

### `GroundingDinoObjectDetectionOutput`

Occurrences: 3

Context: ...HECKING:     from .modeling_grounding_dino import GroundingDinoObjectDetectionOutput   logger = logging.get_logger(__name__)   def _sc...

[View in documentation](modular_grounding_dino.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 the HuggingFace Inc. team. All rights reserved. # # This code is ...

[View in documentation](modular_grounding_dino.py_docs.md)

### `NotImplementedError`

Occurrences: 3

Context: ...rocess_instance_segmentation(self):         raise NotImplementedError("Segmentation post-processing is not implemented ...

[View in documentation](modular_grounding_dino.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...imitations under the License.  from typing import TYPE_CHECKING, Optional, Union  import torch  from transformers...

[View in documentation](modular_grounding_dino.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...nter_to_corners_format from ...utils import (     TensorType,     logging, )   if TYPE_CHECKING:     from .mod...

[View in documentation](modular_grounding_dino.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ... = target_sizes.unbind(1)     else:         raise TypeError("`target_sizes` must be a list, tuple or torch.Te...

[View in documentation](modular_grounding_dino.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...en(target_sizes) != batch_size:             raise ValueError("Make sure that you pass in as many target sizes ...

[View in documentation](modular_grounding_dino.py_docs.md)

### `_scale_boxes`

Occurrences: 2

Context: ...put   logger = logging.get_logger(__name__)   def _scale_boxes(boxes, target_sizes):     """     Scale batch of ...

[View in documentation](modular_grounding_dino.py_docs.md)

### `batch_boxes`

Occurrences: 6

Context: ...ight_y) format.         """         batch_logits, batch_boxes = outputs.logits, outputs.pred_boxes         batc...

[View in documentation](modular_grounding_dino.py_docs.md)

### `batch_class_logits`

Occurrences: 3

Context: ...pe (batch_size, num_queries, num_classes)         batch_class_logits = torch.max(batch_logits, dim=-1)         batch_s...

[View in documentation](modular_grounding_dino.py_docs.md)

### `batch_labels`

Occurrences: 2

Context: ... torch.sigmoid(batch_class_logits.values)         batch_labels = batch_class_logits.indices          # Convert t...

[View in documentation](modular_grounding_dino.py_docs.md)

### `batch_logits`

Occurrences: 4

Context: ...ht_x, bottom_right_y) format.         """         batch_logits, batch_boxes = outputs.logits, outputs.pred_boxes...

[View in documentation](modular_grounding_dino.py_docs.md)

### `batch_scores`

Occurrences: 2

Context: ..._logits = torch.max(batch_logits, dim=-1)         batch_scores = torch.sigmoid(batch_class_logits.values)       ...

[View in documentation](modular_grounding_dino.py_docs.md)

### `batch_size`

Occurrences: 7

Context: ...   Args:         boxes (`torch.Tensor` of shape `(batch_size, num_boxes, 4)`):             Bounding boxes to s...

[View in documentation](modular_grounding_dino.py_docs.md)

### `bottom_right_x`

Occurrences: 2

Context: ...ounding boxes in (top_left_x, top_left_y,         bottom_right_x, bottom_right_y) format.          Args:          ...

[View in documentation](modular_grounding_dino.py_docs.md)

### `bottom_right_y`

Occurrences: 2

Context: ... (top_left_x, top_left_y,         bottom_right_x, bottom_right_y) format.          Args:             outputs ([`Gr...

[View in documentation](modular_grounding_dino.py_docs.md)

### `center_to_corners_format`

Occurrences: 2

Context: ...ageProcessorFast  from ...image_transforms import center_to_corners_format from ...utils import (     TensorType,     loggin...

[View in documentation](modular_grounding_dino.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ndingDinoObjectDetectionOutput   logger = logging.get_logger(__name__)   def _scale_boxes(boxes, target_sizes)...

[View in documentation](modular_grounding_dino.py_docs.md)

### `image_height`

Occurrences: 4

Context: ... isinstance(target_sizes, (list, tuple)):         image_height = torch.tensor([i[0] for i in target_sizes])     ...

[View in documentation](modular_grounding_dino.py_docs.md)

### `image_processing_detr_fast`

Occurrences: 1

Context: ...nion  import torch  from transformers.models.detr.image_processing_detr_fast import DetrImageProcessorFast  from ...image_tran...

[View in documentation](modular_grounding_dino.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ..._detr_fast import DetrImageProcessorFast  from ...image_transforms import center_to_corners_format from ...utils imp...

[View in documentation](modular_grounding_dino.py_docs.md)

### `image_width`

Occurrences: 4

Context: ...orch.tensor([i[0] for i in target_sizes])         image_width = torch.tensor([i[1] for i in target_sizes])     ...

[View in documentation](modular_grounding_dino.py_docs.md)

### `modeling_grounding_dino`

Occurrences: 1

Context: ...ype,     logging, )   if TYPE_CHECKING:     from .modeling_grounding_dino import GroundingDinoObjectDetectionOutput   logge...

[View in documentation](modular_grounding_dino.py_docs.md)

### `num_boxes`

Occurrences: 2

Context: ...     boxes (`torch.Tensor` of shape `(batch_size, num_boxes, 4)`):             Bounding boxes to scale. Each ...

[View in documentation](modular_grounding_dino.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ...# batch_logits of shape (batch_size, num_queries, num_classes)         batch_class_logits = torch.max(batch_log...

[View in documentation](modular_grounding_dino.py_docs.md)

### `num_queries`

Occurrences: 1

Context: ...s")          # batch_logits of shape (batch_size, num_queries, num_classes)         batch_class_logits = torch....

[View in documentation](modular_grounding_dino.py_docs.md)

### `post_process_instance_segmentation`

Occurrences: 1

Context: ..."boxes": boxes})          return results      def post_process_instance_segmentation(self):         raise NotImplementedError("Segment...

[View in documentation](modular_grounding_dino.py_docs.md)

### `post_process_object_detection`

Occurrences: 1

Context: ...ageProcessorFast(DetrImageProcessorFast):     def post_process_object_detection(         self,         outputs: "GroundingDinoObj...

[View in documentation](modular_grounding_dino.py_docs.md)

### `post_process_panoptic_segmentation`

Occurrences: 1

Context: ...ot implemented for Grounding-Dino yet.")      def post_process_panoptic_segmentation(self):         raise NotImplementedError("Panopti...

[View in documentation](modular_grounding_dino.py_docs.md)

### `post_process_semantic_segmentation`

Occurrences: 1

Context: ...ot implemented for Grounding-Dino yet.")      def post_process_semantic_segmentation(self):         raise NotImplementedError("Semanti...

[View in documentation](modular_grounding_dino.py_docs.md)

### `pred_boxes`

Occurrences: 1

Context: ...tch_logits, batch_boxes = outputs.logits, outputs.pred_boxes         batch_size = len(batch_logits)          i...

[View in documentation](modular_grounding_dino.py_docs.md)

### `relative`

Occurrences: 1

Context: ...rners_format(batch_boxes)          # Convert from relative [0, 1] to absolute [0, height] coordinates       ...

[View in documentation](modular_grounding_dino.py_docs.md)

### `scale_factor`

Occurrences: 4

Context: ...zes` must be a list, tuple or torch.Tensor")      scale_factor = torch.stack([image_width, image_height, image_w...

[View in documentation](modular_grounding_dino.py_docs.md)

### `target_sizes`

Occurrences: 14

Context: ...ng.get_logger(__name__)   def _scale_boxes(boxes, target_sizes):     """     Scale batch of bounding boxes to th...

[View in documentation](modular_grounding_dino.py_docs.md)

### `top_left_x`

Occurrences: 2

Context: ...orObjectDetection`] into final bounding boxes in (top_left_x, top_left_y,         bottom_right_x, bottom_right...

[View in documentation](modular_grounding_dino.py_docs.md)

### `top_left_y`

Occurrences: 2

Context: ...ction`] into final bounding boxes in (top_left_x, top_left_y,         bottom_right_x, bottom_right_y) format. ...

[View in documentation](modular_grounding_dino.py_docs.md)

### `torch`

Occurrences: 12

Context: ...ing import TYPE_CHECKING, Optional, Union  import torch  from transformers.models.detr.image_processing_d...

[View in documentation](modular_grounding_dino.py_docs.md)

### `transformers.models.detr.image_processing_detr_fast`

Occurrences: 1

Context: ...YPE_CHECKING, Optional, Union  import torch  from transformers.models.detr.image_processing_detr_fast import DetrImageProcessorFast  from ...image_tran...

[View in documentation](modular_grounding_dino.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import TYPE_CHECKING, Optional, Union  import tor...

[View in documentation](modular_grounding_dino.py_docs.md)

