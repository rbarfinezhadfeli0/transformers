# Keywords: image_processing_eomt_fast.py

**File**: `src/transformers/models/eomt/image_processing_eomt_fast.py`
**Keywords extracted**: 157

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... from ...image_processing_utils_fast import (     BaseImageProcessorFast,     group_images_by_shape,     reorder_images, )...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `BatchFeature`

Occurrences: 4

Context: ...ional as F  from ...image_processing_utils import BatchFeature from ...image_processing_utils_fast import (     ...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `ChannelDimension`

Occurrences: 3

Context: ...GENET_DEFAULT_MEAN,     IMAGENET_DEFAULT_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     Size...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `EomtImageProcessorFast`

Occurrences: 2

Context: ...es), list(sorted_offsets)   @auto_docstring class EomtImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `EomtImageProcessorKwargs`

Occurrences: 5

Context: ...wargs, ) from .image_processing_eomt import (     EomtImageProcessorKwargs,     compute_segments,     convert_segmentation_m...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...025 Mobile Perception Systems Lab at TU/e and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `ImageInput`

Occurrences: 5

Context: ...  IMAGENET_DEFAULT_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     SizeDict, ) from ......

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 2

Context: ... BILINEAR.                     "interpolation": F.InterpolationMode.NEAREST_EXACT,                 }             )   ...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `Optional`

Occurrences: 15

