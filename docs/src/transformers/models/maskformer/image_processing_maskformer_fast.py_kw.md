# Keywords: image_processing_maskformer_fast.py

**File**: `src/transformers/models/maskformer/image_processing_maskformer_fast.py`
**Keywords extracted**: 168

---

## Keyword Index

### `.image_processing_maskformer`

Occurrences: 3

Context: ...      # Copied from transformers.models.maskformer.image_processing_maskformer.MaskFormerImageProcessor.post_process_semantic_se...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... from ...image_processing_utils_fast import (     BaseImageProcessorFast,     SizeDict,     get_image_size_for_max_height_...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `BatchFeature`

Occurrences: 6

Context: ...pect_ratio  from ...image_processing_utils import BatchFeature, get_size_dict from ...image_processing_utils_fas...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `ChannelDimension`

Occurrences: 3

Context: ...GENET_DEFAULT_MEAN,     IMAGENET_DEFAULT_STD,     ChannelDimension,     ImageInput,     PILImageResampling, ) from ....

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `ImageInput`

Occurrences: 6

Context: ...  IMAGENET_DEFAULT_STD,     ChannelDimension,     ImageInput,     PILImageResampling, ) from ...processing_uti...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 6

Context: ...isor: int = 0,         interpolation: Optional["F.InterpolationMode"] = None,         **kwargs,     ) -> torch.Tensor...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `MaskFormer`

Occurrences: 1

Context: ...er the License. """Fast Image processor class for MaskFormer."""  import math from typing import TYPE_CHECKING...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `MaskFormerForInstanceSegmentation`

Occurrences: 4

Context: ...or":         """         Converts the output of [`MaskFormerForInstanceSegmentation`] into semantic segmentation maps. Only supports ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `MaskFormerForInstanceSegmentationOutput`

Occurrences: 3

Context: ...ct]:         """         Converts the output of [`MaskFormerForInstanceSegmentationOutput`] into instance segmentation predictions. Only   ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `MaskFormerImageProcessor`

Occurrences: 3

Context: ...ers.models.maskformer.image_processing_maskformer.MaskFormerImageProcessor.post_process_semantic_segmentation     def post_p...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `MaskFormerImageProcessorFast`

Occurrences: 2

Context: ...ks.float(), labels.long()   @auto_docstring class MaskFormerImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `MaskFormerImageProcessorKwargs`

Occurrences: 5

Context: ... ) from .image_processing_maskformer import (     MaskFormerImageProcessorKwargs,     compute_segments,     convert_segmentation_t...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...semantic segmentation maps. Only supports         PyTorch.          Args:             outputs ([`MaskFormer...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `SizeDict`

Occurrences: 5

Context: ...ils_fast import (     BaseImageProcessorFast,     SizeDict,     get_image_size_for_max_height_width,     get...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...or MaskFormer."""  import math from typing import TYPE_CHECKING, Any, Optional, Union  import torch from torch im...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `TensorType`

Occurrences: 4

Context: ...ng_utils import Unpack from ...utils import (     TensorType,     auto_docstring,     logging, ) from .image_p...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ...mageResampling, ) from ...processing_utils import Unpack from ...utils import (     TensorType,     auto_d...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...ce_labels and ignore_index is None:         raise ValueError("If `do_reduce_labels` is True, `ignore_index` mu...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._kwargs = MaskFormerImageProcessorKwargs      def __init__(self, **kwargs: Unpack[MaskFormerImageProcessorKw...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `_preprocess`

Occurrences: 2

Context: ...imension.FIRST,             )         return self._preprocess(images, segmentation_maps, instance_id_to_semanti...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `_preprocess_image_like_inputs`

Occurrences: 1

Context: ...ntic_id,             **kwargs,         )      def _preprocess_image_like_inputs(         self,         images: ImageInput,       ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...(dim=0), size=target_sizes[idx], mode="bilinear", align_corners=False                 )                 semantic_...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `all_labels`

Occurrences: 8

Context: ...ap == 0, ignore_index, segmentation_map - 1)      all_labels = torch.unique(segmentation_map)      if ignore_i...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...Unpack from ...utils import (     TensorType,     auto_docstring,     logging, ) from .image_processing_maskformer...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `batch_size`

