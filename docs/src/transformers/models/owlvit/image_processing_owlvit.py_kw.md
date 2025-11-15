# Keywords: image_processing_owlvit.py

**File**: `src/transformers/models/owlvit/image_processing_owlvit.py`
**Keywords extracted**: 110

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transf...

[View in documentation](image_processing_owlvit.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import ( ...

[View in documentation](image_processing_owlvit.py_docs.md)

### `ChannelDimension`

Occurrences: 28

Context: ... (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     infe...

[View in documentation](image_processing_owlvit.py_docs.md)

### `DetrImageProcessor`

Occurrences: 1

Context: ...om transformers.models.detr.image_processing_detr.DetrImageProcessor.rescale     def rescale(         self,         im...

[View in documentation](image_processing_owlvit.py_docs.md)

### `FloatTensor`

Occurrences: 2

Context: ...y2) coordinates.      Args:         boxes (`torch.FloatTensor` of shape `(number_of_boxes, 4)`):             Bo...

[View in documentation](image_processing_owlvit.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_owlvit.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ...N,     OPENAI_CLIP_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     infer_channel_dimens...

[View in documentation](image_processing_owlvit.py_docs.md)

### `ImageProcessingMixin`

Occurrences: 1

Context: ...cessor.      This image processor inherits from [`ImageProcessingMixin`] which contains most of the main methods. Users ...

[View in documentation](image_processing_owlvit.py_docs.md)

### `OwlViTImageProcessor`

Occurrences: 2

Context: ...ou, union   @requires(backends=("vision",)) class OwlViTImageProcessor(BaseImageProcessor):     r"""     Constructs an O...

[View in documentation](image_processing_owlvit.py_docs.md)

### `OwlViTObjectDetectionOutput`

Occurrences: 3

Context: ...f TYPE_CHECKING:     from .modeling_owlvit import OwlViTObjectDetectionOutput  if is_torch_available():     import torch   logg...

[View in documentation](image_processing_owlvit.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...processor class for OwlViT"""  from typing import TYPE_CHECKING, Optional, Union  import numpy as np  from ...ima...

[View in documentation](image_processing_owlvit.py_docs.md)

### `TensorType`

Occurrences: 6

Context: ...date_preprocess_arguments, ) from ...utils import TensorType, filter_out_non_signature_kwargs, is_torch_availa...

[View in documentation](image_processing_owlvit.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ... = target_sizes.unbind(1)     else:         raise TypeError("`target_sizes` must be a list, tuple or torch.Te...

[View in documentation](image_processing_owlvit.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...in size or "width" not in size:             raise ValueError("size dictionary must contain height and width ke...

[View in documentation](image_processing_owlvit.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...    model_input_names = ["pixel_values"]      def __init__(         self,         do_resize=True,         si...

[View in documentation](image_processing_owlvit.py_docs.md)

### `_scale_boxes`

Occurrences: 3

Context: ... in (torch.int32, torch.int64) else t.int()   def _scale_boxes(boxes, target_sizes):     """     Scale batch of ...

[View in documentation](image_processing_owlvit.py_docs.md)

### `_upcast`

Occurrences: 2

Context: ...rch   logger = logging.get_logger(__name__)   def _upcast(t):     # Protects from numerical overflows in mu...

[View in documentation](image_processing_owlvit.py_docs.md)

### `batch_boxes`

Occurrences: 6

Context: ...ight_y) format.         """         batch_logits, batch_boxes = outputs.logits, outputs.pred_boxes         batc...

[View in documentation](image_processing_owlvit.py_docs.md)

### `batch_class_logits`

Occurrences: 3

Context: ...pe (batch_size, num_queries, num_classes)         batch_class_logits = torch.max(batch_logits, dim=-1)         batch_s...

[View in documentation](image_processing_owlvit.py_docs.md)

### `batch_labels`

Occurrences: 2

Context: ... torch.sigmoid(batch_class_logits.values)         batch_labels = batch_class_logits.indices          # Convert t...

[View in documentation](image_processing_owlvit.py_docs.md)

### `batch_logits`

Occurrences: 4

Context: ...ht_x, bottom_right_y) format.         """         batch_logits, batch_boxes = outputs.logits, outputs.pred_boxes...

[View in documentation](image_processing_owlvit.py_docs.md)

### `batch_scores`

Occurrences: 2

Context: ..._logits = torch.max(batch_logits, dim=-1)         batch_scores = torch.sigmoid(batch_class_logits.values)       ...

[View in documentation](image_processing_owlvit.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...   Args:         boxes (`torch.Tensor` of shape `(batch_size, num_boxes, 4)`):             Bounding boxes to s...

[View in documentation](image_processing_owlvit.py_docs.md)

### `bottom_right_x`

Occurrences: 2

Context: ...ounding boxes in (top_left_x, top_left_y,         bottom_right_x, bottom_right_y) format.          Args:          ...

[View in documentation](image_processing_owlvit.py_docs.md)

### `bottom_right_y`

Occurrences: 2

Context: ... (top_left_x, top_left_y,         bottom_right_x, bottom_right_y) format.          Args:             outputs ([`Ow...

[View in documentation](image_processing_owlvit.py_docs.md)

### `box_area`

Occurrences: 3

Context: ...xes = boxes * scale_factor     return boxes   def box_area(boxes):     """     Computes the area of a set of...

[View in documentation](image_processing_owlvit.py_docs.md)

### `box_iou`

Occurrences: 2

Context: ... boxes[:, 0]) * (boxes[:, 3] - boxes[:, 1])   def box_iou(boxes1, boxes2):     area1 = box_area(boxes1)    ...

[View in documentation](image_processing_owlvit.py_docs.md)

### `box_scores`

Occurrences: 2

Context: ...s              mask = alphas[idx] > 0             box_scores = alphas[idx][mask]             boxes = target_bo...

[View in documentation](image_processing_owlvit.py_docs.md)

### `center_crop`

Occurrences: 4

Context: ...t_size_dict from ...image_transforms import (     center_crop,     center_to_corners_format,     rescale,     r...

[View in documentation](image_processing_owlvit.py_docs.md)

### `center_to_corners_format`

Occurrences: 3

Context: ......image_transforms import (     center_crop,     center_to_corners_format,     rescale,     resize,     to_channel_dimensio...

[View in documentation](image_processing_owlvit.py_docs.md)

### `channels_first`

Occurrences: 3

Context: ...image is used. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_owlvit.py_docs.md)

### `channels_last`

Occurrences: 3

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_owlvit.py_docs.md)

### `crop_size`

Occurrences: 31

Context: ...at the center. If the input size is smaller than `crop_size` along any edge, the             image is padded ...

[View in documentation](image_processing_owlvit.py_docs.md)

### `data_format`

Occurrences: 15

Context: ...    resample: PILImageResampling.BICUBIC,         data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_owlvit.py_docs.md)

### `default_to_square`

Occurrences: 4

Context: ... "width": 768}         size = get_size_dict(size, default_to_square=True)          crop_size = crop_size if crop_size...

[View in documentation](image_processing_owlvit.py_docs.md)

### `do_center_crop`

Occurrences: 17

Context: ...`do_resize` is set             to `True`.         do_center_crop (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](image_processing_owlvit.py_docs.md)

### `do_normalize`

Occurrences: 16

Context: ... effect if `do_rescale` is set to `True`.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_owlvit.py_docs.md)

### `do_rescale`

Occurrences: 20

Context: ...ect if `do_center_crop` is set to `True`.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_owlvit.py_docs.md)

### `do_resize`

Occurrences: 18

Context: ...ation regarding those methods.      Args:         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_owlvit.py_docs.md)

### `encoded_inputs`

Occurrences: 2

Context: ...ata_format) for image in images         ]         encoded_inputs = BatchFeature(data={"pixel_values": images}, ten...

[View in documentation](image_processing_owlvit.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 2

Context: ...ess_arguments, ) from ...utils import TensorType, filter_out_non_signature_kwargs, is_torch_available, logging from ...utils.import...

[View in documentation](image_processing_owlvit.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._available():     import torch   logger = logging.get_logger(__name__)   def _upcast(t):     # Protects from n...

[View in documentation](image_processing_owlvit.py_docs.md)

### `get_size_dict`

Occurrences: 5

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     center_crop...

[View in documentation](image_processing_owlvit.py_docs.md)

### `image_guided_detection`

Occurrences: 2

Context: ...Converts the output of [`OwlViTForObjectDetection.image_guided_detection`] into the format expected by the COCO         ap...

[View in documentation](image_processing_owlvit.py_docs.md)

### `image_height`

Occurrences: 4

Context: ... isinstance(target_sizes, (list, tuple)):         image_height = torch.tensor([i[0] for i in target_sizes])     ...

[View in documentation](image_processing_owlvit.py_docs.md)

### `image_mean`

Occurrences: 17

Context: ...      Whether or not to normalize the input with `image_mean` and `image_std`. Desired output size when applyi...

[View in documentation](image_processing_owlvit.py_docs.md)

### `image_processing_detr`

Occurrences: 1

Context: ...    )      # Copied from transformers.models.detr.image_processing_detr.DetrImageProcessor.rescale     def rescale(      ...

[View in documentation](image_processing_owlvit.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ING, Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size...

[View in documentation](image_processing_owlvit.py_docs.md)

### `image_std`

Occurrences: 17

Context: ...not to normalize the input with `image_mean` and `image_std`. Desired output size when applying             c...

[View in documentation](image_processing_owlvit.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     center_crop,     center_to_corners_f...

[View in documentation](image_processing_owlvit.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...esize,     to_channel_dimension_format, ) from ...image_utils import (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_ST...

[View in documentation](image_processing_owlvit.py_docs.md)

### `image_width`

Occurrences: 4

Context: ...orch.tensor([i[0] for i in target_sizes])         image_width = torch.tensor([i[1] for i in target_sizes])     ...

[View in documentation](image_processing_owlvit.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...kwargs, is_torch_available, logging from ...utils.import_utils import requires   if TYPE_CHECKING:     from .mod...

[View in documentation](image_processing_owlvit.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 2

Context: ...sion,     ImageInput,     PILImageResampling,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](image_processing_owlvit.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...  to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format) for image in images         ] ...

[View in documentation](image_processing_owlvit.py_docs.md)

### `input_data_format`

Occurrences: 25

Context: ...nal[Union[str, ChannelDimension]] = None,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_owlvit.py_docs.md)

### `is_floating_point`

Occurrences: 1

Context: ... upcasting to the equivalent higher type     if t.is_floating_point():         return t if t.dtype in (torch.float32,...

[View in documentation](image_processing_owlvit.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...sampling,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_owlvit.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...port TensorType, filter_out_non_signature_kwargs, is_torch_available, logging from ...utils.import_utils import requir...

[View in documentation](image_processing_owlvit.py_docs.md)

### `left_top`

Occurrences: 2

Context: ...ox_area(boxes1)     area2 = box_area(boxes2)      left_top = torch.max(boxes1[:, None, :2], boxes2[:, :2])  ...

[View in documentation](image_processing_owlvit.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_owlvit.py_docs.md)

### `max_score`

Occurrences: 3

Context: ...ifferent query, or will not be shown.             max_score = torch.max(query_scores) + 1e-6             quer...

[View in documentation](image_processing_owlvit.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ... to be used when normalizing images.     """      model_input_names = ["pixel_values"]      def __init__(         sel...

[View in documentation](image_processing_owlvit.py_docs.md)

### `modeling_owlvit`

Occurrences: 1

Context: ...ils import requires   if TYPE_CHECKING:     from .modeling_owlvit import OwlViTObjectDetectionOutput  if is_torch_a...

[View in documentation](image_processing_owlvit.py_docs.md)

### `nms_threshold`

Occurrences: 4

Context: ...ge_guided_detection(self, outputs, threshold=0.0, nms_threshold=0.3, target_sizes=None):         """         Conv...

[View in documentation](image_processing_owlvit.py_docs.md)

### `num_boxes`

Occurrences: 2

Context: ...     boxes (`torch.Tensor` of shape `(batch_size, num_boxes, 4)`):             Bounding boxes to scale. Each ...

[View in documentation](image_processing_owlvit.py_docs.md)

### `num_channels`

Occurrences: 8

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                 - `"chann...

[View in documentation](image_processing_owlvit.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ...# batch_logits of shape (batch_size, num_queries, num_classes)         batch_class_logits = torch.max(batch_log...

[View in documentation](image_processing_owlvit.py_docs.md)

### `num_queries`

Occurrences: 1

Context: ...s")          # batch_logits of shape (batch_size, num_queries, num_classes)         batch_class_logits = torch....

[View in documentation](image_processing_owlvit.py_docs.md)

### `number_of_boxes`

Occurrences: 1

Context: ...gs:         boxes (`torch.FloatTensor` of shape `(number_of_boxes, 4)`):             Boxes for which the area will ...

[View in documentation](image_processing_owlvit.py_docs.md)

### `numerical`

Occurrences: 1

Context: ...r(__name__)   def _upcast(t):     # Protects from numerical overflows in multiplications by upcasting to the ...

[View in documentation](image_processing_owlvit.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...ing import TYPE_CHECKING, Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_owlvit.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...lizing images.     """      model_input_names = ["pixel_values"]      def __init__(         self,         do_res...

[View in documentation](image_processing_owlvit.py_docs.md)

### `post_process_image_guided_detection`

Occurrences: 1

Context: ..."boxes": boxes})          return results      def post_process_image_guided_detection(self, outputs, threshold=0.0, nms_threshold=0.3, ...

[View in documentation](image_processing_owlvit.py_docs.md)

### `post_process_object_detection`

Occurrences: 1

Context: ...n_tensors)         return encoded_inputs      def post_process_object_detection(         self,         outputs: "OwlViTObjectDete...

[View in documentation](image_processing_owlvit.py_docs.md)

### `pred_boxes`

Occurrences: 1

Context: ...tch_logits, batch_boxes = outputs.logits, outputs.pred_boxes         batch_size = len(batch_logits)          i...

[View in documentation](image_processing_owlvit.py_docs.md)

### `preprocess`

Occurrences: 1

Context: ...)      @filter_out_non_signature_kwargs()     def preprocess(         self,         images: ImageInput,       ...

[View in documentation](image_processing_owlvit.py_docs.md)

### `query_alphas`

Occurrences: 4

Context: ...core = torch.max(query_scores) + 1e-6             query_alphas = (query_scores - (max_score * 0.1)) / (max_score...

[View in documentation](image_processing_owlvit.py_docs.md)

### `query_scores`

Occurrences: 6

Context: ...for boxes matching the current query:             query_scores = scores[idx]             if not query_scores.non...

[View in documentation](image_processing_owlvit.py_docs.md)

### `relative`

Occurrences: 2

Context: ...rners_format(batch_boxes)          # Convert from relative [0, 1] to absolute [0, height] coordinates       ...

[View in documentation](image_processing_owlvit.py_docs.md)

### `requires`

Occurrences: 2

Context: ...ilable, logging from ...utils.import_utils import requires   if TYPE_CHECKING:     from .modeling_owlvit imp...

[View in documentation](image_processing_owlvit.py_docs.md)

### `rescale`

Occurrences: 15

Context: ...   center_crop,     center_to_corners_format,     rescale,     resize,     to_channel_dimension_format, ) f...

[View in documentation](image_processing_owlvit.py_docs.md)

### `rescale_factor`

Occurrences: 20

Context: ...to rescale the input by a certain factor.         rescale_factor (`float`, *optional*, defaults to `1/255`):      ...

[View in documentation](image_processing_owlvit.py_docs.md)

### `rescale_val`

Occurrences: 2

Context: ...lity.         if "rescale" in kwargs:             rescale_val = kwargs.pop("rescale")             kwargs["do_re...

[View in documentation](image_processing_owlvit.py_docs.md)

### `resize`

Occurrences: 10

Context: ...p,     center_to_corners_format,     rescale,     resize,     to_channel_dimension_format, ) from ...image...

[View in documentation](image_processing_owlvit.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...tional[Union[float, list[float]]] = None,         return_tensors: Optional[Union[TensorType, str]] = None,        ...

[View in documentation](image_processing_owlvit.py_docs.md)

### `right_bottom`

Occurrences: 2

Context: ...oxes1[:, None, :2], boxes2[:, :2])  # [N,M,2]     right_bottom = torch.min(boxes1[:, None, 2:], boxes2[:, 2:])  ...

[View in documentation](image_processing_owlvit.py_docs.md)

### `scale_factor`

Occurrences: 4

Context: ...zes` must be a list, tuple or torch.Tensor")      scale_factor = torch.stack([image_width, image_height, image_w...

[View in documentation](image_processing_owlvit.py_docs.md)

### `target_boxes`

Occurrences: 10

Context: ...hot object detection.         """         logits, target_boxes = outputs.logits, outputs.target_pred_boxes      ...

[View in documentation](image_processing_owlvit.py_docs.md)

### `target_pred_boxes`

Occurrences: 1

Context: ...   logits, target_boxes = outputs.logits, outputs.target_pred_boxes          if target_sizes is not None and len(logi...

[View in documentation](image_processing_owlvit.py_docs.md)

### `target_sizes`

Occurrences: 23

Context: ...rch.int64) else t.int()   def _scale_boxes(boxes, target_sizes):     """     Scale batch of bounding boxes to th...

[View in documentation](image_processing_owlvit.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...uts = BatchFeature(data={"pixel_values": images}, tensor_type=return_tensors)         return encoded_inputs    ...

[View in documentation](image_processing_owlvit.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 2

Context: ...r_to_corners_format,     rescale,     resize,     to_channel_dimension_format, ) from ...image_utils import (     OPENAI_CLIP_M...

[View in documentation](image_processing_owlvit.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...s_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_owlvit.py_docs.md)

### `top_left_x`

Occurrences: 2

Context: ...orObjectDetection`] into final bounding boxes in (top_left_x, top_left_y,         bottom_right_x, bottom_right...

[View in documentation](image_processing_owlvit.py_docs.md)

### `top_left_y`

Occurrences: 2

Context: ...ction`] into final bounding boxes in (top_left_x, top_left_y,         bottom_right_x, bottom_right_y) format. ...

[View in documentation](image_processing_owlvit.py_docs.md)

### `torch`

Occurrences: 29

Context: ...ectionOutput  if is_torch_available():     import torch   logger = logging.get_logger(__name__)   def _up...

[View in documentation](image_processing_owlvit.py_docs.md)

### `transformers.models.detr.image_processing_detr.DetrImageProcessor.rescale`

Occurrences: 1

Context: ...           **kwargs,         )      # Copied from transformers.models.detr.image_processing_detr.DetrImageProcessor.rescale     def rescale(         self,         image: np....

[View in documentation](image_processing_owlvit.py_docs.md)

### `typing`

Occurrences: 1

Context: ...nse. """Image processor class for OwlViT"""  from typing import TYPE_CHECKING, Optional, Union  import num...

[View in documentation](image_processing_owlvit.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...uti...

[View in documentation](image_processing_owlvit.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...utils import TensorType, filter_out_no...

[View in documentation](image_processing_owlvit.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...nd is_scaled_image(images[0]):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_owlvit.py_docs.md)

### `width_height`

Occurrences: 3

Context: ...xes1[:, None, 2:], boxes2[:, 2:])  # [N,M,2]      width_height = (right_bottom - left_top).clamp(min=0)  # [N,M,...

[View in documentation](image_processing_owlvit.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...cores         results = []         alphas = torch.zeros_like(scores)          for idx in range(target_boxes.sh...

[View in documentation](image_processing_owlvit.py_docs.md)