Context: ...lass for EoMT."""  import math from typing import Optional, Union  import numpy as np import torch from torc...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `SizeDict`

Occurrences: 2

Context: ...sion,     ImageInput,     PILImageResampling,     SizeDict, ) from ...processing_utils import Unpack from .....

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...ng_utils import Unpack from ...utils import (     TensorType,     auto_docstring,     filter_out_non_signature...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ...,     SizeDict, ) from ...processing_utils import Unpack from ...utils import (     TensorType,     auto_d...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... valid_kwargs = EomtImageProcessorKwargs      def __init__(self, **kwargs: Unpack[EomtImageProcessorKwargs])...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `_pad`

Occurrences: 2

Context: ...)          return patches, patch_offsets      def _pad(self, images: torch.Tensor, size: dict) -> torch....

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `_preprocess`

Occurrences: 3

Context: ...()         processed_images, patch_offsets = self._preprocess(images, **images_kwargs)         outputs = BatchF...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `_preprocess_image_like_inputs`

Occurrences: 1

Context: ...s, instance_id_to_semantic_id, **kwargs)      def _preprocess_image_like_inputs(         self,         images: ImageInput,       ...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `_split_image`

Occurrences: 2

Context: ...gs]):         super().__init__(**kwargs)      def _split_image(self, images: torch.Tensor, size: dict, image_ind...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `aggregated_logits`

Occurrences: 5

Context: ...um_classes = segmentation_logits.shape[1]         aggregated_logits = []         patch_counts = []          for image...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `align_corners`

Occurrences: 2

Context: ...                 mode="bilinear",                 align_corners=False,             )[0]              reconstructe...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...Unpack from ...utils import (     TensorType,     auto_docstring,     filter_out_non_signature_kwargs, ) from .ima...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `averaged_logits`

Occurrences: 2

Context: ...ip(aggregated_logits, patch_counts)):             averaged_logits = logit_sum / count.clamp(min=1)             resi...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `batch_idx`

Occurrences: 2

Context: ...tch = images[:, :, :, start:end]              for batch_idx, single in enumerate(torch.unbind(batch_patch, di...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `batch_patch`

Occurrences: 3

Context: ...e              if height > width:                 batch_patch = images[:, :, start:end, :]             else:   ...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ...queries_logits = outputs.masks_queries_logits  # [batch_size, num_queries, height, width]         class_querie...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `class_labels`

Occurrences: 4

Context: ... binary masks and labels             mask_labels, class_labels = [], []             for idx, segmentation_map in...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `class_queries_logits`

Occurrences: 13

Context: ... [batch_size, num_queries, height, width]         class_queries_logits = outputs.class_queries_logits  # [batch_size, nu...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `compute_segments`

Occurrences: 2

Context: ...g_eomt import (     EomtImageProcessorKwargs,     compute_segments,     convert_segmentation_map_to_binary_masks,   ...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `convert_segmentation_map_to_binary_masks`

Occurrences: 2

Context: ...mtImageProcessorKwargs,     compute_segments,     convert_segmentation_map_to_binary_masks,     get_size_with_aspect_ratio,     remove_low_a...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `cropped_logits`

Occurrences: 2

Context: ...], size["longest_edge"]             )             cropped_logits = segmentation_logits[idx][:, :target_height, :ta...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `current_segment_id`

Occurrences: 4

Context: ...     instance_maps, segments = [], []             current_segment_id = 0             for j in range(num_queries):     ...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `default_to_square`

Occurrences: 1

Context: ...= {"shortest_edge": 640, "longest_edge": 640}     default_to_square = False     do_resize = True     do_rescale = Tru...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `disable_grouping`

Occurrences: 7

Context: ...std: Optional[Union[float, list[float]]],         disable_grouping: Optional[bool],         return_tensors: Optional...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `do_convert_rgb`

Occurrences: 4

Context: ...to_semantic_id: Optional[dict[int, int]],         do_convert_rgb: bool,         input_data_format: ChannelDimensio...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `do_normalize`

Occurrences: 4

Context: ...se     do_resize = True     do_rescale = True     do_normalize = True     do_split_image = False     do_pad = Fa...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `do_pad`

Occurrences: 4

Context: ...o_normalize = True     do_split_image = False     do_pad = False     ignore_index = None     valid_kwargs ...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `do_rescale`

Occurrences: 4

Context: ...efault_to_square = False     do_resize = True     do_rescale = True     do_normalize = True     do_split_image...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `do_resize`

Occurrences: 4

Context: ...est_edge": 640}     default_to_square = False     do_resize = True     do_rescale = True     do_normalize = T...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `do_split_image`

Occurrences: 4

Context: ...    do_rescale = True     do_normalize = True     do_split_image = False     do_pad = False     ignore_index = Non...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `expected_ndims`

Occurrences: 1

Context: ...        images=segmentation_maps,                 expected_ndims=2,                 do_convert_rgb=False,         ...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 2

Context: ... import (     TensorType,     auto_docstring,     filter_out_non_signature_kwargs, ) from .image_processing_eomt import (     EomtI...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `from_numpy`

Occurrences: 2

Context: ...      )                  mask_labels.append(torch.from_numpy(masks))                 class_labels.append(torch...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `functional`

Occurrences: 7

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils import Batch...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `get_size_with_aspect_ratio`

Occurrences: 3

Context: ...    convert_segmentation_map_to_binary_masks,     get_size_with_aspect_ratio,     remove_low_and_no_objects, )   def get_targe...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `get_target_size`

Occurrences: 5

Context: ...ect_ratio,     remove_low_and_no_objects, )   def get_target_size(size_dict: dict[str, int]) -> tuple[int, int]:   ...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 4

Context: ...ils_fast import (     BaseImageProcessorFast,     group_images_by_shape,     reorder_images, ) from ...image_utils import...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `grouped_images`

Occurrences: 6

Context: ...processed_images, patch_offsets = [], []          grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 7

Context: ..., patch_offsets = [], []          grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `ignore_index`

Occurrences: 5

Context: ...    do_split_image = False     do_pad = False     ignore_index = None     valid_kwargs = EomtImageProcessorKwarg...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `image_idx`

Occurrences: 7

Context: ...nto full-sized logit maps         for patch_idx, (image_idx, patch_start, patch_end) in enumerate(patch_offse...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `image_index`

Occurrences: 1

Context: ...les where each tuple contains:                 - `image_index` (int): Index of the original image this patch be...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `image_indices`

Occurrences: 2

Context: ...lit_image(self, images: torch.Tensor, size: dict, image_indices: int) -> tuple[list, list]:         """Slices an ...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...):     resample = PILImageResampling.BILINEAR     image_mean = IMAGENET_DEFAULT_MEAN     image_std = IMAGENET_...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `image_processing_eomt`

