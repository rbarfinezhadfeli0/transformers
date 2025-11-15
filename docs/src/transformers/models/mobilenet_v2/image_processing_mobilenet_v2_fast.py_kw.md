# Keywords: image_processing_mobilenet_v2_fast.py

**File**: `src/transformers/models/mobilenet_v2/image_processing_mobilenet_v2_fast.py`
**Keywords extracted**: 80

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... from ...image_processing_utils_fast import (     BaseImageProcessorFast,     group_images_by_shape,     reorder_images, )...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `BatchFeature`

Occurrences: 5

Context: ...ional as F  from ...image_processing_utils import BatchFeature from ...image_processing_utils_fast import (     ...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `BeitImageProcessorFast`

Occurrences: 2

Context: ...ansformers.models.beit.image_processing_beit_fast.BeitImageProcessorFast.reduce_label     def reduce_label(self, labels: l...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `ChannelDimension`

Occurrences: 3

Context: ...NET_STANDARD_MEAN,     IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     Size...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `ImageInput`

Occurrences: 6

Context: ... IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     SizeDict,     is_tor...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 2

Context: ... BILINEAR.                     "interpolation": F.InterpolationMode.NEAREST_EXACT,                 }             )   ...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `MobileNetV2ImageProcessorFast`

Occurrences: 2

Context: ...NetV2ImageProcessorKwargs   @auto_docstring class MobileNetV2ImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `MobileNetV2ImageProcessorKwargs`

Occurrences: 5

Context: ...ing, ) from .image_processing_mobilenet_v2 import MobileNetV2ImageProcessorKwargs   @auto_docstring class MobileNetV2ImageProcessor...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `Optional`

Occurrences: 12

