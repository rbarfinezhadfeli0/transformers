# Keywords: loss_utils.py

**File**: `src/transformers/loss/loss_utils.py`
**Keywords extracted**: 64

---

## Keyword Index

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ... torch import torch.nn as nn from torch.nn import BCEWithLogitsLoss, MSELoss  from .loss_d_fine import DFineForObject...

[View in documentation](loss_utils.py_docs.md)

### `ConditionalDetrForObjectDetection`

Occurrences: 1

Context: ...tion": DeformableDetrForObjectDetectionLoss,     "ConditionalDetrForObjectDetection": DeformableDetrForObjectDetectionLoss,     "DabD...

[View in documentation](loss_utils.py_docs.md)

### `ConditionalDetrForSegmentation`

Occurrences: 1

Context: ...ction": GroundingDinoForObjectDetectionLoss,     "ConditionalDetrForSegmentation": DeformableDetrForSegmentationLoss,     "RTDetrF...

[View in documentation](loss_utils.py_docs.md)

### `CsmForConditionalGeneration`

Occurrences: 1

Context: ...jectDetection": DFineForObjectDetectionLoss,     "CsmForConditionalGeneration": ForCausalLMLoss, } ...

[View in documentation](loss_utils.py_docs.md)

### `DFineForObjectDetectionLoss`

Occurrences: 2

Context: ...WithLogitsLoss, MSELoss  from .loss_d_fine import DFineForObjectDetectionLoss from .loss_deformable_detr import DeformableDetrF...

[View in documentation](loss_utils.py_docs.md)

### `DabDetrForObjectDetection`

Occurrences: 1

Context: ...tion": DeformableDetrForObjectDetectionLoss,     "DabDetrForObjectDetection": DeformableDetrForObjectDetectionLoss,     "Grou...

[View in documentation](loss_utils.py_docs.md)

### `DeformableDetrForObjectDetection`

Occurrences: 1

Context: ..."ForConditionalGeneration": ForCausalLMLoss,     "DeformableDetrForObjectDetection": DeformableDetrForObjectDetectionLoss,     "Cond...

[View in documentation](loss_utils.py_docs.md)

### `DeformableDetrForObjectDetectionLoss`

Occurrences: 4

Context: ...ctDetectionLoss from .loss_deformable_detr import DeformableDetrForObjectDetectionLoss, DeformableDetrForSegmentationLoss from .loss_for...

[View in documentation](loss_utils.py_docs.md)

### `DeformableDetrForSegmentationLoss`

Occurrences: 2

Context: ...detr import DeformableDetrForObjectDetectionLoss, DeformableDetrForSegmentationLoss from .loss_for_object_detection import ForObjectD...

[View in documentation](loss_utils.py_docs.md)

### `ForAudioClassification`

Occurrences: 1

Context: ...ssification": ForSequenceClassificationLoss,     "ForAudioClassification": ForSequenceClassificationLoss,     "ForTokenCla...

[View in documentation](loss_utils.py_docs.md)

### `ForCausalLMLoss`

Occurrences: 4

Context: ...= loss / num_items_in_batch     return loss   def ForCausalLMLoss(     logits,     labels,     vocab_size: int,    ...

[View in documentation](loss_utils.py_docs.md)

### `ForConditionalGeneration`

Occurrences: 1

Context: ...ForObjectDetection": ForObjectDetectionLoss,     "ForConditionalGeneration": ForCausalLMLoss,     "DeformableDetrForObjectDe...

[View in documentation](loss_utils.py_docs.md)

### `ForImageClassification`

Occurrences: 1

Context: ...ssification": ForSequenceClassificationLoss,     "ForImageClassification": ForSequenceClassificationLoss,     "ForVideoCla...

[View in documentation](loss_utils.py_docs.md)

### `ForMaskedLMLoss`

Occurrences: 2

Context: ...ch, ignore_index, **kwargs)     return loss   def ForMaskedLMLoss(     logits: torch.Tensor,     labels: torch.Tens...

[View in documentation](loss_utils.py_docs.md)

### `ForObjectDetection`

Occurrences: 1

Context: ...     "ForSegmentation": ForSegmentationLoss,     "ForObjectDetection": ForObjectDetectionLoss,     "ForConditionalGene...

[View in documentation](loss_utils.py_docs.md)

### `ForObjectDetectionLoss`

Occurrences: 2

Context: ...tationLoss from .loss_for_object_detection import ForObjectDetectionLoss, ForSegmentationLoss from .loss_grounding_dino im...

[View in documentation](loss_utils.py_docs.md)

### `ForQuestionAnswering`

Occurrences: 1

Context: ...lLMLoss,     "ForMaskedLM": ForMaskedLMLoss,     "ForQuestionAnswering": ForQuestionAnsweringLoss,     "ForSequenceClass...

[View in documentation](loss_utils.py_docs.md)

### `ForQuestionAnsweringLoss`

Occurrences: 2

Context: ...valid problem type: {config.problem_type}")   def ForQuestionAnsweringLoss(start_logits, end_logits, start_positions, end_po...

[View in documentation](loss_utils.py_docs.md)

### `ForSegmentation`

Occurrences: 1

Context: ...okenClassification": ForTokenClassification,     "ForSegmentation": ForSegmentationLoss,     "ForObjectDetection": ...

[View in documentation](loss_utils.py_docs.md)

### `ForSegmentationLoss`

Occurrences: 2

Context: ...r_object_detection import ForObjectDetectionLoss, ForSegmentationLoss from .loss_grounding_dino import GroundingDinoFor...

[View in documentation](loss_utils.py_docs.md)

### `ForSequenceClassification`

Occurrences: 1

Context: ...uestionAnswering": ForQuestionAnsweringLoss,     "ForSequenceClassification": ForSequenceClassificationLoss,     "ForImageCla...

[View in documentation](loss_utils.py_docs.md)

### `ForSequenceClassificationLoss`

Occurrences: 5

Context: ...ch, ignore_index, **kwargs)     return loss   def ForSequenceClassificationLoss(labels: torch.Tensor, pooled_logits: torch.Tensor...

[View in documentation](loss_utils.py_docs.md)

### `ForTokenClassification`

Occurrences: 3

Context: ..._loss + end_loss) / 2     return total_loss   def ForTokenClassification(logits: torch.Tensor, labels, config, **kwargs): ...