Occurrences: 1

Context: ...ing,     filter_out_non_signature_kwargs, ) from .image_processing_eomt import (     EomtImageProcessorKwargs,     comput...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils import BatchFeature from ...image_processing_util...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_processing_utils_fast import (     BaseImageProcessorFast,     group_im...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `image_size`

Occurrences: 2

Context: ...ogits = []         patch_counts = []          for image_size in target_sizes:             height, width = get_...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...LINEAR     image_mean = IMAGENET_DEFAULT_MEAN     image_std = IMAGENET_DEFAULT_STD     size = {"shortest_edge...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...up_images_by_shape,     reorder_images, ) from ...image_utils import (     IMAGENET_DEFAULT_MEAN,     IMAGENET_...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `images_kwargs`

Occurrences: 2

Context: ..._index = kwargs.pop("ignore_index", None)         images_kwargs = kwargs.copy()         processed_images, patch_o...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `img_shape`

Occurrences: 2

Context: ...[                 original_idx for original_idx, (img_shape, _) in grouped_images_index.items() if img_shape ...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `input_data_format`

Occurrences: 4

Context: ...int, int]],         do_convert_rgb: bool,         input_data_format: ChannelDimension,         device: Optional[Union...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `instance_id`

Occurrences: 3

Context: ...nce_id_to_semantic_id, list):                     instance_id = instance_id_to_semantic_id[idx]                ...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `instance_id_to_semantic_id`

Occurrences: 7

Context: ...aps: Optional[list[torch.Tensor]] = None,         instance_id_to_semantic_id: Optional[dict[int, int]] = None,         **kwarg...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `instance_maps`

Occurrences: 2

Context: ...(target_sizes[i], device=device) - 1              instance_maps, segments = [], []             current_segment_id...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `label_id`

Occurrences: 1

Context: ... current_segment_id,                             "label_id": pred_classes[j].item(),                        ...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `logit_sum`

Occurrences: 2

Context: ...      reconstructed_logits = []         for idx, (logit_sum, count) in enumerate(zip(aggregated_logits, patch...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `longer_side`

Occurrences: 3

Context: ...      patch_size = size["shortest_edge"]          longer_side = max(height, width)         num_patches = math.c...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `longest_edge`

Occurrences: 4

Context: ...ct["shortest_edge"]     target_width = size_dict["longest_edge"] or target_height      return target_height, tar...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `mask_class`

Occurrences: 2

Context: ...      mask_pred = mask_probs_batch[i]             mask_class = class_queries_logits[i]              # Remove t...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `mask_labels`

Occurrences: 4

Context: ...rt to list of binary masks and labels             mask_labels, class_labels = [], []             for idx, segme...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `mask_pred`

Occurrences: 3

Context: ...          for i in range(batch_size):             mask_pred = mask_probs_batch[i]             mask_class = cl...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `mask_probs`

Occurrences: 5

Context: ...          for i in range(batch_size):             mask_probs, pred_scores, pred_labels = remove_low_and_no_obj...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `mask_probs_batch`

Occurrences: 4

Context: ...,             mode="bilinear",         )          mask_probs_batch = self.unpad_image(masks_queries_logits, target_s...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `mask_scores`

Occurrences: 2

Context: ...        # Calculate average mask prob             mask_scores = (mask_pred.sigmoid().flatten(1) * pred_masks.fl...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `mask_threshold`

Occurrences: 3

Context: ...t, int]],         threshold: float = 0.8,         mask_threshold: float = 0.5,         overlap_mask_area_threshold...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `masks_classes`

Occurrences: 2

Context: ...     # Remove the null class `[..., :-1]`         masks_classes = class_queries_logits.softmax(dim=-1)[..., :-1] ...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `masks_probs`

Occurrences: 2

Context: ..._queries_logits.softmax(dim=-1)[..., :-1]         masks_probs = masks_queries_logits.sigmoid()  # [batch_size, ...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `masks_queries_logits`

Occurrences: 16

Context: ... size if size is not None else self.size          masks_queries_logits = outputs.masks_queries_logits  # [batch_size, nu...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `math`

Occurrences: 2

Context: ...""Fast Image processor class for EoMT."""  import math from typing import Optional, Union  import numpy ...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `merge_image_patches`

Occurrences: 2

Context: ...  return processed_images, patch_offsets      def merge_image_patches(         self,         segmentation_logits: torch...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `num_classes`

Occurrences: 6

Context: ...                 A tensor of shape `(num_patches, num_classes, patch_height, patch_width)` representing predict...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `num_labels`

Occurrences: 2

Context: ...atch_size = class_queries_logits.shape[0]         num_labels = class_queries_logits.shape[-1] - 1          out...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `num_patches`

Occurrences: 6

Context: ...         longer_side = max(height, width)         num_patches = math.ceil(longer_side / patch_size)         tot...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `num_queries`

Occurrences: 7

Context: ...ts = outputs.masks_queries_logits  # [batch_size, num_queries, height, width]         class_queries_logits = ou...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...t math from typing import Optional, Union  import numpy as np import torch from torchvision.transforms.v2...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `original_idx`

Occurrences: 2

Context: ...             original_indices = [                 original_idx for original_idx, (img_shape, _) in grouped_image...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `original_indices`

Occurrences: 2

Context: ...ked_images in grouped_images.items():             original_indices = [                 original_idx for original_idx...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `original_size`

Occurrences: 3

Context: ...""          resized_logits = []          for idx, original_size in enumerate(target_sizes):             target_he...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `output_logits`

Occurrences: 2

Context: ...hw -> bchw", masks_classes, masks_probs)          output_logits = self.merge_image_patches(segmentation_logits, p...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `output_size`

Occurrences: 6

Context: ...   patch_offsets = outputs.patch_offsets          output_size = get_target_size(size)         masks_queries_log...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `overlap_mask_area_threshold`

Occurrences: 3

Context: ...0.8,         mask_threshold: float = 0.5,         overlap_mask_area_threshold: float = 0.8,         stuff_classes: Optional[lis...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `overlap_per_patch`

Occurrences: 2

Context: ... = num_patches * patch_size - longer_side         overlap_per_patch = total_overlap / (num_patches - 1) if num_patche...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `pad_h`

Occurrences: 2

Context: ...ght, target_width = get_target_size(size)         pad_h = max(0, target_height - height)         pad_w = ...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `pad_w`

Occurrences: 2

Context: ...   pad_h = max(0, target_height - height)         pad_w = max(0, target_width - width)         padding = ...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `padded_images`

Occurrences: 2

Context: ...)         padding = (0, pad_w, 0, pad_h)          padded_images = torch.nn.functional.pad(images, padding, mode="...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `patch`

Occurrences: 5

Context: ...ructs full-size semantic segmentation logits from patch predictions.          Args:             segmentat...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `patch_counts`

Occurrences: 5

Context: ...s.shape[1]         aggregated_logits = []         patch_counts = []          for image_size in target_sizes:    ...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `patch_end`

Occurrences: 5

Context: ...s         for patch_idx, (image_idx, patch_start, patch_end) in enumerate(patch_offsets):             if targ...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `patch_height`

Occurrences: 1

Context: ...    A tensor of shape `(num_patches, num_classes, patch_height, patch_width)` representing predicted logits     ...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `patch_idx`

Occurrences: 3

Context: ...tches back into full-sized logit maps         for patch_idx, (image_idx, patch_start, patch_end) in enumerate...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `patch_offsets`

Occurrences: 18

Context: ...s for semantic segmentation."""          patches, patch_offsets = [], []          _, _, height, width = images.sh...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `patch_size`

Occurrences: 5

Context: ...       _, _, height, width = images.shape         patch_size = size["shortest_edge"]          longer_side = ma...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `patch_start`

Occurrences: 5

Context: ...zed logit maps         for patch_idx, (image_idx, patch_start, patch_end) in enumerate(patch_offsets):         ...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `patch_width`

Occurrences: 1

Context: ...f shape `(num_patches, num_classes, patch_height, patch_width)` representing predicted logits                 f...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...**images_kwargs)         outputs = BatchFeature({"pixel_values": processed_images})          if segmentation_map...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `post_process_instance_segmentation`

Occurrences: 1

Context: ...s      @filter_out_non_signature_kwargs()     def post_process_instance_segmentation(         self,         outputs,         target_si...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `post_process_panoptic_segmentation`

Occurrences: 1

Context: ...t in output_logits]         return preds      def post_process_panoptic_segmentation(         self,         outputs,         target_si...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `post_process_semantic_segmentation`

Occurrences: 1

Context: ...ed_logits)         return resized_logits      def post_process_semantic_segmentation(         self,         outputs,         target_si...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `pred_classes`

Occurrences: 2

Context: ...e the null class `[..., :-1]`             scores, pred_classes = mask_class.softmax(dim=-1)[..., :-1].max(-1)   ...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `pred_labels`

Occurrences: 3

Context: ...batch_size):             mask_probs, pred_scores, pred_labels = remove_low_and_no_objects(                 mask...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `pred_labels_batch`

Occurrences: 2

Context: ...s, target_sizes, size)         pred_scores_batch, pred_labels_batch = class_queries_logits.softmax(dim=-1).max(-1)   ...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `pred_masks`

Occurrences: 6

Context: ...ass.softmax(dim=-1)[..., :-1].max(-1)             pred_masks = (mask_pred > 0).float()              # Calculat...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `pred_scores`

Occurrences: 5

Context: ...r i in range(batch_size):             mask_probs, pred_scores, pred_labels = remove_low_and_no_objects(        ...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `pred_scores_batch`

Occurrences: 2

Context: ...masks_queries_logits, target_sizes, size)         pred_scores_batch, pred_labels_batch = class_queries_logits.softmax...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `preprocess`

Occurrences: 3

Context: ...return padded_images      @auto_docstring     def preprocess(         self,         images: ImageInput,       ...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `processed_images`

Occurrences: 7

Context: ...ne)         images_kwargs = kwargs.copy()         processed_images, patch_offsets = self._preprocess(images, **image...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 6

Context: ...mages, disable_grouping=disable_grouping)         processed_images_grouped = {}          for shape, stacked_images in groupe...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `processed_segmentation_maps`

Occurrences: 6

Context: ...    if segmentation_maps is not None:             processed_segmentation_maps = self._prepare_image_like_inputs(               ...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...,     PILImageResampling,     SizeDict, ) from ...processing_utils import Unpack from ...utils import (     TensorTy...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `reconstructed_logits`

Occurrences: 3

Context: ... and resize logits to original image size         reconstructed_logits = []         for idx, (logit_sum, count) in enume...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `remove_low_and_no_objects`

Occurrences: 2

Context: ...binary_masks,     get_size_with_aspect_ratio,     remove_low_and_no_objects, )   def get_target_size(size_dict: dict[str, int...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `reorder_images`

Occurrences: 4

Context: ...mageProcessorFast,     group_images_by_shape,     reorder_images, ) from ...image_utils import (     IMAGENET_DEFA...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `reorder_patches_and_offsets`

Occurrences: 2

Context: ...ght      return target_height, target_width   def reorder_patches_and_offsets(     patches: list[torch.Tensor], offsets: list[l...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...images.items():             stacked_images = self.rescale_and_normalize(                 stacked_images, do_rescale, resc...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...polationMode"],         do_rescale: bool,         rescale_factor: float,         do_normalize: bool,         do_sp...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `resized_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         resized_images_grouped = {}          for shape, stacked_images in groupe...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `resized_logits`

Occurrences: 5

Context: ...gits = logit_sum / count.clamp(min=1)             resized_logits = torch.nn.functional.interpolate(               ...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...        disable_grouping: Optional[bool],         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `segmentation_logits`

Occurrences: 11

Context: ...   def merge_image_patches(         self,         segmentation_logits: torch.Tensor,         patch_offsets: list[tuple[...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `segmentation_map`

Occurrences: 2

Context: ...abels, class_labels = [], []             for idx, segmentation_map in enumerate(processed_segmentation_maps):       ...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `segmentation_maps`

Occurrences: 6

Context: ...        self,         images: ImageInput,         segmentation_maps: Optional[list[torch.Tensor]] = None,         ins...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `segmentation_maps_kwargs`

Occurrences: 3

Context: ...hannelDimension.FIRST,             )              segmentation_maps_kwargs = kwargs.copy()             segmentation_maps_kwa...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `segments_info`

Occurrences: 3

Context: ...   results.append({"segmentation": segmentation, "segments_info": []})                 continue              segm...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `shortest_edge`

Occurrences: 5

Context: ...om a size dict."""     target_height = size_dict["shortest_edge"]     target_width = size_dict["longest_edge"] or...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `size`

Occurrences: 50

Context: ... int]:     """Returns the height and width from a size dict."""     target_height = size_dict["shortest_...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `size_dict`

Occurrences: 3

Context: ...emove_low_and_no_objects, )   def get_target_size(size_dict: dict[str, int]) -> tuple[int, int]:     """Retur...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `sorted_offsets`

Occurrences: 2

Context: ...es))     combined.sort(key=lambda x: x[0][0])     sorted_offsets, sorted_patches = zip(*combined)      return list...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `sorted_patches`

Occurrences: 2

Context: ...d.sort(key=lambda x: x[0][0])     sorted_offsets, sorted_patches = zip(*combined)      return list(sorted_patches)...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `stacked_images`

Occurrences: 13

Context: ...  resized_images_grouped = {}          for shape, stacked_images in grouped_images.items():             if do_resi...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `stuff_classes`

Occurrences: 3

Context: ...overlap_mask_area_threshold: float = 0.8,         stuff_classes: Optional[list[int]] = None,         size: Option...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `target_height`

Occurrences: 7

Context: ...rns the height and width from a size dict."""     target_height = size_dict["shortest_edge"]     target_width = s...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `target_size`

Occurrences: 1

Context: ...hold=overlap_mask_area_threshold,                 target_size=target_sizes[i] if target_sizes is not None else ...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `target_sizes`

Occurrences: 19

Context: ...atch_offsets: list[tuple[int, int, int]],         target_sizes: list[tuple[int, int]],         size: dict[str, i...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `target_width`

Occurrences: 6

Context: ...   target_height = size_dict["shortest_edge"]     target_width = size_dict["longest_edge"] or target_height     ...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `torch`

Occurrences: 32

Context: ...import Optional, Union  import numpy as np import torch from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ...onal, Union  import numpy as np import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `total_overlap`

Occurrences: 2

Context: ...hes = math.ceil(longer_side / patch_size)         total_overlap = num_patches * patch_size - longer_side         ...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ge processor class for EoMT."""  import math from typing import Optional, Union  import numpy as np import...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `unpad_image`

Occurrences: 3

Context: ...ts)          return reconstructed_logits      def unpad_image(         self,         segmentation_logits: torch...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `upsampled_logits`

Occurrences: 2

Context: ...dx][:, :target_height, :target_width]             upsampled_logits = torch.nn.functional.interpolate(               ...

[View in documentation](image_processing_eomt_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...se     do_pad = False     ignore_index = None     valid_kwargs = EomtImageProcessorKwargs      def __init__(self...

[View in documentation](image_processing_eomt_fast.py_docs.md)

