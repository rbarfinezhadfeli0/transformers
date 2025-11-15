# Keywords: image_processing_owlvit_fast.py

**File**: `src/transformers/models/owlvit/image_processing_owlvit_fast.py`
**Keywords extracted**: 65

---

## Keyword Index

### `.image_processing_owlvit`

Occurrences: 2

Context: ...es"]      # Copied from transformers.models.owlvit.image_processing_owlvit.OwlViTImageProcessor.post_process_object_detectio...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `BaseImageProcessorFast`

Occurrences: 2

Context: ...torch  from ...image_processing_utils_fast import BaseImageProcessorFast from ...image_transforms import center_to_corners...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `OPENAI_CLIP_MEAN`

Occurrences: 2

Context: ...nter_to_corners_format from ...image_utils import OPENAI_CLIP_MEAN, OPENAI_CLIP_STD, PILImageResampling from ...util...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `OwlViTImageProcessorFast`

Occurrences: 2

Context: ...ging.get_logger(__name__)   @auto_docstring class OwlViTImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `OwlViTObjectDetectionOutput`

Occurrences: 3

Context: ...f TYPE_CHECKING:     from .modeling_owlvit import OwlViTObjectDetectionOutput   logger = logging.get_logger(__name__)   @auto_d...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...processor class for OwlViT"""  from typing import TYPE_CHECKING, Optional, Union  import torch  from ...image_pro...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...CLIP_STD, PILImageResampling from ...utils import TensorType, auto_docstring, logging from .image_processing_o...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...en(target_sizes) != batch_size:             raise ValueError("Make sure that you pass in as many target sizes ...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `_scale_boxes`

Occurrences: 3

Context: ...ing, logging from .image_processing_owlvit import _scale_boxes, box_iou   if TYPE_CHECKING:     from .modeling_o...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...LImageResampling from ...utils import TensorType, auto_docstring, logging from .image_processing_owlvit import _sc...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `batch_boxes`

Occurrences: 6

Context: ...ight_y) format.         """         batch_logits, batch_boxes = outputs.logits, outputs.pred_boxes         batc...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `batch_class_logits`

Occurrences: 3

Context: ...pe (batch_size, num_queries, num_classes)         batch_class_logits = torch.max(batch_logits, dim=-1)         batch_s...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `batch_labels`

Occurrences: 2

Context: ... torch.sigmoid(batch_class_logits.values)         batch_labels = batch_class_logits.indices          # Convert t...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `batch_logits`

Occurrences: 4

Context: ...ht_x, bottom_right_y) format.         """         batch_logits, batch_boxes = outputs.logits, outputs.pred_boxes...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `batch_scores`

Occurrences: 2

Context: ..._logits = torch.max(batch_logits, dim=-1)         batch_scores = torch.sigmoid(batch_class_logits.values)       ...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...`, *optional*):                 Tensor of shape `(batch_size, 2)` or list of tuples (`tuple[int, int]`) contai...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `bottom_right_x`

Occurrences: 2

Context: ...ounding boxes in (top_left_x, top_left_y,         bottom_right_x, bottom_right_y) format.          Args:          ...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `bottom_right_y`

Occurrences: 2

Context: ... (top_left_x, top_left_y,         bottom_right_x, bottom_right_y) format.          Args:             outputs ([`Ow...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `box_iou`

Occurrences: 2

Context: ...rom .image_processing_owlvit import _scale_boxes, box_iou   if TYPE_CHECKING:     from .modeling_owlvit imp...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `box_scores`

Occurrences: 2

Context: ...s              mask = alphas[idx] > 0             box_scores = alphas[idx][mask]             boxes = target_bo...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `center_to_corners_format`

Occurrences: 3

Context: ...mageProcessorFast from ...image_transforms import center_to_corners_format from ...image_utils import OPENAI_CLIP_MEAN, OPEN...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...8, "width": 768}     default_to_square = True     crop_size = {"height": 768, "width": 768}     do_resize = T...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `default_to_square`

Occurrences: 1

Context: ..._STD     size = {"height": 768, "width": 768}     default_to_square = True     crop_size = {"height": 768, "width": 7...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `do_center_crop`

Occurrences: 1

Context: ...ght": 768, "width": 768}     do_resize = True     do_center_crop = False     do_rescale = True     do_normalize = ...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `do_convert_rgb`

Occurrences: 1

Context: ...    do_rescale = True     do_normalize = None     do_convert_rgb = None     model_input_names = ["pixel_values"]  ...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ... do_center_crop = False     do_rescale = True     do_normalize = None     do_convert_rgb = None     model_input_...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `do_rescale`

Occurrences: 1

Context: ...  do_resize = True     do_center_crop = False     do_rescale = True     do_normalize = None     do_convert_rgb...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...    crop_size = {"height": 768, "width": 768}     do_resize = True     do_center_crop = False     do_rescale ...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...rt OwlViTObjectDetectionOutput   logger = logging.get_logger(__name__)   @auto_docstring class OwlViTImageProc...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `image_guided_detection`

Occurrences: 2

Context: ...Converts the output of [`OwlViTForObjectDetection.image_guided_detection`] into the format expected by the COCO         ap...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...t):     resample = PILImageResampling.BICUBIC     image_mean = OPENAI_CLIP_MEAN     image_std = OPENAI_CLIP_ST...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `image_processing_owlvit`

Occurrences: 3

Context: ... import TensorType, auto_docstring, logging from .image_processing_owlvit import _scale_boxes, box_iou   if TYPE_CHECKING: ...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ..._CHECKING, Optional, Union  import torch  from ...image_processing_utils_fast import BaseImageProcessorFast from ...image_trans...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...ing.BICUBIC     image_mean = OPENAI_CLIP_MEAN     image_std = OPENAI_CLIP_STD     size = {"height": 768, "wid...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ..._utils_fast import BaseImageProcessorFast from ...image_transforms import center_to_corners_format from ...image_uti...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ransforms import center_to_corners_format from ...image_utils import OPENAI_CLIP_MEAN, OPENAI_CLIP_STD, PILImag...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `max_score`

Occurrences: 3

Context: ...ifferent query, or will not be shown.             max_score = torch.max(query_scores) + 1e-6             quer...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...do_normalize = None     do_convert_rgb = None     model_input_names = ["pixel_values"]      # Copied from transformer...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `modeling_owlvit`

Occurrences: 1

Context: ...cale_boxes, box_iou   if TYPE_CHECKING:     from .modeling_owlvit import OwlViTObjectDetectionOutput   logger = log...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `nms_threshold`

Occurrences: 4

Context: ...ge_guided_detection(self, outputs, threshold=0.0, nms_threshold=0.3, target_sizes=None):         """         Conv...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ...# batch_logits of shape (batch_size, num_queries, num_classes)         batch_class_logits = torch.max(batch_log...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `num_queries`