Occurrences: 19

Context: ...]]`, *optional*):                 List of length (batch_size), where each list item (`tuple[int, int]]`) corre...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `binary_masks`

Occurrences: 6

Context: ...ndex]  # drop background label if applicable      binary_masks = [(segmentation_map == i) for i in all_labels]  ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `class_id`

Occurrences: 3

Context: ...or i, label in enumerate(all_labels):             class_id = instance_id_to_semantic_id[(label.item() + 1 if...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `class_labels`

Occurrences: 4

Context: ...ot None:             mask_labels = []             class_labels = []             # Convert to list of binary mask...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `class_queries_logits`

Occurrences: 15

Context: ...spond to a semantic class id.         """         class_queries_logits = outputs.class_queries_logits  # [batch_size, nu...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `compute_segments`

Occurrences: 2

Context: ... import (     MaskFormerImageProcessorKwargs,     compute_segments,     convert_segmentation_to_rle,     remove_low_...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `convert_segmentation_map_to_binary_masks_fast`

Occurrences: 2

Context: ...gger(__name__)   if TYPE_CHECKING:     pass   def convert_segmentation_map_to_binary_masks_fast(     segmentation_map: "torch.Tensor",     instan...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `convert_segmentation_to_rle`

Occurrences: 2

Context: ...erImageProcessorKwargs,     compute_segments,     convert_segmentation_to_rle,     remove_low_and_no_objects, )   logger = logg...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `current_segment_id`

Occurrences: 4

Context: ...     instance_maps, segments = [], []             current_segment_id = 0             for j in range(num_queries):     ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `default_to_square`

Occurrences: 2

Context: ... {"shortest_edge": 800, "longest_edge": 1333}     default_to_square = False     do_resize = True     do_rescale = Tru...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `disable_grouping`

Occurrences: 9

Context: ...        do_reduce_labels: Optional[bool],         disable_grouping: Optional[bool],         return_tensors: Optional...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `do_convert_rgb`

Occurrences: 4

Context: ...n[list[dict[int, int]], dict[int, int]]],         do_convert_rgb: bool,         input_data_format: ChannelDimensio...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...o_rescale = True     rescale_factor = 1 / 255     do_normalize = True     do_pad = True     model_input_names = ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `do_pad`

Occurrences: 1

Context: ...cale_factor = 1 / 255     do_normalize = True     do_pad = True     model_input_names = ["pixel_values", "...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `do_reduce_labels`

Occurrences: 10

Context: ...None,     ignore_index: Optional[int] = None,     do_reduce_labels: bool = False, ):     if do_reduce_labels and ign...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...efault_to_square = False     do_resize = True     do_rescale = True     rescale_factor = 1 / 255     do_normal...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `do_resize`

Occurrences: 4

Context: ...st_edge": 1333}     default_to_square = False     do_resize = True     do_rescale = True     rescale_factor =...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `encoded_inputs`

Occurrences: 4

Context: ...ixel_masks_grouped, grouped_images_index)         encoded_inputs = BatchFeature(             data={               ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `expected_ndims`

Occurrences: 1

Context: ...        images=segmentation_maps,                 expected_ndims=2,                 do_convert_rgb=False,         ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `functional`

Occurrences: 5

Context: ...h import nn from torchvision.transforms.v2 import functional as F  from transformers.image_transforms import g...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `get_image_size_for_max_height_width`

Occurrences: 2

Context: ...t (     BaseImageProcessorFast,     SizeDict,     get_image_size_for_max_height_width,     get_max_height_width,     group_images_by_sh...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...  remove_low_and_no_objects, )   logger = logging.get_logger(__name__)   if TYPE_CHECKING:     pass   def conv...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `get_max_height_width`

Occurrences: 2

Context: ...ict,     get_image_size_for_max_height_width,     get_max_height_width,     group_images_by_shape,     reorder_images, )...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `get_size_dict`

Occurrences: 2

Context: ...om ...image_processing_utils import BatchFeature, get_size_dict from ...image_processing_utils_fast import (     ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `get_size_with_aspect_ratio`

Occurrences: 2

Context: ...l as F  from transformers.image_transforms import get_size_with_aspect_ratio  from ...image_processing_utils import BatchFeatu...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 5

Context: ...r_max_height_width,     get_max_height_width,     group_images_by_shape,     reorder_images, ) from ...image_utils import...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `grouped_images`

Occurrences: 5

Context: ...Group images by size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 7

Context: ...size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `grouped_segmentation_maps`

Occurrences: 4

Context: ...    if segmentation_maps is not None:             grouped_segmentation_maps, grouped_segmentation_maps_index = group_images_b...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `grouped_segmentation_maps_index`

Occurrences: 2

Context: ... not None:             grouped_segmentation_maps, grouped_segmentation_maps_index = group_images_by_shape(                 segmenta...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `ignore_index`

Occurrences: 13

Context: ...semantic_id: Optional[dict[int, int]] = None,     ignore_index: Optional[int] = None,     do_reduce_labels: bool...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...):     resample = PILImageResampling.BILINEAR     image_mean = IMAGENET_DEFAULT_MEAN     image_std = IMAGENET_...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `image_processing_maskformer`

Occurrences: 4

Context: ...sorType,     auto_docstring,     logging, ) from .image_processing_maskformer import (     MaskFormerImageProcessorKwargs,     ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...sforms import get_size_with_aspect_ratio  from ...image_processing_utils import BatchFeature, get_size_dict from ...image_...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ..._utils import BatchFeature, get_size_dict from ...image_processing_utils_fast import (     BaseImageProcessorFast,     SizeDict...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `image_processor_dict`

Occurrences: 3

Context: ...ttribute from the dictionary.         """         image_processor_dict = super().to_dict()         image_processor_dict....

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...LINEAR     image_mean = IMAGENET_DEFAULT_MEAN     image_std = IMAGENET_DEFAULT_STD     size = {"shortest_edge...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...orms.v2 import functional as F  from transformers.image_transforms import get_size_with_aspect_ratio  from ...image_...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...up_images_by_shape,     reorder_images, ) from ...image_utils import (     IMAGENET_DEFAULT_MEAN,     IMAGENET_...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `input_data_format`

Occurrences: 4

Context: ...nt, int]]],         do_convert_rgb: bool,         input_data_format: ChannelDimension,         device: Optional[Union...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `instance`

Occurrences: 12

Context: ...), device=segmentation_map.device)      # Convert instance ids to class ids     if instance_id_to_semantic_i...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `instance_id`

Occurrences: 3

Context: ...nce_id_to_semantic_id, list):                     instance_id = instance_id_to_semantic_id[idx]                ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `instance_id_to_semantic_id`

Occurrences: 12

Context: ...s_fast(     segmentation_map: "torch.Tensor",     instance_id_to_semantic_id: Optional[dict[int, int]] = None,     ignore_inde...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `instance_maps`

Occurrences: 4

Context: ... mode="nearest"                 )[0]              instance_maps, segments = [], []             current_segment_id...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `label_id`

Occurrences: 4

Context: ...epresenting the `segment_id`.                 - **label_id** -- An integer representing the label / semantic...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `label_ids_to_fuse`

Occurrences: 8

Context: ...overlap_mask_area_threshold: float = 0.8,         label_ids_to_fuse: Optional[set[int]] = None,         target_sizes:...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `labels_per_image`

Occurrences: 2

Context: ...0, 1).topk(num_queries, sorted=False)             labels_per_image = labels[topk_indices]              topk_indices ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `longest_edge`

Occurrences: 7

Context: ...ET_DEFAULT_STD     size = {"shortest_edge": 800, "longest_edge": 1333}     default_to_square = False     do_resi...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `mask_cls`

Occurrences: 2

Context: ...  mask_pred = masks_queries_logits[i]             mask_cls = class_queries_logits[i]              scores = t...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `mask_labels`

Occurrences: 7

Context: ...    if segmentation_maps is not None:             mask_labels = []             class_labels = []             # ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `mask_pred`

Occurrences: 5

Context: ...range(class_queries_logits.shape[0]):             mask_pred = masks_queries_logits[i]             mask_cls = ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `mask_probs`

Occurrences: 3

Context: ...els = class_queries_logits.shape[-1] - 1          mask_probs = masks_queries_logits.sigmoid()  # [batch_size, ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `mask_probs_item`

Occurrences: 4

Context: ...          for i in range(batch_size):             mask_probs_item, pred_scores_item, pred_labels_item = remove_low_...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `mask_scores_per_image`

Occurrences: 2

Context: ...        # Calculate average mask prob             mask_scores_per_image = (mask_pred.sigmoid().flatten(1) * pred_masks.fl...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `mask_threshold`

Occurrences: 6

Context: ... outputs,         threshold: float = 0.5,         mask_threshold: float = 0.5,         overlap_mask_area_threshold...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `masks_classes`

Occurrences: 2

Context: ...     # Remove the null class `[..., :-1]`         masks_classes = class_queries_logits.softmax(dim=-1)[..., :-1] ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `masks_probs`

Occurrences: 2

Context: ..._queries_logits.softmax(dim=-1)[..., :-1]         masks_probs = masks_queries_logits.sigmoid()  # [batch_size, ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `masks_queries_logits`

Occurrences: 11

Context: ... [batch_size, num_queries, num_classes+1]         masks_queries_logits = outputs.masks_queries_logits  # [batch_size, nu...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `math`

Occurrences: 3

Context: ... Image processor class for MaskFormer."""  import math from typing import TYPE_CHECKING, Any, Optional, ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `max_height`

Occurrences: 4

Context: ...equal to `longest_edge`.                     - `{"max_height": int, "max_width": int}`: The image will be resi...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `max_size`

Occurrences: 6

Context: ...:         size = kwargs.pop("size", None)         max_size = kwargs.pop("max_size", None)          if size i...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `max_width`

Occurrences: 4

Context: ...dge`.                     - `{"max_height": int, "max_width": int}`: The image will be resized to the maximum...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `method`

