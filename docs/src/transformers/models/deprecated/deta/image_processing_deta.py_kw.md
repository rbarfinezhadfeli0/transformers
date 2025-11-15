# Keywords: image_processing_deta.py

**File**: `src/transformers/models/deprecated/deta/image_processing_deta.py`
**Keywords extracted**: 202

---

## Keyword Index

### `AnnotationFormat`

Occurrences: 12

Context: ...GENET_DEFAULT_MEAN,     IMAGENET_DEFAULT_STD,     AnnotationFormat,     AnnotationType,     ChannelDimension,     Im...

[View in documentation](image_processing_deta.py_docs.md)

### `AnnotationType`

Occurrences: 5

Context: ...  IMAGENET_DEFAULT_STD,     AnnotationFormat,     AnnotationType,     ChannelDimension,     ImageInput,     PILIma...

[View in documentation](image_processing_deta.py_docs.md)

### `BaseImageProcessor`

Occurrences: 2

Context: ...tchFeature from ....image_processing_utils import BaseImageProcessor, get_size_dict from ....image_transforms import (...

[View in documentation](image_processing_deta.py_docs.md)

### `BatchFeature`

Occurrences: 7

Context: ...y as np  from ....feature_extraction_utils import BatchFeature from ....image_processing_utils import BaseImageP...

[View in documentation](image_processing_deta.py_docs.md)

### `ChannelDimension`

Occurrences: 42

Context: ...TD,     AnnotationFormat,     AnnotationType,     ChannelDimension,     ImageInput,     PILImageResampling,     get_...

[View in documentation](image_processing_deta.py_docs.md)

### `DetaForObjectDetection`

Occurrences: 1

Context: ...  ):         """         Converts the output of [`DetaForObjectDetection`] into final bounding boxes in (top_left_x, top_l...

[View in documentation](image_processing_deta.py_docs.md)

### `DetaImageProcessor`

Occurrences: 2

Context: ...n[key] = value      return new_annotation   class DetaImageProcessor(BaseImageProcessor):     r"""     Constructs a De...

[View in documentation](image_processing_deta.py_docs.md)

### `DetrObjectDetectionOutput`

Occurrences: 1

Context: ...ts PyTorch.          Args:             outputs ([`DetrObjectDetectionOutput`]):                 Raw outputs of the model.    ...

[View in documentation](image_processing_deta.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_deta.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ...at,     AnnotationType,     ChannelDimension,     ImageInput,     PILImageResampling,     get_image_size,     ...

[View in documentation](image_processing_deta.py_docs.md)

### `ImportError`

Occurrences: 2

Context: ...m pycocotools import mask as coco_mask     except ImportError:         raise ImportError("Pycocotools is not in...

[View in documentation](image_processing_deta.py_docs.md)

### `Iterable`

Occurrences: 5

Context: ...R."""  import pathlib from collections.abc import Iterable from typing import Any, Optional, Union  import n...

[View in documentation](image_processing_deta.py_docs.md)

### `PaddingMode`

Occurrences: 3

Context: ..._size_dict from ....image_transforms import (     PaddingMode,     center_to_corners_format,     corners_to_cen...

[View in documentation](image_processing_deta.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...om_right_x, bottom_right_y) format. Only supports PyTorch.          Args:             outputs ([`DetrObject...

[View in documentation](image_processing_deta.py_docs.md)

### `TensorType`

Occurrences: 8

Context: ...ble,     logging, ) from ....utils.generic import TensorType   if is_torch_available():     import torch   if ...

[View in documentation](image_processing_deta.py_docs.md)

### `ValueError`

Occurrences: 8

Context: ...         return arr.squeeze(axis=axis)     except ValueError:         return arr   def normalize_annotation(an...

[View in documentation](image_processing_deta.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...t_names = ["pixel_values", "pixel_mask"]      def __init__(         self,         format: Union[str, Annotat...

[View in documentation](image_processing_deta.py_docs.md)

### `_pad_image`

Occurrences: 2

Context: ...y] = value         return new_annotation      def _pad_image(         self,         image: np.ndarray,        ...

[View in documentation](image_processing_deta.py_docs.md)

### `_update_annotation_for_padded_image`

Occurrences: 2

Context: ...ation(annotation, image_size=image_size)      def _update_annotation_for_padded_image(         self,         annotation: dict,         ...

[View in documentation](image_processing_deta.py_docs.md)

### `absolute`

Occurrences: 2

Context: ...nter_x, center_y, width, height]` format and from absolute to relative pixel values.         """         ret...

[View in documentation](image_processing_deta.py_docs.md)

### `all_boxes`

Occurrences: 2

Context: ...peat(batch_size, 1).to(out_logits.device)         all_boxes = torch.div(all_indexes, out_logits.shape[2], rou...

[View in documentation](image_processing_deta.py_docs.md)

### `all_indexes`

Occurrences: 3

Context: ...eries * num_labels).to(out_logits.device)         all_indexes = torch.arange(num_queries * num_labels)[None].re...

[View in documentation](image_processing_deta.py_docs.md)

### `all_labels`

Occurrences: 2

Context: ...t_logits.shape[2], rounding_mode="floor")         all_labels = all_indexes % out_logits.shape[2]          boxe...

[View in documentation](image_processing_deta.py_docs.md)

### `all_scores`

Occurrences: 2

Context: ...  )          prob = out_logits.sigmoid()          all_scores = prob.view(batch_size, num_queries * num_labels)...