[View in documentation](loss_utils.py_docs.md)

### `ForVideoClassification`

Occurrences: 1

Context: ...ssification": ForSequenceClassificationLoss,     "ForVideoClassification": ForSequenceClassificationLoss,     "ForAudioCla...

[View in documentation](loss_utils.py_docs.md)

### `GroundingDinoForObjectDetection`

Occurrences: 1

Context: ...tion": DeformableDetrForObjectDetectionLoss,     "GroundingDinoForObjectDetection": GroundingDinoForObjectDetectionLoss,     "MMGro...

[View in documentation](loss_utils.py_docs.md)

### `GroundingDinoForObjectDetectionLoss`

Occurrences: 3

Context: ...SegmentationLoss from .loss_grounding_dino import GroundingDinoForObjectDetectionLoss from .loss_rt_detr import RTDetrForObjectDetectio...

[View in documentation](loss_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](loss_utils.py_docs.md)

### `Optional`

Occurrences: 5

Context: ...imitations under the License.  from typing import Optional  import torch import torch.nn as nn from torch.nn...

[View in documentation](loss_utils.py_docs.md)

### `RTDetrForObjectDetectionLoss`

Occurrences: 3

Context: ...oForObjectDetectionLoss from .loss_rt_detr import RTDetrForObjectDetectionLoss   def fixed_cross_entropy(     source: torch.Tens...

[View in documentation](loss_utils.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...return loss_fct(pooled_logits, labels)      raise RuntimeError(f"Invalid problem type: {config.problem_type}")  ...

[View in documentation](loss_utils.py_docs.md)

### `cross_entropy`

Occurrences: 1

Context: ... is not None else "mean"     loss = nn.functional.cross_entropy(source, target, ignore_index=ignore_index, reduct...

[View in documentation](loss_utils.py_docs.md)

### `end_logits`

Occurrences: 3

Context: ...e}")   def ForQuestionAnsweringLoss(start_logits, end_logits, start_positions, end_positions, **kwargs):     t...

[View in documentation](loss_utils.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ns, ignore_index=ignored_index, **kwargs)         end_loss = fixed_cross_entropy(end_logits, end_positions, ...

[View in documentation](loss_utils.py_docs.md)

### `end_positions`

Occurrences: 8

Context: ...ngLoss(start_logits, end_logits, start_positions, end_positions, **kwargs):     total_loss = None     if start_po...

[View in documentation](loss_utils.py_docs.md)

### `fixed_cross_entropy`

Occurrences: 7

Context: ...rt_detr import RTDetrForObjectDetectionLoss   def fixed_cross_entropy(     source: torch.Tensor,     target: torch.Tens...

[View in documentation](loss_utils.py_docs.md)

### `ignore_index`

Occurrences: 10

Context: ...tems_in_batch: Optional[torch.Tensor] = None,     ignore_index: int = -100,     **kwargs, ) -> torch.Tensor:    ...

[View in documentation](loss_utils.py_docs.md)

### `ignored_index`

Occurrences: 5

Context: ...e our model inputs, we ignore these terms         ignored_index = start_logits.size(1)         start_positions = ...

[View in documentation](loss_utils.py_docs.md)

### `is_tensor`

Occurrences: 1

Context: ...d be the case for custom trainer         if torch.is_tensor(num_items_in_batch):             num_items_in_bat...

[View in documentation](loss_utils.py_docs.md)

### `loss_d_fine`

Occurrences: 1

Context: ...torch.nn import BCEWithLogitsLoss, MSELoss  from .loss_d_fine import DFineForObjectDetectionLoss from .loss_def...

[View in documentation](loss_utils.py_docs.md)

### `loss_deformable_detr`

Occurrences: 1

Context: ...s_d_fine import DFineForObjectDetectionLoss from .loss_deformable_detr import DeformableDetrForObjectDetectionLoss, Defo...

[View in documentation](loss_utils.py_docs.md)

### `loss_fct`

Occurrences: 5

Context: ...  if config.problem_type == "regression":         loss_fct = MSELoss()         if num_labels == 1:          ...

[View in documentation](loss_utils.py_docs.md)

### `loss_for_object_detection`

Occurrences: 1

Context: ...tionLoss, DeformableDetrForSegmentationLoss from .loss_for_object_detection import ForObjectDetectionLoss, ForSegmentationLos...

[View in documentation](loss_utils.py_docs.md)

### `loss_grounding_dino`

Occurrences: 1

Context: ...ForObjectDetectionLoss, ForSegmentationLoss from .loss_grounding_dino import GroundingDinoForObjectDetectionLoss from ....

[View in documentation](loss_utils.py_docs.md)

### `loss_rt_detr`

Occurrences: 1

Context: ... import GroundingDinoForObjectDetectionLoss from .loss_rt_detr import RTDetrForObjectDetectionLoss   def fixed_c...

[View in documentation](loss_utils.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...         else:             config.problem_type = "multi_label_classification"      labels = labels.to(pooled_logits.device)   ...

[View in documentation](loss_utils.py_docs.md)

### `num_items_in_batch`

Occurrences: 11

Context: ...urce: torch.Tensor,     target: torch.Tensor,     num_items_in_batch: Optional[torch.Tensor] = None,     ignore_index:...

[View in documentation](loss_utils.py_docs.md)

### `num_labels`

Occurrences: 7

Context: ...ch.Tensor, config, **kwargs) -> torch.Tensor:     num_labels = config.num_labels     if config.problem_type is...

[View in documentation](loss_utils.py_docs.md)

### `pooled_logits`

Occurrences: 6

Context: ...rSequenceClassificationLoss(labels: torch.Tensor, pooled_logits: torch.Tensor, config, **kwargs) -> torch.Tensor:...

[View in documentation](loss_utils.py_docs.md)

### `problem_type`

Occurrences: 8

Context: ...     num_labels = config.num_labels     if config.problem_type is None:         if num_labels == 1:             ...

[View in documentation](loss_utils.py_docs.md)

### `shift_labels`

Occurrences: 8

Context: ...Tensor] = None,     ignore_index: int = -100,     shift_labels: Optional[torch.Tensor] = None,     **kwargs, ) -...

[View in documentation](loss_utils.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ..., torch.int)):             config.problem_type = "single_label_classification"         else:             config.problem_type = ...

