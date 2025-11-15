# Keywords: image_processing_detr.py

**File**: `src/transformers/models/detr/image_processing_detr.py`
**Keywords extracted**: 280

---

## Keyword Index

### `AnnotationFormat`

Occurrences: 14

Context: ...GENET_DEFAULT_MEAN,     IMAGENET_DEFAULT_STD,     AnnotationFormat,     AnnotationType,     ChannelDimension,     Im...

[View in documentation](image_processing_detr.py_docs.md)

### `AnnotationType`

Occurrences: 13

Context: ...  IMAGENET_DEFAULT_STD,     AnnotationFormat,     AnnotationType,     ChannelDimension,     ImageInput,     PILIma...

[View in documentation](image_processing_detr.py_docs.md)

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transf...

[View in documentation](image_processing_detr.py_docs.md)

### `BatchFeature`

Occurrences: 7

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import ( ...

[View in documentation](image_processing_detr.py_docs.md)

### `ChannelDimension`

Occurrences: 42

Context: ...TD,     AnnotationFormat,     AnnotationType,     ChannelDimension,     ImageInput,     PILImageResampling,     get_...

[View in documentation](image_processing_detr.py_docs.md)

### `DetrForObjectDetection`

Occurrences: 1

Context: ...         """         Converts the raw output of [`DetrForObjectDetection`] into final bounding boxes in (top_left_x, top_l...

[View in documentation](image_processing_detr.py_docs.md)

### `DetrForSegmentation`

Occurrences: 8

Context: ..., ) -> dict:     """     Converts the output of [`DetrForSegmentation`] into panoptic segmentation predictions for a si...

[View in documentation](image_processing_detr.py_docs.md)

### `DetrImageProcessor`

Occurrences: 2

Context: ... segments   @requires(backends=("vision",)) class DetrImageProcessor(BaseImageProcessor):     r"""     Constructs a De...

[View in documentation](image_processing_detr.py_docs.md)

### `DetrImageProcessorKwargs`

Occurrences: 2

Context: ...ETECTION, AnnotationFormat.COCO_PANOPTIC)   class DetrImageProcessorKwargs(ImagesKwargs, total=False):     r"""     format (...

[View in documentation](image_processing_detr.py_docs.md)

### `DetrObjectDetectionOutput`

Occurrences: 1

Context: ...ts PyTorch.          Args:             outputs ([`DetrObjectDetectionOutput`]):                 Raw outputs of the model.    ...

[View in documentation](image_processing_detr.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_detr.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ...at,     AnnotationType,     ChannelDimension,     ImageInput,     PILImageResampling,     get_image_size,     ...

[View in documentation](image_processing_detr.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...cess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import (     TensorType,     is_sci...

[View in documentation](image_processing_detr.py_docs.md)

### `ImportError`

Occurrences: 2

Context: ...m pycocotools import mask as coco_mask     except ImportError:         raise ImportError("Pycocotools is not in...

[View in documentation](image_processing_detr.py_docs.md)

### `Iterable`

Occurrences: 5

Context: ...ns import defaultdict from collections.abc import Iterable from typing import Any, Optional, Union  import n...

[View in documentation](image_processing_detr.py_docs.md)

### `PaddingMode`

Occurrences: 3

Context: ...t_size_dict from ...image_transforms import (     PaddingMode,     center_to_corners_format,     corners_to_cen...

[View in documentation](image_processing_detr.py_docs.md)

### `PyTorch`

Occurrences: 4

Context: ...om_right_x, bottom_right_y) format. Only supports PyTorch.          Args:             outputs ([`DetrObject...

[View in documentation](image_processing_detr.py_docs.md)

### `TensorType`

Occurrences: 10

Context: ...ls import ImagesKwargs from ...utils import (     TensorType,     is_scipy_available,     is_torch_available, ...

[View in documentation](image_processing_detr.py_docs.md)

### `ValueError`

Occurrences: 12

Context: ...         return arr.squeeze(axis=axis)     except ValueError:         return arr   def normalize_annotation(an...

[View in documentation](image_processing_detr.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... valid_kwargs = DetrImageProcessorKwargs      def __init__(         self,         format: Union[str, Annotat...

[View in documentation](image_processing_detr.py_docs.md)

### `_pad_image`

Occurrences: 2

Context: ...y] = value         return new_annotation      def _pad_image(         self,         image: np.ndarray,        ...

[View in documentation](image_processing_detr.py_docs.md)

### `_update_annotation_for_padded_image`

Occurrences: 2

Context: ...ation(annotation, image_size=image_size)      def _update_annotation_for_padded_image(         self,         annotation: dict,         ...

[View in documentation](image_processing_detr.py_docs.md)

### `absolute`

Occurrences: 2

Context: ...nter_x, center_y, width, height]` format and from absolute to relative pixel values.         """         ret...

[View in documentation](image_processing_detr.py_docs.md)

### `align_corners`

Occurrences: 2

Context: ....unsqueeze(0), size=target_size, mode="bilinear", align_corners=False         )[0]      current_segment_id = 0   ...

[View in documentation](image_processing_detr.py_docs.md)

### `annotation_list`

Occurrences: 2

Context: ...es, input_data_format=input_data_format)          annotation_list = annotations if annotations is not None else [No...

[View in documentation](image_processing_detr.py_docs.md)

### `annotation_path`

Occurrences: 2

Context: ...ge_size(image, channel_dim=input_data_format)     annotation_path = pathlib.Path(masks_path) / target["file_name"] ...

[View in documentation](image_processing_detr.py_docs.md)

### `area_ratio`

Occurrences: 2

Context: ...nnected tiny segments     if mask_exists:         area_ratio = mask_k_area / original_area         if not area...

[View in documentation](image_processing_detr.py_docs.md)

### `batch_size`

Occurrences: 23

Context: ...`, *optional*):                 Tensor of shape `(batch_size, 2)` or list of tuples (`tuple[int, int]`) contai...

[View in documentation](image_processing_detr.py_docs.md)

### `binary_mask_to_rle`

Occurrences: 2

Context: ...ion[key] = value      return new_annotation   def binary_mask_to_rle(mask):     """     Converts given binary mask of ...

[View in documentation](image_processing_detr.py_docs.md)

### `bottom_right_x`

Occurrences: 2

Context: ... in the annotation from `[top_left_x, top_left_y, bottom_right_x, bottom_right_y]` to         `[center_x, center_y...

[View in documentation](image_processing_detr.py_docs.md)

### `bottom_right_y`

Occurrences: 2

Context: ...on from `[top_left_x, top_left_y, bottom_right_x, bottom_right_y]` to         `[center_x, center_y, width, height]...

[View in documentation](image_processing_detr.py_docs.md)

### `captured_kwargs`

Occurrences: 1

Context: ...array, or torch.Tensor.")         validate_kwargs(captured_kwargs=kwargs.keys(), valid_processor_keys=self._valid_p...

[View in documentation](image_processing_detr.py_docs.md)

### `category_id`

Occurrences: 3

Context: ... obj or obj["iscrowd"] == 0]      classes = [obj["category_id"] for obj in annotations]     classes = np.asarra...

[View in documentation](image_processing_detr.py_docs.md)

### `center_to_corners_format`

Occurrences: 3

Context: ......image_transforms import (     PaddingMode,     center_to_corners_format,     corners_to_center_format,     get_size_with_...

[View in documentation](image_processing_detr.py_docs.md)

### `center_x`

Occurrences: 5

Context: ...nverts the         bounding boxes to the format `(center_x, center_y, width, height)` and in the range `[0, ...

[View in documentation](image_processing_detr.py_docs.md)

### `center_y`

Occurrences: 5

Context: ...         bounding boxes to the format `(center_x, center_y, width, height)` and in the range `[0, 1]`.      ...

[View in documentation](image_processing_detr.py_docs.md)

### `centre_x`

Occurrences: 1

Context: ... not been converted to relative coordinates and `(centre_x, centre_y, width, height)`                 format...

[View in documentation](image_processing_detr.py_docs.md)

### `centre_y`

Occurrences: 1

Context: ...converted to relative coordinates and `(centre_x, centre_y, width, height)`                 format, the boun...

[View in documentation](image_processing_detr.py_docs.md)

### `channel_dim`

Occurrences: 4

Context: ...input_height, input_width = get_image_size(image, channel_dim=input_data_format)     mask = np.zeros(output_siz...

[View in documentation](image_processing_detr.py_docs.md)

### `channels_first`

Occurrences: 4

Context: ...image is used. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_detr.py_docs.md)

### `channels_last`

Occurrences: 4

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_detr.py_docs.md)

### `check_segment_validity`

Occurrences: 2

Context: ...[to_keep], scores[to_keep], labels[to_keep]   def check_segment_validity(mask_labels, mask_probs, k, mask_threshold=0.5, o...

[View in documentation](image_processing_detr.py_docs.md)

### `class_id`

Occurrences: 1

Context: ...nd 1 denotes the target             segment_id or class_id.     Returns:         `List`: Run-length encoded ...

[View in documentation](image_processing_detr.py_docs.md)

### `class_labels`

Occurrences: 2

Context: ...new_target["image_id"] = image_id     new_target["class_labels"] = classes[keep]     new_target["boxes"] = boxes...

[View in documentation](image_processing_detr.py_docs.md)

### `class_queries_logits`

Occurrences: 11

Context: ...spond to a semantic class id.         """         class_queries_logits = outputs.logits  # [batch_size, num_queries, num...

[View in documentation](image_processing_detr.py_docs.md)

### `coco_detection`

Occurrences: 3

Context: ...:         Data format of the annotations. One of "coco_detection" or "coco_panoptic".     do_convert_annotations (...

[View in documentation](image_processing_detr.py_docs.md)

### `coco_mask`

Occurrences: 3

Context: ...     try:         from pycocotools import mask as coco_mask     except ImportError:         raise ImportError...

[View in documentation](image_processing_detr.py_docs.md)

### `coco_panoptic`

Occurrences: 2

Context: ...t of the annotations. One of "coco_detection" or "coco_panoptic".     do_convert_annotations (`bool`, *optional*,...

[View in documentation](image_processing_detr.py_docs.md)

### `collections`

Occurrences: 2

Context: ...class for DETR."""  import io import pathlib from collections import defaultdict from collections.abc import It...

[View in documentation](image_processing_detr.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... pathlib from collections import defaultdict from collections.abc import Iterable from typing import Any, Optional,...

[View in documentation](image_processing_detr.py_docs.md)

### `compute_segments`

Occurrences: 3

Context: ...sts = False      return mask_exists, mask_k   def compute_segments(     mask_probs,     pred_scores,     pred_labels...

[View in documentation](image_processing_detr.py_docs.md)

### `constant_values`

Occurrences: 8

Context: ...   mode=PaddingMode.CONSTANT,                     constant_values=0,                     input_data_format=ChannelD...

[View in documentation](image_processing_detr.py_docs.md)

### `convert_coco_poly_to_mask`

Occurrences: 2

Context: ...esearch/detr/blob/master/datasets/coco.py#L33 def convert_coco_poly_to_mask(segmentations, height: int, width: int) -> np.nda...

[View in documentation](image_processing_detr.py_docs.md)

### `convert_segmentation_to_rle`

Occurrences: 2

Context: ...ns[1::2] -= runs[::2]     return list(runs)   def convert_segmentation_to_rle(segmentation):     """     Converts given segment...

[View in documentation](image_processing_detr.py_docs.md)

### `corners_to_center_format`

Occurrences: 2

Context: ...   PaddingMode,     center_to_corners_format,     corners_to_center_format,     get_size_with_aspect_ratio,     id_to_rgb,  ...

[View in documentation](image_processing_detr.py_docs.md)

### `cur_boxes`

Occurrences: 2

Context: ...= scores[keep]     cur_classes = labels[keep]     cur_boxes = center_to_corners_format(boxes[keep])      if l...

[View in documentation](image_processing_detr.py_docs.md)

### `cur_classes`

Occurrences: 9

Context: ...s > threshold)      cur_scores = scores[keep]     cur_classes = labels[keep]     cur_boxes = center_to_corners_...

[View in documentation](image_processing_detr.py_docs.md)

### `cur_masks`

Occurrences: 13

Context: ...or("Not as many boxes as there are classes")      cur_masks = masks[keep]     cur_masks = resize(cur_masks[:,...

[View in documentation](image_processing_detr.py_docs.md)

### `cur_scores`

Occurrences: 5

Context: ...logits.shape[-1] - 1) & (scores > threshold)      cur_scores = scores[keep]     cur_classes = labels[keep]    ...

[View in documentation](image_processing_detr.py_docs.md)

### `current_segment_id`

Occurrences: 6

Context: ..."bilinear", align_corners=False         )[0]      current_segment_id = 0      # Weigh each mask by its prediction scor...

[View in documentation](image_processing_detr.py_docs.md)

### `data_format`

Occurrences: 21

Context: ...rmat",             "return_tensors",             "data_format",             "input_data_format",         ]     ...

[View in documentation](image_processing_detr.py_docs.md)

### `default_to_square`

Occurrences: 3

Context: ...    size = get_size_dict(size, max_size=max_size, default_to_square=False)          # Backwards compatibility        ...

[View in documentation](image_processing_detr.py_docs.md)

### `defaultdict`

Occurrences: 2

Context: ... import io import pathlib from collections import defaultdict from collections.abc import Iterable from typing ...

[View in documentation](image_processing_detr.py_docs.md)

### `do_convert_annotations`

Occurrences: 20

Context: .... One of "coco_detection" or "coco_panoptic".     do_convert_annotations (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_detr.py_docs.md)

### `do_normalize`

Occurrences: 17

Context: ...r in the             `preprocess` method.         do_normalize (`bool`, *optional*, defaults to True):          ...

[View in documentation](image_processing_detr.py_docs.md)

### `do_pad`

Occurrences: 14

Context: ...ns` parameter in the `preprocess` method.         do_pad (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_detr.py_docs.md)

### `do_rescale`

Occurrences: 19

Context: ...ling filter to use if resizing the image.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_detr.py_docs.md)

### `do_resize`

Occurrences: 16

Context: ...e of "coco_detection" or "coco_panoptic".         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_detr.py_docs.md)

### `encoded_inputs`

Occurrences: 7

Context: ...]             data["pixel_mask"] = masks          encoded_inputs = BatchFeature(data=data, tensor_type=return_tens...

[View in documentation](image_processing_detr.py_docs.md)

### `eq_id`

Occurrences: 2

Context: ... in stuff_equiv_classes.values():             for eq_id in equiv:                 m_id[m_id == eq_id] = e...

[View in documentation](image_processing_detr.py_docs.md)

### `expand_dims`

Occurrences: 2

Context: ...rid(y, x, indexing="ij")      x_mask = masks * np.expand_dims(x, axis=0)     x_max = x_mask.reshape(x_mask.shap...

[View in documentation](image_processing_detr.py_docs.md)

### `file_name`

Occurrences: 2

Context: ...otation_path = pathlib.Path(masks_path) / target["file_name"]      new_target = {}     new_target["image_id"]...

[View in documentation](image_processing_detr.py_docs.md)

### `fill_value`

Occurrences: 2

Context: ...p.array(masks, dtype=bool)))     x_min = x.filled(fill_value=1e8)     x_min = x_min.reshape(x_min.shape[0], -1...

[View in documentation](image_processing_detr.py_docs.md)

### `filtered_small`

Occurrences: 6

Context: ...ilter empty masks as long as we find some         filtered_small = np.array([a <= 4 for a in area], dtype=bool)   ...

[View in documentation](image_processing_detr.py_docs.md)

### `final_h`

Occurrences: 4

Context: ...s, deduplicate=False ):     h, w = input_size     final_h, final_w = target_size      m_id = scipy.special....

[View in documentation](image_processing_detr.py_docs.md)

### `final_w`

Occurrences: 4

Context: ...icate=False ):     h, w = input_size     final_h, final_w = target_size      m_id = scipy.special.softmax(m...

[View in documentation](image_processing_detr.py_docs.md)

### `get_image_size`

Occurrences: 10

Context: ...sion,     ImageInput,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scale...

[View in documentation](image_processing_detr.py_docs.md)

### `get_image_size_for_max_height_width`

Occurrences: 2

Context: ...6450a8d9b89d918ca9/datasets/transforms.py#L76 def get_image_size_for_max_height_width(     input_image: np.ndarray,     max_height: int...

[View in documentation](image_processing_detr.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...special     import scipy.stats   logger = logging.get_logger(__name__)  # pylint: disable=invalid-name  SUPPOR...

[View in documentation](image_processing_detr.py_docs.md)

### `get_mask_area`

Occurrences: 3

Context: ...ImageResampling.NEAREST)     return seg_img   def get_mask_area(seg_img: np.ndarray, target_size: tuple[int, int]...

[View in documentation](image_processing_detr.py_docs.md)

### `get_max_height_width`

Occurrences: 3

Context: ...om transformers.models.vilt.image_processing_vilt.get_max_height_width def get_max_height_width(     images: list[np.nda...

[View in documentation](image_processing_detr.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 2

Context: ...min_scale)     return new_height, new_width   def get_resize_output_image_size(     input_image: np.ndarray,     size: Union[int...

[View in documentation](image_processing_detr.py_docs.md)

### `get_segmentation_image`

Occurrences: 3

Context: ...np.float32         )      return new_target   def get_segmentation_image(     masks: np.ndarray, input_size: tuple, target...

[View in documentation](image_processing_detr.py_docs.md)

### `get_size_dict`

Occurrences: 4

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     PaddingMode...

[View in documentation](image_processing_detr.py_docs.md)

### `get_size_with_aspect_ratio`

Occurrences: 2

Context: ...corners_format,     corners_to_center_format,     get_size_with_aspect_ratio,     id_to_rgb,     pad,     rescale,     resize,...

[View in documentation](image_processing_detr.py_docs.md)

### `height_scale`

Occurrences: 2

Context: ...t_data_format)     height, width = image_size     height_scale = max_height / height     width_scale = max_width...

[View in documentation](image_processing_detr.py_docs.md)

### `id_to_rgb`

Occurrences: 2

Context: ...enter_format,     get_size_with_aspect_ratio,     id_to_rgb,     pad,     rescale,     resize,     rgb_to_id,...

[View in documentation](image_processing_detr.py_docs.md)

### `image_height`

Occurrences: 11

Context: ... width. Keep aspect ratio.     Important, even if image_height < max_height and image_width < max_width, the ima...

[View in documentation](image_processing_detr.py_docs.md)

### `image_id`

Occurrences: 11

Context: ...e_size(image, channel_dim=input_data_format)      image_id = target["image_id"]     image_id = np.asarray([i...

[View in documentation](image_processing_detr.py_docs.md)

### `image_mean`

Occurrences: 17

Context: ...r in the             `preprocess` method.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_detr.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...Any, Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size...

[View in documentation](image_processing_detr.py_docs.md)

### `image_processing_vilt`

Occurrences: 3

Context: ...notation   # Copied from transformers.models.vilt.image_processing_vilt.max_across_indices def max_across_indices(values:...

[View in documentation](image_processing_detr.py_docs.md)

### `image_size`

Occurrences: 9

Context: ...ill be inferred from the input image.     """     image_size = get_image_size(input_image, input_data_format) ...

[View in documentation](image_processing_detr.py_docs.md)

### `image_std`

Occurrences: 17

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_detr.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     PaddingMode,     center_to_corners_f...

[View in documentation](image_processing_detr.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...to_id,     to_channel_dimension_format, ) from ...image_utils import (     IMAGENET_DEFAULT_MEAN,     IMAGENET_...

[View in documentation](image_processing_detr.py_docs.md)

### `image_width`

Occurrences: 11

Context: ... Important, even if image_height < max_height and image_width < max_width, the image will be resized     to at ...

[View in documentation](image_processing_detr.py_docs.md)

### `img_h`

Occurrences: 4

Context: ...f isinstance(target_sizes, list):                 img_h = torch.Tensor([i[0] for i in target_sizes])     ...

[View in documentation](image_processing_detr.py_docs.md)

### `img_w`

Occurrences: 4

Context: ...sor([i[0] for i in target_sizes])                 img_w = torch.Tensor([i[1] for i in target_sizes])     ...

[View in documentation](image_processing_detr.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...is_vision_available,     logging, ) from ...utils.import_utils import requires   if is_torch_available():     im...

[View in documentation](image_processing_detr.py_docs.md)

### `indices`

Occurrences: 2

Context: ...:     """     Return the maximum value across all indices of an iterable of values.     """     return [max...

[View in documentation](image_processing_detr.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 3

Context: ...,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](image_processing_detr.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...  to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format)                 for image in i...

[View in documentation](image_processing_detr.py_docs.md)

### `input_data_format`

Occurrences: 69

Context: ...ray,     max_height: int,     max_width: int,     input_data_format: Optional[Union[str, ChannelDimension]] = None, )...

[View in documentation](image_processing_detr.py_docs.md)

### `input_height`

Occurrences: 5

Context: ...             Output size of the mask.     """     input_height, input_width = get_image_size(image, channel_dim=...

[View in documentation](image_processing_detr.py_docs.md)

### `input_image`

Occurrences: 6

Context: ...#L76 def get_image_size_for_max_height_width(     input_image: np.ndarray,     max_height: int,     max_width: ...

[View in documentation](image_processing_detr.py_docs.md)

### `input_image_size`

Occurrences: 5

Context: ...(         self,         annotation: dict,         input_image_size: tuple[int, int],         output_image_size: tupl...

[View in documentation](image_processing_detr.py_docs.md)

### `input_size`

Occurrences: 4

Context: ..._height or max_width.      For example:         - input_size: (100, 200), max_height: 50, max_width: 50 -> out...

[View in documentation](image_processing_detr.py_docs.md)

### `input_width`

Occurrences: 5

Context: ...utput size of the mask.     """     input_height, input_width = get_image_size(image, channel_dim=input_data_fo...

[View in documentation](image_processing_detr.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...age_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_detr.py_docs.md)

### `is_scipy_available`

Occurrences: 2

Context: ...Kwargs from ...utils import (     TensorType,     is_scipy_available,     is_torch_available,     is_torch_tensor,    ...

[View in documentation](image_processing_detr.py_docs.md)

### `is_thing_map`

Occurrences: 4

Context: ...[int, int],     target_size: tuple[int, int],     is_thing_map: dict,     threshold=0.85, ) -> dict:     """    ...

[View in documentation](image_processing_detr.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ort (     TensorType,     is_scipy_available,     is_torch_available,     is_torch_tensor,     is_vision_available,   ...

[View in documentation](image_processing_detr.py_docs.md)

### `is_torch_tensor`

Occurrences: 2

Context: ...  is_scipy_available,     is_torch_available,     is_torch_tensor,     is_vision_available,     logging, ) from ......

[View in documentation](image_processing_detr.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...     is_torch_available,     is_torch_tensor,     is_vision_available,     logging, ) from ...utils.import_utils import...

[View in documentation](image_processing_detr.py_docs.md)

### `label_id`

Occurrences: 4

Context: ...   "id": current_segment_id,                     "label_id": pred_class,                     "was_fused": sh...

[View in documentation](image_processing_detr.py_docs.md)

### `label_ids_to_fuse`

Occurrences: 11

Context: ...    overlap_mask_area_threshold: float = 0.8,     label_ids_to_fuse: Optional[set[int]] = None,     target_size: Opti...

[View in documentation](image_processing_detr.py_docs.md)

### `longest_edge`

Occurrences: 11

Context: ... *optional*, defaults to `{"shortest_edge": 800, "longest_edge": 1333}`):             Size of the image's `(heig...

[View in documentation](image_processing_detr.py_docs.md)

### `m_id`

Occurrences: 10

Context: ...nput_size     final_h, final_w = target_size      m_id = scipy.special.softmax(masks.transpose(0, 1), -1...

[View in documentation](image_processing_detr.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_detr.py_docs.md)

### `make_pixel_mask`

Occurrences: 3

Context: ...om transformers.models.vilt.image_processing_vilt.make_pixel_mask def make_pixel_mask(     image: np.ndarray, outpu...

[View in documentation](image_processing_detr.py_docs.md)

### `mask`

Occurrences: 54

Context: ... = None ) -> np.ndarray:     """     Make a pixel mask for the image, where 1 indicates a valid pixel an...

[View in documentation](image_processing_detr.py_docs.md)

### `mask_exists`

Occurrences: 6

Context: ...rea = (mask_probs[k] >= mask_threshold).sum()     mask_exists = mask_k_area > 0 and original_area > 0      # El...

[View in documentation](image_processing_detr.py_docs.md)

### `mask_k`

Occurrences: 5

Context: ...   # Get the mask associated with the k class     mask_k = mask_labels == k     mask_k_area = mask_k.sum()...

[View in documentation](image_processing_detr.py_docs.md)

### `mask_k_area`

Occurrences: 3

Context: ...ith the k class     mask_k = mask_labels == k     mask_k_area = mask_k.sum()      # Compute the area of all the...

[View in documentation](image_processing_detr.py_docs.md)

### `mask_labels`

Occurrences: 4

Context: ...ep], labels[to_keep]   def check_segment_validity(mask_labels, mask_probs, k, mask_threshold=0.5, overlap_mask_...

[View in documentation](image_processing_detr.py_docs.md)

### `mask_probs`

Occurrences: 17

Context: ...o_keep]   def check_segment_validity(mask_labels, mask_probs, k, mask_threshold=0.5, overlap_mask_area_thresho...

[View in documentation](image_processing_detr.py_docs.md)

### `mask_probs_item`

Occurrences: 8

Context: ...          for i in range(batch_size):             mask_probs_item, pred_scores_item, pred_labels_item = remove_low_...

[View in documentation](image_processing_detr.py_docs.md)

### `mask_threshold`

Occurrences: 12

Context: ...heck_segment_validity(mask_labels, mask_probs, k, mask_threshold=0.5, overlap_mask_area_threshold=0.8):     # Get ...

[View in documentation](image_processing_detr.py_docs.md)

### `masks_classes`

Occurrences: 2

Context: ...     # Remove the null class `[..., :-1]`         masks_classes = class_queries_logits.softmax(dim=-1)[..., :-1] ...

[View in documentation](image_processing_detr.py_docs.md)

### `masks_path`

Occurrences: 15

Context: ...to the padding that is applied to the images.     masks_path (`str` or `pathlib.Path`, *optional*):         Pa...

[View in documentation](image_processing_detr.py_docs.md)

### `masks_probs`

Occurrences: 2

Context: ..._queries_logits.softmax(dim=-1)[..., :-1]         masks_probs = masks_queries_logits.sigmoid()  # [batch_size, ...

[View in documentation](image_processing_detr.py_docs.md)

### `masks_queries_logits`

Occurrences: 6

Context: ... [batch_size, num_queries, num_classes+1]         masks_queries_logits = outputs.pred_masks  # [batch_size, num_queries,...

[View in documentation](image_processing_detr.py_docs.md)

### `masks_to_boxes`

Occurrences: 2

Context: ...asks"] = masks[keep]      return new_target   def masks_to_boxes(masks: np.ndarray) -> np.ndarray:     """     Com...

[View in documentation](image_processing_detr.py_docs.md)

### `max_across_indices`

Occurrences: 4

Context: ...om transformers.models.vilt.image_processing_vilt.max_across_indices def max_across_indices(values: Iterable[Any]) -> ...

[View in documentation](image_processing_detr.py_docs.md)

### `max_height`

Occurrences: 18

Context: ...ax_height_width(     input_image: np.ndarray,     max_height: int,     max_width: int,     input_data_format: ...

[View in documentation](image_processing_detr.py_docs.md)

### `max_size`

Occurrences: 8

Context: ...size: Union[int, tuple[int, int], list[int]],     max_size: Optional[int] = None,     input_data_format: Opt...

[View in documentation](image_processing_detr.py_docs.md)

### `max_width`

Occurrences: 18

Context: ...input_image: np.ndarray,     max_height: int,     max_width: int,     input_data_format: Optional[Union[str, ...

[View in documentation](image_processing_detr.py_docs.md)

### `min_scale`

Occurrences: 3

Context: ... / height     width_scale = max_width / width     min_scale = min(height_scale, width_scale)     new_height =...

[View in documentation](image_processing_detr.py_docs.md)

### `min_size`

Occurrences: 1

Context: ... Resize the image to the given size. Size can be `min_size` (scalar) or `(height, width)` tuple. If size is ...

[View in documentation](image_processing_detr.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...      height and width in the batch.     """      model_input_names = ["pixel_values", "pixel_mask"]     valid_kwargs...

[View in documentation](image_processing_detr.py_docs.md)

### `n_classes`

Occurrences: 4

Context: ...eg_img: np.ndarray, target_size: tuple[int, int], n_classes: int) -> np.ndarray:     final_h, final_w = targe...

[View in documentation](image_processing_detr.py_docs.md)

### `new_annotation`

Occurrences: 15

Context: ...ize))     ratio_height, ratio_width = ratios      new_annotation = {}     new_annotation["size"] = target_size    ...

[View in documentation](image_processing_detr.py_docs.md)

### `new_height`

Occurrences: 2

Context: ...   min_scale = min(height_scale, width_scale)     new_height = int(height * min_scale)     new_width = int(wid...

[View in documentation](image_processing_detr.py_docs.md)

### `new_size`

Occurrences: 4

Context: ..." in size and "longest_edge" in size:             new_size = get_resize_output_image_size(                 i...

[View in documentation](image_processing_detr.py_docs.md)

### `new_target`

Occurrences: 20

Context: ...> boxes[:, 1]) & (boxes[:, 2] > boxes[:, 0])      new_target = {}     new_target["image_id"] = image_id     ne...

[View in documentation](image_processing_detr.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...ale)     new_height = int(height * min_scale)     new_width = int(width * min_scale)     return new_height, n...

[View in documentation](image_processing_detr.py_docs.md)

### `norm_annotation`

Occurrences: 4

Context: ...t:     image_height, image_width = image_size     norm_annotation = {}     for key, value in annotation.items():   ...

[View in documentation](image_processing_detr.py_docs.md)

### `normalize_annotation`

Occurrences: 4

Context: ...)     except ValueError:         return arr   def normalize_annotation(annotation: dict, image_size: tuple[int, int]) ->...

[View in documentation](image_processing_detr.py_docs.md)

### `np_seg_img`

Occurrences: 4

Context: ...p.ndarray:     final_h, final_w = target_size     np_seg_img = seg_img.astype(np.uint8)     np_seg_img = np_se...

[View in documentation](image_processing_detr.py_docs.md)

### `num_channels`

Occurrences: 8

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                 - `"chann...

[View in documentation](image_processing_detr.py_docs.md)

### `num_classes`

Occurrences: 4

Context: ...its = outputs.logits  # [batch_size, num_queries, num_classes+1]         masks_queries_logits = outputs.pred_ma...

[View in documentation](image_processing_detr.py_docs.md)

### `num_keypoints`

Occurrences: 2

Context: ...tions         keypoints = keypoints[keep]         num_keypoints = keypoints.shape[0]         keypoints = keypoint...

[View in documentation](image_processing_detr.py_docs.md)

### `num_labels`

Occurrences: 6

Context: ...cts(masks, scores, labels, object_mask_threshold, num_labels):     """     Binarize the given masks using `obj...

[View in documentation](image_processing_detr.py_docs.md)

### `num_queries`

Occurrences: 14

Context: ...(`torch.Tensor`):             A tensor of shape `(num_queries, height, width)`.         scores (`torch.Tensor`)...

[View in documentation](image_processing_detr.py_docs.md)

### `number_masks`

Occurrences: 2

Context: ...asks.      Args:         masks: masks in format `[number_masks, height, width]` where N is the number of masks  ...

[View in documentation](image_processing_detr.py_docs.md)

### `numpy`

Occurrences: 7

Context: ...e from typing import Any, Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_detr.py_docs.md)

### `object_mask_threshold`

Occurrences: 5

Context: ... remove_low_and_no_objects(masks, scores, labels, object_mask_threshold, num_labels):     """     Binarize the given mask...

[View in documentation](image_processing_detr.py_docs.md)

### `orig_size`

Occurrences: 10

Context: ...target["iscrowd"] = iscrowd[keep]     new_target["orig_size"] = np.asarray([int(image_height), int(image_widt...

[View in documentation](image_processing_detr.py_docs.md)

### `original_area`

Occurrences: 3

Context: ... Compute the area of all the stuff in query k     original_area = (mask_probs[k] >= mask_threshold).sum()     mas...

[View in documentation](image_processing_detr.py_docs.md)

### `out_bbox`

Occurrences: 2

Context: ...ted by the model.         """         out_logits, out_bbox = outputs.logits, outputs.pred_boxes          if ...

[View in documentation](image_processing_detr.py_docs.md)

### `out_logits`

Occurrences: 7

Context: ...s, labels   def post_process_panoptic_sample(     out_logits: np.ndarray,     masks: np.ndarray,     boxes: np...

[View in documentation](image_processing_detr.py_docs.md)

### `output_height`

Occurrences: 3

Context: ...ize(image, channel_dim=input_data_format)         output_height, output_width = output_size          pad_bottom =...

[View in documentation](image_processing_detr.py_docs.md)

### `output_image_size`

Occurrences: 7

Context: ...       input_image_size: tuple[int, int],         output_image_size: tuple[int, int],         padding,         update...

[View in documentation](image_processing_detr.py_docs.md)

### `output_size`

Occurrences: 8

Context: ...ize: (100, 200), max_height: 50, max_width: 50 -> output_size: (25, 50)         - input_size: (100, 200), max_h...

[View in documentation](image_processing_detr.py_docs.md)

### `output_width`

Occurrences: 3

Context: ...nel_dim=input_data_format)         output_height, output_width = output_size          pad_bottom = output_height...

[View in documentation](image_processing_detr.py_docs.md)

### `overlap_mask_area_threshold`

Occurrences: 12

Context: ...y(mask_labels, mask_probs, k, mask_threshold=0.5, overlap_mask_area_threshold=0.8):     # Get the mask associated with the k cl...

[View in documentation](image_processing_detr.py_docs.md)

### `pad_and_return_pixel_mask`

Occurrences: 1

Context: ...NET_DEFAULT_STD         self.do_pad = kwargs.pop("pad_and_return_pixel_mask", do_pad)         self.pad_size = pad_size       ...

[View in documentation](image_processing_detr.py_docs.md)

### `pad_bottom`

Occurrences: 2

Context: ...utput_height, output_width = output_size          pad_bottom = output_height - input_height         pad_right ...

[View in documentation](image_processing_detr.py_docs.md)

### `pad_right`

Occurrences: 2

Context: ...pad_bottom = output_height - input_height         pad_right = output_width - input_width         padding = ((...

[View in documentation](image_processing_detr.py_docs.md)

### `pad_size`

Occurrences: 27

Context: ...nd right of the image with zeros.             If `pad_size` is provided, the image will be padded to the spe...

[View in documentation](image_processing_detr.py_docs.md)

### `padded_annotation`

Occurrences: 2

Context: ...ages, annotation_list):             padded_image, padded_annotation = self._pad_image(                 image,        ...

[View in documentation](image_processing_detr.py_docs.md)

### `padded_annotations`

Occurrences: 3

Context: ... * len(images)         padded_images = []         padded_annotations = []         for image, annotation in zip(images,...

[View in documentation](image_processing_detr.py_docs.md)

### `padded_image`

Occurrences: 4

Context: ...dding = ((0, pad_bottom), (0, pad_right))         padded_image = pad(             image,             padding,   ...

[View in documentation](image_processing_detr.py_docs.md)

### `padded_images`

Occurrences: 3

Context: ...ons is not None else [None] * len(images)         padded_images = []         padded_annotations = []         for ...

[View in documentation](image_processing_detr.py_docs.md)

### `padded_size`

Occurrences: 4

Context: ...size         if pad_size is not None:             padded_size = (pad_size["height"], pad_size["width"])        ...

[View in documentation](image_processing_detr.py_docs.md)

### `pathlib`

Occurrences: 10

Context: ...ge processor class for DETR."""  import io import pathlib from collections import defaultdict from collecti...

[View in documentation](image_processing_detr.py_docs.md)

### `pixel_mask`

Occurrences: 3

Context: ...   """      model_input_names = ["pixel_values", "pixel_mask"]     valid_kwargs = DetrImageProcessorKwargs    ...

[View in documentation](image_processing_detr.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ... in the batch.     """      model_input_names = ["pixel_values", "pixel_mask"]     valid_kwargs = DetrImageProce...

[View in documentation](image_processing_detr.py_docs.md)

### `png_string`

Occurrences: 1

Context: ...).save(out, format="PNG")         predictions = {"png_string": out.getvalue(), "segments_info": segments_info}...

[View in documentation](image_processing_detr.py_docs.md)

### `post_process_instance_segmentation`

Occurrences: 1

Context: ...r/blob/master/models/segmentation.py#L218     def post_process_instance_segmentation(         self,         outputs,         threshold...

[View in documentation](image_processing_detr.py_docs.md)

### `post_process_object_detection`

Occurrences: 1

Context: ...arch/detr/blob/master/models/detr.py#L258     def post_process_object_detection(         self, outputs, threshold: float = 0.5, t...

[View in documentation](image_processing_detr.py_docs.md)

### `post_process_panoptic_sample`

Occurrences: 1

Context: ...abels.squeeze(-1)     return scores, labels   def post_process_panoptic_sample(     out_logits: np.ndarray,     masks: np.ndarra...

[View in documentation](image_processing_detr.py_docs.md)

### `post_process_panoptic_segmentation`

Occurrences: 1

Context: ...r/blob/master/models/segmentation.py#L241     def post_process_panoptic_segmentation(         self,         outputs,         threshold...

[View in documentation](image_processing_detr.py_docs.md)

### `post_process_semantic_segmentation`

Occurrences: 1

Context: ..., "boxes": box})          return results      def post_process_semantic_segmentation(self, outputs, target_sizes: Optional[list[tuple[...

[View in documentation](image_processing_detr.py_docs.md)

### `pred_boxes`

Occurrences: 1

Context: ...   out_logits, out_bbox = outputs.logits, outputs.pred_boxes          if target_sizes is not None:            ...

[View in documentation](image_processing_detr.py_docs.md)

### `pred_class`

Occurrences: 6

Context: ...    for k in range(pred_labels.shape[0]):         pred_class = pred_labels[k].item()         should_fuse = pre...

[View in documentation](image_processing_detr.py_docs.md)

### `pred_labels`

Occurrences: 9

Context: ...te_segments(     mask_probs,     pred_scores,     pred_labels,     mask_threshold: float = 0.5,     overlap_mas...

[View in documentation](image_processing_detr.py_docs.md)

### `pred_labels_item`

Occurrences: 4

Context: ...):             mask_probs_item, pred_scores_item, pred_labels_item = remove_low_and_no_objects(                 mask...

[View in documentation](image_processing_detr.py_docs.md)

### `pred_masks`

Occurrences: 3

Context: ...classes+1]         masks_queries_logits = outputs.pred_masks  # [batch_size, num_queries, height, width]      ...

[View in documentation](image_processing_detr.py_docs.md)

### `pred_scores`

Occurrences: 9

Context: ...ask_k   def compute_segments(     mask_probs,     pred_scores,     pred_labels,     mask_threshold: float = 0.5...

[View in documentation](image_processing_detr.py_docs.md)

### `pred_scores_item`

Occurrences: 4

Context: ...n range(batch_size):             mask_probs_item, pred_scores_item, pred_labels_item = remove_low_and_no_objects(   ...

[View in documentation](image_processing_detr.py_docs.md)

### `prepare_annotation`

Occurrences: 2

Context: ...          "input_data_format",         ]      def prepare_annotation(         self,         image: np.ndarray,        ...

[View in documentation](image_processing_detr.py_docs.md)

### `prepare_coco_detection_annotation`

Occurrences: 2

Context: ...esearch/detr/blob/master/datasets/coco.py#L50 def prepare_coco_detection_annotation(     image,     target,     return_segmentation_m...

[View in documentation](image_processing_detr.py_docs.md)

### `prepare_coco_panoptic_annotation`

Occurrences: 2

Context: ...n np.stack([x_min, y_min, x_max, y_max], 1)   def prepare_coco_panoptic_annotation(     image: np.ndarray,     target: dict,     mas...

[View in documentation](image_processing_detr.py_docs.md)

### `prepared_annotations`

Occurrences: 4

Context: ...one:             prepared_images = []             prepared_annotations = []             for image, target in zip(images,...

[View in documentation](image_processing_detr.py_docs.md)

### `prepared_images`

Occurrences: 4

Context: ...)         if annotations is not None:             prepared_images = []             prepared_annotations = []       ...

[View in documentation](image_processing_detr.py_docs.md)

### `preprocess`

Occurrences: 12

Context: ...by the `do_convert_annotations` parameter in the `preprocess` method.     return_segmentation_masks (`bool`, *...

[View in documentation](image_processing_detr.py_docs.md)

### `processed_size`

Occurrences: 5

Context: ...    masks: np.ndarray,     boxes: np.ndarray,     processed_size: tuple[int, int],     target_size: tuple[int, int...

[View in documentation](image_processing_detr.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...rgs,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import (     Te...

[View in documentation](image_processing_detr.py_docs.md)

### `pycocotools`

Occurrences: 1

Context: ... Width of the mask.     """     try:         from pycocotools import mask as coco_mask     except ImportError: ...

[View in documentation](image_processing_detr.py_docs.md)

### `ratio_height`

Occurrences: 4

Context: ...for s, s_orig in zip(target_size, orig_size))     ratio_height, ratio_width = ratios      new_annotation = {}   ...

[View in documentation](image_processing_detr.py_docs.md)

### `ratio_width`

Occurrences: 4

Context: ...in zip(target_size, orig_size))     ratio_height, ratio_width = ratios      new_annotation = {}     new_annotat...

[View in documentation](image_processing_detr.py_docs.md)

### `relative`

Occurrences: 5

Context: ...     width, height)` and values between `[0, 1]`, relative to the size the image (disregarding padding).    ...

[View in documentation](image_processing_detr.py_docs.md)

### `remove_low_and_no_objects`

Occurrences: 3

Context: ...ppend(rle)      return run_length_encodings   def remove_low_and_no_objects(masks, scores, labels, object_mask_threshold, num...

[View in documentation](image_processing_detr.py_docs.md)

### `requires`

Occurrences: 2

Context: ...     logging, ) from ...utils.import_utils import requires   if is_torch_available():     import torch     f...

[View in documentation](image_processing_detr.py_docs.md)

### `rescale`

Occurrences: 8

Context: ...ze_with_aspect_ratio,     id_to_rgb,     pad,     rescale,     resize,     rgb_to_id,     to_channel_dimens...

[View in documentation](image_processing_detr.py_docs.md)

### `rescale_factor`

Occurrences: 22

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by the             `do_rescal...

[View in documentation](image_processing_detr.py_docs.md)

### `resize`

Occurrences: 14

Context: ...t_ratio,     id_to_rgb,     pad,     rescale,     resize,     rgb_to_id,     to_channel_dimension_format, ...

[View in documentation](image_processing_detr.py_docs.md)

### `resize_annotation`

Occurrences: 4

Context: ...fo": segments_info}      return predictions   def resize_annotation(     annotation: dict[str, Any],     orig_size: t...

[View in documentation](image_processing_detr.py_docs.md)

### `resized_annotation`

Occurrences: 2

Context: ..._format                     )                     resized_annotation = self.resize_annotation(                        ...

[View in documentation](image_processing_detr.py_docs.md)

### `resized_annotations`

Occurrences: 4

Context: ...ions is not None:                 resized_images, resized_annotations = [], []                 for image, target in zip...

[View in documentation](image_processing_detr.py_docs.md)

### `resized_image`

Occurrences: 3

Context: ...ize(image, input_data_format)                     resized_image = self.resize(                         image, siz...

[View in documentation](image_processing_detr.py_docs.md)

### `resized_images`

Occurrences: 4

Context: ...      if annotations is not None:                 resized_images, resized_annotations = [], []                 for...

[View in documentation](image_processing_detr.py_docs.md)

### `resized_logits`

Occurrences: 2

Context: ...    for idx in range(batch_size):                 resized_logits = nn.functional.interpolate(                     ...

[View in documentation](image_processing_detr.py_docs.md)

### `return_coco_annotation`

Occurrences: 4

Context: ...: Optional[list[tuple[int, int]]] = None,         return_coco_annotation: Optional[bool] = False,     ) -> list[dict]:    ...

[View in documentation](image_processing_detr.py_docs.md)

### `return_masks`

Occurrences: 3

Context: ...ct,     masks_path: Union[str, pathlib.Path],     return_masks: bool = True,     input_data_format: Union[Channe...

[View in documentation](image_processing_detr.py_docs.md)

### `return_pixel_mask`

Occurrences: 4

Context: ...alues: Union[float, Iterable[float]] = 0,         return_pixel_mask: bool = True,         return_tensors: Optional[Un...

[View in documentation](image_processing_detr.py_docs.md)

### `return_segmentation_masks`

Occurrences: 19

Context: ...ations` parameter in the `preprocess` method.     return_segmentation_masks (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](image_processing_detr.py_docs.md)

### `return_tensors`

Occurrences: 12

Context: ...   "pad_size",             "format",             "return_tensors",             "data_format",             "input_d...

[View in documentation](image_processing_detr.py_docs.md)

### `rgb_to_id`

Occurrences: 3

Context: ... id_to_rgb,     pad,     rescale,     resize,     rgb_to_id,     to_channel_dimension_format, ) from ...image...

[View in documentation](image_processing_detr.py_docs.md)

### `run_length_encodings`

Occurrences: 3

Context: ...    segment_ids = torch.unique(segmentation)      run_length_encodings = []     for idx in segment_ids:         mask = t...

[View in documentation](image_processing_detr.py_docs.md)

### `s_orig`

Occurrences: 2

Context: ...asks.     """     ratios = tuple(float(s) / float(s_orig) for s, s_orig in zip(target_size, orig_size))   ...

[View in documentation](image_processing_detr.py_docs.md)

### `safe_squeeze`

Occurrences: 3

Context: ...th_aspect_ratio(image_size, size, max_size)   def safe_squeeze(arr: np.ndarray, axis: Optional[int] = None) -> n...

[View in documentation](image_processing_detr.py_docs.md)

### `scale_fct`

Occurrences: 2

Context: ...mg_h, img_w = target_sizes.unbind(1)              scale_fct = torch.stack([img_w, img_h, img_w, img_h], dim=1...

[View in documentation](image_processing_detr.py_docs.md)

### `scaled_area`

Occurrences: 2

Context: ...y == "area":             area = value             scaled_area = area * (ratio_width * ratio_height)            ...

[View in documentation](image_processing_detr.py_docs.md)

### `scaled_boxes`

Occurrences: 2

Context: ...== "boxes":             boxes = value             scaled_boxes = boxes * np.asarray([ratio_width, ratio_height, ...

[View in documentation](image_processing_detr.py_docs.md)

### `scipy.special`

Occurrences: 3

Context: ... import PIL   if is_scipy_available():     import scipy.special     import scipy.stats   logger = logging.get_log...

[View in documentation](image_processing_detr.py_docs.md)

### `scipy.stats`

Occurrences: 1

Context: ..._available():     import scipy.special     import scipy.stats   logger = logging.get_logger(__name__)  # pylint...

[View in documentation](image_processing_detr.py_docs.md)

### `score_labels_from_class_probabilities`

Occurrences: 2

Context: ... for i in range(n_classes)]     return area   def score_labels_from_class_probabilities(logits: np.ndarray) -> tuple[np.ndarray, np.ndarr...

[View in documentation](image_processing_detr.py_docs.md)

### `seg_img`

Occurrences: 10

Context: ...              m_id[m_id == eq_id] = equiv[0]      seg_img = id_to_rgb(m_id)     seg_img = resize(seg_img, (...

[View in documentation](image_processing_detr.py_docs.md)

### `segment_id`

Occurrences: 10

Context: ...s background and 1 denotes the target             segment_id or class_id.     Returns:         `List`: Run-len...

[View in documentation](image_processing_detr.py_docs.md)

### `segment_ids`

Occurrences: 2

Context: ...gth encoding of a segment / class id.     """     segment_ids = torch.unique(segmentation)      run_length_enco...

[View in documentation](image_processing_detr.py_docs.md)

### `segment_info`

Occurrences: 8

Context: ...masks = rgb_to_id(masks)          ids = np.array([segment_info["id"] for segment_info in target["segments_info"]...

[View in documentation](image_processing_detr.py_docs.md)

### `segment_score`

Occurrences: 2

Context: ...entation[mask_k] = current_segment_id             segment_score = round(pred_scores[k].item(), 6)             seg...

[View in documentation](image_processing_detr.py_docs.md)

### `segmentation_masks`

Occurrences: 2

Context: ...points      if return_segmentation_masks:         segmentation_masks = [obj["segmentation"] for obj in annotations]   ...

[View in documentation](image_processing_detr.py_docs.md)

### `segments_info`

Occurrences: 15

Context: ...ge_height, image_width], dtype=np.int64)      if "segments_info" in target:         masks = np.asarray(PIL.Image....

[View in documentation](image_processing_detr.py_docs.md)

### `semantic_map`

Occurrences: 2

Context: ...n_corners=False                 )                 semantic_map = resized_logits[0].argmax(dim=0)                ...

[View in documentation](image_processing_detr.py_docs.md)

### `semantic_segmentation`

Occurrences: 7

Context: ...ion of the logits"                 )              semantic_segmentation = []             for idx in range(batch_size):   ...

[View in documentation](image_processing_detr.py_docs.md)

### `shortest_edge`

Occurrences: 11

Context: ...size (`dict[str, int]` *optional*, defaults to `{"shortest_edge": 800, "longest_edge": 1333}`):             Size ...

[View in documentation](image_processing_detr.py_docs.md)

### `should_fuse`

Occurrences: 3

Context: ...       pred_class = pred_labels[k].item()         should_fuse = pred_class in label_ids_to_fuse          # Chec...

[View in documentation](image_processing_detr.py_docs.md)

### `stuff_equiv_classes`

Occurrences: 6

Context: ...p.ndarray, input_size: tuple, target_size: tuple, stuff_equiv_classes, deduplicate=False ):     h, w = input_size     f...

[View in documentation](image_processing_detr.py_docs.md)

### `stuff_memory_list`

Occurrences: 4

Context: ...      # Keep track of instances of each class     stuff_memory_list: dict[str, int] = {}     for k in range(pred_labe...

[View in documentation](image_processing_detr.py_docs.md)

### `take_along_axis`

Occurrences: 1

Context: ...= probs.argmax(-1, keepdims=True)     scores = np.take_along_axis(probs, labels, axis=-1)     scores, labels = scor...

[View in documentation](image_processing_detr.py_docs.md)

### `target_size`

Occurrences: 29

Context: ..._image(     masks: np.ndarray, input_size: tuple, target_size: tuple, stuff_equiv_classes, deduplicate=False ):...

[View in documentation](image_processing_detr.py_docs.md)

### `target_sizes`

Occurrences: 30

Context: ...n(         self, outputs, threshold: float = 0.5, target_sizes: Optional[Union[TensorType, list[tuple]]] = None ...

[View in documentation](image_processing_detr.py_docs.md)

### `tensor_type`

Occurrences: 4

Context: ...         encoded_inputs = BatchFeature(data=data, tensor_type=return_tensors)          if annotations is not No...

[View in documentation](image_processing_detr.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 2

Context: ... pad,     rescale,     resize,     rgb_to_id,     to_channel_dimension_format, ) from ...image_utils import (     IMAGENET_DEFA...

[View in documentation](image_processing_detr.py_docs.md)

### `to_keep`

Occurrences: 4

Context: ...cores and labels must have the same shape!")      to_keep = labels.ne(num_labels) & (scores > object_mask_t...

[View in documentation](image_processing_detr.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...s_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_annotations,     ...

[View in documentation](image_processing_detr.py_docs.md)

### `top_left_x`

Occurrences: 3

Context: ...     Normalize the boxes in the annotation from `[top_left_x, top_left_y, bottom_right_x, bottom_right_y]` to ...

[View in documentation](image_processing_detr.py_docs.md)

### `top_left_y`

Occurrences: 3

Context: ...ze the boxes in the annotation from `[top_left_x, top_left_y, bottom_right_x, bottom_right_y]` to         `[ce...

[View in documentation](image_processing_detr.py_docs.md)

### `torch`

Occurrences: 28

Context: ...rt requires   if is_torch_available():     import torch     from torch import nn   if is_vision_available...

[View in documentation](image_processing_detr.py_docs.md)

### `transformers.models.vilt.image_processing_vilt.get_max_height_width`

Occurrences: 1

Context: ..._i) for values_i in zip(*values)]   # Copied from transformers.models.vilt.image_processing_vilt.get_max_height_width def get_max_height_width(     images: list[np.nda...

[View in documentation](image_processing_detr.py_docs.md)

### `transformers.models.vilt.image_processing_vilt.make_pixel_mask`

Occurrences: 1

Context: ...   return (max_height, max_width)   # Copied from transformers.models.vilt.image_processing_vilt.make_pixel_mask def make_pixel_mask(     image: np.ndarray, outpu...

[View in documentation](image_processing_detr.py_docs.md)

### `transformers.models.vilt.image_processing_vilt.max_across_indices`

Occurrences: 1

Context: ... value     return norm_annotation   # Copied from transformers.models.vilt.image_processing_vilt.max_across_indices def max_across_indices(values: Iterable[Any]) -> ...

[View in documentation](image_processing_detr.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ultdict from collections.abc import Iterable from typing import Any, Optional, Union  import numpy as np  ...

[View in documentation](image_processing_detr.py_docs.md)

### `update_bboxes`

Occurrences: 9

Context: ...e_size: tuple[int, int],         padding,         update_bboxes,     ) -> dict:         """         Update the an...

[View in documentation](image_processing_detr.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_annotations,     validate_kwargs,  ...

[View in documentation](image_processing_detr.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ..._input_names = ["pixel_values", "pixel_mask"]     valid_kwargs = DetrImageProcessorKwargs      def __init__(    ...

[View in documentation](image_processing_detr.py_docs.md)

### `valid_processor_keys`

Occurrences: 1

Context: ...   validate_kwargs(captured_kwargs=kwargs.keys(), valid_processor_keys=self._valid_processor_keys)          # Here, the ...

[View in documentation](image_processing_detr.py_docs.md)

### `validate_annotations`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_annotations,     validate_kwargs,     validate_preprocess_arg...

[View in documentation](image_processing_detr.py_docs.md)

### `validate_kwargs`

Occurrences: 2

Context: ...,     valid_images,     validate_annotations,     validate_kwargs,     validate_preprocess_arguments, ) from ...pro...

[View in documentation](image_processing_detr.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...   validate_annotations,     validate_kwargs,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_detr.py_docs.md)

### `values_i`

Occurrences: 2

Context: ...of an iterable of values.     """     return [max(values_i) for values_i in zip(*values)]   # Copied from tr...

[View in documentation](image_processing_detr.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ...nd is_scaled_image(images[0]):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_detr.py_docs.md)

### `was_fused`

Occurrences: 2

Context: ...     "label_id": pred_class,                     "was_fused": should_fuse,                     "score": segme...

[View in documentation](image_processing_detr.py_docs.md)

### `width_scale`

Occurrences: 2

Context: ...e_size     height_scale = max_height / height     width_scale = max_width / width     min_scale = min(height_sc...

[View in documentation](image_processing_detr.py_docs.md)

### `x_mask`

Occurrences: 5

Context: ...     y, x = np.meshgrid(y, x, indexing="ij")      x_mask = masks * np.expand_dims(x, axis=0)     x_max = x...

[View in documentation](image_processing_detr.py_docs.md)

### `x_max`

Occurrences: 2

Context: ...   x_mask = masks * np.expand_dims(x, axis=0)     x_max = x_mask.reshape(x_mask.shape[0], -1).max(-1)    ...

[View in documentation](image_processing_detr.py_docs.md)

### `x_min`

Occurrences: 5

Context: ...(x_mask, mask=~(np.array(masks, dtype=bool)))     x_min = x.filled(fill_value=1e8)     x_min = x_min.resh...

[View in documentation](image_processing_detr.py_docs.md)

### `y_mask`

Occurrences: 3

Context: ... = x_min.reshape(x_min.shape[0], -1).min(-1)      y_mask = masks * np.expand_dims(y, axis=0)     y_max = y...

[View in documentation](image_processing_detr.py_docs.md)

### `y_max`

Occurrences: 2

Context: ...   y_mask = masks * np.expand_dims(y, axis=0)     y_max = y_mask.reshape(x_mask.shape[0], -1).max(-1)    ...

[View in documentation](image_processing_detr.py_docs.md)

### `y_min`

Occurrences: 5

Context: ...(y_mask, mask=~(np.array(masks, dtype=bool)))     y_min = y.filled(fill_value=1e8)     y_min = y_min.resh...

[View in documentation](image_processing_detr.py_docs.md)

