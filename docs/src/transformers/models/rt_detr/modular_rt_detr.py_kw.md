# Keywords: modular_rt_detr.py

**File**: `src/transformers/models/rt_detr/modular_rt_detr.py`
**Keywords extracted**: 110

---

## Keyword Index

### `AnnotationFormat`

Occurrences: 7

Context: ...GENET_DEFAULT_MEAN,     IMAGENET_DEFAULT_STD,     AnnotationFormat,     AnnotationType,     ChannelDimension,     PI...

[View in documentation](modular_rt_detr.py_docs.md)

### `AnnotationType`

Occurrences: 3

Context: ...  IMAGENET_DEFAULT_STD,     AnnotationFormat,     AnnotationType,     ChannelDimension,     PILImageResampling,   ...

[View in documentation](modular_rt_detr.py_docs.md)

### `BaseImageProcessorFast`

Occurrences: 2

Context: ...eature from ...image_processing_utils_fast import BaseImageProcessorFast, SizeDict, get_max_height_width from ...image_tra...

[View in documentation](modular_rt_detr.py_docs.md)

### `BatchFeature`

Occurrences: 4

Context: ...cessorFast  from ...image_processing_utils import BatchFeature from ...image_processing_utils_fast import BaseIm...

[View in documentation](modular_rt_detr.py_docs.md)

### `ChannelDimension`

Occurrences: 5

Context: ...TD,     AnnotationFormat,     AnnotationType,     ChannelDimension,     PILImageResampling,     get_image_size,     ...

[View in documentation](modular_rt_detr.py_docs.md)

### `DetrForObjectDetection`

Occurrences: 1

