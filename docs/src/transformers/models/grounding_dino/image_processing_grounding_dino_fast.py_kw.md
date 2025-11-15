# Keywords: image_processing_grounding_dino_fast.py

**File**: `src/transformers/models/grounding_dino/image_processing_grounding_dino_fast.py`
**Keywords extracted**: 164

---

## Keyword Index

### `AnnotationFormat`

Occurrences: 10

Context: ...GENET_DEFAULT_MEAN,     IMAGENET_DEFAULT_STD,     AnnotationFormat,     AnnotationType,     ChannelDimension,     PI...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `AnnotationType`

Occurrences: 3

Context: ...  IMAGENET_DEFAULT_STD,     AnnotationFormat,     AnnotationType,     ChannelDimension,     PILImageResampling,   ...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... from ...image_processing_utils_fast import (     BaseImageProcessorFast,     SizeDict,     get_image_size_for_max_height_...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `BatchFeature`

Occurrences: 4

Context: ...ional as F  from ...image_processing_utils import BatchFeature, get_size_dict from ...image_processing_utils_fas...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `ChannelDimension`

Occurrences: 6

Context: ...TD,     AnnotationFormat,     AnnotationType,     ChannelDimension,     PILImageResampling,     get_image_size,     ...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `GroundingDinoForObjectDetection`

Occurrences: 1

Context: ...         """         Converts the raw output of [`GroundingDinoForObjectDetection`] into final bounding boxes in (top_left_x, top_l...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `GroundingDinoImageProcessorFast`

Occurrences: 2

Context: ...requires(backends=("torchvision", "torch")) class GroundingDinoImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `GroundingDinoImageProcessorKwargs`

Occurrences: 3

Context: ...ires from .image_processing_grounding_dino import GroundingDinoImageProcessorKwargs, get_size_with_aspect_ratio   if TYPE_CHECKING:  ...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `GroundingDinoObjectDetectionOutput`

Occurrences: 3

Context: ...HECKING:     from .modeling_grounding_dino import GroundingDinoObjectDetectionOutput  SUPPORTED_ANNOTATION_FORMATS = (AnnotationFormat...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2025 the HuggingFace Inc. team. All rights reserved. # # This code is ...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `ImportError`

Occurrences: 2

Context: ...m pycocotools import mask as coco_mask     except ImportError:         raise ImportError("Pycocotools is not in...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 9

Context: ...ize: SizeDict,         interpolation: Optional["F.InterpolationMode"] = None,         **kwargs,     ) -> torch.Tensor...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `SizeDict`

Occurrences: 5

Context: ...ils_fast import (     BaseImageProcessorFast,     SizeDict,     get_image_size_for_max_height_width,     get...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...r the License.  import pathlib from typing import TYPE_CHECKING, Any, Optional, Union  import torch from torchvis...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `TensorType`

Occurrences: 3

Context: ...ocessing_utils import Unpack from ...utils import TensorType, auto_docstring from ...utils.import_utils import...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ... = target_sizes.unbind(1)     else:         raise TypeError("`target_sizes` must be a list, tuple or torch.Te...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...te_annotations, ) from ...processing_utils import Unpack from ...utils import TensorType, auto_docstring f...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...at,             )         else:             raise ValueError(f"Format {format} is not supported.")         ret...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...args = GroundingDinoImageProcessorKwargs      def __init__(self, **kwargs: Unpack[GroundingDinoImageProcesso...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...    return image, pixel_mask, annotation      def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `_scale_boxes`

Occurrences: 2

Context: ...ge.device,         )      return new_target   def _scale_boxes(boxes, target_sizes):     """     Scale batch of ...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `_update_annotation_for_padded_image`

Occurrences: 2

Context: ...] = value         return norm_annotation      def _update_annotation_for_padded_image(         self,         annotation: dict,         ...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `annotation_path`

Occurrences: 2

Context: ...ge_size(image, channel_dim=input_data_format)     annotation_path = pathlib.Path(masks_path) / target["file_name"] ...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `as_tensor`

Occurrences: 17

Context: ...      mask = mask[..., None]         mask = torch.as_tensor(mask, dtype=torch.uint8, device=device)         m...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...ls import Unpack from ...utils import TensorType, auto_docstring from ...utils.import_utils import requires from ....

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `batch_boxes`

Occurrences: 6

Context: ...ight_y) format.         """         batch_logits, batch_boxes = outputs.logits, outputs.pred_boxes         batc...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `batch_class_logits`

Occurrences: 3

Context: ...pe (batch_size, num_queries, num_classes)         batch_class_logits = torch.max(batch_logits, dim=-1)         batch_s...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `batch_labels`

Occurrences: 2

Context: ... torch.sigmoid(batch_class_logits.values)         batch_labels = batch_class_logits.indices          # Convert t...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `batch_logits`

Occurrences: 4

Context: ...ht_x, bottom_right_y) format.         """         batch_logits, batch_boxes = outputs.logits, outputs.pred_boxes...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `batch_scores`