[View in documentation](loss_utils.py_docs.md)

### `start_logits`

Occurrences: 4

Context: ...ig.problem_type}")   def ForQuestionAnsweringLoss(start_logits, end_logits, start_positions, end_positions, **kw...

[View in documentation](loss_utils.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ... = end_positions.clamp(0, ignored_index)          start_loss = fixed_cross_entropy(start_logits, start_positio...

[View in documentation](loss_utils.py_docs.md)

### `start_positions`

Occurrences: 8

Context: ...orQuestionAnsweringLoss(start_logits, end_logits, start_positions, end_positions, **kwargs):     total_loss = None ...

[View in documentation](loss_utils.py_docs.md)

### `torch`

Occurrences: 20

Context: ...the License.  from typing import Optional  import torch import torch.nn as nn from torch.nn import BCEWit...

[View in documentation](loss_utils.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ... from typing import Optional  import torch import torch.nn as nn from torch.nn import BCEWithLogitsLoss, MSE...

[View in documentation](loss_utils.py_docs.md)

### `total_loss`

Occurrences: 3

Context: ...s, start_positions, end_positions, **kwargs):     total_loss = None     if start_positions is not None and end...

[View in documentation](loss_utils.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional  import torch import torch.nn as ...

[View in documentation](loss_utils.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ... def ForCausalLMLoss(     logits,     labels,     vocab_size: int,     num_items_in_batch: Optional[torch.Tens...

[View in documentation](loss_utils.py_docs.md)