Context: ...         """         Converts the raw output of [`DetrForObjectDetection`] into final bounding boxes in (top_left_x, top_l...

[View in documentation](modular_rt_detr.py_docs.md)

### `DetrImageProcessorFast`

Occurrences: 2

Context: ...ers.models.detr.image_processing_detr_fast import DetrImageProcessorFast  from ...image_processing_utils import BatchFeatu...

[View in documentation](modular_rt_detr.py_docs.md)

### `DetrObjectDetectionOutput`

Occurrences: 1

Context: ...ts PyTorch.          Args:             outputs ([`DetrObjectDetectionOutput`]):                 Raw outputs of the model.    ...

[View in documentation](modular_rt_detr.py_docs.md)

### `InterpolationMode`

Occurrences: 1

Context: ...ize: SizeDict,         interpolation: Optional["F.InterpolationMode"],         do_rescale: bool,         rescale_fact...

[View in documentation](modular_rt_detr.py_docs.md)

### `NotImplementedError`

Occurrences: 3

Context: ...rocess_instance_segmentation(self):         raise NotImplementedError("Segmentation post-processing is not implemented ...

[View in documentation](modular_rt_detr.py_docs.md)

### `Optional`

Occurrences: 14

Context: ...import pathlib from typing import Optional, Union  import torch from torchvision.transforms....

[View in documentation](modular_rt_detr.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...om_right_x, bottom_right_y) format. Only supports PyTorch.          Args:             outputs ([`DetrObject...

[View in documentation](modular_rt_detr.py_docs.md)

### `RTDetrImageProcessorFast`

Occurrences: 2

Context: ...ints"] = keypoints      return new_target   class RTDetrImageProcessorFast(DetrImageProcessorFast):     resample = PILImageR...

[View in documentation](modular_rt_detr.py_docs.md)

### `RTDetrImageProcessorKwargs`

Occurrences: 3

Context: ...backends, ) from .image_processing_rt_detr import RTDetrImageProcessorKwargs   logger = logging.get_logger(__name__)  SUPPORTE...

[View in documentation](modular_rt_detr.py_docs.md)

### `SizeDict`

Occurrences: 3

Context: ...cessing_utils_fast import BaseImageProcessorFast, SizeDict, get_max_height_width from ...image_transforms im...

[View in documentation](modular_rt_detr.py_docs.md)

### `TensorType`

Occurrences: 3

Context: ...ng_utils import Unpack from ...utils import (     TensorType,     logging,     requires_backends, ) from .imag...

[View in documentation](modular_rt_detr.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...te_annotations, ) from ...processing_utils import Unpack from ...utils import (     TensorType,     loggin...

[View in documentation](modular_rt_detr.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...mat             )         else:             raise ValueError(f"Format {format} is not supported.")         ret...

[View in documentation](modular_rt_detr.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...alid_kwargs = RTDetrImageProcessorKwargs      def __init__(self, **kwargs: Unpack[RTDetrImageProcessorKwargs...

[View in documentation](modular_rt_detr.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...s not supported.")         return target      def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](modular_rt_detr.py_docs.md)

### `as_tensor`

Occurrences: 7

Context: ...mage_id = target["image_id"]     image_id = torch.as_tensor([image_id], dtype=torch.int64, device=image.devic...

[View in documentation](modular_rt_detr.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ...`, *optional*):                 Tensor of shape `(batch_size, 2)` or list of tuples (`tuple[int, int]`) contai...

[View in documentation](modular_rt_detr.py_docs.md)

### `bottom_right_x`

Occurrences: 1

Context: ...ounding boxes in (top_left_x, top_left_y,         bottom_right_x, bottom_right_y) format. Only supports PyTorch.  ...

[View in documentation](modular_rt_detr.py_docs.md)

### `bottom_right_y`

Occurrences: 1

Context: ... (top_left_x, top_left_y,         bottom_right_x, bottom_right_y) format. Only supports PyTorch.          Args:   ...

[View in documentation](modular_rt_detr.py_docs.md)

### `category_id`

Occurrences: 1

Context: ...["iscrowd"] == 0:             classes.append(obj["category_id"])             area.append(obj["area"])          ...

[View in documentation](modular_rt_detr.py_docs.md)

### `center_to_corners_format`

Occurrences: 2

Context: ..._max_height_width from ...image_transforms import center_to_corners_format from ...image_utils import (     IMAGENET_DEFAULT...

[View in documentation](modular_rt_detr.py_docs.md)

### `class_labels`

Occurrences: 1

Context: ...target = {         "image_id": image_id,         "class_labels": classes[keep],         "boxes": boxes[keep],   ...

[View in documentation](modular_rt_detr.py_docs.md)

### `default_to_square`

Occurrences: 1

Context: ...alse     size = {"height": 640, "width": 640}     default_to_square = False     model_input_names = ["pixel_values", ...

[View in documentation](modular_rt_detr.py_docs.md)

### `do_convert_annotations`

Occurrences: 9

Context: ...     format = AnnotationFormat.COCO_DETECTION     do_convert_annotations = True     do_resize = True     do_rescale = True...

[View in documentation](modular_rt_detr.py_docs.md)

### `do_normalize`

Occurrences: 8

Context: ...ue     do_resize = True     do_rescale = True     do_normalize = False     do_pad = False     size = {"height": ...

[View in documentation](modular_rt_detr.py_docs.md)

### `do_pad`

Occurrences: 3

Context: ...   do_rescale = True     do_normalize = False     do_pad = False     size = {"height": 640, "width": 640} ...

[View in documentation](modular_rt_detr.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...nvert_annotations = True     do_resize = True     do_rescale = True     do_normalize = False     do_pad = Fals...

[View in documentation](modular_rt_detr.py_docs.md)

### `do_resize`

Occurrences: 3

Context: ...O_DETECTION     do_convert_annotations = True     do_resize = True     do_rescale = True     do_normalize = F...

[View in documentation](modular_rt_detr.py_docs.md)

### `encoded_inputs`

Occurrences: 3

Context: ...xel_values": torch.stack(images, dim=0)})         encoded_inputs = BatchFeature(data, tensor_type=return_tensors) ...

[View in documentation](modular_rt_detr.py_docs.md)

### `functional`

Occurrences: 3

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from transformers.models.detr.image_process...

[View in documentation](modular_rt_detr.py_docs.md)

### `get_image_size`

Occurrences: 2

Context: ...    ChannelDimension,     PILImageResampling,     get_image_size,     validate_annotations, ) from ...processing_u...

[View in documentation](modular_rt_detr.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort RTDetrImageProcessorKwargs   logger = logging.get_logger(__name__)  SUPPORTED_ANNOTATION_FORMATS = (Annota...

[View in documentation](modular_rt_detr.py_docs.md)

### `get_max_height_width`

Occurrences: 2

Context: ...ils_fast import BaseImageProcessorFast, SizeDict, get_max_height_width from ...image_transforms import center_to_corners...

[View in documentation](modular_rt_detr.py_docs.md)

### `image_height`

Occurrences: 3

Context: ... into the format expected by RT-DETR.     """     image_height, image_width = image.size()[-2:]      image_id = ...

[View in documentation](modular_rt_detr.py_docs.md)

### `image_id`

Occurrences: 6

Context: ...mage_height, image_width = image.size()[-2:]      image_id = target["image_id"]     image_id = torch.as_tens...

