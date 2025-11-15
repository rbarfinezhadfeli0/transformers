# Keywords: image_processing_rt_detr.py

**File**: `src/transformers/models/rt_detr/image_processing_rt_detr.py`
**Keywords extracted**: 193

---

## Keyword Index

### `AnnotationFormat`

Occurrences: 12

Context: ...GENET_DEFAULT_MEAN,     IMAGENET_DEFAULT_STD,     AnnotationFormat,     AnnotationType,     ChannelDimension,     Im...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `AnnotationType`

Occurrences: 13

Context: ...  IMAGENET_DEFAULT_STD,     AnnotationFormat,     AnnotationType,     ChannelDimension,     ImageInput,     PILIma...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `BaseImageProcessor`

Occurrences: 2

Context: ...atchFeature from ...image_processing_utils import BaseImageProcessor, get_size_dict from ...image_transforms import ( ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `BatchFeature`

Occurrences: 7

Context: ...py as np  from ...feature_extraction_utils import BatchFeature from ...image_processing_utils import BaseImagePr...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `ChannelDimension`

Occurrences: 41

Context: ...TD,     AnnotationFormat,     AnnotationType,     ChannelDimension,     ImageInput,     PILImageResampling,     get_...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `DetrForObjectDetection`

Occurrences: 1

Context: ...         """         Converts the raw output of [`DetrForObjectDetection`] into final bounding boxes in (top_left_x, top_l...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `DetrImageProcessor`

Occurrences: 7

Context: ...om transformers.models.detr.image_processing_detr.DetrImageProcessor.resize     def resize(         self,         imag...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `DetrObjectDetectionOutput`

Occurrences: 1

Context: ...ts PyTorch.          Args:             outputs ([`DetrObjectDetectionOutput`]):                 Raw outputs of the model.    ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ...at,     AnnotationType,     ChannelDimension,     ImageInput,     PILImageResampling,     get_image_size,     ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...cess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import (     filter_out_non_signatu...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `Iterable`

Occurrences: 5

Context: ...R."""  import pathlib from collections.abc import Iterable from typing import Any, Optional, Union  import n...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `PaddingMode`

Occurrences: 3

Context: ...t_size_dict from ...image_transforms import (     PaddingMode,     center_to_corners_format,     corners_to_cen...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...om_right_x, bottom_right_y) format. Only supports PyTorch.          Args:             outputs ([`DetrObject...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `RTDetrImageProcessor`

Occurrences: 2

Context: ...n[key] = value      return new_annotation   class RTDetrImageProcessor(BaseImageProcessor):     r"""     Constructs a RT...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `RTDetrImageProcessorKwargs`

Occurrences: 2

Context: ...MATS = (AnnotationFormat.COCO_DETECTION,)   class RTDetrImageProcessorKwargs(ImagesKwargs, total=False):     r"""     format (...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `TensorType`

Occurrences: 8

Context: ...requires_backends, ) from ...utils.generic import TensorType   if is_torch_available():     import torch   log...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `ValueError`

Occurrences: 8

Context: ...         return arr.squeeze(axis=axis)     except ValueError:         return arr   # Copied from transformers....

[View in documentation](image_processing_rt_detr.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...alid_kwargs = RTDetrImageProcessorKwargs      def __init__(         self,         format: Union[str, Annotat...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `_pad_image`

Occurrences: 3

Context: ...els.detr.image_processing_detr.DetrImageProcessor._pad_image     def _pad_image(         self,         image: ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `_update_annotation_for_padded_image`

Occurrences: 3

Context: ...els.detr.image_processing_detr.DetrImageProcessor._update_annotation_for_padded_image     def _update_annotation_for_padded_image(     ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `absolute`

Occurrences: 2

Context: ...nter_x, center_y, width, height]` format and from absolute to relative pixel values.         """         ret...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `annotation_list`

Occurrences: 2

Context: ...es, input_data_format=input_data_format)          annotation_list = annotations if annotations is not None else [No...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `as_tensor`

Occurrences: 1

Context: ...izes, list):                 img_h, img_w = torch.as_tensor(target_sizes).unbind(1)             else:        ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ...`, *optional*):                 Tensor of shape `(batch_size, 2)` or list of tuples (`tuple[int, int]`) contai...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `bottom_right_x`

Occurrences: 2

Context: ... in the annotation from `[top_left_x, top_left_y, bottom_right_x, bottom_right_y]` to         `[center_x, center_y...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `bottom_right_y`

Occurrences: 2

Context: ...on from `[top_left_x, top_left_y, bottom_right_x, bottom_right_y]` to         `[center_x, center_y, width, height]...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `category_id`

Occurrences: 1

Context: ... obj or obj["iscrowd"] == 0]      classes = [obj["category_id"] for obj in annotations]     classes = np.asarra...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `center_to_corners_format`

Occurrences: 2

Context: ......image_transforms import (     PaddingMode,     center_to_corners_format,     corners_to_center_format,     get_size_with_...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `center_x`

Occurrences: 4

Context: ...nverts the         bounding boxes to the format `(center_x, center_y, width, height)` and in the range `[0, ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `center_y`

Occurrences: 4

Context: ...         bounding boxes to the format `(center_x, center_y, width, height)` and in the range `[0, 1]`.      ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `centre_x`

Occurrences: 1

Context: ... not been converted to relative coordinates and `(centre_x, centre_y, width, height)`                 format...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `centre_y`

Occurrences: 1

Context: ...converted to relative coordinates and `(centre_x, centre_y, width, height)`                 format, the boun...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `channel_dim`

Occurrences: 3

Context: ...input_height, input_width = get_image_size(image, channel_dim=input_data_format)     mask = np.zeros(output_siz...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `channels_first`

Occurrences: 4

Context: ...image is used. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `channels_last`

Occurrences: 4

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `class_labels`

Occurrences: 1

Context: ...new_target["image_id"] = image_id     new_target["class_labels"] = classes[keep]     new_target["boxes"] = boxes...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `coco_detection`

Occurrences: 2

Context: ...:         Data format of the annotations. One of "coco_detection" or "coco_panoptic".     do_convert_annotations (...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `coco_panoptic`

Occurrences: 2

Context: ...t of the annotations. One of "coco_detection" or "coco_panoptic".     do_convert_annotations (`bool`, *optional*,...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...cessor class for RT-DETR."""  import pathlib from collections.abc import Iterable from typing import Any, Optional,...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `constant_values`

Occurrences: 8

Context: ...   mode=PaddingMode.CONSTANT,                     constant_values=0,                     input_data_format=ChannelD...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `corners_to_center_format`

Occurrences: 2

Context: ...   PaddingMode,     center_to_corners_format,     corners_to_center_format,     get_size_with_aspect_ratio,     pad,     res...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `data_format`

Occurrences: 20

Context: ...Resampling = PILImageResampling.BILINEAR,         data_format: Optional[ChannelDimension] = None,         input...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `default_to_square`

Occurrences: 3

Context: ... "width": 640}         size = get_size_dict(size, default_to_square=False)          if do_convert_annotations is None...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `do_convert_annotations`

Occurrences: 19

Context: .... One of "coco_detection" or "coco_panoptic".     do_convert_annotations (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `do_normalize`

Occurrences: 16

Context: ...to normalize the image. Can be overridden by the `do_normalize` parameter in the             `preprocess` method...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `do_pad`

Occurrences: 13

Context: ...ns` parameter in the `preprocess` method.         do_pad (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `do_rescale`

Occurrences: 18

Context: ...ling filter to use if resizing the image.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `do_resize`

Occurrences: 15

Context: ...e of "coco_detection" or "coco_panoptic".         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `encoded_inputs`

Occurrences: 7

Context: ...]             data["pixel_mask"] = masks          encoded_inputs = BatchFeature(data=data, tensor_type=return_tens...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...Any, Optional, Union  import numpy as np  from ...feature_extraction_utils import BatchFeature from ...image_processing_util...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `file_name`

Occurrences: 1

Context: ...case the list should be empty.                 - "file_name" (`str`): The file name of the image.            ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 2

Context: ...ls import ImagesKwargs from ...utils import (     filter_out_non_signature_kwargs,     is_torch_available,     logging,     require...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `get_image_size`

Occurrences: 9

Context: ...sion,     ImageInput,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scale...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `get_image_size_for_max_height_width`

Occurrences: 3

Context: ...om transformers.models.detr.image_processing_detr.get_image_size_for_max_height_width def get_image_size_for_max_height_width(     inpu...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._available():     import torch   logger = logging.get_logger(__name__)  # pylint: disable=invalid-name  SUPPOR...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `get_max_height_width`

Occurrences: 3

Context: ...om transformers.models.detr.image_processing_detr.get_max_height_width def get_max_height_width(     images: list[np.nda...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 2

Context: ...ks_path: Optional[Union[str, pathlib.Path]]   def get_resize_output_image_size(     input_image: np.ndarray,     size: Union[int...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `get_size_dict`

Occurrences: 4

Context: ...image_processing_utils import BaseImageProcessor, get_size_dict from ...image_transforms import (     PaddingMode...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `get_size_with_aspect_ratio`

Occurrences: 2

Context: ...corners_format,     corners_to_center_format,     get_size_with_aspect_ratio,     pad,     rescale,     resize,     to_channel...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `height_scale`

Occurrences: 2

Context: ...t_data_format)     height, width = image_size     height_scale = max_height / height     width_scale = max_width...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `image_height`

Occurrences: 7

Context: ... width. Keep aspect ratio.     Important, even if image_height < max_height and image_width < max_width, the ima...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `image_id`

Occurrences: 8

Context: ...e_size(image, channel_dim=input_data_format)      image_id = target["image_id"]     image_id = np.asarray([i...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `image_mean`

Occurrences: 16

Context: ...          Whether to normalize the image.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `image_processing_detr`

Occurrences: 14

Context: ...ax_size)   # Copied from transformers.models.detr.image_processing_detr.get_image_size_for_max_height_width def get_image...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...image_processing_utils import BaseImageProcessor, get_size_dict from ......

[View in documentation](image_processing_rt_detr.py_docs.md)

### `image_size`

Occurrences: 9

Context: ...ill be inferred from the input image.     """     image_size = get_image_size(input_image, input_data_format) ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `image_std`

Occurrences: 16

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ... import BaseImageProcessor, get_size_dict from ...image_transforms import (     PaddingMode,     center_to_corners_f...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...esize,     to_channel_dimension_format, ) from ...image_utils import (     IMAGENET_DEFAULT_MEAN,     IMAGENET_...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `image_width`

Occurrences: 7

Context: ... Important, even if image_height < max_height and image_width < max_width, the image will be resized     to at ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `img_h`

Occurrences: 4

Context: ...f isinstance(target_sizes, list):                 img_h, img_w = torch.as_tensor(target_sizes).unbind(1) ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `img_w`

Occurrences: 4

Context: ...tance(target_sizes, list):                 img_h, img_w = torch.as_tensor(target_sizes).unbind(1)        ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 3

Context: ...,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...  to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format)                 for image in i...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `input_data_format`

Occurrences: 64

Context: ...st[int]],     max_size: Optional[int] = None,     input_data_format: Optional[Union[str, ChannelDimension]] = None, )...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `input_height`

Occurrences: 5

Context: ...             Output size of the mask.     """     input_height, input_width = get_image_size(image, channel_dim=...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `input_image`

Occurrences: 6

Context: ...ib.Path]]   def get_resize_output_image_size(     input_image: np.ndarray,     size: Union[int, tuple[int, int]...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `input_image_size`

Occurrences: 5

Context: ...(         self,         annotation: dict,         input_image_size: tuple[int, int],         output_image_size: tupl...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `input_size`

Occurrences: 2

Context: ...x_height or max_width.     For example:         - input_size: (100, 200), max_height: 50, max_width: 50 -> out...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `input_width`

Occurrences: 5

Context: ...utput size of the mask.     """     input_height, input_width = get_image_size(image, channel_dim=input_data_fo...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...age_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...import (     filter_out_non_signature_kwargs,     is_torch_available,     logging,     requires_backends, ) from ...ut...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `longest_edge`

Occurrences: 9

Context: ...ratio.                 - `{"shortest_edge": int, "longest_edge": int}`: The image will be resized to a maximum s...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 3

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `make_pixel_mask`

Occurrences: 3

Context: ...om transformers.models.detr.image_processing_detr.make_pixel_mask def make_pixel_mask(     image: np.ndarray, outpu...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `masks_path`

Occurrences: 7

Context: ...to the padding that is applied to the images.     masks_path (`str` or `pathlib.Path`, *optional*):         Pa...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `max_across_indices`

Occurrences: 4

Context: ...om transformers.models.detr.image_processing_detr.max_across_indices def max_across_indices(values: Iterable[Any]) -> ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `max_height`

Occurrences: 18

Context: ...ax_height_width(     input_image: np.ndarray,     max_height: int,     max_width: int,     input_data_format: ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `max_size`

Occurrences: 4

Context: ...size: Union[int, tuple[int, int], list[int]],     max_size: Optional[int] = None,     input_data_format: Opt...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `max_width`

Occurrences: 18

Context: ...input_image: np.ndarray,     max_height: int,     max_width: int,     input_data_format: Optional[Union[str, ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `min_scale`

Occurrences: 3

Context: ... / height     width_scale = max_width / width     min_scale = min(height_scale, width_scale)     new_height =...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `min_size`

Occurrences: 1

Context: ... Resize the image to the given size. Size can be `min_size` (scalar) or `(height, width)` tuple. If size is ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...      height and width in the batch.     """      model_input_names = ["pixel_values", "pixel_mask"]     valid_kwargs...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `new_annotation`

Occurrences: 15

Context: ...ize))     ratio_height, ratio_width = ratios      new_annotation = {}     new_annotation["size"] = target_size    ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `new_height`

Occurrences: 2

Context: ...   min_scale = min(height_scale, width_scale)     new_height = int(height * min_scale)     new_width = int(wid...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `new_size`

Occurrences: 4

Context: ..." in size and "longest_edge" in size:             new_size = get_resize_output_image_size(                 i...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `new_target`

Occurrences: 9

Context: ...> boxes[:, 1]) & (boxes[:, 2] > boxes[:, 0])      new_target = {}     new_target["image_id"] = image_id     ne...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...ale)     new_height = int(height * min_scale)     new_width = int(width * min_scale)     return new_height, n...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `norm_annotation`

Occurrences: 4

Context: ...t:     image_height, image_width = image_size     norm_annotation = {}     for key, value in annotation.items():   ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `normalize_annotation`

Occurrences: 6

Context: ...om transformers.models.detr.image_processing_detr.normalize_annotation def normalize_annotation(annotation: dict, image_...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `num_channels`

Occurrences: 8

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                 - `"chann...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `num_classes`

Occurrences: 3

Context: ...    num_top_queries = out_logits.shape[1]         num_classes = out_logits.shape[2]          if use_focal_loss:...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `num_keypoints`

Occurrences: 2

Context: ...tions         keypoints = keypoints[keep]         num_keypoints = keypoints.shape[0]         keypoints = keypoint...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `num_top_queries`

Occurrences: 4

Context: ...   boxes = boxes * scale_fct[:, None, :]          num_top_queries = out_logits.shape[1]         num_classes = out_l...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `numpy`

Occurrences: 5

Context: ...e from typing import Any, Optional, Union  import numpy as np  from ...feature_extraction_utils import Ba...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `orig_size`

Occurrences: 9

Context: ...target["iscrowd"] = iscrowd[keep]     new_target["orig_size"] = np.asarray([int(image_height), int(image_widt...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `out_bbox`

Occurrences: 2

Context: ...res_backends(self, ["torch"])         out_logits, out_bbox = outputs.logits, outputs.pred_boxes         # co...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `out_logits`

Occurrences: 6

Context: ...       requires_backends(self, ["torch"])         out_logits, out_bbox = outputs.logits, outputs.pred_boxes   ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `output_height`

Occurrences: 3

Context: ...ize(image, channel_dim=input_data_format)         output_height, output_width = output_size          pad_bottom =...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `output_image_size`

Occurrences: 7

Context: ...       input_image_size: tuple[int, int],         output_image_size: tuple[int, int],         padding,         update...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `output_size`

Occurrences: 8

Context: ...ize: (100, 200), max_height: 50, max_width: 50 -> output_size: (25, 50)         - input_size: (100, 200), max_h...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `output_width`

Occurrences: 3

Context: ...nel_dim=input_data_format)         output_height, output_width = output_size          pad_bottom = output_height...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `pad_bottom`

Occurrences: 2

Context: ...utput_height, output_width = output_size          pad_bottom = output_height - input_height         pad_right ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `pad_right`

Occurrences: 2

Context: ...pad_bottom = output_height - input_height         pad_right = output_width - input_width         padding = ((...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `pad_size`

Occurrences: 26

Context: ...nd right of the image with zeros.             If `pad_size` is provided, the image will be padded to the spe...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `padded_annotation`

Occurrences: 2

Context: ...ages, annotation_list):             padded_image, padded_annotation = self._pad_image(                 image,        ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `padded_annotations`

Occurrences: 3

Context: ... * len(images)         padded_images = []         padded_annotations = []         for image, annotation in zip(images,...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `padded_image`

Occurrences: 4

Context: ...dding = ((0, pad_bottom), (0, pad_right))         padded_image = pad(             image,             padding,   ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `padded_images`

Occurrences: 3

Context: ...ons is not None else [None] * len(images)         padded_images = []         padded_annotations = []         for ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `padded_size`

Occurrences: 4

Context: ...size         if pad_size is not None:             padded_size = (pad_size["height"], pad_size["width"])        ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `pathlib`

Occurrences: 6

Context: ... """Image processor class for RT-DETR."""  import pathlib from collections.abc import Iterable from typing ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `pixel_mask`

Occurrences: 3

Context: ...   """      model_input_names = ["pixel_values", "pixel_mask"]     valid_kwargs = RTDetrImageProcessorKwargs  ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ... in the batch.     """      model_input_names = ["pixel_values", "pixel_mask"]     valid_kwargs = RTDetrImagePro...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `post_process_object_detection`

Occurrences: 1

Context: ...        ]          return encoded_inputs      def post_process_object_detection(         self,         outputs,         threshold...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `pred_boxes`

Occurrences: 1

Context: ...   out_logits, out_bbox = outputs.logits, outputs.pred_boxes         # convert from relative cxcywh to absolut...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `prepare_annotation`

Occurrences: 2

Context: ... do_pad         self.pad_size = pad_size      def prepare_annotation(         self,         image: np.ndarray,        ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `prepare_coco_detection_annotation`

Occurrences: 2

Context: ...t_height, :input_width] = 1     return mask   def prepare_coco_detection_annotation(     image,     target,     return_segmentation_m...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `prepared_annotations`

Occurrences: 4

Context: ...one:             prepared_images = []             prepared_annotations = []             for image, target in zip(images,...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `prepared_images`

Occurrences: 4

Context: ...)         if annotations is not None:             prepared_images = []             prepared_annotations = []       ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `preprocess`

Occurrences: 12

Context: ...by the `do_convert_annotations` parameter in the `preprocess` method.     return_segmentation_masks (`bool`, *...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ons,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import (     fi...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `ratio_height`

Occurrences: 4

Context: ...for s, s_orig in zip(target_size, orig_size))     ratio_height, ratio_width = ratios      new_annotation = {}   ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `ratio_width`

Occurrences: 4

Context: ...in zip(target_size, orig_size))     ratio_height, ratio_width = ratios      new_annotation = {}     new_annotat...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `relative`

Occurrences: 4

Context: ...er_y, width, height]` format and from absolute to relative pixel values.         """         return normaliz...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ..._kwargs,     is_torch_available,     logging,     requires_backends, ) from ...utils.generic import TensorType   if i...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `rescale`

Occurrences: 9

Context: ...mat,     get_size_with_aspect_ratio,     pad,     rescale,     resize,     to_channel_dimension_format, ) f...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `rescale_factor`

Occurrences: 20

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by the             `do_rescal...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `resize`

Occurrences: 13

Context: ...size_with_aspect_ratio,     pad,     rescale,     resize,     to_channel_dimension_format, ) from ...image...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `resize_annotation`

Occurrences: 6

Context: ...om transformers.models.detr.image_processing_detr.resize_annotation def resize_annotation(     annotation: dict[str, ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `resized_annotation`

Occurrences: 2

Context: ..._format                     )                     resized_annotation = self.resize_annotation(                        ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `resized_annotations`

Occurrences: 4

Context: ...ions is not None:                 resized_images, resized_annotations = [], []                 for image, target in zip...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `resized_image`

Occurrences: 3

Context: ...ize(image, input_data_format)                     resized_image = self.resize(                         image, siz...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `resized_images`

Occurrences: 4

Context: ...      if annotations is not None:                 resized_images, resized_annotations = [], []                 for...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `return_pixel_mask`

Occurrences: 4

Context: ...alues: Union[float, Iterable[float]] = 0,         return_pixel_mask: bool = True,         return_tensors: Optional[Un...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `return_segmentation_masks`

Occurrences: 13

Context: ...ations` parameter in the `preprocess` method.     return_segmentation_masks (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `return_tensors`

Occurrences: 11

Context: ...,         return_pixel_mask: bool = True,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `s_orig`

Occurrences: 2

Context: ...asks.     """     ratios = tuple(float(s) / float(s_orig) for s, s_orig in zip(target_size, orig_size))   ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `safe_squeeze`

Occurrences: 3

Context: ...om transformers.models.detr.image_processing_detr.safe_squeeze def safe_squeeze(arr: np.ndarray, axis: Optional[...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `scale_fct`

Occurrences: 2

Context: ...img_h, img_w = target_sizes.unbind(1)             scale_fct = torch.stack([img_w, img_h, img_w, img_h], dim=1...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `scaled_area`

Occurrences: 2

Context: ...y == "area":             area = value             scaled_area = area * (ratio_width * ratio_height)            ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `scaled_boxes`

Occurrences: 2

Context: ...== "boxes":             boxes = value             scaled_boxes = boxes * np.asarray([ratio_width, ratio_height, ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `segments_info`

Occurrences: 1

Context: ...age_id" (`int`): The image id.                 - "segments_info" (`list[Dict]`): List of segments for an image. E...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `shortest_edge`

Occurrences: 9

Context: ...o NOT keep the aspect ratio.                 - `{"shortest_edge": int, "longest_edge": int}`: The image will be r...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `target_size`

Occurrences: 7

Context: ...ct[str, Any],     orig_size: tuple[int, int],     target_size: tuple[int, int],     threshold: float = 0.5,    ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `target_sizes`

Occurrences: 7

Context: ... outputs,         threshold: float = 0.5,         target_sizes: Optional[Union[TensorType, list[tuple]]] = None,...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `tensor_type`

Occurrences: 4

Context: ...         encoded_inputs = BatchFeature(data=data, tensor_type=return_tensors)          if annotations is not No...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 2

Context: ...pect_ratio,     pad,     rescale,     resize,     to_channel_dimension_format, ) from ...image_utils import (     IMAGENET_DEFA...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...s_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_annotations,     ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `top_left_x`

Occurrences: 3

Context: ...     Normalize the boxes in the annotation from `[top_left_x, top_left_y, bottom_right_x, bottom_right_y]` to ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `top_left_y`

Occurrences: 3

Context: ...ze the boxes in the annotation from `[top_left_x, top_left_y, bottom_right_x, bottom_right_y]` to         `[ce...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `torch`

Occurrences: 14

Context: ... TensorType   if is_torch_available():     import torch   logger = logging.get_logger(__name__)  # pylint...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `transformers.models.detr.image_processing_detr.DetrImageProcessor._pad_image`

Occurrences: 1

Context: ...         return new_annotation      # Copied from transformers.models.detr.image_processing_detr.DetrImageProcessor._pad_image     def _pad_image(         self,         image: ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `transformers.models.detr.image_processing_detr.DetrImageProcessor._update_annotation_for_padded_image`

Occurrences: 1

Context: ...tation, image_size=image_size)      # Copied from transformers.models.detr.image_processing_detr.DetrImageProcessor._update_annotation_for_padded_image     def _update_annotation_for_padded_image(     ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `transformers.models.detr.image_processing_detr.DetrImageProcessor.normalize_annotation`

Occurrences: 1

Context: ...data_format=input_data_format)      # Copied from transformers.models.detr.image_processing_detr.DetrImageProcessor.normalize_annotation     def normalize_annotation(self, annotation: di...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `transformers.models.detr.image_processing_detr.DetrImageProcessor.pad`

Occurrences: 1

Context: ...eturn padded_image, annotation      # Copied from transformers.models.detr.image_processing_detr.DetrImageProcessor.pad     def pad(         self,         images: list[n...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `transformers.models.detr.image_processing_detr.DetrImageProcessor.rescale`

Occurrences: 1

Context: ..._size=size, resample=resample)      # Copied from transformers.models.detr.image_processing_detr.DetrImageProcessor.rescale     def rescale(         self,         image: np....

[View in documentation](image_processing_rt_detr.py_docs.md)

### `transformers.models.detr.image_processing_detr.DetrImageProcessor.resize`

Occurrences: 1

Context: ...orted.")         return target      # Copied from transformers.models.detr.image_processing_detr.DetrImageProcessor.resize     def resize(         self,         image: np.n...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `transformers.models.detr.image_processing_detr.DetrImageProcessor.resize_annotation`

Occurrences: 1

Context: ...        )         return image      # Copied from transformers.models.detr.image_processing_detr.DetrImageProcessor.resize_annotation     def resize_annotation(         self,         ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `transformers.models.detr.image_processing_detr.get_image_size_for_max_height_width`

Occurrences: 1

Context: ...ratio(image_size, size, max_size)   # Copied from transformers.models.detr.image_processing_detr.get_image_size_for_max_height_width def get_image_size_for_max_height_width(     inpu...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `transformers.models.detr.image_processing_detr.get_max_height_width`

Occurrences: 1

Context: ..._i) for values_i in zip(*values)]   # Copied from transformers.models.detr.image_processing_detr.get_max_height_width def get_max_height_width(     images: list[np.nda...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `transformers.models.detr.image_processing_detr.make_pixel_mask`

Occurrences: 1

Context: ...   return (max_height, max_width)   # Copied from transformers.models.detr.image_processing_detr.make_pixel_mask def make_pixel_mask(     image: np.ndarray, outpu...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `transformers.models.detr.image_processing_detr.max_across_indices`

Occurrences: 1

Context: ... value     return norm_annotation   # Copied from transformers.models.detr.image_processing_detr.max_across_indices def max_across_indices(values: Iterable[Any]) -> ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `transformers.models.detr.image_processing_detr.normalize_annotation`

Occurrences: 1

Context: ...pt ValueError:         return arr   # Copied from transformers.models.detr.image_processing_detr.normalize_annotation def normalize_annotation(annotation: dict, image_...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `transformers.models.detr.image_processing_detr.resize_annotation`

Occurrences: 1

Context: ... keypoints      return new_target   # Copied from transformers.models.detr.image_processing_detr.resize_annotation def resize_annotation(     annotation: dict[str, ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `transformers.models.detr.image_processing_detr.safe_squeeze`

Occurrences: 1

Context: ...     return new_height, new_width   # Copied from transformers.models.detr.image_processing_detr.safe_squeeze def safe_squeeze(arr: np.ndarray, axis: Optional[...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `typing`

Occurrences: 1

Context: ...pathlib from collections.abc import Iterable from typing import Any, Optional, Union  import numpy as np  ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `update_bboxes`

Occurrences: 9

Context: ...e_size: tuple[int, int],         padding,         update_bboxes,     ) -> dict:         """         Update the an...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `use_focal_loss`

Occurrences: 3

Context: ...l[Union[TensorType, list[tuple]]] = None,         use_focal_loss: bool = True,     ):         """         Converts...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `valid_images`

Occurrences: 3

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_annotations,     validate_preproces...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ..._input_names = ["pixel_values", "pixel_mask"]     valid_kwargs = RTDetrImageProcessorKwargs      def __init__(  ...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `validate_annotations`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_annotations,     validate_preprocess_arguments, ) from ...pro...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...,     valid_images,     validate_annotations,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `values_i`

Occurrences: 2

Context: ...of an iterable of values.     """     return [max(values_i) for values_i in zip(*values)]   # Copied from tr...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...nd is_scaled_image(images[0]):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_rt_detr.py_docs.md)

### `width_scale`

Occurrences: 2

Context: ...e_size     height_scale = max_height / height     width_scale = max_width / width     min_scale = min(height_sc...

[View in documentation](image_processing_rt_detr.py_docs.md)

