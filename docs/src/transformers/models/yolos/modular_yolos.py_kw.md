# Keywords: modular_yolos.py

**File**: `src/transformers/models/yolos/modular_yolos.py`
**Keywords extracted**: 51

---

## Keyword Index

### `DetrImageProcessorFast`

Occurrences: 2

Context: ...ers.models.detr.image_processing_detr_fast import DetrImageProcessorFast  from ...image_transforms import center_to_corner...

[View in documentation](modular_yolos.py_docs.md)

### `NotImplementedError`

Occurrences: 3

Context: ...rocess_instance_segmentation(self):         raise NotImplementedError("Segmentation post-processing is not implemented ...

[View in documentation](modular_yolos.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...from typing import Optional, Union  import torch  from transformers.models.de...

[View in documentation](modular_yolos.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...om_right_x, bottom_right_y) format. Only supports PyTorch.          Args:             outputs ([`YolosObjec...

[View in documentation](modular_yolos.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...nter_to_corners_format from ...utils import (     TensorType,     logging, )   logger = logging.get_logger(__n...

[View in documentation](modular_yolos.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...gits) != len(target_sizes):                 raise ValueError(                     "Make sure that you pass in ...

[View in documentation](modular_yolos.py_docs.md)

### `YolosForObjectDetection`

Occurrences: 1

Context: ...         """         Converts the raw output of [`YolosForObjectDetection`] into final bounding boxes in (top_left_x,      ...

[View in documentation](modular_yolos.py_docs.md)

### `YolosImageProcessorFast`

Occurrences: 2

Context: ...    oh = oh - oh_mod      return (oh, ow)   class YolosImageProcessorFast(DetrImageProcessorFast):     def post_process_obj...

[View in documentation](modular_yolos.py_docs.md)

### `YolosObjectDetectionOutput`

Occurrences: 1

Context: ...ts PyTorch.          Args:             outputs ([`YolosObjectDetectionOutput`]):                 Raw outputs of the model.    ...

[View in documentation](modular_yolos.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ...`, *optional*):                 Tensor of shape `(batch_size, 2)` or list of tuples (`tuple[int, int]`) contai...

[View in documentation](modular_yolos.py_docs.md)

### `bottom_right_x`

Occurrences: 1

Context: ...ounding boxes in (top_left_x,         top_left_y, bottom_right_x, bottom_right_y) format. Only supports PyTorch.  ...

[View in documentation](modular_yolos.py_docs.md)

### `bottom_right_y`

Occurrences: 1

Context: ... (top_left_x,         top_left_y, bottom_right_x, bottom_right_y) format. Only supports PyTorch.          Args:   ...

[View in documentation](modular_yolos.py_docs.md)

### `center_to_corners_format`

Occurrences: 2

Context: ...ageProcessorFast  from ...image_transforms import center_to_corners_format from ...utils import (     TensorType,     loggin...

[View in documentation](modular_yolos.py_docs.md)

### `divisible_size`

Occurrences: 1

Context: ...size and the desired output size with multiple of divisible_size.      Args:         image_size (`tuple[int, int]`...

[View in documentation](modular_yolos.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...    TensorType,     logging, )   logger = logging.get_logger(__name__)   def get_size_with_aspect_ratio(     i...

[View in documentation](modular_yolos.py_docs.md)

### `get_size_with_aspect_ratio`

Occurrences: 1

Context: ..., )   logger = logging.get_logger(__name__)   def get_size_with_aspect_ratio(     image_size: tuple[int, int], size: int, max_...

[View in documentation](modular_yolos.py_docs.md)

### `image_processing_detr_fast`

Occurrences: 1

Context: ...nion  import torch  from transformers.models.detr.image_processing_detr_fast import DetrImageProcessorFast  from ...image_tran...

[View in documentation](modular_yolos.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...r(__name__)   def get_size_with_aspect_ratio(     image_size: tuple[int, int], size: int, max_size: Optional[i...

[View in documentation](modular_yolos.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ..._detr_fast import DetrImageProcessorFast  from ...image_transforms import center_to_corners_format from ...utils imp...

[View in documentation](modular_yolos.py_docs.md)

### `img_h`

Occurrences: 4

Context: ...f isinstance(target_sizes, list):                 img_h = torch.Tensor([i[0] for i in target_sizes])     ...

[View in documentation](modular_yolos.py_docs.md)

### `img_w`

Occurrences: 4

Context: ...sor([i[0] for i in target_sizes])                 img_w = torch.Tensor([i[1] for i in target_sizes])     ...

[View in documentation](modular_yolos.py_docs.md)

### `k_value`

Occurrences: 2

Context: ...prob = prob.view(out_logits.shape[0], -1)         k_value = min(top_k, prob.size(1))         topk_values, t...

[View in documentation](modular_yolos.py_docs.md)

### `max_original_size`

Occurrences: 3

Context: ...iginal_size = float(min((height, width)))         max_original_size = float(max((height, width)))         if max_orig...

[View in documentation](modular_yolos.py_docs.md)

### `max_size`

Occurrences: 7

Context: ...atio(     image_size: tuple[int, int], size: int, max_size: Optional[int] = None, mod_size: int = 16 ) -> tu...

[View in documentation](modular_yolos.py_docs.md)

### `min_original_size`

Occurrences: 3

Context: ..._size = None     if max_size is not None:         min_original_size = float(min((height, width)))         max_origina...

[View in documentation](modular_yolos.py_docs.md)

### `mod_size`

Occurrences: 6

Context: ... int], size: int, max_size: Optional[int] = None, mod_size: int = 16 ) -> tuple[int, int]:     """     Compu...

[View in documentation](modular_yolos.py_docs.md)

### `oh_mod`

Occurrences: 2

Context: ...ainder(torch.tensor(ow), mod_size).item()         oh_mod = torch.remainder(torch.tensor(oh), mod_size).ite...

[View in documentation](modular_yolos.py_docs.md)

### `out_bbox`

Occurrences: 2

Context: ...ted by the model.         """         out_logits, out_bbox = outputs.logits, outputs.pred_boxes          if ...

[View in documentation](modular_yolos.py_docs.md)

### `out_logits`

Occurrences: 6

Context: ...ch as predicted by the model.         """         out_logits, out_bbox = outputs.logits, outputs.pred_boxes   ...

[View in documentation](modular_yolos.py_docs.md)

### `ow_mod`

Occurrences: 2

Context: ...h / height)      if mod_size is not None:         ow_mod = torch.remainder(torch.tensor(ow), mod_size).ite...

[View in documentation](modular_yolos.py_docs.md)

### `post_process_instance_segmentation`

Occurrences: 1

Context: ..., "boxes": box})          return results      def post_process_instance_segmentation(self):         raise NotImplementedError("Segment...

[View in documentation](modular_yolos.py_docs.md)

### `post_process_object_detection`

Occurrences: 1

Context: ...ageProcessorFast(DetrImageProcessorFast):     def post_process_object_detection(         self, outputs, threshold: float = 0.5, t...

[View in documentation](modular_yolos.py_docs.md)

### `post_process_panoptic_segmentation`

Occurrences: 1

Context: ...t implemented for Deformable DETR yet.")      def post_process_panoptic_segmentation(self):         raise NotImplementedError("Panopti...

[View in documentation](modular_yolos.py_docs.md)

### `post_process_semantic_segmentation`

Occurrences: 1

Context: ...t implemented for Deformable DETR yet.")      def post_process_semantic_segmentation(self):         raise NotImplementedError("Semanti...

[View in documentation](modular_yolos.py_docs.md)

### `pred_boxes`

Occurrences: 1

Context: ...   out_logits, out_bbox = outputs.logits, outputs.pred_boxes          if target_sizes is not None:            ...

[View in documentation](modular_yolos.py_docs.md)

### `raw_size`

Occurrences: 7

Context: ..._size.     """     height, width = image_size     raw_size = None     if max_size is not None:         min_o...

[View in documentation](modular_yolos.py_docs.md)

### `relative`

Occurrences: 1

Context: ...nsqueeze(-1).repeat(1, 1, 4))          # and from relative [0, 1] to absolute [0, height] coordinates       ...

[View in documentation](modular_yolos.py_docs.md)

### `rounding_mode`

Occurrences: 1

Context: ...es = torch.div(topk_indexes, out_logits.shape[2], rounding_mode="floor")         labels = topk_indexes % out_logi...

[View in documentation](modular_yolos.py_docs.md)

### `scale_fct`

Occurrences: 2

Context: ...img_h, img_w = target_sizes.unbind(1)             scale_fct = torch.stack([img_w, img_h, img_w, img_h], dim=1...

[View in documentation](modular_yolos.py_docs.md)

### `target_sizes`

Occurrences: 9

Context: ...n(         self, outputs, threshold: float = 0.5, target_sizes: Union[TensorType, list[tuple]] = None, top_k: in...

[View in documentation](modular_yolos.py_docs.md)

### `top_k`

Occurrences: 3

Context: ...get_sizes: Union[TensorType, list[tuple]] = None, top_k: int = 100     ):         """         Converts th...

[View in documentation](modular_yolos.py_docs.md)

### `top_left_x`

Occurrences: 1

Context: ...orObjectDetection`] into final bounding boxes in (top_left_x,         top_left_y, bottom_right_x, bottom_right...

[View in documentation](modular_yolos.py_docs.md)

### `top_left_y`

Occurrences: 1

Context: ...into final bounding boxes in (top_left_x,         top_left_y, bottom_right_x, bottom_right_y) format. Only sup...

[View in documentation](modular_yolos.py_docs.md)

### `topk_boxes`

Occurrences: 2

Context: ...alue, dim=1)         scores = topk_values         topk_boxes = torch.div(topk_indexes, out_logits.shape[2], ro...

[View in documentation](modular_yolos.py_docs.md)

### `topk_indexes`

Occurrences: 3

Context: ...e = min(top_k, prob.size(1))         topk_values, topk_indexes = torch.topk(prob, k_value, dim=1)         scores...

[View in documentation](modular_yolos.py_docs.md)

### `topk_values`

Occurrences: 2

Context: ...       k_value = min(top_k, prob.size(1))         topk_values, topk_indexes = torch.topk(prob, k_value, dim=1) ...

[View in documentation](modular_yolos.py_docs.md)

### `torch`

Occurrences: 12

Context: ...from typing import Optional, Union  import torch  from transformers.models.detr.image_processing_d...

[View in documentation](modular_yolos.py_docs.md)

### `transformers.models.detr.image_processing_detr_fast`

Occurrences: 1

Context: ...typing import Optional, Union  import torch  from transformers.models.detr.image_processing_detr_fast import DetrImageProcessorFast  from ...image_tran...

[View in documentation](modular_yolos.py_docs.md)

### `typing`

Occurrences: 1

Context: ...from typing import Optional, Union  import torch  from transf...

[View in documentation](modular_yolos.py_docs.md)