Occurrences: 2

Context: ...alizes this instance to a Python dictionary. This method calls the superclass method and then removes the ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `min_size`

Occurrences: 1

Context: ... Resize the image to the given size. Size can be `min_size` (scalar) or `(height, width)` tuple. If size is ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...255     do_normalize = True     do_pad = True     model_input_names = ["pixel_values", "pixel_mask"]     size_divisor...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `new_size`

Occurrences: 6

Context: ...e aspect ratio of the original image.             new_size = get_size_with_aspect_ratio(                 ima...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `num_classes`

Occurrences: 7

Context: ...class_queries_logits  # [batch_size, num_queries, num_classes+1]         masks_queries_logits = outputs.masks_q...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `num_instances`

Occurrences: 1

Context: ...t to               `True`, or a tensor of shape `(num_instances, height, width)` if return_binary_maps is set to ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `num_labels`

Occurrences: 2

Context: ...atch_size = class_queries_logits.shape[0]         num_labels = class_queries_logits.shape[-1] - 1          mas...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `num_queries`

Occurrences: 13

Context: ...ts = outputs.class_queries_logits  # [batch_size, num_queries, num_classes+1]         masks_queries_logits = ou...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `original_size`

Occurrences: 7

Context: ..._index: int = 255,     ) -> BatchFeature:         original_size = images.size()[-2:]         padding_bottom = pad...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `overlap_mask_area_threshold`

