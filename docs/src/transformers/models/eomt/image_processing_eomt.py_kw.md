# Keywords: image_processing_eomt.py

**File**: `src/transformers/models/eomt/image_processing_eomt.py`
**Keywords extracted**: 177

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 3

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transf...

[View in documentation](image_processing_eomt.py_docs.md)

### `BatchFeature`

Occurrences: 5

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import ( ...

[View in documentation](image_processing_eomt.py_docs.md)

### `ChannelDimension`

Occurrences: 17

Context: ...d,     resize, ) from ...image_utils import (     ChannelDimension,     ImageInput,     PILImageResampling,     get_...

[View in documentation](image_processing_eomt.py_docs.md)

### `EomtImageProcessor`

Occurrences: 2

Context: ...t      return target_height, target_width   class EomtImageProcessor(BaseImageProcessor):     r"""     Constructs a Eo...

[View in documentation](image_processing_eomt.py_docs.md)

### `EomtImageProcessorKwargs`

Occurrences: 1

Context: ...torch     import torch.nn.functional as F   class EomtImageProcessorKwargs(ImagesKwargs, total=False):     """     do_split_...

[View in documentation](image_processing_eomt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...025 Mobile Perception Systems Lab at TU/e and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_eomt.py_docs.md)

### `ImageInput`

Occurrences: 12

Context: ......image_utils import (     ChannelDimension,     ImageInput,     PILImageResampling,     get_image_size,     ...

[View in documentation](image_processing_eomt.py_docs.md)

### `ImageNet`

Occurrences: 2

Context: ... be used when normalizing images. Defaults to the ImageNet mean.         image_std (`int`, *optional*, defau...

[View in documentation](image_processing_eomt.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...cess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import (     IMAGENET_DEFAULT_MEAN,...

[View in documentation](image_processing_eomt.py_docs.md)

### `NumPy`

Occurrences: 1

Context: ...           If set, will return tensors instead of NumPy arrays. If set to `'pt'`, return PyTorch `torch.T...

[View in documentation](image_processing_eomt.py_docs.md)

### `Optional`

Occurrences: 54

Context: ...lass for EoMT."""  import math from typing import Optional, Union  import numpy as np  from ...image_process...

[View in documentation](image_processing_eomt.py_docs.md)

### `PaddingMode`

Occurrences: 2

Context: ...t_size_dict from ...image_transforms import (     PaddingMode,     get_size_with_aspect_ratio,     pad,     res...

[View in documentation](image_processing_eomt.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...instead of NumPy arrays. If set to `'pt'`, return PyTorch `torch.Tensor`                 objects.          ...

[View in documentation](image_processing_eomt.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ...GENET_DEFAULT_MEAN,     IMAGENET_DEFAULT_STD,     TensorType,     filter_out_non_signature_kwargs,     is_torc...

[View in documentation](image_processing_eomt.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ... used to binarize the masks.     Raises:         `ValueError`: Raised when the first dimension doesn't match i...

[View in documentation](image_processing_eomt.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...    model_input_names = ["pixel_values"]      def __init__(         self,         do_resize: bool = True,   ...

[View in documentation](image_processing_eomt.py_docs.md)

### `_pad`

Occurrences: 3

Context: ...)          return patches, patch_offsets      def _pad(self, image: ImageInput, size: dict) -> np.ndarra...

[View in documentation](image_processing_eomt.py_docs.md)

### `_preprocess_images`

Occurrences: 2

Context: ..._values=0.0)         return padded_image      def _preprocess_images(         self,         images: ImageInput,       ...

[View in documentation](image_processing_eomt.py_docs.md)

### `_preprocess_mask`

Occurrences: 2

Context: ... ]          return images, patch_offsets      def _preprocess_mask(         self,         segmentation_map: ImageInp...

[View in documentation](image_processing_eomt.py_docs.md)

### `_split_image`

Occurrences: 2

Context: ...*kwargs,         )          return image      def _split_image(self, image: ImageInput, size: dict, image_index:...

[View in documentation](image_processing_eomt.py_docs.md)

### `added_channel_dim`

Occurrences: 3

Context: ...       if segmentation_map.ndim == 2:             added_channel_dim = True             segmentation_map = segmentatio...

[View in documentation](image_processing_eomt.py_docs.md)

### `aggregated_logits`

Occurrences: 5

Context: ...um_classes = segmentation_logits.shape[1]         aggregated_logits = []         patch_counts = []          for image...

[View in documentation](image_processing_eomt.py_docs.md)

### `align_corners`

Occurrences: 2

Context: ...                 mode="bilinear",                 align_corners=False,             )[0]              reconstructe...

[View in documentation](image_processing_eomt.py_docs.md)

### `all_labels`

Occurrences: 9

Context: ...ue ids (class or instance ids based on input)     all_labels = np.unique(segmentation_map)      # Drop backgro...

[View in documentation](image_processing_eomt.py_docs.md)

### `area_ratio`

Occurrences: 2

Context: ... final_mask_area > 0      if mask_exists:         area_ratio = mask_k_area / original_area         if not area...

[View in documentation](image_processing_eomt.py_docs.md)

### `averaged_logits`

Occurrences: 2

Context: ...ip(aggregated_logits, patch_counts)):             averaged_logits = logit_sum / count.clamp(min=1)             resi...

[View in documentation](image_processing_eomt.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ...queries_logits = outputs.masks_queries_logits  # [batch_size, num_queries, height, width]         class_querie...

[View in documentation](image_processing_eomt.py_docs.md)

### `binary_masks`

Occurrences: 6

Context: ...nerate a binary mask for each object instance     binary_masks = [(segmentation_map == i) for i in all_labels]  ...

[View in documentation](image_processing_eomt.py_docs.md)

### `channels_first`

Occurrences: 1

Context: ...     Channel format of the output image. Either `"channels_first"` or `"channels_last"`.             input_data_fo...

[View in documentation](image_processing_eomt.py_docs.md)

### `channels_last`

Occurrences: 1

Context: ... the output image. Either `"channels_first"` or `"channels_last"`.             input_data_format (`ChannelDimensi...

[View in documentation](image_processing_eomt.py_docs.md)

### `check_segment_validity`

Occurrences: 2

Context: ...[to_keep], scores[to_keep], labels[to_keep]   def check_segment_validity(mask_labels, mask_probs, k, mask_threshold=0.5, o...

[View in documentation](image_processing_eomt.py_docs.md)

### `class_id`

Occurrences: 3

Context: ...0])          for label in all_labels:             class_id = instance_id_to_semantic_id[label + 1 if ignore_...

[View in documentation](image_processing_eomt.py_docs.md)

### `class_labels`

Occurrences: 7

Context: ...0],[0,0,1,0],[0,0,0,1]]` (four binary masks) and `class_labels = [2,6,7,9]`, the labels for         each mask.  ...

[View in documentation](image_processing_eomt.py_docs.md)

### `class_queries_logits`

Occurrences: 13

Context: ... [batch_size, num_queries, height, width]         class_queries_logits = outputs.class_queries_logits  # [batch_size, nu...

[View in documentation](image_processing_eomt.py_docs.md)

### `compute_segments`

Occurrences: 2

Context: ...= False      return mask_exists, final_mask   def compute_segments(     mask_probs,     pred_scores,     pred_labels...

[View in documentation](image_processing_eomt.py_docs.md)

### `constant_values`

Occurrences: 1

Context: ...mage, padding=padding, mode=PaddingMode.CONSTANT, constant_values=0.0)         return padded_image      def _prepro...

[View in documentation](image_processing_eomt.py_docs.md)

### `convert_segmentation_map_to_binary_masks`

Occurrences: 3

Context: ...ers.models.maskformer.image_processing_maskformer.convert_segmentation_map_to_binary_masks def convert_segmentation_map_to_binary_masks(    ...

[View in documentation](image_processing_eomt.py_docs.md)

### `cropped_logits`

Occurrences: 2

Context: ...], size["longest_edge"]             )             cropped_logits = segmentation_logits[idx][:, :target_height, :ta...

[View in documentation](image_processing_eomt.py_docs.md)

### `current_segment_id`

Occurrences: 9

Context: ...      # Keep track of instances of each class     current_segment_id = 0     stuff_memory_list: dict[str, int] = {}   ...

[View in documentation](image_processing_eomt.py_docs.md)

### `data_format`

Occurrences: 17

Context: ...Resampling = PILImageResampling.BILINEAR,         data_format=None,         input_data_format: Optional[Union[s...

[View in documentation](image_processing_eomt.py_docs.md)

### `default_to_square`

Occurrences: 2

Context: ...st_edge": 640}         size = get_size_dict(size, default_to_square=False)          self.do_resize = do_resize       ...

[View in documentation](image_processing_eomt.py_docs.md)

### `do_normalize`

Occurrences: 17

Context: ... effect if `do_rescale` is set to `True`.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_eomt.py_docs.md)

### `do_pad`

Occurrences: 18

Context: ...images will be padded to the target size.         do_pad (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](image_processing_eomt.py_docs.md)

### `do_rescale`

Occurrences: 18

Context: ...`do_resize` is set             to `True`.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_eomt.py_docs.md)

### `do_resize`

Occurrences: 23

Context: ...ation regarding those methods.      Args:         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_eomt.py_docs.md)

### `do_split_image`

Occurrences: 18

Context: ...sorKwargs(ImagesKwargs, total=False):     """     do_split_image (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](image_processing_eomt.py_docs.md)

### `encode_inputs`

Occurrences: 2

Context: ...maps             ]          encoded_inputs = self.encode_inputs(             pixel_values_list,             segme...

[View in documentation](image_processing_eomt.py_docs.md)

### `encoded_inputs`

Occurrences: 7

Context: ...n_map in segmentation_maps             ]          encoded_inputs = self.encode_inputs(             pixel_values_li...

[View in documentation](image_processing_eomt.py_docs.md)

### `expected_ndims`

Occurrences: 1

Context: ...aps = make_flat_list_of_images(segmentation_maps, expected_ndims=2)             segmentation_maps = [to_numpy_arra...

[View in documentation](image_processing_eomt.py_docs.md)

### `fetch_images`

Occurrences: 1

Context: ...one else self.ignore_index          images = self.fetch_images(images)         images = make_flat_list_of_images...

[View in documentation](image_processing_eomt.py_docs.md)

### `file_utils`

Occurrences: 1

Context: ...arately.              return_tensors (`str` or [`~file_utils.TensorType`], *optional*):                 If set...

[View in documentation](image_processing_eomt.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 3

Context: ...AN,     IMAGENET_DEFAULT_STD,     TensorType,     filter_out_non_signature_kwargs,     is_torch_available,     logging, )   logger ...

[View in documentation](image_processing_eomt.py_docs.md)

### `final_mask`

Occurrences: 6

Context: ...hold     original_area = original_mask.sum()      final_mask = mask_k & original_mask     final_mask_area = fi...

[View in documentation](image_processing_eomt.py_docs.md)

### `final_mask_area`

Occurrences: 2

Context: ...um()      final_mask = mask_k & original_mask     final_mask_area = final_mask.sum()      mask_exists = mask_k_area...

[View in documentation](image_processing_eomt.py_docs.md)

### `from_numpy`

Occurrences: 3

Context: ... segmentation_map.squeeze(0)         return torch.from_numpy(segmentation_map)      @filter_out_non_signature_...

[View in documentation](image_processing_eomt.py_docs.md)

### `get_image_size`

Occurrences: 4

Context: ...sion,     ImageInput,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     make_fla...

[View in documentation](image_processing_eomt.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...orch_available,     logging, )   logger = logging.get_logger(__name__)  if is_torch_available():     import to...

[View in documentation](image_processing_eomt.py_docs.md)

### `get_size_dict`

Occurrences: 3

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     PaddingMode...

[View in documentation](image_processing_eomt.py_docs.md)

### `get_size_with_aspect_ratio`

Occurrences: 4

Context: ......image_transforms import (     PaddingMode,     get_size_with_aspect_ratio,     pad,     resize, ) from ...image_utils impor...

[View in documentation](image_processing_eomt.py_docs.md)

### `get_target_size`

Occurrences: 5

Context: ...t_id += 1     return segmentation, segments   def get_target_size(size_dict: dict[str, int]) -> tuple[int, int]:   ...

[View in documentation](image_processing_eomt.py_docs.md)

### `ignore_index`

Occurrences: 30

Context: ...put images will be padded to the target size.     ignore_index (`int`, *optional*):         Label to be assigned...

[View in documentation](image_processing_eomt.py_docs.md)

### `image_idx`

Occurrences: 7

Context: ...nto full-sized logit maps         for patch_idx, (image_idx, patch_start, patch_end) in enumerate(patch_offse...

[View in documentation](image_processing_eomt.py_docs.md)

### `image_index`

Occurrences: 3

Context: ..._split_image(self, image: ImageInput, size: dict, image_index: int) -> tuple[list, list]:         """Slices an ...

[View in documentation](image_processing_eomt.py_docs.md)

### `image_mean`

Occurrences: 18

Context: ...plied to the bottom and right with zeros.         image_mean (`int`, *optional*, defaults to `[0.485, 0.456, 0...

[View in documentation](image_processing_eomt.py_docs.md)

### `image_processing_maskformer`

Occurrences: 1

Context: ...]   # Adapted from transformers.models.maskformer.image_processing_maskformer.convert_segmentation_map_to_binary_masks def conv...

[View in documentation](image_processing_eomt.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size...

[View in documentation](image_processing_eomt.py_docs.md)

### `image_size`

Occurrences: 8

Context: ...rovided, it will be inferred.         """         image_size = get_image_size(image)         output_size = get...

[View in documentation](image_processing_eomt.py_docs.md)

### `image_std`

Occurrences: 18

Context: ...ng images. Defaults to the ImageNet mean.         image_std (`int`, *optional*, defaults to `[0.229, 0.224, 0...

[View in documentation](image_processing_eomt.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     PaddingMode,     get_size_with_aspec...

[View in documentation](image_processing_eomt.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...with_aspect_ratio,     pad,     resize, ) from ...image_utils import (     ChannelDimension,     ImageInput,   ...

[View in documentation](image_processing_eomt.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 3

Context: ...,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_eomt.py_docs.md)

### `input_data_format`

Occurrences: 26

Context: ...pling.BILINEAR,         data_format=None,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_eomt.py_docs.md)

### `instance_id`

Occurrences: 3

Context: ...nce_id_to_semantic_id, list):                     instance_id = instance_id_to_semantic_id[idx]                ...

[View in documentation](image_processing_eomt.py_docs.md)

### `instance_id_to_semantic_id`

Occurrences: 11

Context: ...nary_masks(     segmentation_map: np.ndarray,     instance_id_to_semantic_id: Optional[dict[int, int]] = None,     ignore_inde...

[View in documentation](image_processing_eomt.py_docs.md)

### `instance_maps`

Occurrences: 2

Context: ...(target_sizes[i], device=device) - 1              instance_maps, segments = [], []             current_segment_id...

[View in documentation](image_processing_eomt.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...sorType,     filter_out_non_signature_kwargs,     is_torch_available,     logging, )   logger = logging.get_logger(__n...

[View in documentation](image_processing_eomt.py_docs.md)

### `label_id`

Occurrences: 2

Context: ...       "id": current_segment_id,                 "label_id": pred_class,                 "score": segment_sc...

[View in documentation](image_processing_eomt.py_docs.md)

### `labels`

Occurrences: 21

Context: ...f instance_id_to_semantic_id is not None:         labels = np.zeros(all_labels.shape[0])          for labe...

[View in documentation](image_processing_eomt.py_docs.md)

### `logit_sum`

Occurrences: 2

Context: ...      reconstructed_logits = []         for idx, (logit_sum, count) in enumerate(zip(aggregated_logits, patch...

[View in documentation](image_processing_eomt.py_docs.md)

### `longer_side`

Occurrences: 3

Context: ...      patch_size = size["shortest_edge"]          longer_side = max(image_size)         num_patches = math.ceil...

[View in documentation](image_processing_eomt.py_docs.md)

### `longest_edge`

Occurrences: 6

Context: ...shortest_edge"]     target_width = size_dict.get("longest_edge") or target_height      return target_height, tar...

[View in documentation](image_processing_eomt.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 3

Context: ...age_size,     infer_channel_dimension_format,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_eomt.py_docs.md)

### `mask_class`

Occurrences: 2

Context: ...      mask_pred = mask_probs_batch[i]             mask_class = class_queries_logits[i]              # Remove t...

[View in documentation](image_processing_eomt.py_docs.md)

### `mask_exists`

Occurrences: 6

Context: ..._mask     final_mask_area = final_mask.sum()      mask_exists = mask_k_area > 0 and original_area > 0 and final...

[View in documentation](image_processing_eomt.py_docs.md)

### `mask_k`

Occurrences: 3

Context: ...   # Get the mask associated with the k class     mask_k = mask_labels == k     mask_k_area = mask_k.sum()...

[View in documentation](image_processing_eomt.py_docs.md)

### `mask_k_area`

Occurrences: 3

Context: ...ith the k class     mask_k = mask_labels == k     mask_k_area = mask_k.sum()      # Compute the area of all the...

[View in documentation](image_processing_eomt.py_docs.md)

### `mask_labels`

Occurrences: 12

Context: ...ep], labels[to_keep]   def check_segment_validity(mask_labels, mask_probs, k, mask_threshold=0.5, overlap_mask_...

[View in documentation](image_processing_eomt.py_docs.md)

### `mask_pred`

Occurrences: 3

Context: ...          for i in range(batch_size):             mask_pred = mask_probs_batch[i]             mask_class = cl...

[View in documentation](image_processing_eomt.py_docs.md)

### `mask_probs`

Occurrences: 15

Context: ...o_keep]   def check_segment_validity(mask_labels, mask_probs, k, mask_threshold=0.5, overlap_mask_area_thresho...

[View in documentation](image_processing_eomt.py_docs.md)

### `mask_probs_batch`

Occurrences: 4

Context: ...,             mode="bilinear",         )          mask_probs_batch = self.unpad_image(masks_queries_logits, target_s...

[View in documentation](image_processing_eomt.py_docs.md)

### `mask_scores`

Occurrences: 2

Context: ...        # Calculate average mask prob             mask_scores = (mask_pred.sigmoid().flatten(1) * pred_masks.fl...

[View in documentation](image_processing_eomt.py_docs.md)

### `mask_threshold`

Occurrences: 7

Context: ...heck_segment_validity(mask_labels, mask_probs, k, mask_threshold=0.5, overlap_mask_area_threshold=0.8):     # Get ...

[View in documentation](image_processing_eomt.py_docs.md)

### `masks_classes`

Occurrences: 2

Context: ...     # Remove the null class `[..., :-1]`         masks_classes = class_queries_logits.softmax(dim=-1)[..., :-1] ...

[View in documentation](image_processing_eomt.py_docs.md)

### `masks_probs`

Occurrences: 2

Context: ..._queries_logits.softmax(dim=-1)[..., :-1]         masks_probs = masks_queries_logits.sigmoid()  # [batch_size, ...

[View in documentation](image_processing_eomt.py_docs.md)

### `masks_queries_logits`

Occurrences: 16

Context: ... size if size is not None else self.size          masks_queries_logits = outputs.masks_queries_logits  # [batch_size, nu...

[View in documentation](image_processing_eomt.py_docs.md)

### `math`

Occurrences: 2

Context: ...se. """Image processor class for EoMT."""  import math from typing import Optional, Union  import numpy ...

[View in documentation](image_processing_eomt.py_docs.md)

### `merge_image_patches`

Occurrences: 2

Context: ...ss_labels          return encoded_inputs      def merge_image_patches(         self,         segmentation_logits: torch...

[View in documentation](image_processing_eomt.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...r of labels in the segmentation map.     """      model_input_names = ["pixel_values"]      def __init__(         sel...

[View in documentation](image_processing_eomt.py_docs.md)

### `num_classes`

Occurrences: 6

Context: ...                 A tensor of shape `(num_patches, num_classes, patch_height, patch_width)` representing predict...

[View in documentation](image_processing_eomt.py_docs.md)

### `num_labels`

Occurrences: 8

Context: ...cts(masks, scores, labels, object_mask_threshold, num_labels):     """     Binarize the given masks using `obj...

[View in documentation](image_processing_eomt.py_docs.md)

### `num_patches`

Occurrences: 6

Context: ..."]          longer_side = max(image_size)         num_patches = math.ceil(longer_side / patch_size)         tot...

[View in documentation](image_processing_eomt.py_docs.md)

### `num_queries`

Occurrences: 10

Context: ...(`torch.Tensor`):             A tensor of shape `(num_queries, height, width)`.         scores (`torch.Tensor`)...

[View in documentation](image_processing_eomt.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...t math from typing import Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_eomt.py_docs.md)

### `object_mask_threshold`

Occurrences: 5

Context: ... remove_low_and_no_objects(masks, scores, labels, object_mask_threshold, num_labels):     """     Binarize the given mask...

[View in documentation](image_processing_eomt.py_docs.md)

### `original_area`

Occurrences: 3

Context: ...iginal_mask = mask_probs[k] >= mask_threshold     original_area = original_mask.sum()      final_mask = mask_k & ...

[View in documentation](image_processing_eomt.py_docs.md)

### `original_mask`

Occurrences: 3

Context: ... Compute the area of all the stuff in query k     original_mask = mask_probs[k] >= mask_threshold     original_ar...

[View in documentation](image_processing_eomt.py_docs.md)

### `original_size`

Occurrences: 3

Context: ...""          resized_logits = []          for idx, original_size in enumerate(target_sizes):             target_he...

[View in documentation](image_processing_eomt.py_docs.md)

### `output_logits`

Occurrences: 2

Context: ...hw -> bchw", masks_classes, masks_probs)          output_logits = self.merge_image_patches(segmentation_logits, p...

[View in documentation](image_processing_eomt.py_docs.md)

### `output_size`

Occurrences: 8

Context: ...       image_size = get_image_size(image)         output_size = get_size_with_aspect_ratio(image_size, size["sh...

[View in documentation](image_processing_eomt.py_docs.md)

### `overlap_mask_area_threshold`

Occurrences: 7

Context: ...y(mask_labels, mask_probs, k, mask_threshold=0.5, overlap_mask_area_threshold=0.8):     # Get the mask associated with the k cl...

[View in documentation](image_processing_eomt.py_docs.md)

### `overlap_per_patch`

Occurrences: 2

Context: ... = num_patches * patch_size - longer_side         overlap_per_patch = total_overlap / (num_patches - 1) if num_patche...

[View in documentation](image_processing_eomt.py_docs.md)

### `pad_h`

Occurrences: 2

Context: ...ght, target_width = get_target_size(size)         pad_h = max(0, target_height - height)         pad_w = ...

[View in documentation](image_processing_eomt.py_docs.md)

### `pad_w`

Occurrences: 2

Context: ...   pad_h = max(0, target_height - height)         pad_w = max(0, target_width - width)          padding =...

[View in documentation](image_processing_eomt.py_docs.md)

### `padded_image`

Occurrences: 2

Context: ...ast; default padding format is compatible         padded_image = pad(image=image, padding=padding, mode=PaddingM...

[View in documentation](image_processing_eomt.py_docs.md)

### `patch`

Occurrences: 10

Context: ...Whether to pad the image. If `True`, will pad the patch dimension of the images in the batch to the large...

[View in documentation](image_processing_eomt.py_docs.md)

### `patch_counts`

Occurrences: 5

Context: ...s.shape[1]         aggregated_logits = []         patch_counts = []          for image_size in target_sizes:    ...

[View in documentation](image_processing_eomt.py_docs.md)

### `patch_end`

Occurrences: 5

Context: ...s         for patch_idx, (image_idx, patch_start, patch_end) in enumerate(patch_offsets):             if targ...

[View in documentation](image_processing_eomt.py_docs.md)

### `patch_height`

Occurrences: 1

Context: ...    A tensor of shape `(num_patches, num_classes, patch_height, patch_width)` representing predicted logits     ...

[View in documentation](image_processing_eomt.py_docs.md)

### `patch_idx`

Occurrences: 3

Context: ...tches back into full-sized logit maps         for patch_idx, (image_idx, patch_start, patch_end) in enumerate...

[View in documentation](image_processing_eomt.py_docs.md)

### `patch_offsets`

Occurrences: 16

Context: ...s for semantic segmentation."""          patches, patch_offsets = [], []          image_size = get_image_size(ima...

[View in documentation](image_processing_eomt.py_docs.md)

### `patch_size`

Occurrences: 5

Context: ...       image_size = get_image_size(image)         patch_size = size["shortest_edge"]          longer_side = ma...

[View in documentation](image_processing_eomt.py_docs.md)

### `patch_start`

Occurrences: 5

Context: ...zed logit maps         for patch_idx, (image_idx, patch_start, patch_end) in enumerate(patch_offsets):         ...

[View in documentation](image_processing_eomt.py_docs.md)

### `patch_width`

Occurrences: 1

Context: ...f shape `(num_patches, num_classes, patch_height, patch_width)` representing predicted logits                 f...

[View in documentation](image_processing_eomt.py_docs.md)

### `pixel_mask`

Occurrences: 1

Context: ...gest image in a batch and create a corresponding `pixel_mask`.          EoMT addresses semantic segmentation w...

[View in documentation](image_processing_eomt.py_docs.md)

### `pixel_values`

Occurrences: 5

Context: ...mentation map.     """      model_input_names = ["pixel_values"]      def __init__(         self,         do_res...

[View in documentation](image_processing_eomt.py_docs.md)

### `pixel_values_list`

Occurrences: 8

Context: ...            resample=resample,         )          pixel_values_list, patch_offsets = self._preprocess_images(        ...

[View in documentation](image_processing_eomt.py_docs.md)

### `post_process_instance_segmentation`

Occurrences: 1

Context: ...s      @filter_out_non_signature_kwargs()     def post_process_instance_segmentation(         self,         outputs,         target_si...

[View in documentation](image_processing_eomt.py_docs.md)

### `post_process_panoptic_segmentation`

Occurrences: 1

Context: ...t in output_logits]         return preds      def post_process_panoptic_segmentation(         self,         outputs,         target_si...

[View in documentation](image_processing_eomt.py_docs.md)

### `post_process_semantic_segmentation`

Occurrences: 1

Context: ...ed_logits)         return resized_logits      def post_process_semantic_segmentation(         self,         outputs,         target_si...

[View in documentation](image_processing_eomt.py_docs.md)

### `pred_class`

Occurrences: 6

Context: ...    for k in range(pred_labels.shape[0]):         pred_class = pred_labels[k].item()          # Check if mask ...

[View in documentation](image_processing_eomt.py_docs.md)

### `pred_classes`

Occurrences: 2

Context: ...e the null class `[..., :-1]`             scores, pred_classes = mask_class.softmax(dim=-1)[..., :-1].max(-1)   ...

[View in documentation](image_processing_eomt.py_docs.md)

### `pred_labels`

Occurrences: 6

Context: ...te_segments(     mask_probs,     pred_scores,     pred_labels,     stuff_classes,     mask_threshold: float = 0...

[View in documentation](image_processing_eomt.py_docs.md)

### `pred_labels_batch`

Occurrences: 2

Context: ...s, target_sizes, size)         pred_scores_batch, pred_labels_batch = class_queries_logits.softmax(dim=-1).max(-1)   ...

[View in documentation](image_processing_eomt.py_docs.md)

### `pred_masks`

Occurrences: 6

Context: ...ass.softmax(dim=-1)[..., :-1].max(-1)             pred_masks = (mask_pred > 0).float()              # Calculat...

[View in documentation](image_processing_eomt.py_docs.md)

### `pred_scores`

Occurrences: 8

Context: ..._mask   def compute_segments(     mask_probs,     pred_scores,     pred_labels,     stuff_classes,     mask_thr...

[View in documentation](image_processing_eomt.py_docs.md)

### `pred_scores_batch`

Occurrences: 2

Context: ...masks_queries_logits, target_sizes, size)         pred_scores_batch, pred_labels_batch = class_queries_logits.softmax...

[View in documentation](image_processing_eomt.py_docs.md)

### `preprocess`

Occurrences: 2

Context: ...)      @filter_out_non_signature_kwargs()     def preprocess(         self,         images: ImageInput,       ...

[View in documentation](image_processing_eomt.py_docs.md)

### `processed_images`

Occurrences: 3

Context: ...       for image in images             ]          processed_images, patch_offsets = [], []          if do_split_imag...

[View in documentation](image_processing_eomt.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ges,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import (     IM...

[View in documentation](image_processing_eomt.py_docs.md)

### `reconstructed_logits`

Occurrences: 3

Context: ... and resize logits to original image size         reconstructed_logits = []         for idx, (logit_sum, count) in enume...

[View in documentation](image_processing_eomt.py_docs.md)

### `remove_low_and_no_objects`

Occurrences: 2

Context: ...astype(np.float32), labels.astype(np.int64)   def remove_low_and_no_objects(masks, scores, labels, object_mask_threshold, num...

[View in documentation](image_processing_eomt.py_docs.md)

### `rescale_factor`

Occurrences: 18

Context: ...o rescale the input to a certain `scale`.         rescale_factor (`float`, *optional*, defaults to `1/ 255`):     ...

[View in documentation](image_processing_eomt.py_docs.md)

### `resize`

Occurrences: 10

Context: ...ode,     get_size_with_aspect_ratio,     pad,     resize, ) from ...image_utils import (     ChannelDimens...

[View in documentation](image_processing_eomt.py_docs.md)

### `resized_logits`

Occurrences: 5

Context: ...gits = logit_sum / count.clamp(min=1)             resized_logits = F.interpolate(                 averaged_logits[...

[View in documentation](image_processing_eomt.py_docs.md)

### `return_numpy`

Occurrences: 1

Context: ... input_data_format=input_data_format,             return_numpy=True,             **kwargs,         )          re...

[View in documentation](image_processing_eomt.py_docs.md)

### `return_tensors`

Occurrences: 6

Context: ...      ignore_index: Optional[int] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_eomt.py_docs.md)

### `segment_score`

Occurrences: 2

Context: ...entation[final_mask] = current_segment_id         segment_score = round(pred_scores[k].item(), 6)         segment...

[View in documentation](image_processing_eomt.py_docs.md)

### `segmentation_logits`

Occurrences: 11

Context: ...   def merge_image_patches(         self,         segmentation_logits: torch.Tensor,         patch_offsets: list[tuple[...

[View in documentation](image_processing_eomt.py_docs.md)

### `segmentation_map`

Occurrences: 25

Context: ...def convert_segmentation_map_to_binary_masks(     segmentation_map: np.ndarray,     instance_id_to_semantic_id: Opti...

[View in documentation](image_processing_eomt.py_docs.md)

### `segmentation_maps`

Occurrences: 16

Context: ...        self,         images: ImageInput,         segmentation_maps: Optional[Union[list[dict[int, int]], dict[int, i...

[View in documentation](image_processing_eomt.py_docs.md)

### `segments_info`

Occurrences: 3

Context: ...   results.append({"segmentation": segmentation, "segments_info": []})                 continue              segm...

[View in documentation](image_processing_eomt.py_docs.md)

### `shortest_edge`

Occurrences: 10

Context: ... images will be split into patches of size `size["shortest_edge"]` with an overlap between patches.         Other...

[View in documentation](image_processing_eomt.py_docs.md)

### `size`

Occurrences: 95

Context: ...       input images will be split into patches of size `size["shortest_edge"]` with an overlap between p...

[View in documentation](image_processing_eomt.py_docs.md)

### `size_dict`

Occurrences: 3

Context: ...turn segmentation, segments   def get_target_size(size_dict: dict[str, int]) -> tuple[int, int]:     """Retur...

[View in documentation](image_processing_eomt.py_docs.md)

### `stuff_classes`

Occurrences: 6

Context: ...mask_probs,     pred_scores,     pred_labels,     stuff_classes,     mask_threshold: float = 0.5,     overlap_mas...

[View in documentation](image_processing_eomt.py_docs.md)

### `stuff_memory_list`

Occurrences: 4

Context: ...nces of each class     current_segment_id = 0     stuff_memory_list: dict[str, int] = {}      for k in range(pred_lab...

[View in documentation](image_processing_eomt.py_docs.md)

### `target_height`

Occurrences: 7

Context: ...rns the height and width from a size dict."""     target_height = size_dict["shortest_edge"]     target_width = s...

[View in documentation](image_processing_eomt.py_docs.md)

### `target_size`

Occurrences: 6

Context: ...    overlap_mask_area_threshold: float = 0.8,     target_size: Optional[tuple[int, int]] = None, ):     height ...

[View in documentation](image_processing_eomt.py_docs.md)

### `target_sizes`

Occurrences: 19

Context: ...atch_offsets: list[tuple[int, int, int]],         target_sizes: list[tuple[int, int]],         size: dict[str, i...

[View in documentation](image_processing_eomt.py_docs.md)

### `target_width`

Occurrences: 6

Context: ...   target_height = size_dict["shortest_edge"]     target_width = size_dict.get("longest_edge") or target_height ...

[View in documentation](image_processing_eomt.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...BatchFeature({"pixel_values": pixel_values_list}, tensor_type=return_tensors)          if segmentation_maps is ...

[View in documentation](image_processing_eomt.py_docs.md)

### `to_keep`

Occurrences: 4

Context: ...cores and labels must have the same shape!")      to_keep = labels.ne(num_labels) & (scores > object_mask_t...

[View in documentation](image_processing_eomt.py_docs.md)

### `to_numpy_array`

Occurrences: 5

Context: ...mension_format,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_eomt.py_docs.md)

### `torch`

Occurrences: 27

Context: ...er(__name__)  if is_torch_available():     import torch     import torch.nn.functional as F   class EomtI...

[View in documentation](image_processing_eomt.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...is_torch_available():     import torch     import torch.nn.functional as F   class EomtImageProcessorKwargs(ImagesKwarg...

[View in documentation](image_processing_eomt.py_docs.md)

### `total_overlap`

Occurrences: 2

Context: ...hes = math.ceil(longer_side / patch_size)         total_overlap = num_patches * patch_size - longer_side         ...

[View in documentation](image_processing_eomt.py_docs.md)

### `transformers.models.maskformer.image_processing_maskformer.convert_segmentation_map_to_binary_masks`

Occurrences: 1

Context: ...     ignore_index: Optional[int]   # Adapted from transformers.models.maskformer.image_processing_maskformer.convert_segmentation_map_to_binary_masks def convert_segmentation_map_to_binary_masks(    ...

[View in documentation](image_processing_eomt.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ge processor class for EoMT."""  import math from typing import Optional, Union  import numpy as np  from ...

[View in documentation](image_processing_eomt.py_docs.md)

### `unpad_image`

Occurrences: 3

Context: ...ts)          return reconstructed_logits      def unpad_image(         self,         segmentation_logits: torch...

[View in documentation](image_processing_eomt.py_docs.md)

### `upsampled_logits`

Occurrences: 2

Context: ...dx][:, :target_height, :target_width]             upsampled_logits = F.interpolate(                 cropped_logits[N...

[View in documentation](image_processing_eomt.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...pro...

[View in documentation](image_processing_eomt.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_eomt.py_docs.md)