Occurrences: 1

Context: ...s")          # batch_logits of shape (batch_size, num_queries, num_classes)         batch_class_logits = torch....

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...  do_convert_rgb = None     model_input_names = ["pixel_values"]      # Copied from transformers.models.owlvit.i...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `post_process_image_guided_detection`

Occurrences: 2

Context: ...lvit.image_processing_owlvit.OwlViTImageProcessor.post_process_image_guided_detection     def post_process_image_guided_detection(self,...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `post_process_object_detection`

Occurrences: 2

Context: ...lvit.image_processing_owlvit.OwlViTImageProcessor.post_process_object_detection     def post_process_object_detection(         se...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `pred_boxes`

Occurrences: 1

Context: ...tch_logits, batch_boxes = outputs.logits, outputs.pred_boxes         batch_size = len(batch_logits)          i...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `query_alphas`

Occurrences: 4

Context: ...core = torch.max(query_scores) + 1e-6             query_alphas = (query_scores - (max_score * 0.1)) / (max_score...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `query_scores`

Occurrences: 6

Context: ...for boxes matching the current query:             query_scores = scores[idx]             if not query_scores.non...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `relative`

Occurrences: 2

Context: ...rners_format(batch_boxes)          # Convert from relative [0, 1] to absolute [0, height] coordinates       ...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `target_boxes`

Occurrences: 10

Context: ...hot object detection.         """         logits, target_boxes = outputs.logits, outputs.target_pred_boxes      ...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `target_pred_boxes`

Occurrences: 1

Context: ...   logits, target_boxes = outputs.logits, outputs.target_pred_boxes          if target_sizes is not None and len(logi...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `target_sizes`

Occurrences: 15

Context: ...nOutput",         threshold: float = 0.1,         target_sizes: Optional[Union[TensorType, list[tuple]]] = None,...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `top_left_x`

Occurrences: 2

Context: ...orObjectDetection`] into final bounding boxes in (top_left_x, top_left_y,         bottom_right_x, bottom_right...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `top_left_y`

Occurrences: 2

Context: ...ction`] into final bounding boxes in (top_left_x, top_left_y,         bottom_right_x, bottom_right_y) format. ...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `torch`

Occurrences: 11

Context: ...ing import TYPE_CHECKING, Optional, Union  import torch  from ...image_processing_utils_fast import BaseI...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `transformers.models.owlvit.image_processing_owlvit.OwlViTImageProcessor.post_process_image_guided_detection`

Occurrences: 1

Context: ...oxes})          return results      # Copied from transformers.models.owlvit.image_processing_owlvit.OwlViTImageProcessor.post_process_image_guided_detection     def post_process_image_guided_detection(self,...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `transformers.models.owlvit.image_processing_owlvit.OwlViTImageProcessor.post_process_object_detection`

Occurrences: 1

Context: ...input_names = ["pixel_values"]      # Copied from transformers.models.owlvit.image_processing_owlvit.OwlViTImageProcessor.post_process_object_detection     def post_process_object_detection(         se...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ..."""Fast Image processor class for OwlViT"""  from typing import TYPE_CHECKING, Optional, Union  import tor...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...cores         results = []         alphas = torch.zeros_like(scores)          for idx in range(target_boxes.sh...

[View in documentation](image_processing_owlvit_fast.py_docs.md)

