# Keywords: image_processing_oneformer.py

**File**: `src/transformers/models/oneformer/image_processing_oneformer.py`
**Keywords extracted**: 235

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 3

Context: ...mage_processing_utils import INIT_SERVICE_KWARGS, BaseImageProcessor, BatchFeature, get_size_dict from ...image_transf...

[View in documentation](image_processing_oneformer.py_docs.md)

### `BatchFeature`

Occurrences: 7

Context: ...s import INIT_SERVICE_KWARGS, BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import ( ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `ChannelDimension`

Occurrences: 32

Context: ...ension_format, ) from ...image_utils import (     ChannelDimension,     ImageInput,     PILImageResampling,     get_...

[View in documentation](image_processing_oneformer.py_docs.md)

### `DetrImageProcessor`

Occurrences: 1

Context: ...om transformers.models.detr.image_processing_detr.DetrImageProcessor.rescale     def rescale(         self,         im...

[View in documentation](image_processing_oneformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 SHI Labs and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_oneformer.py_docs.md)

### `INIT_SERVICE_KWARGS`

Occurrences: 2

Context: ...FoundError  from ...image_processing_utils import INIT_SERVICE_KWARGS, BaseImageProcessor, BatchFeature, get_size_dict ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `ImageInput`

Occurrences: 10

Context: ......image_utils import (     ChannelDimension,     ImageInput,     PILImageResampling,     get_image_size,     ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `ImageNet`

Occurrences: 2

Context: ... be used when normalizing images. Defaults to the ImageNet mean.         image_std (`int`, *optional*, defau...

[View in documentation](image_processing_oneformer.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...cess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import (     IMAGENET_DEFAULT_MEAN,...

[View in documentation](image_processing_oneformer.py_docs.md)

### `Iterable`

Occurrences: 5

Context: ...import json import os from collections.abc import Iterable from typing import Any, Optional, Union  import n...

[View in documentation](image_processing_oneformer.py_docs.md)

### `MaskFormerForInstanceSegmentation`

Occurrences: 3

Context: ...or":         """         Converts the output of [`MaskFormerForInstanceSegmentation`] into semantic segmentation maps. Only supports ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `MaskFormerForInstanceSegmentationOutput`

Occurrences: 2

Context: ...ct]:         """         Converts the output of [`MaskFormerForInstanceSegmentationOutput`] into image panoptic segmentation         predic...

[View in documentation](image_processing_oneformer.py_docs.md)

### `MaskFormerImageProcessor`

Occurrences: 4

Context: ...ers.models.maskformer.image_processing_maskformer.MaskFormerImageProcessor.to_dict     def to_dict(self) -> dict[str, Any]: ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `NumPy`

Occurrences: 1

Context: ...           If set, will return tensors instead of NumPy arrays. If set to `'pt'`, return PyTorch `torch.T...

[View in documentation](image_processing_oneformer.py_docs.md)

### `OneFormer`

Occurrences: 3

Context: ...s under the License. """Image processor class for OneFormer."""  import json import os from collections.abc i...

[View in documentation](image_processing_oneformer.py_docs.md)

### `OneFormerForUniversalSegmentationOutput`

Occurrences: 3

Context: ...  ):         """         Converts the output of [`OneFormerForUniversalSegmentationOutput`] into image instance segmentation         predic...

[View in documentation](image_processing_oneformer.py_docs.md)

### `OneFormerImageProcessor`

Occurrences: 2

Context: ...nfo = json.load(f)      return class_info   class OneFormerImageProcessor(BaseImageProcessor):     r"""     Constructs a On...

[View in documentation](image_processing_oneformer.py_docs.md)

### `OneFormerImageProcessorKwargs`

Occurrences: 2

Context: ...    import torch     from torch import nn   class OneFormerImageProcessorKwargs(ImagesKwargs, total=False):     r"""     repo_pat...

[View in documentation](image_processing_oneformer.py_docs.md)

### `PaddingMode`

Occurrences: 2

Context: ...t_size_dict from ...image_transforms import (     PaddingMode,     get_resize_output_image_size,     pad,     r...

[View in documentation](image_processing_oneformer.py_docs.md)

### `PyTorch`

Occurrences: 4

Context: ...instead of NumPy arrays. If set to `'pt'`, return PyTorch `torch.Tensor`                 objects.          ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `RepositoryNotFoundError`

Occurrences: 2

Context: ...hf_hub_download from huggingface_hub.utils import RepositoryNotFoundError  from ...image_processing_utils import INIT_SERVI...

[View in documentation](image_processing_oneformer.py_docs.md)

### `TensorType`

Occurrences: 9

Context: ...GENET_DEFAULT_MEAN,     IMAGENET_DEFAULT_STD,     TensorType,     filter_out_non_signature_kwargs,     is_torc...

[View in documentation](image_processing_oneformer.py_docs.md)

### `ValueError`

Occurrences: 12

Context: ...shape for img in images])     else:         raise ValueError(f"Invalid channel dimension format: {input_data_f...

[View in documentation](image_processing_oneformer.py_docs.md)

### `ViltImageProcessor`

Occurrences: 2

Context: ...om transformers.models.vilt.image_processing_vilt.ViltImageProcessor._pad_image     def _pad_image(         self,     ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...educe_labels=do_reduce_labels,         )      def __call__(self, images, task_inputs=None, segmentation_maps...

[View in documentation](image_processing_oneformer.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...size", "metadata", *INIT_SERVICE_KWARGS])     def __init__(         self,         do_resize: bool = True,   ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `_pad_image`

Occurrences: 4

Context: ...els.vilt.image_processing_vilt.ViltImageProcessor._pad_image     def _pad_image(         self,         image: ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `_preprocess`

Occurrences: 3

Context: ...tation_maps=segmentation_maps, **kwargs)      def _preprocess(         self,         image: ImageInput,        ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `_preprocess_image`

Occurrences: 2

Context: ...=input_data_format)         return image      def _preprocess_image(         self,         image: ImageInput,        ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `_preprocess_mask`

Occurrences: 2

Context: ...=input_data_format)         return image      def _preprocess_mask(         self,         segmentation_map: ImageInp...

[View in documentation](image_processing_oneformer.py_docs.md)

### `added_channel_dim`

Occurrences: 3

Context: ...       if segmentation_map.ndim == 2:             added_channel_dim = True             segmentation_map = segmentatio...

[View in documentation](image_processing_oneformer.py_docs.md)

### `align_corners`

Occurrences: 2

Context: ....unsqueeze(0), size=target_size, mode="bilinear", align_corners=False         )[0]      current_segment_id = 0   ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `all_labels`

Occurrences: 9

Context: ...ue ids (class or instance ids based on input)     all_labels = np.unique(segmentation_map)      # Drop backgro...

[View in documentation](image_processing_oneformer.py_docs.md)

### `annotation_classes`

Occurrences: 9

Context: ..._annotations(self, label, num_class_obj):         annotation_classes = label["classes"]         annotation_masks = lab...

[View in documentation](image_processing_oneformer.py_docs.md)

### `annotation_masks`

Occurrences: 6

Context: ...    annotation_classes = label["classes"]         annotation_masks = label["masks"]          texts = ["a semantic ph...

[View in documentation](image_processing_oneformer.py_docs.md)

### `area_ratio`

Occurrences: 2

Context: ...nnected tiny segments     if mask_exists:         area_ratio = mask_k_area / original_area         if not area...

[View in documentation](image_processing_oneformer.py_docs.md)

### `batch_size`

Occurrences: 21

Context: ...]]`, *optional*):                 List of length (batch_size), where each list item (`tuple[int, int]]`) corre...

[View in documentation](image_processing_oneformer.py_docs.md)

### `binary_mask_to_rle`

Occurrences: 3

Context: ...om transformers.models.detr.image_processing_detr.binary_mask_to_rle def binary_mask_to_rle(mask):     """     Convert...

[View in documentation](image_processing_oneformer.py_docs.md)

### `binary_masks`

Occurrences: 6

Context: ...nerate a binary mask for each object instance     binary_masks = [(segmentation_map == i) for i in all_labels]  ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `channel_dim`

Occurrences: 2

Context: ...input_height, input_width = get_image_size(image, channel_dim=input_data_format)     mask = np.zeros(output_siz...

[View in documentation](image_processing_oneformer.py_docs.md)

### `channels_first`

Occurrences: 2

Context: ...image is used. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_oneformer.py_docs.md)

### `channels_last`

Occurrences: 2

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_oneformer.py_docs.md)

### `check_segment_validity`

Occurrences: 3

Context: ...om transformers.models.detr.image_processing_detr.check_segment_validity def check_segment_validity(mask_labels, mask_prob...

[View in documentation](image_processing_oneformer.py_docs.md)

### `cityscapes_panoptic`

Occurrences: 1

Context: ...ion for the dataset. See `shi-labs/oneformer_demo/cityscapes_panoptic.json` for an example.         num_text (`int`, *o...

[View in documentation](image_processing_oneformer.py_docs.md)

### `class_id`

Occurrences: 16

Context: ...nd 1 denotes the target             segment_id or class_id.     Returns:         `List`: Run-length encoded ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `class_info`

Occurrences: 4

Context: ...  )     return output_size   def prepare_metadata(class_info):     metadata = {}     class_names = []     thin...

[View in documentation](image_processing_oneformer.py_docs.md)

### `class_info_file`

Occurrences: 15

Context: ...ace Hub repository containing model metadata.     class_info_file (`str`, *optional*):         Path to the JSON fil...

[View in documentation](image_processing_oneformer.py_docs.md)

### `class_labels`

Occurrences: 7

Context: ...0],[0,0,1,0],[0,0,0,1]]` (four binary masks) and `class_labels = [2,6,7,9]`, the labels for         each mask.  ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `class_names`

Occurrences: 8

Context: ...epare_metadata(class_info):     metadata = {}     class_names = []     thing_ids = []     for key, info in clas...

[View in documentation](image_processing_oneformer.py_docs.md)

### `class_queries_logits`

Occurrences: 15

Context: ...spond to a semantic class id.         """         class_queries_logits = outputs.class_queries_logits  # [batch_size, nu...

[View in documentation](image_processing_oneformer.py_docs.md)

### `cls_name`

Occurrences: 20

Context: ...  if class_id not in classes:                     cls_name = self.metadata[str(class_id)]                   ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ass for OneFormer."""  import json import os from collections.abc import Iterable from typing import Any, Optional,...

[View in documentation](image_processing_oneformer.py_docs.md)

### `compute_segments`

Occurrences: 4

Context: ...om transformers.models.detr.image_processing_detr.compute_segments def compute_segments(     mask_probs,     pred_sc...

[View in documentation](image_processing_oneformer.py_docs.md)

### `constant_values`

Occurrences: 8

Context: ...ay,         output_size: tuple[int, int],         constant_values: Union[float, Iterable[float]] = 0,         data_...

[View in documentation](image_processing_oneformer.py_docs.md)

### `convert_segmentation_map_to_binary_masks`

Occurrences: 6

Context: ...ers.models.maskformer.image_processing_maskformer.convert_segmentation_map_to_binary_masks def convert_segmentation_map_to_binary_masks(    ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `convert_segmentation_to_rle`

Occurrences: 3

Context: ...om transformers.models.detr.image_processing_detr.convert_segmentation_to_rle def convert_segmentation_to_rle(segmentation):   ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `current_segment_id`

Occurrences: 6

Context: ..."bilinear", align_corners=False         )[0]      current_segment_id = 0      # Weigh each mask by its prediction scor...

[View in documentation](image_processing_oneformer.py_docs.md)

### `data_format`

Occurrences: 21

Context: ...Resampling = PILImageResampling.BILINEAR,         data_format=None,         input_data_format: Optional[Union[s...

[View in documentation](image_processing_oneformer.py_docs.md)

### `default_to_square`

Occurrences: 8

Context: ...le[int]],     max_size: Optional[int] = None,     default_to_square: bool = True,     input_data_format: Optional[Uni...

[View in documentation](image_processing_oneformer.py_docs.md)

### `do_normalize`

Occurrences: 19

Context: ... effect if `do_rescale` is set to `True`.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `do_reduce_labels`

Occurrences: 32

Context: ...in segmentation maps, often used for padding.     do_reduce_labels (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `do_rescale`

Occurrences: 22

Context: ...`do_resize` is set             to `True`.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `do_resize`

Occurrences: 24

Context: ...ation regarding those methods.      Args:         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `encode_inputs`

Occurrences: 2

Context: ..._maps             ]         encoded_inputs = self.encode_inputs(             images,             task_inputs,    ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `encoded_inputs`

Occurrences: 8

Context: ...on_map in segmentation_maps             ]         encoded_inputs = self.encode_inputs(             images,        ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `expected_ndims`

Occurrences: 1

Context: ...aps = make_flat_list_of_images(segmentation_maps, expected_ndims=2)          if segmentation_maps is not None and ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `file_utils`

Occurrences: 1

Context: ...arately.              return_tensors (`str` or [`~file_utils.TensorType`], *optional*):                 If set...

[View in documentation](image_processing_oneformer.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 4

Context: ...AN,     IMAGENET_DEFAULT_STD,     TensorType,     filter_out_non_signature_kwargs,     is_torch_available,     is_torch_tensor,    ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `from_numpy`

Occurrences: 2

Context: ... axis=0)                 mask_labels.append(torch.from_numpy(masks))                 class_labels.append(torch...

[View in documentation](image_processing_oneformer.py_docs.md)

### `get_image_size`

Occurrences: 3

Context: ...sion,     ImageInput,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scale...

[View in documentation](image_processing_oneformer.py_docs.md)

### `get_instance_annotations`

Occurrences: 2

Context: ...ks)         return classes, masks, texts      def get_instance_annotations(self, label, num_class_obj):         annotation_c...

[View in documentation](image_processing_oneformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s_torch_tensor,     logging, )   logger = logging.get_logger(__name__)   if is_torch_available():     import t...

[View in documentation](image_processing_oneformer.py_docs.md)

### `get_max_height_width`

Occurrences: 4

Context: ...om transformers.models.detr.image_processing_detr.get_max_height_width def get_max_height_width(     images: list[np.nda...

[View in documentation](image_processing_oneformer.py_docs.md)

### `get_oneformer_resize_output_image_size`

Occurrences: 2

Context: ...astype(np.float32), labels.astype(np.int64)   def get_oneformer_resize_output_image_size(     image: np.ndarray,     size: Union[int, tupl...

[View in documentation](image_processing_oneformer.py_docs.md)

### `get_panoptic_annotations`

Occurrences: 2

Context: ...ks)         return classes, masks, texts      def get_panoptic_annotations(self, label, num_class_obj):         annotation_c...

[View in documentation](image_processing_oneformer.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 2

Context: ......image_transforms import (     PaddingMode,     get_resize_output_image_size,     pad,     rescale,     resize,     to_channel...

[View in documentation](image_processing_oneformer.py_docs.md)

### `get_semantic_annotations`

Occurrences: 2

Context: ...e(data=data, tensor_type=return_tensors)      def get_semantic_annotations(self, label, num_class_obj):         annotation_c...

[View in documentation](image_processing_oneformer.py_docs.md)

### `get_size_dict`

Occurrences: 4

Context: ...SERVICE_KWARGS, BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     PaddingMode...

[View in documentation](image_processing_oneformer.py_docs.md)

### `hf_hub_download`

Occurrences: 3

Context: ...n  import numpy as np from huggingface_hub import hf_hub_download from huggingface_hub.utils import RepositoryNotFo...

[View in documentation](image_processing_oneformer.py_docs.md)

### `huggingface_hub`

Occurrences: 2

Context: ...ort Any, Optional, Union  import numpy as np from huggingface_hub import hf_hub_download from huggingface_hub.utils...

[View in documentation](image_processing_oneformer.py_docs.md)

### `huggingface_hub.utils`

Occurrences: 1

Context: ... from huggingface_hub import hf_hub_download from huggingface_hub.utils import RepositoryNotFoundError  from ...image_pro...

[View in documentation](image_processing_oneformer.py_docs.md)

### `ignore_index`

Occurrences: 36

Context: ...ntation, determining the output layer's size.     ignore_index (`int`, *optional*):         Label to ignore in s...

[View in documentation](image_processing_oneformer.py_docs.md)

### `image_mean`

Occurrences: 19

Context: ...e input with mean and standard deviation.         image_mean (`int`, *optional*, defaults to `[0.485, 0.456, 0...

[View in documentation](image_processing_oneformer.py_docs.md)

### `image_processing_detr`

Occurrences: 9

Context: ...ls: bool   # Copied from transformers.models.detr.image_processing_detr.max_across_indices def max_across_indices(values:...

[View in documentation](image_processing_oneformer.py_docs.md)

### `image_processing_maskformer`

Occurrences: 5

Context: ...ts   # Copied from transformers.models.maskformer.image_processing_maskformer.convert_segmentation_map_to_binary_masks def conv...

[View in documentation](image_processing_oneformer.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...hub.utils import RepositoryNotFoundError  from ...image_processing_utils import INIT_SERVICE_KWARGS, BaseImageProcessor, B...

[View in documentation](image_processing_oneformer.py_docs.md)

### `image_processing_vilt`

Occurrences: 2

Context: ...nputs      # Copied from transformers.models.vilt.image_processing_vilt.ViltImageProcessor._pad_image     def _pad_image(...

[View in documentation](image_processing_oneformer.py_docs.md)

### `image_processor_dict`

Occurrences: 3

Context: ...ttribute from the dictionary.         """         image_processor_dict = super().to_dict()         image_processor_dict....

[View in documentation](image_processing_oneformer.py_docs.md)

### `image_std`

Occurrences: 19

Context: ...ng images. Defaults to the ImageNet mean.         image_std (`int`, *optional*, defaults to `[0.229, 0.224, 0...

[View in documentation](image_processing_oneformer.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     PaddingMode,     get_resize_output_i...

[View in documentation](image_processing_oneformer.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...esize,     to_channel_dimension_format, ) from ...image_utils import (     ChannelDimension,     ImageInput,   ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 5

Context: ...,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](image_processing_oneformer.py_docs.md)

### `information`

Occurrences: 8

Context: ...st of the binary mask. Refer to COCO API for more information about the RLE         format.     """     if is_t...

[View in documentation](image_processing_oneformer.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...= to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format)         return image      def ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `input_data_format`

Occurrences: 66

Context: ...t_max_height_width(     images: list[np.ndarray], input_data_format: Optional[Union[str, ChannelDimension]] = None ) ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `input_height`

Occurrences: 4

Context: ...             Output size of the mask.     """     input_height, input_width = get_image_size(image, channel_dim=...

[View in documentation](image_processing_oneformer.py_docs.md)

### `input_image`

Occurrences: 1

Context: ...tput_size = get_resize_output_image_size(         input_image=image,         size=size,         default_to_squa...

[View in documentation](image_processing_oneformer.py_docs.md)

### `input_width`

Occurrences: 4

Context: ...utput size of the mask.     """     input_height, input_width = get_image_size(image, channel_dim=input_data_fo...

[View in documentation](image_processing_oneformer.py_docs.md)

### `instance_id`

Occurrences: 3

Context: ...nce_id_to_semantic_id, list):                     instance_id = instance_id_to_semantic_id[idx]                ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `instance_id_to_semantic_id`

Occurrences: 13

Context: ...nary_masks(     segmentation_map: np.ndarray,     instance_id_to_semantic_id: Optional[dict[int, int]] = None,     ignore_inde...

[View in documentation](image_processing_oneformer.py_docs.md)

### `is_demo`

Occurrences: 4

Context: ...uts,         task_type: str = "instance",         is_demo: bool = True,         threshold: float = 0.5,    ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...age_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_oneformer.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...sorType,     filter_out_non_signature_kwargs,     is_torch_available,     is_torch_tensor,     logging, )   logger = l...

[View in documentation](image_processing_oneformer.py_docs.md)

### `is_torch_tensor`

Occurrences: 2

Context: ...non_signature_kwargs,     is_torch_available,     is_torch_tensor,     logging, )   logger = logging.get_logger(__n...

[View in documentation](image_processing_oneformer.py_docs.md)

### `json`

Occurrences: 3

Context: ...""Image processor class for OneFormer."""  import json import os from collections.abc import Iterable fr...

[View in documentation](image_processing_oneformer.py_docs.md)

### `label_id`

Occurrences: 5

Context: ...   "id": current_segment_id,                     "label_id": pred_class,                     "was_fused": sh...

[View in documentation](image_processing_oneformer.py_docs.md)

### `label_ids_to_fuse`

Occurrences: 11

Context: ...    overlap_mask_area_threshold: float = 0.8,     label_ids_to_fuse: Optional[set[int]] = None,     target_size: Opti...

[View in documentation](image_processing_oneformer.py_docs.md)

### `labels`

Occurrences: 24

Context: ...ects def remove_low_and_no_objects(masks, scores, labels, object_mask_threshold, num_labels):     """     ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `labels_per_image`

Occurrences: 10

Context: ...0, 1).topk(num_queries, sorted=False)             labels_per_image = labels[topk_indices]              topk_indices ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `load_metadata`

Occurrences: 2

Context: ...s_names"] = class_names     return metadata   def load_metadata(repo_id, class_info_file):     fname = os.path.jo...

[View in documentation](image_processing_oneformer.py_docs.md)

### `longest_edge`

Occurrences: 4

Context: ... if size is not None else {"shortest_edge": 800, "longest_edge": self._max_size}         size = get_size_dict(si...

[View in documentation](image_processing_oneformer.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 3

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_oneformer.py_docs.md)

### `make_pixel_mask`

Occurrences: 3

Context: ...om transformers.models.detr.image_processing_detr.make_pixel_mask def make_pixel_mask(     image: np.ndarray, outpu...

[View in documentation](image_processing_oneformer.py_docs.md)

### `mask_exists`

Occurrences: 6

Context: ...rea = (mask_probs[k] >= mask_threshold).sum()     mask_exists = mask_k_area > 0 and original_area > 0      # El...

[View in documentation](image_processing_oneformer.py_docs.md)

### `mask_k`

Occurrences: 5

Context: ...   # Get the mask associated with the k class     mask_k = mask_labels == k     mask_k_area = mask_k.sum()...

[View in documentation](image_processing_oneformer.py_docs.md)

### `mask_k_area`

Occurrences: 3

Context: ...ith the k class     mask_k = mask_labels == k     mask_k_area = mask_k.sum()      # Compute the area of all the...

[View in documentation](image_processing_oneformer.py_docs.md)

### `mask_labels`

Occurrences: 12

Context: ...check_segment_validity def check_segment_validity(mask_labels, mask_probs, k, mask_threshold=0.5, overlap_mask_...

[View in documentation](image_processing_oneformer.py_docs.md)

### `mask_pred`

Occurrences: 10

Context: ...num_classes, rounding_mode="floor")             # mask_pred = mask_pred.unsqueeze(1).repeat(1, self.sem_seg_h...

[View in documentation](image_processing_oneformer.py_docs.md)

### `mask_probs`

Occurrences: 14

Context: ..._validity def check_segment_validity(mask_labels, mask_probs, k, mask_threshold=0.5, overlap_mask_area_thresho...

[View in documentation](image_processing_oneformer.py_docs.md)

### `mask_probs_item`

Occurrences: 4

Context: ...          for i in range(batch_size):             mask_probs_item, pred_scores_item, pred_labels_item = remove_low_...

[View in documentation](image_processing_oneformer.py_docs.md)

### `mask_threshold`

Occurrences: 11

Context: ...heck_segment_validity(mask_labels, mask_probs, k, mask_threshold=0.5, overlap_mask_area_threshold=0.8):     # Get ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `masks_classes`

Occurrences: 2

Context: ...     # Remove the null class `[..., :-1]`         masks_classes = class_queries_logits.softmax(dim=-1)[..., :-1] ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `masks_probs`

Occurrences: 2

Context: ..._queries_logits.softmax(dim=-1)[..., :-1]         masks_probs = masks_queries_logits.sigmoid()  # [batch_size, ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `masks_queries_logits`

Occurrences: 10

Context: ... [batch_size, num_queries, num_classes+1]         masks_queries_logits = outputs.masks_queries_logits  # [batch_size, nu...

[View in documentation](image_processing_oneformer.py_docs.md)

### `max_across_indices`

Occurrences: 4

Context: ...om transformers.models.detr.image_processing_detr.max_across_indices def max_across_indices(values: Iterable[Any]) -> ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `max_height`

Occurrences: 3

Context: ...data_format == ChannelDimension.FIRST:         _, max_height, max_width = max_across_indices([img.shape for im...

[View in documentation](image_processing_oneformer.py_docs.md)

### `max_size`

Occurrences: 17

Context: ...int, tuple[int, int], list[int], tuple[int]],     max_size: Optional[int] = None,     default_to_square: boo...

[View in documentation](image_processing_oneformer.py_docs.md)

### `max_width`

Occurrences: 3

Context: ...== ChannelDimension.FIRST:         _, max_height, max_width = max_across_indices([img.shape for img in images...

[View in documentation](image_processing_oneformer.py_docs.md)

### `metadata`

Occurrences: 19

Context: ...y or Hugging Face Hub repository containing model metadata.     class_info_file (`str`, *optional*):        ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `method`

Occurrences: 2

Context: ...alizes this instance to a Python dictionary. This method calls the superclass method and then removes the ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `min_size`

Occurrences: 1

Context: ...  Resize the image to the given size. Size can be min_size (scalar) or `(height, width)` tuple. If size is a...

[View in documentation](image_processing_oneformer.py_docs.md)

### `model_input_names`

Occurrences: 2

Context: ...r of labels in the segmentation map.     """      model_input_names = ["pixel_values", "pixel_mask", "task_inputs"]  ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `num_channels`

Occurrences: 5

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                 - `"chann...

[View in documentation](image_processing_oneformer.py_docs.md)

### `num_class_obj`

Occurrences: 17

Context: ...s)      def get_semantic_annotations(self, label, num_class_obj):         annotation_classes = label["classes"]  ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `num_classes`

Occurrences: 8

Context: ...class_queries_logits  # [batch_size, num_queries, num_classes+1]         masks_queries_logits = outputs.masks_q...

[View in documentation](image_processing_oneformer.py_docs.md)

### `num_labels`

Occurrences: 10

Context: ...e text encoder, used as task-guiding prompts.     num_labels (`int`, *optional*):         Number of semantic c...

[View in documentation](image_processing_oneformer.py_docs.md)

### `num_queries`

Occurrences: 16

Context: ...(`torch.Tensor`):             A tensor of shape `(num_queries, height, width)`.         scores (`torch.Tensor`)...

[View in documentation](image_processing_oneformer.py_docs.md)

### `num_text`

Occurrences: 9

Context: ... the repository that contains class metadata.     num_text (`int`, *optional*):         Number of text queri...

[View in documentation](image_processing_oneformer.py_docs.md)

### `numpy`

Occurrences: 7

Context: ...e from typing import Any, Optional, Union  import numpy as np from huggingface_hub import hf_hub_download...

[View in documentation](image_processing_oneformer.py_docs.md)

### `object_mask_threshold`

Occurrences: 5

Context: ... remove_low_and_no_objects(masks, scores, labels, object_mask_threshold, num_labels):     """     Binarize the given mask...

[View in documentation](image_processing_oneformer.py_docs.md)

### `oneformer_demo`

Occurrences: 4

Context: ...po_path (`str`, *optional*, defaults to `shi-labs/oneformer_demo`):         Path to a local directory or Hugging F...

[View in documentation](image_processing_oneformer.py_docs.md)

### `original_area`

Occurrences: 3

Context: ... Compute the area of all the stuff in query k     original_area = (mask_probs[k] >= mask_threshold).sum()     mas...

[View in documentation](image_processing_oneformer.py_docs.md)

### `output_height`

Occurrences: 2

Context: ...ize(image, channel_dim=input_data_format)         output_height, output_width = output_size          pad_bottom =...

[View in documentation](image_processing_oneformer.py_docs.md)

### `output_size`

Occurrences: 9

Context: ..._mask def make_pixel_mask(     image: np.ndarray, output_size: tuple[int, int], input_data_format: Optional[Uni...

[View in documentation](image_processing_oneformer.py_docs.md)

### `output_width`

Occurrences: 2

Context: ...nel_dim=input_data_format)         output_height, output_width = output_size          pad_bottom = output_height...

[View in documentation](image_processing_oneformer.py_docs.md)

### `overlap_mask_area_threshold`

Occurrences: 11

Context: ...y(mask_labels, mask_probs, k, mask_threshold=0.5, overlap_mask_area_threshold=0.8):     # Get the mask associated with the k cl...

[View in documentation](image_processing_oneformer.py_docs.md)

### `pad_bottom`

Occurrences: 2

Context: ...utput_height, output_width = output_size          pad_bottom = output_height - input_height         pad_right ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `pad_right`

Occurrences: 2

Context: ...pad_bottom = output_height - input_height         pad_right = output_width - input_width         padding = ((...

[View in documentation](image_processing_oneformer.py_docs.md)

### `pad_size`

Occurrences: 5

Context: ...rovided, it will be inferred.         """         pad_size = get_max_height_width(images, input_data_format=...

[View in documentation](image_processing_oneformer.py_docs.md)

### `padded_image`

Occurrences: 2

Context: ...dding = ((0, pad_bottom), (0, pad_right))         padded_image = pad(             image,             padding,   ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `padded_images`

Occurrences: 2

Context: ...es, input_data_format=input_data_format)          padded_images = [             self._pad_image(                 ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `pixel_mask`

Occurrences: 5

Context: ...   """      model_input_names = ["pixel_values", "pixel_mask", "task_inputs"]     valid_kwargs = OneFormerImag...

[View in documentation](image_processing_oneformer.py_docs.md)

### `pixel_values`

Occurrences: 5

Context: ...mentation map.     """      model_input_names = ["pixel_values", "pixel_mask", "task_inputs"]     valid_kwargs =...

[View in documentation](image_processing_oneformer.py_docs.md)

### `pixel_values_list`

Occurrences: 7

Context: ...xts      def encode_inputs(         self,         pixel_values_list: list[ImageInput],         task_inputs: list[str]...

[View in documentation](image_processing_oneformer.py_docs.md)

### `post_process_instance_segmentation`

Occurrences: 1

Context: ...)]          return semantic_segmentation      def post_process_instance_segmentation(         self,         outputs,         task_type...

[View in documentation](image_processing_oneformer.py_docs.md)

### `post_process_panoptic_segmentation`

Occurrences: 2

Context: ...ge_processing_maskformer.MaskFormerImageProcessor.post_process_panoptic_segmentation     def post_process_panoptic_segmentation(      ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `post_process_semantic_segmentation`

Occurrences: 2

Context: ...ge_processing_maskformer.MaskFormerImageProcessor.post_process_semantic_segmentation     def post_process_semantic_segmentation(      ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `pred_class`

Occurrences: 6

Context: ...    for k in range(pred_labels.shape[0]):         pred_class = pred_labels[k].item()         should_fuse = pre...

[View in documentation](image_processing_oneformer.py_docs.md)

### `pred_labels`

Occurrences: 6

Context: ...te_segments(     mask_probs,     pred_scores,     pred_labels,     mask_threshold: float = 0.5,     overlap_mas...

[View in documentation](image_processing_oneformer.py_docs.md)

### `pred_labels_item`

Occurrences: 2

Context: ...):             mask_probs_item, pred_scores_item, pred_labels_item = remove_low_and_no_objects(                 mask...

[View in documentation](image_processing_oneformer.py_docs.md)

### `pred_scores`

Occurrences: 6

Context: ...egments def compute_segments(     mask_probs,     pred_scores,     pred_labels,     mask_threshold: float = 0.5...

[View in documentation](image_processing_oneformer.py_docs.md)

### `pred_scores_item`

Occurrences: 2

Context: ...n range(batch_size):             mask_probs_item, pred_scores_item, pred_labels_item = remove_low_and_no_objects(   ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `prepare_metadata`

Occurrences: 2

Context: ...t_data_format,     )     return output_size   def prepare_metadata(class_info):     metadata = {}     class_names = ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `preprocess`

Occurrences: 2

Context: ...e, **kwargs) -> BatchFeature:         return self.preprocess(images, task_inputs=task_inputs, segmentation_map...

[View in documentation](image_processing_oneformer.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ges,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import (     IM...

[View in documentation](image_processing_oneformer.py_docs.md)

### `remove_low_and_no_objects`

Occurrences: 3

Context: ...om transformers.models.detr.image_processing_detr.remove_low_and_no_objects def remove_low_and_no_objects(masks, scores, labe...

[View in documentation](image_processing_oneformer.py_docs.md)

### `repo_id`

Occurrences: 7

Context: ...ass_names     return metadata   def load_metadata(repo_id, class_info_file):     fname = os.path.join("" if...

[View in documentation](image_processing_oneformer.py_docs.md)

### `repo_path`

Occurrences: 7

Context: ...orKwargs(ImagesKwargs, total=False):     r"""     repo_path (`str`, *optional*, defaults to `shi-labs/oneform...

[View in documentation](image_processing_oneformer.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...fname = hf_hub_download(repo_id, class_info_file, repo_type="dataset")         except RepositoryNotFoundError...

[View in documentation](image_processing_oneformer.py_docs.md)

### `rescale`

Occurrences: 8

Context: ...e,     get_resize_output_image_size,     pad,     rescale,     resize,     to_channel_dimension_format, ) f...

[View in documentation](image_processing_oneformer.py_docs.md)

### `rescale_factor`

Occurrences: 23

Context: ...o rescale the input to a certain `scale`.         rescale_factor (`float`, *optional*, defaults to `1/ 255`):     ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `resize`

Occurrences: 5

Context: ...size_output_image_size,     pad,     rescale,     resize,     to_channel_dimension_format, ) from ...image...

[View in documentation](image_processing_oneformer.py_docs.md)

### `resized_logits`

Occurrences: 2

Context: ...    for idx in range(batch_size):                 resized_logits = torch.nn.functional.interpolate(               ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `return_coco_annotation`

Occurrences: 3

Context: ...: Optional[list[tuple[int, int]]] = None,         return_coco_annotation: Optional[bool] = False,     ):         """      ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `return_pixel_mask`

Occurrences: 3

Context: ...alues: Union[float, Iterable[float]] = 0,         return_pixel_mask: bool = True,         return_tensors: Optional[Un...

[View in documentation](image_processing_oneformer.py_docs.md)

### `return_tensors`

Occurrences: 9

Context: ... do_reduce_labels: Optional[bool] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `rounding_mode`

Occurrences: 1

Context: ...pk_indices = torch.div(topk_indices, num_classes, rounding_mode="floor")             # mask_pred = mask_pred.unsq...

[View in documentation](image_processing_oneformer.py_docs.md)

### `run_length_encodings`

Occurrences: 3

Context: ...    segment_ids = torch.unique(segmentation)      run_length_encodings = []     for idx in segment_ids:         mask = t...

[View in documentation](image_processing_oneformer.py_docs.md)

### `scores_per_image`

Occurrences: 9

Context: ...peat(num_queries, 1).flatten(0, 1)              # scores_per_image, topk_indices = scores.flatten(0, 1).topk(self.nu...

[View in documentation](image_processing_oneformer.py_docs.md)

### `segment_id`

Occurrences: 11

Context: ...s background and 1 denotes the target             segment_id or class_id.     Returns:         `List`: Run-len...

[View in documentation](image_processing_oneformer.py_docs.md)

### `segment_ids`

Occurrences: 2

Context: ...gth encoding of a segment / class id.     """     segment_ids = torch.unique(segmentation)      run_length_enco...

[View in documentation](image_processing_oneformer.py_docs.md)

### `segment_score`

Occurrences: 2

Context: ...entation[mask_k] = current_segment_id             segment_score = round(pred_scores[k].item(), 6)             seg...

[View in documentation](image_processing_oneformer.py_docs.md)

### `segmentation_map`

Occurrences: 26

Context: ...def convert_segmentation_map_to_binary_masks(     segmentation_map: np.ndarray,     instance_id_to_semantic_id: Opti...

[View in documentation](image_processing_oneformer.py_docs.md)

### `segmentation_maps`

Occurrences: 23

Context: ...     def __call__(self, images, task_inputs=None, segmentation_maps=None, **kwargs) -> BatchFeature:         return s...

[View in documentation](image_processing_oneformer.py_docs.md)

### `segments_info`

Occurrences: 6

Context: ...rresponding `target_sizes` entry.             - **segments_info** -- A dictionary that contains additional inform...

[View in documentation](image_processing_oneformer.py_docs.md)

### `sem_seg_head`

Occurrences: 1

Context: ...mask_pred = mask_pred.unsqueeze(1).repeat(1, self.sem_seg_head.num_classes, 1).flatten(0, 1)             mask_pr...

[View in documentation](image_processing_oneformer.py_docs.md)

### `semantic_map`

Occurrences: 2

Context: ...n_corners=False                 )                 semantic_map = resized_logits[0].argmax(dim=0)                ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `semantic_segmentation`

Occurrences: 7

Context: ...ion of the logits"                 )              semantic_segmentation = []             for idx in range(batch_size):   ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `shortest_edge`

Occurrences: 4

Context: ...)          size = size if size is not None else {"shortest_edge": 800, "longest_edge": self._max_size}         si...

[View in documentation](image_processing_oneformer.py_docs.md)

### `should_fuse`

Occurrences: 3

Context: ...       pred_class = pred_labels[k].item()         should_fuse = pred_class in label_ids_to_fuse          # Chec...

[View in documentation](image_processing_oneformer.py_docs.md)

### `size`

Occurrences: 80

Context: ... for segmentation, determining the output layer's size.     ignore_index (`int`, *optional*):         La...

[View in documentation](image_processing_oneformer.py_docs.md)

### `stuff_memory_list`

Occurrences: 4

Context: ...      # Keep track of instances of each class     stuff_memory_list: dict[str, int] = {}     for k in range(pred_labe...

[View in documentation](image_processing_oneformer.py_docs.md)

### `target_size`

Occurrences: 12

Context: ...label_ids_to_fuse: Optional[set[int]] = None,     target_size: Optional[tuple[int, int]] = None, ):     height ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `target_sizes`

Occurrences: 23

Context: ...ess_semantic_segmentation(         self, outputs, target_sizes: Optional[list[tuple[int, int]]] = None     ) -> ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `task_input`

Occurrences: 2

Context: ...  encoded_inputs["task_inputs"] = [f"the task is {task_input}" for task_input in task_inputs]          return ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `task_inputs`

Occurrences: 13

Context: ...del_input_names = ["pixel_values", "pixel_mask", "task_inputs"]     valid_kwargs = OneFormerImageProcessorKwarg...

[View in documentation](image_processing_oneformer.py_docs.md)

### `task_type`

Occurrences: 5

Context: ...mentation(         self,         outputs,         task_type: str = "instance",         is_demo: bool = True, ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...] = masks          return BatchFeature(data=data, tensor_type=return_tensors)      def get_semantic_annotations...

[View in documentation](image_processing_oneformer.py_docs.md)

### `text_inputs`

Occurrences: 5

Context: ...s[i][j]` if `class_labels[i][j]`.             - **text_inputs** -- Optional list of text string entries to be f...

[View in documentation](image_processing_oneformer.py_docs.md)

### `thing_ids`

Occurrences: 7

Context: ...info):     metadata = {}     class_names = []     thing_ids = []     for key, info in class_info.items():    ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 2

Context: ...image_size,     pad,     rescale,     resize,     to_channel_dimension_format, ) from ...image_utils import (     ChannelDimens...

[View in documentation](image_processing_oneformer.py_docs.md)

### `to_dict`

Occurrences: 3

Context: ...ge_processing_maskformer.MaskFormerImageProcessor.to_dict     def to_dict(self) -> dict[str, Any]:         ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `to_keep`

Occurrences: 4

Context: ...cores and labels must have the same shape!")      to_keep = labels.ne(num_labels) & (scores > object_mask_t...

[View in documentation](image_processing_oneformer.py_docs.md)

### `to_numpy_array`

Occurrences: 4

Context: ...s_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_oneformer.py_docs.md)

### `topk_indices`

Occurrences: 6

Context: ...1).flatten(0, 1)              # scores_per_image, topk_indices = scores.flatten(0, 1).topk(self.num_queries, sor...

[View in documentation](image_processing_oneformer.py_docs.md)

### `torch`

Occurrences: 32

Context: ...r(__name__)   if is_torch_available():     import torch     from torch import nn   class OneFormerImagePr...

[View in documentation](image_processing_oneformer.py_docs.md)

### `transformers.models.detr.image_processing_detr.DetrImageProcessor.rescale`

Occurrences: 1

Context: ...        )         return image      # Copied from transformers.models.detr.image_processing_detr.DetrImageProcessor.rescale     def rescale(         self,         image: np....

[View in documentation](image_processing_oneformer.py_docs.md)

### `transformers.models.detr.image_processing_detr.binary_mask_to_rle`

Occurrences: 1

Context: ...:input_width] = 1     return mask   # Copied from transformers.models.detr.image_processing_detr.binary_mask_to_rle def binary_mask_to_rle(mask):     """     Convert...

[View in documentation](image_processing_oneformer.py_docs.md)

### `transformers.models.detr.image_processing_detr.check_segment_validity`

Occurrences: 1

Context: ... scores[to_keep], labels[to_keep]   # Copied from transformers.models.detr.image_processing_detr.check_segment_validity def check_segment_validity(mask_labels, mask_prob...

[View in documentation](image_processing_oneformer.py_docs.md)

### `transformers.models.detr.image_processing_detr.compute_segments`

Occurrences: 1

Context: ...e      return mask_exists, mask_k   # Copied from transformers.models.detr.image_processing_detr.compute_segments def compute_segments(     mask_probs,     pred_sc...

[View in documentation](image_processing_oneformer.py_docs.md)

### `transformers.models.detr.image_processing_detr.convert_segmentation_to_rle`

Occurrences: 1

Context: ...= runs[::2]     return list(runs)   # Copied from transformers.models.detr.image_processing_detr.convert_segmentation_to_rle def convert_segmentation_to_rle(segmentation):   ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `transformers.models.detr.image_processing_detr.get_max_height_width`

Occurrences: 1

Context: ..._i) for values_i in zip(*values)]   # Copied from transformers.models.detr.image_processing_detr.get_max_height_width def get_max_height_width(     images: list[np.nda...

[View in documentation](image_processing_oneformer.py_docs.md)

### `transformers.models.detr.image_processing_detr.make_pixel_mask`

Occurrences: 1

Context: ...   return (max_height, max_width)   # Copied from transformers.models.detr.image_processing_detr.make_pixel_mask def make_pixel_mask(     image: np.ndarray, outpu...

[View in documentation](image_processing_oneformer.py_docs.md)

### `transformers.models.detr.image_processing_detr.max_across_indices`

Occurrences: 1

Context: ...l[int]     do_reduce_labels: bool   # Copied from transformers.models.detr.image_processing_detr.max_across_indices def max_across_indices(values: Iterable[Any]) -> ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `transformers.models.detr.image_processing_detr.remove_low_and_no_objects`

Occurrences: 1

Context: ...      return run_length_encodings   # Copied from transformers.models.detr.image_processing_detr.remove_low_and_no_objects def remove_low_and_no_objects(masks, scores, labe...

[View in documentation](image_processing_oneformer.py_docs.md)

### `transformers.models.maskformer.image_processing_maskformer.MaskFormerImageProcessor.convert_segmentation_map_to_binary_masks`

Occurrences: 1

Context: ...data_format=input_data_format)      # Copied from transformers.models.maskformer.image_processing_maskformer.MaskFormerImageProcessor.convert_segmentation_map_to_binary_masks     def convert_segmentation_map_to_binary_masks(...

[View in documentation](image_processing_oneformer.py_docs.md)

### `transformers.models.maskformer.image_processing_maskformer.MaskFormerImageProcessor.post_process_panoptic_segmentation`

Occurrences: 1

Context: ...ments})         return results      # Copied from transformers.models.maskformer.image_processing_maskformer.MaskFormerImageProcessor.post_process_panoptic_segmentation     def post_process_panoptic_segmentation(      ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `transformers.models.maskformer.image_processing_maskformer.MaskFormerImageProcessor.post_process_semantic_segmentation`

Occurrences: 1

Context: ...         return encoded_inputs      # Copied from transformers.models.maskformer.image_processing_maskformer.MaskFormerImageProcessor.post_process_semantic_segmentation     def post_process_semantic_segmentation(      ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `transformers.models.maskformer.image_processing_maskformer.MaskFormerImageProcessor.to_dict`

Occurrences: 1

Context: ...  self.num_labels = num_labels      # Copied from transformers.models.maskformer.image_processing_maskformer.MaskFormerImageProcessor.to_dict     def to_dict(self) -> dict[str, Any]:         ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `transformers.models.maskformer.image_processing_maskformer.convert_segmentation_map_to_binary_masks`

Occurrences: 1

Context: ...    return segmentation, segments   # Copied from transformers.models.maskformer.image_processing_maskformer.convert_segmentation_map_to_binary_masks def convert_segmentation_map_to_binary_masks(    ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `transformers.models.vilt.image_processing_vilt.ViltImageProcessor._pad_image`

Occurrences: 1

Context: ...         return encoded_inputs      # Copied from transformers.models.vilt.image_processing_vilt.ViltImageProcessor._pad_image     def _pad_image(         self,         image: ...

[View in documentation](image_processing_oneformer.py_docs.md)

### `transformers.models.vilt.image_processing_vilt.ViltImageProcessor.pad`

Occurrences: 1

Context: ... )         return padded_image      # Copied from transformers.models.vilt.image_processing_vilt.ViltImageProcessor.pad     def pad(         self,         images: list[n...

[View in documentation](image_processing_oneformer.py_docs.md)

### `typing`

Occurrences: 1

Context: ...port os from collections.abc import Iterable from typing import Any, Optional, Union  import numpy as np f...

[View in documentation](image_processing_oneformer.py_docs.md)

### `valid_images`

Occurrences: 3

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...pro...

[View in documentation](image_processing_oneformer.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...["pixel_values", "pixel_mask", "task_inputs"]     valid_kwargs = OneFormerImageProcessorKwargs      @filter_out_...

[View in documentation](image_processing_oneformer.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_oneformer.py_docs.md)

### `values_i`

Occurrences: 2

Context: ...of an iterable of values.     """     return [max(values_i) for values_i in zip(*values)]   # Copied from tr...

[View in documentation](image_processing_oneformer.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...le and is_scaled_image(image):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_oneformer.py_docs.md)

### `was_fused`

Occurrences: 3

Context: ...     "label_id": pred_class,                     "was_fused": should_fuse,                     "score": segme...

[View in documentation](image_processing_oneformer.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ..._type == "panoptic":                 keep = torch.zeros_like(scores_per_image).bool()                 for j, l...

[View in documentation](image_processing_oneformer.py_docs.md)