Occurrences: 2

Context: ..._logits = torch.max(batch_logits, dim=-1)         batch_scores = torch.sigmoid(batch_class_logits.values)       ...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `batch_size`

Occurrences: 7

Context: ...   Args:         boxes (`torch.Tensor` of shape `(batch_size, num_boxes, 4)`):             Bounding boxes to s...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `bottom_right_x`

Occurrences: 2

Context: ...ounding boxes in (top_left_x, top_left_y,         bottom_right_x, bottom_right_y) format.          Args:          ...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `bottom_right_y`

Occurrences: 2

Context: ... (top_left_x, top_left_y,         bottom_right_x, bottom_right_y) format.          Args:             outputs ([`Gr...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `category_id`

Occurrences: 2

Context: ...["iscrowd"] == 0:             classes.append(obj["category_id"])             area.append(obj["area"])          ...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `center_to_corners_format`

Occurrences: 2

Context: ...  safe_squeeze, ) from ...image_transforms import center_to_corners_format, corners_to_center_format from ...image_utils imp...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `channel_dim`

Occurrences: 1

Context: ...image_height, image_width = get_image_size(image, channel_dim=input_data_format)     annotation_path = pathlib....

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `class_labels`

Occurrences: 2

Context: ...target = {         "image_id": image_id,         "class_labels": classes[keep],         "boxes": boxes[keep],   ...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `coco_mask`

Occurrences: 3

Context: ...     try:         from pycocotools import mask as coco_mask     except ImportError:         raise ImportError...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `convert_coco_poly_to_mask`

Occurrences: 2

Context: ...ounding_dino/blob/master/datasets/coco.py#L33 def convert_coco_poly_to_mask(segmentations, height: int, width: int, device: t...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `corners_to_center_format`

Occurrences: 2

Context: ...image_transforms import center_to_corners_format, corners_to_center_format from ...image_utils import (     IMAGENET_DEFAULT...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `default_to_square`

Occurrences: 2

Context: ... {"shortest_edge": 800, "longest_edge": 1333}     default_to_square = False     model_input_names = ["pixel_values", ...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `do_convert_annotations`

Occurrences: 8

Context: ...False)          # Backwards compatibility         do_convert_annotations = kwargs.get("do_convert_annotations")         do...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `do_normalize`

Occurrences: 8

Context: ...ON     do_resize = True     do_rescale = True     do_normalize = True     do_pad = True     size = {"shortest_ed...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `do_pad`

Occurrences: 5

Context: ...    do_rescale = True     do_normalize = True     do_pad = True     size = {"shortest_edge": 800, "longest...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...ionFormat.COCO_DETECTION     do_resize = True     do_rescale = True     do_normalize = True     do_pad = True ...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `do_resize`

Occurrences: 3

Context: ...     format = AnnotationFormat.COCO_DETECTION     do_resize = True     do_rescale = True     do_normalize = T...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `encoded_inputs`

Occurrences: 3

Context: ...xel_values": torch.stack(images, dim=0)})         encoded_inputs = BatchFeature(data, tensor_type=return_tensors) ...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `file_name`

Occurrences: 1

Context: ...otation_path = pathlib.Path(masks_path) / target["file_name"]      new_target = {}     new_target["image_id"]...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `functional`

Occurrences: 1

Context: ... read_image from torchvision.transforms.v2 import functional as F  from ...image_processing_utils import Batch...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `get_image_size`

Occurrences: 3

Context: ...    ChannelDimension,     PILImageResampling,     get_image_size,     validate_annotations, ) from ...processing_u...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `get_image_size_for_max_height_width`

Occurrences: 2

Context: ...t (     BaseImageProcessorFast,     SizeDict,     get_image_size_for_max_height_width,     get_max_height_width,     safe_squeeze, ) fr...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `get_max_height_width`

Occurrences: 2

Context: ...ict,     get_image_size_for_max_height_width,     get_max_height_width,     safe_squeeze, ) from ...image_transforms imp...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `get_size_dict`

Occurrences: 2

Context: ...om ...image_processing_utils import BatchFeature, get_size_dict from ...image_processing_utils_fast import (     ...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `get_size_with_aspect_ratio`

Occurrences: 2

Context: ...ng_dino import GroundingDinoImageProcessorKwargs, get_size_with_aspect_ratio   if TYPE_CHECKING:     from .modeling_grounding_...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `grounding_dino`

Occurrences: 3

Context: ...omatically generated from src/transformers/models/grounding_dino/modular_grounding_dino.py. #               Do NOT...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `https`

Occurrences: 4

Context: ..., AnnotationFormat.COCO_PANOPTIC)   # inspired by https://github.com/facebookresearch/grounding_dino/blob...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `image_height`

Occurrences: 14

Context: ...he format expected by GROUNDING_DINO.     """     image_height, image_width = image.size()[-2:]      image_id = ...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `image_id`

Occurrences: 9

Context: ...mage_height, image_width = image.size()[-2:]      image_id = target["image_id"]     image_id = torch.as_tens...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...):     resample = PILImageResampling.BILINEAR     image_mean = IMAGENET_DEFAULT_MEAN     image_std = IMAGENET_...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `image_processing_grounding_dino`

Occurrences: 1

Context: ... from ...utils.import_utils import requires from .image_processing_grounding_dino import GroundingDinoImageProcessorKwargs, get_siz...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils import BatchFeature, get_size_dict from ...image_...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ..._utils import BatchFeature, get_size_dict from ...image_processing_utils_fast import (     BaseImageProcessorFast,     SizeDict...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `image_size`

Occurrences: 2

Context: ... def normalize_annotation(self, annotation: dict, image_size: tuple[int, int]) -> dict:         image_height, ...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...LINEAR     image_mean = IMAGENET_DEFAULT_MEAN     image_std = IMAGENET_DEFAULT_STD     format = AnnotationFor...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...get_max_height_width,     safe_squeeze, ) from ...image_transforms import center_to_corners_format, corners_to_cente...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ..._corners_format, corners_to_center_format from ...image_utils import (     IMAGENET_DEFAULT_MEAN,     IMAGENET_...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `image_width`

Occurrences: 14

Context: ...cted by GROUNDING_DINO.     """     image_height, image_width = image.size()[-2:]      image_id = target["image...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...s import TensorType, auto_docstring from ...utils.import_utils import requires from .image_processing_grounding_...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `input_data_format`

Occurrences: 9

Context: ...     return_segmentation_masks: bool = False,     input_data_format: Optional[Union[ChannelDimension, str]] = None, )...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `input_image_size`

Occurrences: 2

Context: ...(         self,         annotation: dict,         input_image_size: tuple[int, int],         output_image_size: tupl...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `longest_edge`

Occurrences: 7

Context: ... do_pad = True     size = {"shortest_edge": 800, "longest_edge": 1333}     default_to_square = False     model_i...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `mask`

Occurrences: 19

Context: ...   """     Convert a COCO polygon annotation to a mask.      Args:         segmentations (`list[list[flo...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `masks_path`

Occurrences: 11

Context: ...n(     image: torch.Tensor,     target: dict,     masks_path: Union[str, pathlib.Path],     return_masks: bool...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `masks_to_boxes`

Occurrences: 2

Context: ...asks"] = masks[keep]      return new_target   def masks_to_boxes(masks: torch.Tensor) -> torch.Tensor:     """    ...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `max_height`

Occurrences: 4

Context: ...equal to `longest_edge`.                     - `{"max_height": int, "max_width": int}`: The image will be resi...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `max_size`

Occurrences: 4

Context: ...          size = kwargs.pop("size", None)         max_size = None if size is None else kwargs.pop("max_size"...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `max_width`

Occurrences: 4

Context: ...dge`.                     - `{"max_height": int, "max_width": int}`: The image will be resized to the maximum...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `min_size`

Occurrences: 1

Context: ... Resize the image to the given size. Size can be `min_size` (scalar) or `(height, width)` tuple. If size is ...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...st_edge": 1333}     default_to_square = False     model_input_names = ["pixel_values", "pixel_mask"]     valid_kwargs...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `modeling_grounding_dino`

Occurrences: 1

Context: ...e_with_aspect_ratio   if TYPE_CHECKING:     from .modeling_grounding_dino import GroundingDinoObjectDetectionOutput  SUPPOR...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `modular_grounding_dino`

Occurrences: 2

Context: ...rated from src/transformers/models/grounding_dino/modular_grounding_dino.py. #               Do NOT edit this file manuall...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `new_annotation`

Occurrences: 15

Context: ...et, orig in zip(target_size, orig_size)]          new_annotation = {}         new_annotation["size"] = target_size...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `new_size`

Occurrences: 4

Context: ...e aspect ratio of the original image.             new_size = get_size_with_aspect_ratio(                 ima...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `new_target`

Occurrences: 14

Context: ...> boxes[:, 1]) & (boxes[:, 2] > boxes[:, 0])      new_target = {         "image_id": image_id,         "class_...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `norm_annotation`

Occurrences: 4

Context: ...   image_height, image_width = image_size         norm_annotation = {}         for key, value in annotation.items()...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `normalize_annotation`

Occurrences: 2

Context: ...] = value          return new_annotation      def normalize_annotation(self, annotation: dict, image_size: tuple[int, in...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `num_boxes`

Occurrences: 2

Context: ...     boxes (`torch.Tensor` of shape `(batch_size, num_boxes, 4)`):             Bounding boxes to scale. Each ...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ...# batch_logits of shape (batch_size, num_queries, num_classes)         batch_class_logits = torch.max(batch_log...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `num_keypoints`

Occurrences: 2

Context: ...tions         keypoints = keypoints[keep]         num_keypoints = keypoints.shape[0]         keypoints = keypoint...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `num_queries`

Occurrences: 1

Context: ...s")          # batch_logits of shape (batch_size, num_queries, num_classes)         batch_class_logits = torch....

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `number_masks`

Occurrences: 2

Context: ...asks.      Args:         masks: masks in format `[number_masks, height, width]` where N is the number of masks  ...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `orig_size`

Occurrences: 6

Context: ...keep],         "iscrowd": iscrowd[keep],         "orig_size": torch.as_tensor([int(image_height), int(image_w...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `original_size`

Occurrences: 8

Context: ...ool = True,         fill: int = 0,     ):         original_size = image.size()[-2:]         padding_bottom = padd...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `output_image_size`

Occurrences: 4

Context: ...       input_image_size: tuple[int, int],         output_image_size: tuple[int, int],         padding,         update...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `pad_and_return_pixel_mask`

Occurrences: 1

Context: ...:         kwargs.setdefault("do_pad", kwargs.pop("pad_and_return_pixel_mask", self.do_pad))          size = kwargs.pop("size"...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `pad_size`

Occurrences: 4

Context: ...oat, list[float]]],         do_pad: bool,         pad_size: Optional[SizeDict],         format: Optional[Uni...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `padded_annotations`

Occurrences: 4

Context: ...ages)              padded_images = []             padded_annotations = []             for image, annotation in zip(ima...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `padded_images`

Occurrences: 4

Context: ..._size = get_max_height_width(images)              padded_images = []             padded_annotations = []         ...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `padded_size`

Occurrences: 12

Context: ...       self,         image: torch.Tensor,         padded_size: tuple[int, int],         annotation: Optional[di...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `padding_bottom`

Occurrences: 3

Context: ...        original_size = image.size()[-2:]         padding_bottom = padded_size[0] - original_size[0]         paddi...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `padding_right`

Occurrences: 3

Context: ...ottom = padded_size[0] - original_size[0]         padding_right = padded_size[1] - original_size[1]         if pa...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `pathlib`

Occurrences: 7

Context: ...ions and # limitations under the License.  import pathlib from typing import TYPE_CHECKING, Any, Optional, ...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `pixel_mask`

Occurrences: 8

Context: ...= False     model_input_names = ["pixel_values", "pixel_mask"]     valid_kwargs = GroundingDinoImageProcessorK...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `pixel_masks`

Occurrences: 5

Context: ...s = []         processed_annotations = []         pixel_masks = []  # Initialize pixel_masks here         for i...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ...fault_to_square = False     model_input_names = ["pixel_values", "pixel_mask"]     valid_kwargs = GroundingDinoI...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `post_process_object_detection`

Occurrences: 1

Context: ...         ]         return encoded_inputs      def post_process_object_detection(         self,         outputs: "GroundingDinoObj...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `pred_boxes`

Occurrences: 1

Context: ...tch_logits, batch_boxes = outputs.logits, outputs.pred_boxes         batch_size = len(batch_logits)          i...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `prepare_annotation`

Occurrences: 2

Context: ...lize          super().__init__(**kwargs)      def prepare_annotation(         self,         image: torch.Tensor,      ...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `prepare_coco_detection_annotation`

Occurrences: 2

Context: ...ounding_dino/blob/master/datasets/coco.py#L50 def prepare_coco_detection_annotation(     image,     target,     return_segmentation_m...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `prepare_coco_panoptic_annotation`

Occurrences: 2

Context: ...0] + 256 * color[1] + 256 * 256 * color[2])   def prepare_coco_panoptic_annotation(     image: torch.Tensor,     target: dict,     m...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `processed_annotations`

Occurrences: 3

Context: ... data = {}          processed_images = []         processed_annotations = []         pixel_masks = []  # Initialize pixel...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `processed_images`

Occurrences: 3

Context: ...stead."             )          data = {}          processed_images = []         processed_annotations = []         p...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...t_image_size,     validate_annotations, ) from ...processing_utils import Unpack from ...utils import TensorType, au...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `pycocotools`

Occurrences: 1

Context: ... Width of the mask.     """     try:         from pycocotools import mask as coco_mask     except ImportError: ...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `ratio_height`

Occurrences: 7

Context: ...ne else F.InterpolationMode.NEAREST_EXACT         ratio_height, ratio_width = [target / orig for target, orig in...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `ratio_width`

Occurrences: 7

Context: ...rpolationMode.NEAREST_EXACT         ratio_height, ratio_width = [target / orig for target, orig in zip(target_s...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `read_image`

Occurrences: 2

Context: ...l, Union  import torch from torchvision.io import read_image from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `relative`

Occurrences: 1

Context: ...rners_format(batch_boxes)          # Convert from relative [0, 1] to absolute [0, height] coordinates       ...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `requires`

Occurrences: 2

Context: ... auto_docstring from ...utils.import_utils import requires from .image_processing_grounding_dino import Grou...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...ed rescale and normalize             image = self.rescale_and_normalize(image, do_rescale, rescale_factor, do_normalize, ...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...polationMode"],         do_rescale: bool,         rescale_factor: float,         do_normalize: bool,         do_co...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `resize`

Occurrences: 6

Context: ...s not supported.")         return target      def resize(         self,         image: torch.Tensor,      ...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `resize_annotation`

Occurrences: 2

Context: ...**kwargs,         )         return image      def resize_annotation(         self,         annotation: dict[str, Any]...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `resized_image`

Occurrences: 3

Context: ...     )              if do_resize:                 resized_image = self.resize(image, size=size, interpolation=int...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `return_masks`

Occurrences: 3

Context: ...ct,     masks_path: Union[str, pathlib.Path],     return_masks: bool = True,     input_data_format: Union[Channe...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `return_segmentation_masks`

Occurrences: 14

Context: ..._detection_annotation(     image,     target,     return_segmentation_masks: bool = False,     input_data_format: Optional[Un...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...: Optional[Union[str, AnnotationFormat]],         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `rgb_to_id`

Occurrences: 2

Context: ...18, Alexander Kirillov # All rights reserved. def rgb_to_id(color):     """     Converts RGB color to unique ...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `safe_squeeze`

Occurrences: 2

Context: ...r_max_height_width,     get_max_height_width,     safe_squeeze, ) from ...image_transforms import center_to_corn...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `scale_factor`

Occurrences: 4

Context: ...zes` must be a list, tuple or torch.Tensor")      scale_factor = torch.stack([image_width, image_height, image_w...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `scaled_area`

Occurrences: 2

Context: ...ea":                 area = value                 scaled_area = area * (ratio_width * ratio_height)            ...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `scaled_boxes`

Occurrences: 2

Context: ...s":                 boxes = value                 scaled_boxes = boxes * torch.as_tensor(                     [r...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `segment_info`

Occurrences: 8

Context: ... rgb_to_id(masks)          ids = torch.as_tensor([segment_info["id"] for segment_info in target["segments_info"]...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `segmentation_masks`

Occurrences: 2

Context: ...points      if return_segmentation_masks:         segmentation_masks = [obj["segmentation"] for obj in annotations]   ...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `segments_info`

Occurrences: 5

Context: ... dtype=torch.int64, device=image.device)      if "segments_info" in target:         masks = read_image(annotation...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `shortest_edge`

Occurrences: 7

Context: ...o_normalize = True     do_pad = True     size = {"shortest_edge": 800, "longest_edge": 1333}     default_to_squar...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `target_size`

Occurrences: 7

Context: ...Any],         orig_size: tuple[int, int],         target_size: tuple[int, int],         threshold: float = 0.5,...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `target_sizes`

Occurrences: 14

Context: ...      return new_target   def _scale_boxes(boxes, target_sizes):     """     Scale batch of bounding boxes to th...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `tensor_type`

Occurrences: 2

Context: ...=0)})         encoded_inputs = BatchFeature(data, tensor_type=return_tensors)         if annotations is not Non...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `top_left_x`

Occurrences: 2

Context: ...orObjectDetection`] into final bounding boxes in (top_left_x, top_left_y,         bottom_right_x, bottom_right...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `top_left_y`

Occurrences: 2

Context: ...ction`] into final bounding boxes in (top_left_x, top_left_y,         bottom_right_x, bottom_right_y) format. ...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `torch`

Occurrences: 88

Context: ...mport TYPE_CHECKING, Any, Optional, Union  import torch from torchvision.io import read_image from torchv...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `torchvision.io`

Occurrences: 1

Context: ...CHECKING, Any, Optional, Union  import torch from torchvision.io import read_image from torchvision.transforms.v2 ...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ... torch from torchvision.io import read_image from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mitations under the License.  import pathlib from typing import TYPE_CHECKING, Any, Optional, Union  impor...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `update_bboxes`

Occurrences: 5

Context: ...e_size: tuple[int, int],         padding,         update_bboxes,     ) -> dict:         """         Update the an...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ..._input_names = ["pixel_values", "pixel_mask"]     valid_kwargs = GroundingDinoImageProcessorKwargs      def __in...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `validate_annotations`

Occurrences: 2

Context: ...,     PILImageResampling,     get_image_size,     validate_annotations, ) from ...processing_utils import Unpack from .....

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `x_mask`

Occurrences: 3

Context: ...  y, x = torch.meshgrid(y, x, indexing="ij")      x_mask = masks * torch.unsqueeze(x, 0)     x_max = x_mas...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `x_max`

Occurrences: 2

Context: ...)      x_mask = masks * torch.unsqueeze(x, 0)     x_max = x_mask.view(x_mask.shape[0], -1).max(-1)[0]    ...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `x_min`

Occurrences: 2

Context: ...= x_mask.view(x_mask.shape[0], -1).max(-1)[0]     x_min = (         torch.where(masks, x.unsqueeze(0), to...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `y_mask`

Occurrences: 3

Context: ...)).view(masks.shape[0], -1).min(-1)[0]     )      y_mask = masks * torch.unsqueeze(y, 0)     y_max = y_mas...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `y_max`

Occurrences: 2

Context: ...)      y_mask = masks * torch.unsqueeze(y, 0)     y_max = y_mask.view(y_mask.shape[0], -1).max(-1)[0]    ...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `y_min`

Occurrences: 2

Context: ...= y_mask.view(y_mask.shape[0], -1).max(-1)[0]     y_min = (         torch.where(masks, y.unsqueeze(0), to...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...float32, device=image.device)     iscrowd = torch.zeros_like(classes, dtype=torch.int64, device=image.device) ...

[View in documentation](image_processing_grounding_dino_fast.py_docs.md)

