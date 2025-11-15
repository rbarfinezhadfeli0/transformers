# Keywords: image_processing_superpoint_fast.py

**File**: `src/transformers/models/superpoint/image_processing_superpoint_fast.py`
**Keywords extracted**: 59

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... from ...image_processing_utils_fast import (     BaseImageProcessorFast,     group_images_by_shape,     reorder_images, )...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...port torch  from ...image_processing_utils import BatchFeature from ...image_processing_utils_fast import (     ...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 1

Context: ..._resize: bool,         interpolation: Optional["F.InterpolationMode"],         do_grayscale: bool,         disable_gr...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `SizeDict`

Occurrences: 2

Context: ....image_utils import (     PILImageResampling,     SizeDict, ) from ...processing_utils import Unpack from .....

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `SuperPointForKeypointDetection`

Occurrences: 1

Context: ...         """         Converts the raw output of [`SuperPointForKeypointDetection`] into lists of keypoints, scores and descriptors...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `SuperPointImageProcessorFast`

Occurrences: 2

Context: ...e, num_output_channels=3)   @auto_docstring class SuperPointImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `SuperPointImageProcessorKwargs`

Occurrences: 3

Context: ...tring, ) from .image_processing_superpoint import SuperPointImageProcessorKwargs   if TYPE_CHECKING:     from .modeling_superpoint...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `SuperPointKeypointDescriptionOutput`

Occurrences: 3

Context: ...PE_CHECKING:     from .modeling_superpoint import SuperPointKeypointDescriptionOutput  import torchvision.transforms.v2.functional as F...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...ssor class for Superpoint."""  from typing import TYPE_CHECKING, Optional, Union  import torch  from ...image_pro...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `TensorType`

Occurrences: 3

Context: ...ng_utils import Unpack from ...utils import (     TensorType,     auto_docstring, ) from .image_processing_sup...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...,     SizeDict, ) from ...processing_utils import Unpack from ...utils import (     TensorType,     auto_d...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...uts.mask) != len(target_sizes):             raise ValueError("Make sure that you pass in as many target sizes ...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._kwargs = SuperPointImageProcessorKwargs      def __init__(self, **kwargs: Unpack[SuperPointImageProcessorKw...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...gs]):         super().__init__(**kwargs)      def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...Unpack from ...utils import (     TensorType,     auto_docstring, ) from .image_processing_superpoint import Super...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ...e[int, int]]`):                 Tensor of shape `(batch_size, 2)` or list of tuples (`Tuple[int, int]`) contai...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `convert_to_grayscale`

Occurrences: 2

Context: ...[..., 1, :, :] == image[..., 2, :, :]     )   def convert_to_grayscale(     image: "torch.Tensor", ) -> "torch.Tensor": ...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `default_to_square`

Occurrences: 1

Context: ...NEAR     size = {"height": 480, "width": 640}     default_to_square = False     do_resize = True     do_rescale = Tru...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `disable_grouping`

Occurrences: 3

Context: ...lationMode"],         do_grayscale: bool,         disable_grouping: bool,         return_tensors: Union[str, TensorT...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `do_grayscale`

Occurrences: 2

Context: ...olation: Optional["F.InterpolationMode"],         do_grayscale: bool,         disable_grouping: bool,         re...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ...o_rescale = True     rescale_factor = 1 / 255     do_normalize = None     valid_kwargs = SuperPointImageProcesso...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...efault_to_square = False     do_resize = True     do_rescale = True     rescale_factor = 1 / 255     do_normal...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `do_resize`

Occurrences: 3

Context: ..., "width": 640}     default_to_square = False     do_resize = True     do_rescale = True     rescale_factor =...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 2

Context: ...ils_fast import (     BaseImageProcessorFast,     group_images_by_shape,     reorder_images, ) from ...image_utils import...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `grouped_images`

Occurrences: 2

Context: ...         **kwargs,     ) -> BatchFeature:         grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 2