Occurrences: 6

Context: ...0.5,         mask_threshold: float = 0.5,         overlap_mask_area_threshold: float = 0.8,         target_sizes: Optional[list...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `pad_size`

Occurrences: 4

Context: ...[bool],         size: Optional[SizeDict],         pad_size: Optional[SizeDict],         size_divisor: Option...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `padded_images`

Occurrences: 2

Context: ..., image_mean, image_std             )             padded_images, pixel_masks, padded_segmentation_maps = self.pad...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `padded_segmentation_maps`

Occurrences: 2

Context: ...        )             padded_images, pixel_masks, padded_segmentation_maps = self.pad(                 images=stacked_images...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `padded_size`

Occurrences: 10

Context: ...      self,         images: torch.Tensor,         padded_size: tuple[int, int],         segmentation_maps: Opti...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `padding_bottom`

Occurrences: 3

Context: ...       original_size = images.size()[-2:]         padding_bottom = padded_size[0] - original_size[0]         paddi...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `padding_right`

Occurrences: 3

Context: ...ottom = padded_size[0] - original_size[0]         padding_right = padded_size[1] - original_size[1]         if pa...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `pixel_mask`

Occurrences: 5

Context: ... = True     model_input_names = ["pixel_values", "pixel_mask"]     size_divisor = 32     do_reduce_labels = Fa...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `pixel_masks`

Occurrences: 2

Context: ...mage_std             )             padded_images, pixel_masks, padded_segmentation_maps = self.pad(            ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ... True     do_pad = True     model_input_names = ["pixel_values", "pixel_mask"]     size_divisor = 32     do_redu...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `post_process_instance_segmentation`

Occurrences: 2

Context: ...ge_processing_maskformer.MaskFormerImageProcessor.post_process_instance_segmentation     def post_process_instance_segmentation(      ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `post_process_panoptic_segmentation`

Occurrences: 2

Context: ...ge_processing_maskformer.MaskFormerImageProcessor.post_process_panoptic_segmentation     def post_process_panoptic_segmentation(      ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `post_process_semantic_segmentation`

Occurrences: 2

Context: ...ge_processing_maskformer.MaskFormerImageProcessor.post_process_semantic_segmentation     def post_process_semantic_segmentation(      ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `pred_classes`

Occurrences: 2

Context: ...res_per_image * mask_scores_per_image             pred_classes = labels_per_image              segmentation = to...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `pred_labels`

Occurrences: 3

Context: ...ry (batch_size, num_queries)         pred_scores, pred_labels = nn.functional.softmax(class_queries_logits, dim...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `pred_labels_item`

Occurrences: 2

Context: ...):             mask_probs_item, pred_scores_item, pred_labels_item = remove_low_and_no_objects(                 mask...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `pred_masks`

Occurrences: 8

Context: ...  mask_pred = mask_pred[topk_indices]             pred_masks = (mask_pred > 0).float()              # Calculat...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `pred_scores`

Occurrences: 5

Context: ...latten(1).sum(1) + 1e-6             )             pred_scores = scores_per_image * mask_scores_per_image       ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `pred_scores_item`

Occurrences: 2

Context: ...n range(batch_size):             mask_probs_item, pred_scores_item, pred_labels_item = remove_low_and_no_objects(   ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `preprocess`

Occurrences: 2

Context: ...k, segmentation_maps      @auto_docstring     def preprocess(         self,         images: ImageInput,       ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `processed_images`

Occurrences: 3

Context: ...rouped[shape] = padded_segmentation_maps          processed_images = reorder_images(processed_images_grouped, groupe...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 3

Context: ...e_grouping=disable_grouping             )         processed_images_grouped = {}         processed_pixel_masks_grouped = {}  ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `processed_pixel_masks`

Occurrences: 3

Context: ...sed_images_grouped, grouped_images_index)         processed_pixel_masks = reorder_images(processed_pixel_masks_grouped, g...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `processed_pixel_masks_grouped`

Occurrences: 3

Context: ...  )         processed_images_grouped = {}         processed_pixel_masks_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `processed_segmentation_maps_grouped`

Occurrences: 3

Context: ...ouping=disable_grouping             )             processed_segmentation_maps_grouped = {}         else:             grouped_images, gr...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...    ImageInput,     PILImageResampling, ) from ...processing_utils import Unpack from ...utils import (     TensorTy...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `reduce_label`

Occurrences: 1

Context: ...one)         return image_processor_dict      def reduce_label(self, labels: list["torch.Tensor"]):         for ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `remove_low_and_no_objects`

Occurrences: 2

Context: ...te_segments,     convert_segmentation_to_rle,     remove_low_and_no_objects, )   logger = logging.get_logger(__name__)   if T...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `reorder_images`

Occurrences: 6

Context: ..._max_height_width,     group_images_by_shape,     reorder_images, ) from ...image_utils import (     IMAGENET_DEFA...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...e and normalize             stacked_images = self.rescale_and_normalize(                 stacked_images, do_rescale, resc...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `rescale_factor`

Occurrences: 3

Context: ...se     do_resize = True     do_rescale = True     rescale_factor = 1 / 255     do_normalize = True     do_pad = Tr...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `resize`

Occurrences: 5

Context: ..., label)             labels[idx] = label      def resize(         self,         image: torch.Tensor,      ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `resized_images`

Occurrences: 4

Context: ...rouped[shape] = stacked_segmentation_maps         resized_images = reorder_images(resized_images_grouped, grouped_...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `resized_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         resized_images_grouped = {}         if segmentation_maps is not None:   ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `resized_logits`

Occurrences: 2

Context: ...    for idx in range(batch_size):                 resized_logits = torch.nn.functional.interpolate(               ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `resized_segmentation_maps`

Occurrences: 2

Context: ...    if segmentation_maps is not None:             resized_segmentation_maps = reorder_images(                 resized_segment...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `resized_segmentation_maps_grouped`

Occurrences: 3

Context: ...ouping=disable_grouping             )             resized_segmentation_maps_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `return_binary_maps`

Occurrences: 7

Context: ..._coco_annotation: Optional[bool] = False,         return_binary_maps: Optional[bool] = False,     ) -> list[dict]:    ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `return_coco_annotation`

Occurrences: 7

Context: ...: Optional[list[tuple[int, int]]] = None,         return_coco_annotation: Optional[bool] = False,         return_binary_ma...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...        disable_grouping: Optional[bool],         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `rounding_mode`

Occurrences: 1

Context: ...pk_indices = torch.div(topk_indices, num_classes, rounding_mode="floor")             mask_pred = mask_pred[topk_i...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `scores_per_image`

Occurrences: 2

Context: ...repeat(num_queries, 1).flatten(0, 1)              scores_per_image, topk_indices = scores.flatten(0, 1).topk(num_que...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `segment_id`

Occurrences: 9

Context: ... `(height, width)` where each pixel represents a `segment_id`, or               `list[List]` run-length encodi...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `segmentation_map`

Occurrences: 11

Context: ...onvert_segmentation_map_to_binary_masks_fast(     segmentation_map: "torch.Tensor",     instance_id_to_semantic_id: ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `segmentation_maps`

Occurrences: 27

Context: ...or,         padded_size: tuple[int, int],         segmentation_maps: Optional[torch.Tensor] = None,         fill: int...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `segments_info`

Occurrences: 5

Context: ... mask if found above `threshold`.             - **segments_info** -- A dictionary that contains additional inform...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `semantic_map`

Occurrences: 2

Context: ...n_corners=False                 )                 semantic_map = resized_logits[0].argmax(dim=0)                ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `semantic_segmentation`

Occurrences: 7

Context: ...ion of the logits"                 )              semantic_segmentation = []             for idx in range(batch_size):   ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `shortest_edge`

Occurrences: 6

Context: ...    image_std = IMAGENET_DEFAULT_STD     size = {"shortest_edge": 800, "longest_edge": 1333}     default_to_squar...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `size`

Occurrences: 56

Context: ...ULT_MEAN     image_std = IMAGENET_DEFAULT_STD     size = {"shortest_edge": 800, "longest_edge": 1333}   ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `size_divisor`

Occurrences: 14

Context: ..._input_names = ["pixel_values", "pixel_mask"]     size_divisor = 32     do_reduce_labels = False     valid_kwarg...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `stacked_images`

Occurrences: 8

Context: ...segmentation_maps_grouped = {}         for shape, stacked_images in grouped_images.items():             if do_resi...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `stacked_segmentation_maps`

Occurrences: 4

Context: ...if segmentation_maps is not None:                 stacked_segmentation_maps = grouped_segmentation_maps[shape]               ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `target_size`

Occurrences: 3

Context: ...and segment information of batch item             target_size = target_sizes[i] if target_sizes is not None els...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `target_sizes`

Occurrences: 20

Context: ...ess_semantic_segmentation(         self, outputs, target_sizes: Optional[list[tuple[int, int]]] = None     ) -> ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...processed_pixel_masks,             },             tensor_type=return_tensors,         )         if segmentation...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...lse)          super().__init__(**kwargs)      def to_dict(self) -> dict[str, Any]:         """         Seri...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `topk_indices`

Occurrences: 5

Context: ..., 1).flatten(0, 1)              scores_per_image, topk_indices = scores.flatten(0, 1).topk(num_queries, sorted=F...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `torch`

Occurrences: 39

Context: ...mport TYPE_CHECKING, Any, Optional, Union  import torch from torch import nn from torchvision.transforms....

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torchvision.transforms.v2 import functional as F  from transformers.image_t...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `transformers.image_transforms`

Occurrences: 1

Context: ...vision.transforms.v2 import functional as F  from transformers.image_transforms import get_size_with_aspect_ratio  from ...image_...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `transformers.models.maskformer.image_processing_maskformer.MaskFormerImageProcessor.post_process_instance_segmentation`

Occurrences: 1

Context: ...  return semantic_segmentation      # Copied from transformers.models.maskformer.image_processing_maskformer.MaskFormerImageProcessor.post_process_instance_segmentation     def post_process_instance_segmentation(      ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `transformers.models.maskformer.image_processing_maskformer.MaskFormerImageProcessor.post_process_panoptic_segmentation`

Occurrences: 1

Context: ...ments})         return results      # Copied from transformers.models.maskformer.image_processing_maskformer.MaskFormerImageProcessor.post_process_panoptic_segmentation     def post_process_panoptic_segmentation(      ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `transformers.models.maskformer.image_processing_maskformer.MaskFormerImageProcessor.post_process_semantic_segmentation`

Occurrences: 1

Context: ...         return encoded_inputs      # Copied from transformers.models.maskformer.image_processing_maskformer.MaskFormerImageProcessor.post_process_semantic_segmentation     def post_process_semantic_segmentation(      ...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cessor class for MaskFormer."""  import math from typing import TYPE_CHECKING, Any, Optional, Union  impor...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...ize_divisor = 32     do_reduce_labels = False     valid_kwargs = MaskFormerImageProcessorKwargs      def __init_...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

### `was_fused`

Occurrences: 2

Context: ...d_classes[j].item(),                             "was_fused": False,                             "score": rou...

[View in documentation](image_processing_maskformer_fast.py_docs.md)

