# Keywords: image_processing_owlv2.py

**File**: `src/transformers/models/owlv2/image_processing_owlv2.py`
**Keywords extracted**: 131

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transf...

[View in documentation](image_processing_owlv2.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import ( ...

[View in documentation](image_processing_owlv2.py_docs.md)

### `ChannelDimension`

Occurrences: 22

Context: ... (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     get_...

[View in documentation](image_processing_owlv2.py_docs.md)

### `FloatTensor`

Occurrences: 2

Context: ...y2) coordinates.      Args:         boxes (`torch.FloatTensor` of shape `(number_of_boxes, 4)`):             Bo...

[View in documentation](image_processing_owlv2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_owlv2.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ...N,     OPENAI_CLIP_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     get_image_size,     ...

[View in documentation](image_processing_owlv2.py_docs.md)

### `NaNs`

Occurrences: 1

Context: ...(input_image)     if np.isnan(min_val):         # NaNs detected, use NaN-safe min/max         min_func =...

[View in documentation](image_processing_owlv2.py_docs.md)

### `Owlv2ImageProcessor`

Occurrences: 2

Context: ...in_val, max_val)      return output_image   class Owlv2ImageProcessor(BaseImageProcessor):     r"""     Constructs an O...

[View in documentation](image_processing_owlv2.py_docs.md)

### `Owlv2ObjectDetectionOutput`

Occurrences: 3

Context: ...if TYPE_CHECKING:     from .modeling_owlv2 import Owlv2ObjectDetectionOutput  logger = logging.get_logger(__name__)   def _sca...

[View in documentation](image_processing_owlv2.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...for OWLv2."""  import warnings from typing import TYPE_CHECKING, Optional, Union  import numpy as np  from ...ima...

[View in documentation](image_processing_owlv2.py_docs.md)

### `TensorType`

Occurrences: 6

Context: ...reprocess_arguments, ) from ...utils import (     TensorType,     filter_out_non_signature_kwargs,     is_scip...

[View in documentation](image_processing_owlv2.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ... = target_sizes.unbind(1)     else:         raise TypeError("`target_sizes` must be a list, tuple or torch.Te...

[View in documentation](image_processing_owlv2.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ...tput shape converted to tuple.      Raises ------ ValueError:         If output_shape length is smaller than t...

[View in documentation](image_processing_owlv2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...    model_input_names = ["pixel_values"]      def __init__(         self,         do_rescale: bool = True,  ...

[View in documentation](image_processing_owlv2.py_docs.md)

### `_clip_warp_output`

Occurrences: 2

Context: ...imensions")      return image, output_shape   def _clip_warp_output(input_image, output_image):     """Clip output im...

[View in documentation](image_processing_owlv2.py_docs.md)

### `_preprocess_resize_output_shape`

Occurrences: 2

Context: ...  iou = inter / union     return iou, union   def _preprocess_resize_output_shape(image, output_shape):     """Validate resize outp...

[View in documentation](image_processing_owlv2.py_docs.md)

### `_scale_boxes`

Occurrences: 3

Context: ...tput  logger = logging.get_logger(__name__)   def _scale_boxes(boxes, target_sizes):     """     Scale batch of ...

[View in documentation](image_processing_owlv2.py_docs.md)

### `_upcast`

Occurrences: 3

Context: ...ransformers.models.owlvit.image_processing_owlvit._upcast def _upcast(t):     # Protects from numerical ove...

[View in documentation](image_processing_owlv2.py_docs.md)

### `anti_aliasing`

Occurrences: 3

Context: ...np.ndarray,         size: dict[str, int],         anti_aliasing: bool = True,         anti_aliasing_sigma=None,  ...

[View in documentation](image_processing_owlv2.py_docs.md)

### `anti_aliasing_sigma`

Occurrences: 9

Context: ...int],         anti_aliasing: bool = True,         anti_aliasing_sigma=None,         data_format: Optional[Union[str, Ch...

[View in documentation](image_processing_owlv2.py_docs.md)

### `batch_boxes`

Occurrences: 6

Context: ...ight_y) format.         """         batch_logits, batch_boxes = outputs.logits, outputs.pred_boxes         batc...

[View in documentation](image_processing_owlv2.py_docs.md)

### `batch_class_logits`

Occurrences: 3

Context: ...pe (batch_size, num_queries, num_classes)         batch_class_logits = torch.max(batch_logits, dim=-1)         batch_s...

[View in documentation](image_processing_owlv2.py_docs.md)

### `batch_labels`

Occurrences: 2

Context: ... torch.sigmoid(batch_class_logits.values)         batch_labels = batch_class_logits.indices          # Convert t...

[View in documentation](image_processing_owlv2.py_docs.md)

### `batch_logits`

Occurrences: 4

Context: ...ht_x, bottom_right_y) format.         """         batch_logits, batch_boxes = outputs.logits, outputs.pred_boxes...

[View in documentation](image_processing_owlv2.py_docs.md)

### `batch_scores`

Occurrences: 2

Context: ..._logits = torch.max(batch_logits, dim=-1)         batch_scores = torch.sigmoid(batch_class_logits.values)       ...

[View in documentation](image_processing_owlv2.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...   Args:         boxes (`torch.Tensor` of shape `(batch_size, num_boxes, 4)`):             Bounding boxes to s...

[View in documentation](image_processing_owlv2.py_docs.md)

### `bottom_right_x`

Occurrences: 2

Context: ...ounding boxes in (top_left_x, top_left_y,         bottom_right_x, bottom_right_y) format.          Args:          ...

[View in documentation](image_processing_owlv2.py_docs.md)

### `bottom_right_y`

Occurrences: 2

Context: ... (top_left_x, top_left_y,         bottom_right_x, bottom_right_y) format.          Args:             outputs ([`Ow...

[View in documentation](image_processing_owlv2.py_docs.md)

### `box_area`

Occurrences: 4

Context: ...ransformers.models.owlvit.image_processing_owlvit.box_area def box_area(boxes):     """     Computes the are...

[View in documentation](image_processing_owlv2.py_docs.md)

### `box_iou`

Occurrences: 3

Context: ...ransformers.models.owlvit.image_processing_owlvit.box_iou def box_iou(boxes1, boxes2):     area1 = box_area...

[View in documentation](image_processing_owlv2.py_docs.md)

### `box_scores`

Occurrences: 2

Context: ...s              mask = alphas[idx] > 0             box_scores = alphas[idx][mask]             boxes = target_bo...

[View in documentation](image_processing_owlv2.py_docs.md)

### `center_to_corners_format`

Occurrences: 3

Context: ...t_size_dict from ...image_transforms import (     center_to_corners_format,     pad,     to_channel_dimension_format, ) from...

[View in documentation](image_processing_owlv2.py_docs.md)

### `channels_first`

Occurrences: 2

Context: ... output image. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_owlv2.py_docs.md)

### `channels_last`

Occurrences: 2

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_owlv2.py_docs.md)

### `constant_values`

Occurrences: 1

Context: ..., size - height), (0, size - width)),             constant_values=0.0,             data_format=data_format,        ...

[View in documentation](image_processing_owlv2.py_docs.md)

### `data_format`

Occurrences: 11

Context: ...         self,         image: np.ndarray,         data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_owlv2.py_docs.md)

### `do_normalize`

Occurrences: 15

Context: ...by `resample` in the `preprocess` method.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_owlv2.py_docs.md)

### `do_pad`

Occurrences: 13

Context: ...` in the `preprocess`             method.         do_pad (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_owlv2.py_docs.md)

### `do_rescale`

Occurrences: 19

Context: ...ucts an OWLv2 image processor.      Args:         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_owlv2.py_docs.md)

### `do_resize`

Occurrences: 13

Context: ...     `do_pad` in the `preprocess` method.         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_owlv2.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 2

Context: ...nts, ) from ...utils import (     TensorType,     filter_out_non_signature_kwargs,     is_scipy_available,     is_torch_available, ...

[View in documentation](image_processing_owlv2.py_docs.md)

### `gaussian_filter`

Occurrences: 1

Context: ...                     )             filtered = ndi.gaussian_filter(image, anti_aliasing_sigma, cval=cval, mode=ndi_m...

[View in documentation](image_processing_owlv2.py_docs.md)

### `get_image_size`

Occurrences: 2

Context: ...sion,     ImageInput,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scale...

[View in documentation](image_processing_owlv2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...port Owlv2ObjectDetectionOutput  logger = logging.get_logger(__name__)   def _scale_boxes(boxes, target_sizes)...

[View in documentation](image_processing_owlv2.py_docs.md)

### `get_size_dict`

Occurrences: 2

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     center_to_c...

[View in documentation](image_processing_owlv2.py_docs.md)

### `grid_mode`

Occurrences: 1

Context: ...m_factors, order=order, mode=ndi_mode, cval=cval, grid_mode=True)          image = _clip_warp_output(image, o...

[View in documentation](image_processing_owlv2.py_docs.md)

### `image_guided_detection`

Occurrences: 2

Context: ...Converts the output of [`OwlViTForObjectDetection.image_guided_detection`] into the format expected by the COCO         ap...

[View in documentation](image_processing_owlv2.py_docs.md)

### `image_height`

Occurrences: 3

Context: ... isinstance(target_sizes, (list, tuple)):         image_height = torch.tensor([i[0] for i in target_sizes])     ...

[View in documentation](image_processing_owlv2.py_docs.md)

### `image_mean`

Occurrences: 16

Context: ...r in the `preprocess`             method.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_owlv2.py_docs.md)

### `image_processing_owlvit`

Occurrences: 5

Context: ... boxes   # Copied from transformers.models.owlvit.image_processing_owlvit._upcast def _upcast(t):     # Protects from numer...

[View in documentation](image_processing_owlv2.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ING, Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size...

[View in documentation](image_processing_owlv2.py_docs.md)

### `image_std`

Occurrences: 16

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_owlv2.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     center_to_corners_format,     pad,  ...

[View in documentation](image_processing_owlv2.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...  pad,     to_channel_dimension_format, ) from ...image_utils import (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_ST...

[View in documentation](image_processing_owlv2.py_docs.md)

### `image_width`

Occurrences: 3

Context: ...orch.tensor([i[0] for i in target_sizes])         image_width = torch.tensor([i[1] for i in target_sizes])     ...

[View in documentation](image_processing_owlv2.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 2

Context: ...,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](image_processing_owlv2.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...  to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format) for image in images         ] ...

[View in documentation](image_processing_owlv2.py_docs.md)

### `input_data_format`

Occurrences: 21

Context: ...nal[Union[str, ChannelDimension]] = None,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_owlv2.py_docs.md)

### `input_image`

Occurrences: 5

Context: ...eturn image, output_shape   def _clip_warp_output(input_image, output_image):     """Clip output image to range...

[View in documentation](image_processing_owlv2.py_docs.md)

### `input_shape`

Occurrences: 6

Context: ...ut_shape)     output_ndim = len(output_shape)     input_shape = image.shape     if output_ndim > image.ndim:   ...

[View in documentation](image_processing_owlv2.py_docs.md)

### `is_floating_point`

Occurrences: 1

Context: ... upcasting to the equivalent higher type     if t.is_floating_point():         return t if t.dtype in (torch.float32,...

[View in documentation](image_processing_owlv2.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...age_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_owlv2.py_docs.md)

### `is_scipy_available`

Occurrences: 2

Context: ...sorType,     filter_out_non_signature_kwargs,     is_scipy_available,     is_torch_available,     is_vision_available,...

[View in documentation](image_processing_owlv2.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...non_signature_kwargs,     is_scipy_available,     is_torch_available,     is_vision_available,     logging,     requir...

[View in documentation](image_processing_owlv2.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...  is_scipy_available,     is_torch_available,     is_vision_available,     logging,     requires_backends, )   if is_to...

[View in documentation](image_processing_owlv2.py_docs.md)

### `left_top`

Occurrences: 2

Context: ...ox_area(boxes1)     area2 = box_area(boxes2)      left_top = torch.max(boxes1[:, None, :2], boxes2[:, :2])  ...

[View in documentation](image_processing_owlv2.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_owlv2.py_docs.md)

### `max_func`

Occurrences: 3

Context: ...safe min/max         min_func = np.nanmin         max_func = np.nanmax         min_val = min_func(input_imag...

[View in documentation](image_processing_owlv2.py_docs.md)

### `max_score`

Occurrences: 3

Context: ...ifferent query, or will not be shown.             max_score = torch.max(query_scores) + 1e-6             quer...

[View in documentation](image_processing_owlv2.py_docs.md)

### `max_size`

Occurrences: 5

Context: ...that's why we have to scale boxes to max size     max_size = torch.max(image_height, image_width)      scale...

[View in documentation](image_processing_owlv2.py_docs.md)

### `max_val`

Occurrences: 2

Context: ...  min_func = np.min         max_func = np.max     max_val = max_func(input_image)      output_image = np.cl...

[View in documentation](image_processing_owlv2.py_docs.md)

### `min_func`

Occurrences: 3

Context: ...    # NaNs detected, use NaN-safe min/max         min_func = np.nanmin         max_func = np.nanmax         ...

[View in documentation](image_processing_owlv2.py_docs.md)

### `min_val`

Occurrences: 4

Context: ...ut image, which is modified in-place.     """     min_val = np.min(input_image)     if np.isnan(min_val):  ...

[View in documentation](image_processing_owlv2.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...arameter in the `preprocess` method.     """      model_input_names = ["pixel_values"]      def __init__(         sel...

[View in documentation](image_processing_owlv2.py_docs.md)

### `ndi_mode`

Occurrences: 3

Context: ... by np.pad to those used by scipy.ndimage         ndi_mode = "mirror"         cval = 0         order = 1    ...

[View in documentation](image_processing_owlv2.py_docs.md)

### `ndimage`

Occurrences: 2

Context: ...L  if is_scipy_available():     from scipy import ndimage as ndi  if TYPE_CHECKING:     from .modeling_owlv...

[View in documentation](image_processing_owlv2.py_docs.md)

### `nms_threshold`

Occurrences: 4

Context: ...ge_guided_detection(self, outputs, threshold=0.0, nms_threshold=0.3, target_sizes=None):         """         Conv...

[View in documentation](image_processing_owlv2.py_docs.md)

### `num_boxes`

Occurrences: 2

Context: ...     boxes (`torch.Tensor` of shape `(batch_size, num_boxes, 4)`):             Bounding boxes to scale. Each ...

[View in documentation](image_processing_owlv2.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                 - `"chann...

[View in documentation](image_processing_owlv2.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ...# batch_logits of shape (batch_size, num_queries, num_classes)         batch_class_logits = torch.max(batch_log...

[View in documentation](image_processing_owlv2.py_docs.md)

### `num_queries`

Occurrences: 1

Context: ...s")          # batch_logits of shape (batch_size, num_queries, num_classes)         batch_class_logits = torch....

[View in documentation](image_processing_owlv2.py_docs.md)

### `number_of_boxes`

Occurrences: 1

Context: ...gs:         boxes (`torch.FloatTensor` of shape `(number_of_boxes, 4)`):             Boxes for which the area will ...

[View in documentation](image_processing_owlv2.py_docs.md)

### `numerical`

Occurrences: 1

Context: ...wlvit._upcast def _upcast(t):     # Protects from numerical overflows in multiplications by upcasting to the ...

[View in documentation](image_processing_owlv2.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...ing import TYPE_CHECKING, Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_owlv2.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...g_sigma = np.atleast_1d(anti_aliasing_sigma) * np.ones_like(factors)                 if np.any(anti_aliasing_...

[View in documentation](image_processing_owlv2.py_docs.md)

### `output_image`

Occurrences: 6

Context: ...output_shape   def _clip_warp_output(input_image, output_image):     """Clip output image to range of values of ...

[View in documentation](image_processing_owlv2.py_docs.md)

### `output_ndim`

Occurrences: 5

Context: ...   """     output_shape = tuple(output_shape)     output_ndim = len(output_shape)     input_shape = image.shape...

[View in documentation](image_processing_owlv2.py_docs.md)

### `output_shape`

Occurrences: 16

Context: ...nion   def _preprocess_resize_output_shape(image, output_shape):     """Validate resize output shape according t...

[View in documentation](image_processing_owlv2.py_docs.md)

### `output_shape_length`

Occurrences: 1

Context: ...haped if its number of dimensions is not equal to output_shape_length.      """     output_shape = tuple(output_shape) ...

[View in documentation](image_processing_owlv2.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...ocess` method.     """      model_input_names = ["pixel_values"]      def __init__(         self,         do_res...

[View in documentation](image_processing_owlv2.py_docs.md)

### `post_process_image_guided_detection`

Occurrences: 2

Context: ...lvit.image_processing_owlvit.OwlViTImageProcessor.post_process_image_guided_detection     def post_process_image_guided_detection(self,...

[View in documentation](image_processing_owlv2.py_docs.md)

### `post_process_object_detection`

Occurrences: 2

Context: ...lvit.image_processing_owlvit.OwlViTImageProcessor.post_process_object_detection with OwlViT->Owlv2     def post_process_object_de...

[View in documentation](image_processing_owlv2.py_docs.md)

### `pred_boxes`

Occurrences: 1

Context: ...tch_logits, batch_boxes = outputs.logits, outputs.pred_boxes         batch_size = len(batch_logits)          i...

[View in documentation](image_processing_owlv2.py_docs.md)

### `preprocess`

Occurrences: 11

Context: ...be overridden by `do_rescale` in             the `preprocess` method.         rescale_factor (`int` or `float`...

[View in documentation](image_processing_owlv2.py_docs.md)

### `query_alphas`

Occurrences: 4

Context: ...core = torch.max(query_scores) + 1e-6             query_alphas = (query_scores - (max_score * 0.1)) / (max_score...

[View in documentation](image_processing_owlv2.py_docs.md)

### `query_scores`

Occurrences: 6

Context: ...for boxes matching the current query:             query_scores = scores[idx]             if not query_scores.non...

[View in documentation](image_processing_owlv2.py_docs.md)

### `relative`

Occurrences: 2

Context: ...rners_format(batch_boxes)          # Convert from relative [0, 1] to absolute [0, height] coordinates       ...

[View in documentation](image_processing_owlv2.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...ilable,     is_vision_available,     logging,     requires_backends, )   if is_torch_available():     import torch   ...

[View in documentation](image_processing_owlv2.py_docs.md)

### `rescale_factor`

Occurrences: 16

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by `do_rescale` in           ...

[View in documentation](image_processing_owlv2.py_docs.md)

### `resize`

Occurrences: 11

Context: ...utput_shape(image, output_shape):     """Validate resize output shape according to input image.      Args:...

[View in documentation](image_processing_owlv2.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...tional[Union[float, list[float]]] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_owlv2.py_docs.md)

### `right_bottom`

Occurrences: 2

Context: ...oxes1[:, None, :2], boxes2[:, :2])  # [N,M,2]     right_bottom = torch.min(boxes1[:, None, 2:], boxes2[:, 2:])  ...

[View in documentation](image_processing_owlv2.py_docs.md)

### `scale_factor`

Occurrences: 4

Context: ..._size = torch.max(image_height, image_width)      scale_factor = torch.stack([max_size, max_size, max_size, max_...

[View in documentation](image_processing_owlv2.py_docs.md)

### `scipy`

Occurrences: 3

Context: ...    import PIL  if is_scipy_available():     from scipy import ndimage as ndi  if TYPE_CHECKING:     from...

[View in documentation](image_processing_owlv2.py_docs.md)

### `target_boxes`

Occurrences: 10

Context: ...hot object detection.         """         logits, target_boxes = outputs.logits, outputs.target_pred_boxes      ...

[View in documentation](image_processing_owlv2.py_docs.md)

### `target_pred_boxes`

Occurrences: 1

Context: ...   logits, target_boxes = outputs.logits, outputs.target_pred_boxes          if target_sizes is not None and len(logi...

[View in documentation](image_processing_owlv2.py_docs.md)

### `target_sizes`

Occurrences: 23

Context: ...ng.get_logger(__name__)   def _scale_boxes(boxes, target_sizes):     """     Scale batch of bounding boxes to th...

[View in documentation](image_processing_owlv2.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...": images}         return BatchFeature(data=data, tensor_type=return_tensors)      # Copied from transformers.m...

[View in documentation](image_processing_owlv2.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 5

Context: ...port (     center_to_corners_format,     pad,     to_channel_dimension_format, ) from ...image_utils import (     OPENAI_CLIP_M...

[View in documentation](image_processing_owlv2.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...s_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_owlv2.py_docs.md)

### `top_left_x`

Occurrences: 2

Context: ...orObjectDetection`] into final bounding boxes in (top_left_x, top_left_y,         bottom_right_x, bottom_right...

[View in documentation](image_processing_owlv2.py_docs.md)

### `top_left_y`

Occurrences: 2

Context: ...ction`] into final bounding boxes in (top_left_x, top_left_y,         bottom_right_x, bottom_right_y) format. ...

[View in documentation](image_processing_owlv2.py_docs.md)

### `torch`

Occurrences: 30

Context: ...backends, )   if is_torch_available():     import torch   if is_vision_available():     import PIL  if is...

[View in documentation](image_processing_owlv2.py_docs.md)

### `transformers.models.owlvit.image_processing_owlvit.OwlViTImageProcessor.post_process_image_guided_detection`

Occurrences: 1

Context: ...oxes})          return results      # Copied from transformers.models.owlvit.image_processing_owlvit.OwlViTImageProcessor.post_process_image_guided_detection     def post_process_image_guided_detection(self,...

[View in documentation](image_processing_owlv2.py_docs.md)

### `transformers.models.owlvit.image_processing_owlvit.OwlViTImageProcessor.post_process_object_detection`

Occurrences: 1

Context: ...a, tensor_type=return_tensors)      # Copied from transformers.models.owlvit.image_processing_owlvit.OwlViTImageProcessor.post_process_object_detection with OwlViT->Owlv2     def post_process_object_de...

[View in documentation](image_processing_owlv2.py_docs.md)

### `transformers.models.owlvit.image_processing_owlvit._upcast`

Occurrences: 1

Context: ...s * scale_factor     return boxes   # Copied from transformers.models.owlvit.image_processing_owlvit._upcast def _upcast(t):     # Protects from numerical ove...

[View in documentation](image_processing_owlv2.py_docs.md)

### `transformers.models.owlvit.image_processing_owlvit.box_area`

Occurrences: 1

Context: ....int32, torch.int64) else t.int()   # Copied from transformers.models.owlvit.image_processing_owlvit.box_area def box_area(boxes):     """     Computes the are...

[View in documentation](image_processing_owlv2.py_docs.md)

### `transformers.models.owlvit.image_processing_owlvit.box_iou`

Occurrences: 1

Context: ...0]) * (boxes[:, 3] - boxes[:, 1])   # Copied from transformers.models.owlvit.image_processing_owlvit.box_iou def box_iou(boxes1, boxes2):     area1 = box_area...

[View in documentation](image_processing_owlv2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ocessor class for OWLv2."""  import warnings from typing import TYPE_CHECKING, Optional, Union  import num...

[View in documentation](image_processing_owlv2.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...uti...

[View in documentation](image_processing_owlv2.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 3

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...utils import (     TensorType,     fil...

[View in documentation](image_processing_owlv2.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...nd is_scaled_image(images[0]):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_owlv2.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...e. """Image processor class for OWLv2."""  import warnings from typing import TYPE_CHECKING, Optional, Union...

[View in documentation](image_processing_owlv2.py_docs.md)

### `width_height`

Occurrences: 3

Context: ...xes1[:, None, 2:], boxes2[:, 2:])  # [N,M,2]      width_height = (right_bottom - left_top).clamp(min=0)  # [N,M,...

[View in documentation](image_processing_owlv2.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...cores         results = []         alphas = torch.zeros_like(scores)          for idx in range(target_boxes.sh...

[View in documentation](image_processing_owlv2.py_docs.md)

### `zoom_factors`

Occurrences: 2

Context: ...      else:             filtered = image          zoom_factors = [1 / f for f in factors]         out = ndi.zoom...

[View in documentation](image_processing_owlv2.py_docs.md)