Context: ...s,     ) -> BatchFeature:         grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `image_mask`

Occurrences: 2

Context: ...to(torch.int32)          results = []         for image_mask, keypoints, scores, descriptors in zip(          ...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `image_processing_superpoint`

Occurrences: 1

Context: ...ort (     TensorType,     auto_docstring, ) from .image_processing_superpoint import SuperPointImageProcessorKwargs   if TYPE_C...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ..._CHECKING, Optional, Union  import torch  from ...image_processing_utils import BatchFeature from ...image_processing_util...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_processing_utils_fast import (     BaseImageProcessorFast,     group_im...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `image_sizes`

Occurrences: 5

Context: ...   if isinstance(target_sizes, list):             image_sizes = torch.tensor(target_sizes, device=outputs.mask....

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...up_images_by_shape,     reorder_images, ) from ...image_utils import (     PILImageResampling,     SizeDict, ) ...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `is_grayscale`

Occurrences: 2

Context: ...t torchvision.transforms.v2.functional as F   def is_grayscale(     image: "torch.Tensor", ):     """Checks if a...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `masked_keypoints`

Occurrences: 5

Context: ...mage_sizes = torch.flip(image_sizes, [1])         masked_keypoints = outputs.keypoints * image_sizes[:, None]       ...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `modeling_superpoint`

Occurrences: 1

Context: ...mageProcessorKwargs   if TYPE_CHECKING:     from .modeling_superpoint import SuperPointKeypointDescriptionOutput  impor...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `num_output_channels`

Occurrences: 1

Context: ...return image     return F.rgb_to_grayscale(image, num_output_channels=3)   @auto_docstring class SuperPointImageProcess...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...ocessed_images         return BatchFeature(data={"pixel_values": processed_images})      def post_process_keypoi...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `post_process_keypoint_detection`

Occurrences: 1

Context: ...data={"pixel_values": processed_images})      def post_process_keypoint_detection(         self, outputs: "SuperPointKeypointDescri...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `processed_images`

Occurrences: 5

Context: ...ed_images_grouped[shape] = stacked_images         processed_images = reorder_images(processed_images_grouped, groupe...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         processed_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...(     PILImageResampling,     SizeDict, ) from ...processing_utils import Unpack from ...utils import (     TensorTy...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `reorder_images`

Occurrences: 2

Context: ...mageProcessorFast,     group_images_by_shape,     reorder_images, ) from ...image_utils import (     PILImageResam...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `rescale_factor`

Occurrences: 3

Context: ...se     do_resize = True     do_rescale = True     rescale_factor = 1 / 255     do_normalize = None     valid_kwarg...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...le: bool,         disable_grouping: bool,         return_tensors: Union[str, TensorType],         **kwargs,     ) ...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `rgb_to_grayscale`

Occurrences: 1

Context: ...ayscale(image):         return image     return F.rgb_to_grayscale(image, num_output_channels=3)   @auto_docstring c...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `stacked_images`

Occurrences: 8

Context: ... processed_images_grouped = {}         for shape, stacked_images in grouped_images.items():             if do_gray...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `target_sizes`

Occurrences: 9

Context: ..., outputs: "SuperPointKeypointDescriptionOutput", target_sizes: Union[TensorType, list[tuple]]     ) -> list[dic...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `torch`

Occurrences: 16

Context: ...ing import TYPE_CHECKING, Optional, Union  import torch  from ...image_processing_utils import BatchFeatu...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `torchvision.transforms.v2.functional`

Occurrences: 1

Context: ...mport SuperPointKeypointDescriptionOutput  import torchvision.transforms.v2.functional as F   def is_grayscale(     image: "torch.Tensor...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...st Image processor class for Superpoint."""  from typing import TYPE_CHECKING, Optional, Union  import tor...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...cale_factor = 1 / 255     do_normalize = None     valid_kwargs = SuperPointImageProcessorKwargs      def __init_...

[View in documentation](image_processing_superpoint_fast.py_docs.md)