[View in documentation](modular_rt_detr.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...):     resample = PILImageResampling.BILINEAR     image_mean = IMAGENET_DEFAULT_MEAN     image_std = IMAGENET_...

[View in documentation](modular_rt_detr.py_docs.md)

### `image_processing_detr_fast`

Occurrences: 1

Context: ...rt functional as F  from transformers.models.detr.image_processing_detr_fast import DetrImageProcessorFast  from ...image_proc...

[View in documentation](modular_rt_detr.py_docs.md)

### `image_processing_rt_detr`

Occurrences: 1

Context: ...Type,     logging,     requires_backends, ) from .image_processing_rt_detr import RTDetrImageProcessorKwargs   logger = logg...

[View in documentation](modular_rt_detr.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ..._detr_fast import DetrImageProcessorFast  from ...image_processing_utils import BatchFeature from ...image_processing_util...

[View in documentation](modular_rt_detr.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_processing_utils_fast import BaseImageProcessorFast, SizeDict, get_max_...

[View in documentation](modular_rt_detr.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...LINEAR     image_mean = IMAGENET_DEFAULT_MEAN     image_std = IMAGENET_DEFAULT_STD     format = AnnotationFor...

[View in documentation](modular_rt_detr.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...essorFast, SizeDict, get_max_height_width from ...image_transforms import center_to_corners_format from ...image_uti...

[View in documentation](modular_rt_detr.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ransforms import center_to_corners_format from ...image_utils import (     IMAGENET_DEFAULT_MEAN,     IMAGENET_...

[View in documentation](modular_rt_detr.py_docs.md)

### `image_width`

Occurrences: 3

Context: ...at expected by RT-DETR.     """     image_height, image_width = image.size()[-2:]      image_id = target["image...

[View in documentation](modular_rt_detr.py_docs.md)

### `img_h`

Occurrences: 4

Context: ...f isinstance(target_sizes, list):                 img_h, img_w = torch.as_tensor(target_sizes).unbind(1) ...

[View in documentation](modular_rt_detr.py_docs.md)

### `img_w`

Occurrences: 4

Context: ...tance(target_sizes, list):                 img_h, img_w = torch.as_tensor(target_sizes).unbind(1)        ...

[View in documentation](modular_rt_detr.py_docs.md)

### `input_data_format`

Occurrences: 5

Context: ...     return_segmentation_masks: bool = False,     input_data_format: Optional[Union[ChannelDimension, str]] = None, )...

[View in documentation](modular_rt_detr.py_docs.md)

### `masks_path`

Occurrences: 4

Context: ...egmentation_masks: Optional[bool] = None,         masks_path: Optional[Union[str, pathlib.Path]] = None,      ...

[View in documentation](modular_rt_detr.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ..., "width": 640}     default_to_square = False     model_input_names = ["pixel_values", "pixel_mask"]     valid_kwargs...

[View in documentation](modular_rt_detr.py_docs.md)

### `new_target`

Occurrences: 3

Context: ...> boxes[:, 1]) & (boxes[:, 2] > boxes[:, 0])      new_target = {         "image_id": image_id,         "class_...

[View in documentation](modular_rt_detr.py_docs.md)

### `normalize_annotation`

Occurrences: 1

Context: ...ns is not None:                 annotation = self.normalize_annotation(annotation, get_image_size(image, ChannelDimensio...

[View in documentation](modular_rt_detr.py_docs.md)

### `num_classes`

Occurrences: 3

Context: ...    num_top_queries = out_logits.shape[1]         num_classes = out_logits.shape[2]          if use_focal_loss:...

[View in documentation](modular_rt_detr.py_docs.md)

### `num_keypoints`

Occurrences: 2

Context: ...tions         keypoints = keypoints[keep]         num_keypoints = keypoints.shape[0]         keypoints = keypoint...

[View in documentation](modular_rt_detr.py_docs.md)

### `num_top_queries`

Occurrences: 4

Context: ...   boxes = boxes * scale_fct[:, None, :]          num_top_queries = out_logits.shape[1]         num_classes = out_l...

[View in documentation](modular_rt_detr.py_docs.md)

### `orig_size`

Occurrences: 2

Context: ...keep],         "iscrowd": iscrowd[keep],         "orig_size": torch.as_tensor([int(image_height), int(image_w...

[View in documentation](modular_rt_detr.py_docs.md)

### `out_bbox`

Occurrences: 2

Context: ...res_backends(self, ["torch"])         out_logits, out_bbox = outputs.logits, outputs.pred_boxes         # co...

[View in documentation](modular_rt_detr.py_docs.md)

### `out_logits`

Occurrences: 6

Context: ...       requires_backends(self, ["torch"])         out_logits, out_bbox = outputs.logits, outputs.pred_boxes   ...

[View in documentation](modular_rt_detr.py_docs.md)

### `pad_size`

Occurrences: 4

Context: ...oat, list[float]]],         do_pad: bool,         pad_size: Optional[SizeDict],         format: Optional[Uni...

[View in documentation](modular_rt_detr.py_docs.md)

### `padded_annotations`

Occurrences: 4

Context: ...ages)              padded_images = []             padded_annotations = []             for image, annotation in zip(ima...

[View in documentation](modular_rt_detr.py_docs.md)

### `padded_images`

Occurrences: 4

Context: ..._size = get_max_height_width(images)              padded_images = []             padded_annotations = []         ...

[View in documentation](modular_rt_detr.py_docs.md)

### `padded_size`

Occurrences: 5

Context: ...         if pad_size is not None:                 padded_size = (pad_size.height, pad_size.width)             e...

[View in documentation](modular_rt_detr.py_docs.md)

### `pathlib`

Occurrences: 3

Context: ...import pathlib from typing import Optional, Union  import torch ...

[View in documentation](modular_rt_detr.py_docs.md)

### `pixel_mask`

Occurrences: 5

Context: ...= False     model_input_names = ["pixel_values", "pixel_mask"]     valid_kwargs = RTDetrImageProcessorKwargs  ...

[View in documentation](modular_rt_detr.py_docs.md)

### `pixel_masks`

Occurrences: 5

Context: ...s = []         processed_annotations = []         pixel_masks = []  # Initialize pixel_masks here         for i...

[View in documentation](modular_rt_detr.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ...fault_to_square = False     model_input_names = ["pixel_values", "pixel_mask"]     valid_kwargs = RTDetrImagePro...

[View in documentation](modular_rt_detr.py_docs.md)

### `post_process_instance_segmentation`

Occurrences: 1

Context: ... }             )          return results      def post_process_instance_segmentation(self):         raise NotImplementedError("Segment...

[View in documentation](modular_rt_detr.py_docs.md)

### `post_process_object_detection`

Occurrences: 1

Context: ...         ]         return encoded_inputs      def post_process_object_detection(         self,         outputs,         threshold...

[View in documentation](modular_rt_detr.py_docs.md)

### `post_process_panoptic_segmentation`

Occurrences: 1

Context: ...ng is not implemented for RT-DETR yet.")      def post_process_panoptic_segmentation(self):         raise NotImplementedError("Panopti...

[View in documentation](modular_rt_detr.py_docs.md)

### `post_process_semantic_segmentation`

Occurrences: 1

Context: ...ng is not implemented for RT-DETR yet.")      def post_process_semantic_segmentation(self):         raise NotImplementedError("Semanti...

[View in documentation](modular_rt_detr.py_docs.md)

### `pred_boxes`

Occurrences: 1

Context: ...   out_logits, out_bbox = outputs.logits, outputs.pred_boxes         # convert from relative cxcywh to absolut...

[View in documentation](modular_rt_detr.py_docs.md)

### `prepare_annotation`

Occurrences: 2

Context: ...geProcessorFast.__init__(self, **kwargs)      def prepare_annotation(         self,         image: torch.Tensor,      ...

[View in documentation](modular_rt_detr.py_docs.md)

### `prepare_coco_detection_annotation`

Occurrences: 2

Context: ...ORMATS = (AnnotationFormat.COCO_DETECTION,)   def prepare_coco_detection_annotation(     image,     target,     return_segmentation_m...

[View in documentation](modular_rt_detr.py_docs.md)

### `processed_annotations`

Occurrences: 3

Context: ...  data = {}         processed_images = []         processed_annotations = []         pixel_masks = []  # Initialize pixel...

[View in documentation](modular_rt_detr.py_docs.md)

### `processed_images`

Occurrences: 3

Context: ..._FORMATS, annotations)          data = {}         processed_images = []         processed_annotations = []         p...

[View in documentation](modular_rt_detr.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...t_image_size,     validate_annotations, ) from ...processing_utils import Unpack from ...utils import (     TensorTy...

[View in documentation](modular_rt_detr.py_docs.md)

### `relative`

Occurrences: 1

Context: ...logits, outputs.pred_boxes         # convert from relative cxcywh to absolute xyxy         boxes = center_to...

[View in documentation](modular_rt_detr.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: .....utils import (     TensorType,     logging,     requires_backends, ) from .image_processing_rt_detr import RTDetrIm...

[View in documentation](modular_rt_detr.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...ed rescale and normalize             image = self.rescale_and_normalize(image, do_rescale, rescale_factor, do_normalize, ...

[View in documentation](modular_rt_detr.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...polationMode"],         do_rescale: bool,         rescale_factor: float,         do_normalize: bool,         do_co...

[View in documentation](modular_rt_detr.py_docs.md)

### `resize_annotation`

Occurrences: 1

Context: ...s not None:                     annotation = self.resize_annotation(                         annotation,             ...

[View in documentation](modular_rt_detr.py_docs.md)

### `resized_image`

Occurrences: 3

Context: ...     )              if do_resize:                 resized_image = self.resize(image, size=size, interpolation=int...

[View in documentation](modular_rt_detr.py_docs.md)

### `return_segmentation_masks`

Occurrences: 9

Context: ..._detection_annotation(     image,     target,     return_segmentation_masks: bool = False,     input_data_format: Optional[Un...

[View in documentation](modular_rt_detr.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...: Optional[Union[str, AnnotationFormat]],         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](modular_rt_detr.py_docs.md)

### `scale_fct`

Occurrences: 2

Context: ...img_h, img_w = target_sizes.unbind(1)             scale_fct = torch.stack([img_w, img_h, img_w, img_h], dim=1...

[View in documentation](modular_rt_detr.py_docs.md)

### `target_size`

Occurrences: 1

Context: ...g_size=image.size()[-2:],                         target_size=resized_image.size()[-2:],                     ) ...

[View in documentation](modular_rt_detr.py_docs.md)

### `target_sizes`

Occurrences: 7

Context: ... outputs,         threshold: float = 0.5,         target_sizes: Union[TensorType, list[tuple]] = None,         u...

[View in documentation](modular_rt_detr.py_docs.md)

### `tensor_type`

Occurrences: 2

Context: ...=0)})         encoded_inputs = BatchFeature(data, tensor_type=return_tensors)         if annotations is not Non...

[View in documentation](modular_rt_detr.py_docs.md)

### `top_left_x`

Occurrences: 1

Context: ...orObjectDetection`] into final bounding boxes in (top_left_x, top_left_y,         bottom_right_x, bottom_right...

[View in documentation](modular_rt_detr.py_docs.md)

### `top_left_y`

Occurrences: 1

Context: ...ction`] into final bounding boxes in (top_left_x, top_left_y,         bottom_right_x, bottom_right_y) format. ...

[View in documentation](modular_rt_detr.py_docs.md)

### `torch`

Occurrences: 31

Context: ...athlib from typing import Optional, Union  import torch from torchvision.transforms.v2 import functional ...

[View in documentation](modular_rt_detr.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ... typing import Optional, Union  import torch from torchvision.transforms.v2 import functional as F  from transformers.models....

[View in documentation](modular_rt_detr.py_docs.md)

### `transformers.models.detr.image_processing_detr_fast`

Occurrences: 1

Context: ...vision.transforms.v2 import functional as F  from transformers.models.detr.image_processing_detr_fast import DetrImageProcessorFast  from ...image_proc...

[View in documentation](modular_rt_detr.py_docs.md)

### `typing`

Occurrences: 1

Context: ...import pathlib from typing import Optional, Union  import torch from torchvi...

[View in documentation](modular_rt_detr.py_docs.md)

### `update_bboxes`

Occurrences: 1

Context: ...       image, padded_size, annotation=annotation, update_bboxes=do_convert_annotations                 )         ...

[View in documentation](modular_rt_detr.py_docs.md)

### `use_focal_loss`

Occurrences: 3

Context: ...s: Union[TensorType, list[tuple]] = None,         use_focal_loss: bool = True,     ):         """         Converts...

[View in documentation](modular_rt_detr.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ..._input_names = ["pixel_values", "pixel_mask"]     valid_kwargs = RTDetrImageProcessorKwargs      def __init__(se...

[View in documentation](modular_rt_detr.py_docs.md)

### `validate_annotations`

Occurrences: 2

Context: ...,     PILImageResampling,     get_image_size,     validate_annotations, ) from ...processing_utils import Unpack from .....

[View in documentation](modular_rt_detr.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...float32, device=image.device)     iscrowd = torch.zeros_like(classes, dtype=torch.int64, device=image.device) ...

[View in documentation](modular_rt_detr.py_docs.md)