Context: ...sor class for MobileNetV2."""  from typing import Optional, Union  import torch from torchvision.transforms....

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `SizeDict`

Occurrences: 3

Context: ...sion,     ImageInput,     PILImageResampling,     SizeDict,     is_torch_tensor, ) from ...processing_utils ...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...ng_utils import Unpack from ...utils import (     TensorType,     auto_docstring, ) from .image_processing_mob...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ...s_torch_tensor, ) from ...processing_utils import Unpack from ...utils import (     TensorType,     auto_d...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...gits) != len(target_sizes):                 raise ValueError(                     "Make sure that you pass in ...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...kwargs = MobileNetV2ImageProcessorKwargs      def __init__(self, **kwargs: Unpack[MobileNetV2ImageProcessorK...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `_preprocess`

Occurrences: 3

Context: ...uce_labels"] = False         batch_feature = self._preprocess(images, **images_kwargs)          if segmentation...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `_preprocess_image_like_inputs`

Occurrences: 1

Context: ...ess(images, segmentation_maps, **kwargs)      def _preprocess_image_like_inputs(         self,         images: ImageInput,       ...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...(dim=0), size=target_sizes[idx], mode="bilinear", align_corners=False                 )                 semantic_...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...Unpack from ...utils import (     TensorType,     auto_docstring, ) from .image_processing_mobilenet_v2 import Mob...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `batch_feature`

Occurrences: 3

Context: ...images_kwargs["do_reduce_labels"] = False         batch_feature = self._preprocess(images, **images_kwargs)      ...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...           target_sizes (`list[Tuple]` of length `batch_size`, *optional*):                 List of tuples cor...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...enter_crop:                 stacked_images = self.center_crop(stacked_images, crop_size)             # Fused re...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `crop_size`

Occurrences: 3

Context: ...est_edge": 256}     default_to_square = False     crop_size = {"height": 224, "width": 224}     do_resize = T...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `default_to_square`

Occurrences: 1

Context: ...TANDARD_STD     size = {"shortest_edge": 256}     default_to_square = False     crop_size = {"height": 224, "width": ...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `disable_grouping`

Occurrences: 5

Context: ...std: Optional[Union[float, list[float]]],         disable_grouping: bool,         return_tensors: Optional[Union[str...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `do_center_crop`

Occurrences: 3

Context: ...ght": 224, "width": 224}     do_resize = True     do_center_crop = True     do_rescale = True     do_normalize = T...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `do_convert_rgb`

Occurrences: 4

Context: ... segmentation_maps: Optional[ImageInput],         do_convert_rgb: bool,         input_data_format: ChannelDimensio...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `do_normalize`

Occurrences: 4

Context: ...  do_center_crop = True     do_rescale = True     do_normalize = True     do_reduce_labels = False     valid_kwa...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `do_reduce_labels`

Occurrences: 4

Context: ...    do_rescale = True     do_normalize = True     do_reduce_labels = False     valid_kwargs = MobileNetV2ImageProces...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `do_rescale`

Occurrences: 4

Context: ...   do_resize = True     do_center_crop = True     do_rescale = True     do_normalize = True     do_reduce_labe...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `do_resize`

Occurrences: 3

Context: ...    crop_size = {"height": 224, "width": 224}     do_resize = True     do_center_crop = True     do_rescale =...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `expected_ndims`

Occurrences: 1

Context: ...        images=segmentation_maps,                 expected_ndims=2,                 do_convert_rgb=False,         ...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `functional`

Occurrences: 2

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils import Batch...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 3

Context: ...ils_fast import (     BaseImageProcessorFast,     group_images_by_shape,     reorder_images, ) from ...image_utils import...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `grouped_images`

Occurrences: 4

Context: ...shape for more efficient batch processing         grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 4

Context: ...fficient batch processing         grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...):     resample = PILImageResampling.BILINEAR     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `image_processing_beit_fast`

Occurrences: 2

Context: ...args)      # Copied from transformers.models.beit.image_processing_beit_fast.BeitImageProcessorFast.reduce_label     def reduc...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils import BatchFeature from ...image_processing_util...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_processing_utils_fast import (     BaseImageProcessorFast,     group_im...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...INEAR     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET_STANDARD_STD     size = {"shortest_edg...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...up_images_by_shape,     reorder_images, ) from ...image_utils import (     IMAGENET_STANDARD_MEAN,     IMAGENET...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `images_kwargs`

Occurrences: 3

Context: ...nput_data_format, device=device         )         images_kwargs = kwargs.copy()         images_kwargs["do_reduce_...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `input_data_format`

Occurrences: 4

Context: ...mageInput],         do_convert_rgb: bool,         input_data_format: ChannelDimension,         device: Optional[Union...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `is_torch_tensor`

Occurrences: 2

Context: ...eInput,     PILImageResampling,     SizeDict,     is_torch_tensor, ) from ...processing_utils import Unpack from .....

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...on_maps, **segmentation_maps_kwargs             ).pixel_values             batch_feature["labels"] = processed_s...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `post_process_semantic_segmentation`

Occurrences: 2

Context: ...image_processing_beit_fast.BeitImageProcessorFast.post_process_semantic_segmentation with Beit->MobileNetV2     def post_process_seman...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `preprocess`

Occurrences: 3

Context: ...        return label      @auto_docstring     def preprocess(         self,         images: ImageInput,       ...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `processed_images`

Occurrences: 6

Context: ...         **kwargs,     ) -> BatchFeature:         processed_images = []          if do_reduce_labels:             im...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         processed_images_grouped = {}          for shape, stacked_images in groupe...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `processed_segmentation_maps`

Occurrences: 4

Context: ...    if segmentation_maps is not None:             processed_segmentation_maps = self._prepare_image_like_inputs(               ...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ing,     SizeDict,     is_torch_tensor, ) from ...processing_utils import Unpack from ...utils import (     TensorTy...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `reduce_label`

Occurrences: 3

Context: ...image_processing_beit_fast.BeitImageProcessorFast.reduce_label     def reduce_label(self, labels: list["torch.Te...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `reorder_images`

Occurrences: 3

Context: ...mageProcessorFast,     group_images_by_shape,     reorder_images, ) from ...image_utils import (     IMAGENET_STAN...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...e and normalize             stacked_images = self.rescale_and_normalize(                 stacked_images, do_rescale, resc...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...olation: Optional["F.InterpolationMode"],         rescale_factor: Optional[float],         crop_size: Optional[Siz...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `resized_images`

Occurrences: 2

Context: ...    # Reorder images to original sequence         resized_images = reorder_images(resized_images_grouped, grouped_...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `resized_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         resized_images_grouped = {}          # Process each group of images with...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `resized_logits`

Occurrences: 2

Context: ...   for idx in range(len(logits)):                 resized_logits = torch.nn.functional.interpolate(               ...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...float]]],         disable_grouping: bool,         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `segmentation_maps`

Occurrences: 6

Context: ...        self,         images: ImageInput,         segmentation_maps: Optional[ImageInput] = None,         **kwargs: U...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `segmentation_maps_kwargs`

Occurrences: 3

Context: ...hannelDimension.FIRST,             )              segmentation_maps_kwargs = kwargs.copy()             segmentation_maps_kwa...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `semantic_map`

Occurrences: 2

Context: ...n_corners=False                 )                 semantic_map = resized_logits[0].argmax(dim=0)                ...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `semantic_segmentation`

Occurrences: 8

Context: ...ill not be resized.          Returns:             semantic_segmentation: `list[torch.Tensor]` of length `batch_size`, whe...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `shortest_edge`

Occurrences: 1

Context: ...   image_std = IMAGENET_STANDARD_STD     size = {"shortest_edge": 256}     default_to_square = False     crop_siz...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `stacked_images`

Occurrences: 10

Context: ... of images with the same shape         for shape, stacked_images in grouped_images.items():             if do_resi...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `target_sizes`

Occurrences: 10

Context: ...post_process_semantic_segmentation(self, outputs, target_sizes: Optional[list[tuple]] = None):         """      ...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...hFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors)      # Copied from transformers.m...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `torch`

Occurrences: 13

Context: ...2."""  from typing import Optional, Union  import torch from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ... typing import Optional, Union  import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `transformers.models.beit.image_processing_beit_fast.BeitImageProcessorFast.post_process_semantic_segmentation`

Occurrences: 1

Context: ...}, tensor_type=return_tensors)      # Copied from transformers.models.beit.image_processing_beit_fast.BeitImageProcessorFast.post_process_semantic_segmentation with Beit->MobileNetV2     def post_process_seman...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `transformers.models.beit.image_processing_beit_fast.BeitImageProcessorFast.reduce_label`

Occurrences: 1

Context: ...    super().__init__(**kwargs)      # Copied from transformers.models.beit.image_processing_beit_fast.BeitImageProcessorFast.reduce_label     def reduce_label(self, labels: list["torch.Te...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Image processor class for MobileNetV2."""  from typing import Optional, Union  import torch from torchvi...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...normalize = True     do_reduce_labels = False     valid_kwargs = MobileNetV2ImageProcessorKwargs      def __init...

[View in documentation](image_processing_mobilenet_v2_fast.py_docs.md)