[View in documentation](image_processing_deta.py_docs.md)

### `annotation_list`

Occurrences: 2

Context: ...es, input_data_format=input_data_format)          annotation_list = annotations if annotations is not None else [No...

[View in documentation](image_processing_deta.py_docs.md)

### `annotation_path`

Occurrences: 2

Context: ...ge_size(image, channel_dim=input_data_format)     annotation_path = pathlib.Path(masks_path) / target["file_name"] ...

[View in documentation](image_processing_deta.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...`, *optional*):                 Tensor of shape `(batch_size, 2)` or list of tuples (`tuple[int, int]`) contai...

[View in documentation](image_processing_deta.py_docs.md)

### `batched_nms`

Occurrences: 2

Context: ...vailable():     from torchvision.ops.boxes import batched_nms  if is_vision_available():     import PIL   logge...

[View in documentation](image_processing_deta.py_docs.md)

### `bottom_right_x`

Occurrences: 2

Context: ... in the annotation from `[top_left_x, top_left_y, bottom_right_x, bottom_right_y]` to         `[center_x, center_y...

[View in documentation](image_processing_deta.py_docs.md)

### `bottom_right_y`

Occurrences: 2

Context: ...on from `[top_left_x, top_left_y, bottom_right_x, bottom_right_y]` to         `[center_x, center_y, width, height]...

[View in documentation](image_processing_deta.py_docs.md)

### `category_id`

Occurrences: 2

Context: ... obj or obj["iscrowd"] == 0]      classes = [obj["category_id"] for obj in annotations]     classes = np.asarra...

[View in documentation](image_processing_deta.py_docs.md)

### `center_to_corners_format`

Occurrences: 2

Context: ......image_transforms import (     PaddingMode,     center_to_corners_format,     corners_to_center_format,     get_size_with_...

[View in documentation](image_processing_deta.py_docs.md)

### `center_x`

Occurrences: 3

Context: ...ts the             bounding boxes to the format `(center_x, center_y, width, height)` and in the range `[0, ...

[View in documentation](image_processing_deta.py_docs.md)

### `center_y`

Occurrences: 3

Context: ...         bounding boxes to the format `(center_x, center_y, width, height)` and in the range `[0, 1]`.      ...

[View in documentation](image_processing_deta.py_docs.md)

### `centre_x`

Occurrences: 1

Context: ... not been converted to relative coordinates and `(centre_x, centre_y, width, height)`                 format...

[View in documentation](image_processing_deta.py_docs.md)

### `centre_y`

Occurrences: 1

Context: ...converted to relative coordinates and `(centre_x, centre_y, width, height)`                 format, the boun...

[View in documentation](image_processing_deta.py_docs.md)

### `channel_dim`

Occurrences: 4

Context: ...input_height, input_width = get_image_size(image, channel_dim=input_data_format)     mask = np.zeros(output_siz...

[View in documentation](image_processing_deta.py_docs.md)

### `channels_first`

Occurrences: 4

Context: ...image is used. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_deta.py_docs.md)

### `channels_last`

Occurrences: 4

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_deta.py_docs.md)

### `class_labels`

Occurrences: 2

Context: ...new_target["image_id"] = image_id     new_target["class_labels"] = classes[keep]     new_target["boxes"] = boxes...

[View in documentation](image_processing_deta.py_docs.md)

### `coco_detection`

Occurrences: 2

Context: ...         format (`str`, *optional*, defaults to `"coco_detection"`):             Data format of the annotations. O...

[View in documentation](image_processing_deta.py_docs.md)

### `coco_mask`

Occurrences: 3

Context: ...     try:         from pycocotools import mask as coco_mask     except ImportError:         raise ImportError...

[View in documentation](image_processing_deta.py_docs.md)

### `coco_panoptic`

Occurrences: 1

Context: ...t of the annotations. One of "coco_detection" or "coco_panoptic".         do_resize (`bool`, *optional*, defaults...

[View in documentation](image_processing_deta.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...lass for Deformable DETR."""  import pathlib from collections.abc import Iterable from typing import Any, Optional,...

[View in documentation](image_processing_deta.py_docs.md)

### `constant_values`

Occurrences: 8

Context: ...   mode=PaddingMode.CONSTANT,                     constant_values=0,                     input_data_format=ChannelD...

[View in documentation](image_processing_deta.py_docs.md)

### `convert_coco_poly_to_mask`

Occurrences: 2

Context: ...t_height, :input_width] = 1     return mask   def convert_coco_poly_to_mask(segmentations, height: int, width: int) -> np.nda...

[View in documentation](image_processing_deta.py_docs.md)

### `corners_to_center_format`

Occurrences: 2

Context: ...   PaddingMode,     center_to_corners_format,     corners_to_center_format,     get_size_with_aspect_ratio,     pad,     res...

[View in documentation](image_processing_deta.py_docs.md)

### `data_format`

Occurrences: 20

Context: ...Resampling = PILImageResampling.BILINEAR,         data_format: Optional[ChannelDimension] = None,         input...

[View in documentation](image_processing_deta.py_docs.md)

### `default_to_square`

Occurrences: 3

Context: ...t_edge": 1333}         size = get_size_dict(size, default_to_square=False)          if do_convert_annotations is None...

[View in documentation](image_processing_deta.py_docs.md)

### `do_convert_annotations`

Occurrences: 16

Context: ...td` parameter in the `preprocess` method.         do_convert_annotations (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_deta.py_docs.md)

### `do_normalize`

Occurrences: 16

Context: ...r in the             `preprocess` method.         do_normalize:             Controls whether to normalize the im...

[View in documentation](image_processing_deta.py_docs.md)

### `do_pad`

Occurrences: 15

Context: ...ns` parameter in the `preprocess` method.         do_pad (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_deta.py_docs.md)

### `do_rescale`

Occurrences: 18

Context: ...ling filter to use if resizing the image.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_deta.py_docs.md)

### `do_resize`

Occurrences: 15

Context: ...e of "coco_detection" or "coco_panoptic".         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_deta.py_docs.md)

### `encoded_inputs`

Occurrences: 7

Context: ...]             data["pixel_mask"] = masks          encoded_inputs = BatchFeature(data=data, tensor_type=return_tens...

[View in documentation](image_processing_deta.py_docs.md)

### `expand_dims`

Occurrences: 2

Context: ...rid(y, x, indexing="ij")      x_mask = masks * np.expand_dims(x, axis=0)     x_max = x_mask.reshape(x_mask.shap...

[View in documentation](image_processing_deta.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...ny, Optional, Union  import numpy as np  from ....feature_extraction_utils import BatchFeature from ....image_processing_uti...

[View in documentation](image_processing_deta.py_docs.md)

### `file_name`

Occurrences: 2

Context: ...otation_path = pathlib.Path(masks_path) / target["file_name"]      new_target = {}     new_target["image_id"]...

[View in documentation](image_processing_deta.py_docs.md)

### `fill_value`

Occurrences: 2

Context: ...p.array(masks, dtype=bool)))     x_min = x.filled(fill_value=1e8)     x_min = x_min.reshape(x_min.shape[0], -1...

[View in documentation](image_processing_deta.py_docs.md)

### `get_image_size`

Occurrences: 10

Context: ...sion,     ImageInput,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_batch...

[View in documentation](image_processing_deta.py_docs.md)

### `get_image_size_for_max_height_width`

Occurrences: 2

Context: ...th_aspect_ratio(image_size, size, max_size)   def get_image_size_for_max_height_width(     input_image: np.ndarray,     max_height: int...

[View in documentation](image_processing_deta.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...on_available():     import PIL   logger = logging.get_logger(__name__)  # pylint: disable=invalid-name  SUPPOR...

[View in documentation](image_processing_deta.py_docs.md)

### `get_max_height_width`

Occurrences: 2

Context: ...max(values_i) for values_i in zip(*values)]   def get_max_height_width(     images: list[np.ndarray], input_data_format:...

[View in documentation](image_processing_deta.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 2

Context: ..._DETECTION, AnnotationFormat.COCO_PANOPTIC)   def get_resize_output_image_size(     input_image: np.ndarray,     size: Union[int...

[View in documentation](image_processing_deta.py_docs.md)

### `get_size_dict`

Occurrences: 4

Context: ...image_processing_utils import BaseImageProcessor, get_size_dict from ....image_transforms import (     PaddingMod...

[View in documentation](image_processing_deta.py_docs.md)

### `get_size_with_aspect_ratio`

Occurrences: 2

Context: ...corners_format,     corners_to_center_format,     get_size_with_aspect_ratio,     pad,     rescale,     resize,     rgb_to_id,...

[View in documentation](image_processing_deta.py_docs.md)

### `height_scale`

Occurrences: 2

Context: ...t_data_format)     height, width = image_size     height_scale = max_height / height     width_scale = max_width...

[View in documentation](image_processing_deta.py_docs.md)

### `image_height`

Occurrences: 11

Context: ... width. Keep aspect ratio.     Important, even if image_height < max_height and image_width < max_width, the ima...

[View in documentation](image_processing_deta.py_docs.md)

### `image_id`

Occurrences: 11

Context: ...e_size(image, channel_dim=input_data_format)      image_id = target["image_id"]     image_id = np.asarray([i...

[View in documentation](image_processing_deta.py_docs.md)

### `image_mean`

Occurrences: 16

Context: ...r in the             `preprocess` method.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_deta.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ure_extraction_utils import BatchFeature from ....image_processing_utils import BaseImageProcessor, get_size_dict from ......

[View in documentation](image_processing_deta.py_docs.md)

### `image_size`

Occurrences: 9

Context: ...ill be inferred from the input image.     """     image_size = get_image_size(input_image, input_data_format) ...

[View in documentation](image_processing_deta.py_docs.md)

### `image_std`

Occurrences: 16

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_deta.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...import BaseImageProcessor, get_size_dict from ....image_transforms import (     PaddingMode,     center_to_corners_f...

[View in documentation](image_processing_deta.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...o_id,     to_channel_dimension_format, ) from ....image_utils import (     IMAGENET_DEFAULT_MEAN,     IMAGENET_...

[View in documentation](image_processing_deta.py_docs.md)

### `image_width`

Occurrences: 11

Context: ... Important, even if image_height < max_height and image_width < max_width, the image will be resized     to at ...

[View in documentation](image_processing_deta.py_docs.md)

### `img_h`

Occurrences: 4

Context: ...f isinstance(target_sizes, list):                 img_h = torch.Tensor([i[0] for i in target_sizes])     ...

[View in documentation](image_processing_deta.py_docs.md)

### `img_w`

Occurrences: 4

Context: ...sor([i[0] for i in target_sizes])                 img_w = torch.Tensor([i[1] for i in target_sizes])     ...

[View in documentation](image_processing_deta.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 3

Context: ...,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_batched,     is_scaled_image,     to_nump...

[View in documentation](image_processing_deta.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...  to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format)                 for image in i...

[View in documentation](image_processing_deta.py_docs.md)

### `input_data_format`

Occurrences: 68

Context: ...st[int]],     max_size: Optional[int] = None,     input_data_format: Optional[Union[str, ChannelDimension]] = None, )...

[View in documentation](image_processing_deta.py_docs.md)

### `input_height`

Occurrences: 5

Context: ...             Output size of the mask.     """     input_height, input_width = get_image_size(image, channel_dim=...

[View in documentation](image_processing_deta.py_docs.md)

### `input_image`

Occurrences: 6

Context: ...PANOPTIC)   def get_resize_output_image_size(     input_image: np.ndarray,     size: Union[int, tuple[int, int]...

[View in documentation](image_processing_deta.py_docs.md)

### `input_image_size`

Occurrences: 5

Context: ...(         self,         annotation: dict,         input_image_size: tuple[int, int],         output_image_size: tupl...

[View in documentation](image_processing_deta.py_docs.md)

### `input_size`

Occurrences: 2

Context: ..._height or max_width.      For example:         - input_size: (100, 200), max_height: 50, max_width: 50 -> out...

[View in documentation](image_processing_deta.py_docs.md)

### `input_width`

Occurrences: 5

Context: ...utput size of the mask.     """     input_height, input_width = get_image_size(image, channel_dim=input_data_fo...

[View in documentation](image_processing_deta.py_docs.md)

### `is_batched`

Occurrences: 2

Context: ...age_size,     infer_channel_dimension_format,     is_batched,     is_scaled_image,     to_numpy_array,     val...

[View in documentation](image_processing_deta.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...fer_channel_dimension_format,     is_batched,     is_scaled_image,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_deta.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...eprocess_arguments, ) from ....utils import (     is_torch_available,     is_torchvision_available,     is_vision_avai...

[View in documentation](image_processing_deta.py_docs.md)

### `is_torchvision_available`

Occurrences: 2

Context: ...om ....utils import (     is_torch_available,     is_torchvision_available,     is_vision_available,     logging, ) from ......

[View in documentation](image_processing_deta.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...orch_available,     is_torchvision_available,     is_vision_available,     logging, ) from ....utils.generic import Ten...

[View in documentation](image_processing_deta.py_docs.md)

### `keep_inds`

Occurrences: 4

Context: ...ls[pre_topk]              # apply NMS             keep_inds = batched_nms(box, score, lbls, nms_threshold)[:1...

[View in documentation](image_processing_deta.py_docs.md)

### `longest_edge`

Occurrences: 11

Context: ... *optional*, defaults to `{"shortest_edge": 800, "longest_edge": 1333}`):             Size of the image's `(heig...

[View in documentation](image_processing_deta.py_docs.md)

### `make_pixel_mask`

Occurrences: 2

Context: ...ormat}")     return (max_height, max_width)   def make_pixel_mask(     image: np.ndarray, output_size: tuple[int, i...

[View in documentation](image_processing_deta.py_docs.md)

### `mask`

Occurrences: 29

Context: ... = None ) -> np.ndarray:     """     Make a pixel mask for the image, where 1 indicates a valid pixel an...

[View in documentation](image_processing_deta.py_docs.md)

### `masks_path`

Occurrences: 12

Context: ...ion(     image: np.ndarray,     target: dict,     masks_path: Union[str, pathlib.Path],     return_masks: bool...

[View in documentation](image_processing_deta.py_docs.md)

### `masks_to_boxes`

Occurrences: 2

Context: ...asks"] = masks[keep]      return new_target   def masks_to_boxes(masks: np.ndarray) -> np.ndarray:     """     Com...

[View in documentation](image_processing_deta.py_docs.md)

### `max_across_indices`

Occurrences: 3

Context: ...ion[key] = value     return norm_annotation   def max_across_indices(values: Iterable[Any]) -> list[Any]:     """     ...

[View in documentation](image_processing_deta.py_docs.md)

### `max_height`

Occurrences: 18

Context: ...ax_height_width(     input_image: np.ndarray,     max_height: int,     max_width: int,     input_data_format: ...

[View in documentation](image_processing_deta.py_docs.md)

### `max_size`

Occurrences: 3

Context: ...size: Union[int, tuple[int, int], list[int]],     max_size: Optional[int] = None,     input_data_format: Opt...

[View in documentation](image_processing_deta.py_docs.md)

### `max_width`

Occurrences: 18

Context: ...input_image: np.ndarray,     max_height: int,     max_width: int,     input_data_format: Optional[Union[str, ...

[View in documentation](image_processing_deta.py_docs.md)

### `min_scale`

Occurrences: 3

Context: ... / height     width_scale = max_width / width     min_scale = min(height_scale, width_scale)     new_height =...

[View in documentation](image_processing_deta.py_docs.md)

### `min_size`

Occurrences: 1

Context: ... Resize the image to the given size. Size can be `min_size` (scalar) or `(height, width)` tuple. If size is ...

[View in documentation](image_processing_deta.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...      height and width in the batch.     """      model_input_names = ["pixel_values", "pixel_mask"]      def __init_...

[View in documentation](image_processing_deta.py_docs.md)

### `new_annotation`

Occurrences: 15

Context: ...ize))     ratio_height, ratio_width = ratios      new_annotation = {}     new_annotation["size"] = target_size    ...

[View in documentation](image_processing_deta.py_docs.md)

### `new_height`

Occurrences: 2

Context: ...   min_scale = min(height_scale, width_scale)     new_height = int(height * min_scale)     new_width = int(wid...

[View in documentation](image_processing_deta.py_docs.md)

### `new_size`

Occurrences: 4

Context: ..." in size and "longest_edge" in size:             new_size = get_resize_output_image_size(                 i...

[View in documentation](image_processing_deta.py_docs.md)

### `new_target`

Occurrences: 20

Context: ...> boxes[:, 1]) & (boxes[:, 2] > boxes[:, 0])      new_target = {}     new_target["image_id"] = image_id     ne...

[View in documentation](image_processing_deta.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...ale)     new_height = int(height * min_scale)     new_width = int(width * min_scale)     return new_height, n...

[View in documentation](image_processing_deta.py_docs.md)

### `nms_threshold`

Occurrences: 3

Context: ...s: Union[TensorType, list[tuple]] = None,         nms_threshold: float = 0.7,     ):         """         Converts...

[View in documentation](image_processing_deta.py_docs.md)

### `norm_annotation`

Occurrences: 4

Context: ...t:     image_height, image_width = image_size     norm_annotation = {}     for key, value in annotation.items():   ...

[View in documentation](image_processing_deta.py_docs.md)

### `normalize_annotation`

Occurrences: 4

Context: ...)     except ValueError:         return arr   def normalize_annotation(annotation: dict, image_size: tuple[int, int]) ->...

[View in documentation](image_processing_deta.py_docs.md)

### `num_channels`

Occurrences: 8

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                 - `"chann...

[View in documentation](image_processing_deta.py_docs.md)

### `num_keypoints`

Occurrences: 2

Context: ...tions         keypoints = keypoints[keep]         num_keypoints = keypoints.shape[0]         keypoints = keypoint...

[View in documentation](image_processing_deta.py_docs.md)

### `num_labels`

Occurrences: 4

Context: ...tputs.pred_boxes         batch_size, num_queries, num_labels = out_logits.shape          if target_sizes is no...

[View in documentation](image_processing_deta.py_docs.md)

### `num_queries`

Occurrences: 4

Context: ...ts.logits, outputs.pred_boxes         batch_size, num_queries, num_labels = out_logits.shape          if target...

[View in documentation](image_processing_deta.py_docs.md)

### `number_masks`

Occurrences: 2

Context: ...asks.      Args:         masks: masks in format `[number_masks, height, width]` where N is the number of masks  ...

[View in documentation](image_processing_deta.py_docs.md)

### `numpy`

Occurrences: 4

Context: ...e from typing import Any, Optional, Union  import numpy as np  from ....feature_extraction_utils import B...

[View in documentation](image_processing_deta.py_docs.md)

### `orig_size`

Occurrences: 10

Context: ...target["iscrowd"] = iscrowd[keep]     new_target["orig_size"] = np.asarray([int(image_height), int(image_widt...

[View in documentation](image_processing_deta.py_docs.md)

### `out_bbox`

Occurrences: 2

Context: ...ted by the model.         """         out_logits, out_bbox = outputs.logits, outputs.pred_boxes         batc...

[View in documentation](image_processing_deta.py_docs.md)

### `out_logits`

Occurrences: 8

Context: ...ch as predicted by the model.         """         out_logits, out_bbox = outputs.logits, outputs.pred_boxes   ...

[View in documentation](image_processing_deta.py_docs.md)

### `output_height`

Occurrences: 3

Context: ...ize(image, channel_dim=input_data_format)         output_height, output_width = output_size          pad_bottom =...

[View in documentation](image_processing_deta.py_docs.md)

### `output_image_size`

Occurrences: 7

Context: ...       input_image_size: tuple[int, int],         output_image_size: tuple[int, int],         padding,         update...

[View in documentation](image_processing_deta.py_docs.md)

### `output_size`

Occurrences: 8

Context: ...ize: (100, 200), max_height: 50, max_width: 50 -> output_size: (25, 50)         - input_size: (100, 200), max_h...

[View in documentation](image_processing_deta.py_docs.md)

### `output_width`

Occurrences: 3

Context: ...nel_dim=input_data_format)         output_height, output_width = output_size          pad_bottom = output_height...

[View in documentation](image_processing_deta.py_docs.md)

### `pad_and_return_pixel_mask`

Occurrences: 4

Context: ...NET_DEFAULT_STD         self.do_pad = kwargs.pop("pad_and_return_pixel_mask", do_pad)         self.pad_size = pad_size      d...

[View in documentation](image_processing_deta.py_docs.md)

### `pad_bottom`

Occurrences: 2

Context: ...utput_height, output_width = output_size          pad_bottom = output_height - input_height         pad_right ...

[View in documentation](image_processing_deta.py_docs.md)

### `pad_right`

Occurrences: 2

Context: ...pad_bottom = output_height - input_height         pad_right = output_width - input_width         padding = ((...

[View in documentation](image_processing_deta.py_docs.md)

### `pad_size`

Occurrences: 26

Context: ...nd right of the image with zeros.             If `pad_size` is provided, the image will be padded to the spe...

[View in documentation](image_processing_deta.py_docs.md)

### `padded_annotation`

Occurrences: 2

Context: ...ages, annotation_list):             padded_image, padded_annotation = self._pad_image(                 image,        ...

[View in documentation](image_processing_deta.py_docs.md)

### `padded_annotations`

Occurrences: 3

Context: ... * len(images)         padded_images = []         padded_annotations = []         for image, annotation in zip(images,...

[View in documentation](image_processing_deta.py_docs.md)

### `padded_image`

Occurrences: 4

Context: ...dding = ((0, pad_bottom), (0, pad_right))         padded_image = pad(             image,             padding,   ...

[View in documentation](image_processing_deta.py_docs.md)

### `padded_images`

Occurrences: 3

Context: ...ons is not None else [None] * len(images)         padded_images = []         padded_annotations = []         for ...

[View in documentation](image_processing_deta.py_docs.md)

### `padded_size`

Occurrences: 4

Context: ...size         if pad_size is not None:             padded_size = (pad_size["height"], pad_size["width"])        ...

[View in documentation](image_processing_deta.py_docs.md)

### `pathlib`

Occurrences: 8

Context: ...e processor class for Deformable DETR."""  import pathlib from collections.abc import Iterable from typing ...

[View in documentation](image_processing_deta.py_docs.md)

### `pixel_mask`

Occurrences: 3

Context: ...   """      model_input_names = ["pixel_values", "pixel_mask"]      def __init__(         self,         format...

[View in documentation](image_processing_deta.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ... in the batch.     """      model_input_names = ["pixel_values", "pixel_mask"]      def __init__(         self, ...

[View in documentation](image_processing_deta.py_docs.md)

### `post_process_object_detection`

Occurrences: 1

Context: ...        ]          return encoded_inputs      def post_process_object_detection(         self,         outputs,         threshold...

[View in documentation](image_processing_deta.py_docs.md)

### `pre_topk`

Occurrences: 4

Context: ...[b]             lbls = all_labels[b]              pre_topk = score.topk(min(10000, num_queries * num_labels)...

[View in documentation](image_processing_deta.py_docs.md)

### `pred_boxes`

Occurrences: 1

Context: ...   out_logits, out_bbox = outputs.logits, outputs.pred_boxes         batch_size, num_queries, num_labels = out...

[View in documentation](image_processing_deta.py_docs.md)

### `prepare_annotation`

Occurrences: 2

Context: ...do_pad)         self.pad_size = pad_size      def prepare_annotation(         self,         image: np.ndarray,        ...

[View in documentation](image_processing_deta.py_docs.md)

### `prepare_coco_detection_annotation`

Occurrences: 2

Context: ..., width), dtype=np.uint8)      return masks   def prepare_coco_detection_annotation(     image,     target,     return_segmentation_m...

[View in documentation](image_processing_deta.py_docs.md)

### `prepare_coco_panoptic_annotation`

Occurrences: 2

Context: ...n np.stack([x_min, y_min, x_max, y_max], 1)   def prepare_coco_panoptic_annotation(     image: np.ndarray,     target: dict,     mas...

[View in documentation](image_processing_deta.py_docs.md)

### `prepared_annotations`

Occurrences: 4

Context: ...one:             prepared_images = []             prepared_annotations = []             for image, target in zip(images,...

[View in documentation](image_processing_deta.py_docs.md)

### `prepared_images`

Occurrences: 4

Context: ...)         if annotations is not None:             prepared_images = []             prepared_annotations = []       ...

[View in documentation](image_processing_deta.py_docs.md)

### `preprocess`

Occurrences: 11

Context: ...  overridden by the `do_resize` parameter in the `preprocess` method.         size (`dict[str, int]` *optional...

[View in documentation](image_processing_deta.py_docs.md)

### `pycocotools`

Occurrences: 1

Context: ... Width of the mask.     """     try:         from pycocotools import mask as coco_mask     except ImportError: ...

[View in documentation](image_processing_deta.py_docs.md)

### `ratio_height`

Occurrences: 4

Context: ...for s, s_orig in zip(target_size, orig_size))     ratio_height, ratio_width = ratios      new_annotation = {}   ...

[View in documentation](image_processing_deta.py_docs.md)

### `ratio_width`

Occurrences: 4

Context: ...in zip(target_size, orig_size))     ratio_height, ratio_width = ratios      new_annotation = {}     new_annotat...

[View in documentation](image_processing_deta.py_docs.md)

### `relative`

Occurrences: 4

Context: ...er_y, width, height]` format and from absolute to relative pixel values.         """         return normaliz...

[View in documentation](image_processing_deta.py_docs.md)

### `rescale`

Occurrences: 8

Context: ...mat,     get_size_with_aspect_ratio,     pad,     rescale,     resize,     rgb_to_id,     to_channel_dimens...

[View in documentation](image_processing_deta.py_docs.md)

### `rescale_factor`

Occurrences: 20

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by the             `do_rescal...

[View in documentation](image_processing_deta.py_docs.md)

### `resize`

Occurrences: 12

Context: ...size_with_aspect_ratio,     pad,     rescale,     resize,     rgb_to_id,     to_channel_dimension_format, ...

[View in documentation](image_processing_deta.py_docs.md)

### `resize_annotation`

Occurrences: 4

Context: ...np.float32         )      return new_target   def resize_annotation(     annotation: dict[str, Any],     orig_size: t...

[View in documentation](image_processing_deta.py_docs.md)

### `resized_annotation`

Occurrences: 2

Context: ..._format                     )                     resized_annotation = self.resize_annotation(                        ...

[View in documentation](image_processing_deta.py_docs.md)

### `resized_annotations`

Occurrences: 4

Context: ...ions is not None:                 resized_images, resized_annotations = [], []                 for image, target in zip...

[View in documentation](image_processing_deta.py_docs.md)

### `resized_image`

Occurrences: 3

Context: ...ize(image, input_data_format)                     resized_image = self.resize(                         image, siz...

[View in documentation](image_processing_deta.py_docs.md)

### `resized_images`

Occurrences: 4

Context: ...      if annotations is not None:                 resized_images, resized_annotations = [], []                 for...

[View in documentation](image_processing_deta.py_docs.md)

### `return_masks`

Occurrences: 3

Context: ...ct,     masks_path: Union[str, pathlib.Path],     return_masks: bool = True,     input_data_format: Union[Channe...

[View in documentation](image_processing_deta.py_docs.md)

### `return_pixel_mask`

Occurrences: 4

Context: ...alues: Union[float, Iterable[float]] = 0,         return_pixel_mask: bool = True,         return_tensors: Optional[Un...

[View in documentation](image_processing_deta.py_docs.md)

### `return_segmentation_masks`

Occurrences: 16

Context: ..._detection_annotation(     image,     target,     return_segmentation_masks: bool = False,     input_data_format: Optional[Un...

[View in documentation](image_processing_deta.py_docs.md)

### `return_tensors`

Occurrences: 11

Context: ...,         return_pixel_mask: bool = True,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_deta.py_docs.md)

### `rgb_to_id`

Occurrences: 2

Context: ...pect_ratio,     pad,     rescale,     resize,     rgb_to_id,     to_channel_dimension_format, ) from ....imag...

[View in documentation](image_processing_deta.py_docs.md)

### `rounding_mode`

Occurrences: 1

Context: ...xes = torch.div(all_indexes, out_logits.shape[2], rounding_mode="floor")         all_labels = all_indexes % out_l...

[View in documentation](image_processing_deta.py_docs.md)

### `s_orig`

Occurrences: 2

Context: ...asks.     """     ratios = tuple(float(s) / float(s_orig) for s, s_orig in zip(target_size, orig_size))   ...

[View in documentation](image_processing_deta.py_docs.md)

### `safe_squeeze`

Occurrences: 2

Context: ...min_scale)     return new_height, new_width   def safe_squeeze(arr: np.ndarray, axis: Optional[int] = None) -> n...

[View in documentation](image_processing_deta.py_docs.md)

### `scale_fct`

Occurrences: 2

Context: ...mg_h, img_w = target_sizes.unbind(1)              scale_fct = torch.stack([img_w, img_h, img_w, img_h], dim=1...

[View in documentation](image_processing_deta.py_docs.md)

### `scaled_area`

Occurrences: 2

Context: ...y == "area":             area = value             scaled_area = area * (ratio_width * ratio_height)            ...

[View in documentation](image_processing_deta.py_docs.md)

### `scaled_boxes`

Occurrences: 2

Context: ...== "boxes":             boxes = value             scaled_boxes = boxes * np.asarray([ratio_width, ratio_height, ...

[View in documentation](image_processing_deta.py_docs.md)

### `segment_info`

Occurrences: 8

Context: ...masks = rgb_to_id(masks)          ids = np.array([segment_info["id"] for segment_info in target["segments_info"]...

[View in documentation](image_processing_deta.py_docs.md)

### `segmentation_masks`

Occurrences: 2

Context: ...points      if return_segmentation_masks:         segmentation_masks = [obj["segmentation"] for obj in annotations]   ...

[View in documentation](image_processing_deta.py_docs.md)

### `segments_info`

Occurrences: 6

Context: ...ge_height, image_width], dtype=np.int64)      if "segments_info" in target:         masks = np.asarray(PIL.Image....

[View in documentation](image_processing_deta.py_docs.md)

### `shortest_edge`

Occurrences: 11

Context: ...size (`dict[str, int]` *optional*, defaults to `{"shortest_edge": 800, "longest_edge": 1333}`):             Size ...

[View in documentation](image_processing_deta.py_docs.md)

### `target_size`

Occurrences: 7

Context: ...ct[str, Any],     orig_size: tuple[int, int],     target_size: tuple[int, int],     threshold: float = 0.5,    ...

[View in documentation](image_processing_deta.py_docs.md)

### `target_sizes`

Occurrences: 9

Context: ... outputs,         threshold: float = 0.5,         target_sizes: Union[TensorType, list[tuple]] = None,         n...

[View in documentation](image_processing_deta.py_docs.md)

### `tensor_type`

Occurrences: 4

Context: ...         encoded_inputs = BatchFeature(data=data, tensor_type=return_tensors)          if annotations is not No...

[View in documentation](image_processing_deta.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 2

Context: ... pad,     rescale,     resize,     rgb_to_id,     to_channel_dimension_format, ) from ....image_utils import (     IMAGENET_DEF...

[View in documentation](image_processing_deta.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ..._format,     is_batched,     is_scaled_image,     to_numpy_array,     valid_images,     validate_annotations,     ...

[View in documentation](image_processing_deta.py_docs.md)

### `top_left_x`

Occurrences: 3

Context: ...     Normalize the boxes in the annotation from `[top_left_x, top_left_y, bottom_right_x, bottom_right_y]` to ...

[View in documentation](image_processing_deta.py_docs.md)

### `top_left_y`

Occurrences: 3

Context: ...ze the boxes in the annotation from `[top_left_x, top_left_y, bottom_right_x, bottom_right_y]` to         `[ce...

[View in documentation](image_processing_deta.py_docs.md)

### `torch`

Occurrences: 10

Context: ... TensorType   if is_torch_available():     import torch   if is_torchvision_available():     from torchvi...

[View in documentation](image_processing_deta.py_docs.md)

### `torchvision.ops.boxes`

Occurrences: 1

Context: ...t torch   if is_torchvision_available():     from torchvision.ops.boxes import batched_nms  if is_vision_available():    ...

[View in documentation](image_processing_deta.py_docs.md)

### `typing`

Occurrences: 1

Context: ...pathlib from collections.abc import Iterable from typing import Any, Optional, Union  import numpy as np  ...

[View in documentation](image_processing_deta.py_docs.md)

### `update_bboxes`

Occurrences: 9

Context: ...e_size: tuple[int, int],         padding,         update_bboxes,     ) -> dict:         """         Update the an...

[View in documentation](image_processing_deta.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...hed,     is_scaled_image,     to_numpy_array,     valid_images,     validate_annotations,     validate_preproces...

[View in documentation](image_processing_deta.py_docs.md)

### `validate_annotations`

Occurrences: 2

Context: ..._image,     to_numpy_array,     valid_images,     validate_annotations,     validate_preprocess_arguments, ) from ....ut...

[View in documentation](image_processing_deta.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...,     valid_images,     validate_annotations,     validate_preprocess_arguments, ) from ....utils import (     is_torch_available...

[View in documentation](image_processing_deta.py_docs.md)

### `values_i`

Occurrences: 2

Context: ...of an iterable of values.     """     return [max(values_i) for values_i in zip(*values)]   def get_max_heig...

[View in documentation](image_processing_deta.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ..._return_pixel_mask" in kwargs:             logger.warning_once(                 "The `pad_and_return_pixel_mask`...

[View in documentation](image_processing_deta.py_docs.md)

### `width_scale`

Occurrences: 2

Context: ...e_size     height_scale = max_height / height     width_scale = max_width / width     min_scale = min(height_sc...

[View in documentation](image_processing_deta.py_docs.md)

### `x_mask`

Occurrences: 5

Context: ...     y, x = np.meshgrid(y, x, indexing="ij")      x_mask = masks * np.expand_dims(x, axis=0)     x_max = x...

[View in documentation](image_processing_deta.py_docs.md)

### `x_max`

Occurrences: 2

Context: ...   x_mask = masks * np.expand_dims(x, axis=0)     x_max = x_mask.reshape(x_mask.shape[0], -1).max(-1)    ...

[View in documentation](image_processing_deta.py_docs.md)

### `x_min`

Occurrences: 5

Context: ...(x_mask, mask=~(np.array(masks, dtype=bool)))     x_min = x.filled(fill_value=1e8)     x_min = x_min.resh...

[View in documentation](image_processing_deta.py_docs.md)

### `y_mask`

Occurrences: 3

Context: ... = x_min.reshape(x_min.shape[0], -1).min(-1)      y_mask = masks * np.expand_dims(y, axis=0)     y_max = y...

[View in documentation](image_processing_deta.py_docs.md)

### `y_max`

Occurrences: 2

Context: ...   y_mask = masks * np.expand_dims(y, axis=0)     y_max = y_mask.reshape(x_mask.shape[0], -1).max(-1)    ...

[View in documentation](image_processing_deta.py_docs.md)

### `y_min`

Occurrences: 5

Context: ...(y_mask, mask=~(np.array(masks, dtype=bool)))     y_min = y.filled(fill_value=1e8)     y_min = y_min.resh...

[View in documentation](image_processing_deta.py_docs.md)

