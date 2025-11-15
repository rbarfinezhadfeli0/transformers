# Keywords: image_processing_depth_pro_fast.py

**File**: `src/transformers/models/depth_pro/image_processing_depth_pro_fast.py`
**Keywords extracted**: 66

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 3

Context: ...eature from ...image_processing_utils_fast import BaseImageProcessorFast, group_images_by_shape, reorder_images from ...im...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `BaseImageProcessorFast._preprocess`

Occurrences: 1

Context: ... normalizing,     # which makes it different from BaseImageProcessorFast._preprocess     def _preprocess(         self,         images...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...mport torch  from ...image_processing_base import BatchFeature from ...image_processing_utils_fast import BaseIm...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `DepthPro`

Occurrences: 2

Context: ...er the License. """Fast Image processor class for DepthPro."""  from typing import TYPE_CHECKING, Optional, ...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `DepthProDepthEstimatorOutput`

Occurrences: 3

Context: ...YPE_CHECKING:     from .modeling_depth_pro import DepthProDepthEstimatorOutput   from torchvision.transforms.v2 import functiona...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `DepthProImageProcessor`

Occurrences: 1

Context: ...rmers.models.depth_pro.image_processing_depth_pro.DepthProImageProcessor.post_process_depth_estimation     def post_proces...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `DepthProImageProcessorFast`

Occurrences: 2

Context: ...requires(backends=("torchvision", "torch")) class DepthProImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 1

Context: ...ize: SizeDict,         interpolation: Optional["F.InterpolationMode"],         do_center_crop: bool,         crop_siz...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `SizeDict`

Occurrences: 3

Context: ...MAGENET_STANDARD_STD,     PILImageResampling,     SizeDict,     pil_torch_interpolation_mapping, ) from ...u...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...cessor class for DepthPro."""  from typing import TYPE_CHECKING, Optional, Union  import torch  from ...image_pro...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `TensorType`

Occurrences: 6

Context: ...terpolation_mapping, ) from ...utils import (     TensorType,     auto_docstring,     logging,     requires_ba...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...given in `outputs`.          Raises:             `ValueError`:                 If the lengths of `predicted_de...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `_preprocess`

Occurrences: 2

Context: ...ch makes it different from BaseImageProcessorFast._preprocess     def _preprocess(         self,         images...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...ing, ) from ...utils import (     TensorType,     auto_docstring,     logging,     requires_backends, ) from ...ut...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...the depth predictions. Can be a tensor of shape `(batch_size, 2)`                 or a list of tuples `(height...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...tionMode"],         do_center_crop: bool,         crop_size: SizeDict,         do_rescale: bool,         resc...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `depth_pro`

Occurrences: 1

Context: ...n_tensors)      # Copied from transformers.models.depth_pro.image_processing_depth_pro.DepthProImageProcessor...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `disable_grouping`

Occurrences: 3

Context: ...std: Optional[Union[float, list[float]]],         disable_grouping: Optional[bool],         return_tensors: Optional...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `do_center_crop`

Occurrences: 1

Context: ...olation: Optional["F.InterpolationMode"],         do_center_crop: bool,         crop_size: SizeDict,         do_re...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...6}     do_resize = True     do_rescale = True     do_normalize = True      # DepthPro resizes image after rescal...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...t": 1536, "width": 1536}     do_resize = True     do_rescale = True     do_normalize = True      # DepthPro re...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `do_resize`

Occurrences: 3

Context: ...TD     size = {"height": 1536, "width": 1536}     do_resize = True     do_rescale = True     do_normalize = T...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `field_of_view`

Occurrences: 3

Context: ...d of view (degrees) and focal length (pixels) if `field_of_view` is given in `outputs`.          Raises:         ...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `focal_length`

Occurrences: 5

Context: ...(predicted_depth, fov, target_sizes):             focal_length = None             if target_size is not None:   ...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `fov_value`

Occurrences: 4

Context: ...izes is None else target_sizes         for depth, fov_value, target_size in zip(predicted_depth, fov, target_...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `functional`

Occurrences: 2

Context: ...torOutput   from torchvision.transforms.v2 import functional as F   logger = logging.get_logger(__name__)   @a...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...orms.v2 import functional as F   logger = logging.get_logger(__name__)   @auto_docstring @requires(backends=("...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 2

Context: ...cessing_utils_fast import BaseImageProcessorFast, group_images_by_shape, reorder_images from ...image_utils import (     ...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `grouped_images`

Occurrences: 2

Context: ... Group images by size for batched scaling         grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 2

Context: ... size for batched scaling         grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...):     resample = PILImageResampling.BILINEAR     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `image_processing_base`

Occurrences: 1

Context: ..._CHECKING, Optional, Union  import torch  from ...image_processing_base import BatchFeature from ...image_processing_util...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `image_processing_depth_pro`

Occurrences: 1

Context: ...      # Copied from transformers.models.depth_pro.image_processing_depth_pro.DepthProImageProcessor.post_process_depth_estimat...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...image_processing_base import BatchFeature from ...image_processing_utils_fast import BaseImageProcessorFast, group_images_by_sh...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...INEAR     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET_STANDARD_STD     size = {"height": 153...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...st, group_images_by_shape, reorder_images from ...image_utils import (     IMAGENET_STANDARD_MEAN,     IMAGENET...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...  logging,     requires_backends, ) from ...utils.import_utils import requires   if TYPE_CHECKING:     from .mod...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `modeling_depth_pro`

Occurrences: 1

Context: ...ils import requires   if TYPE_CHECKING:     from .modeling_depth_pro import DepthProDepthEstimatorOutput   from torchv...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `pil_torch_interpolation_mapping`

Occurrences: 2

Context: ...RD_STD,     PILImageResampling,     SizeDict,     pil_torch_interpolation_mapping, ) from ...utils import (     TensorType,     aut...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...cessed_images          return BatchFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors) ...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `post_process_depth_estimation`

Occurrences: 2

Context: ...image_processing_depth_pro.DepthProImageProcessor.post_process_depth_estimation     def post_process_depth_estimation(         se...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `predicted_depth`

Occurrences: 5

Context: ...        requires_backends(self, "torch")          predicted_depth = outputs.predicted_depth         fov = outputs.f...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `predicted_depths`

Occurrences: 1

Context: ... `ValueError`:                 If the lengths of `predicted_depths`, `fovs`, or `target_sizes` are mismatched.      ...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `processed_images`

Occurrences: 5

Context: ...d_images_grouped[shape] = stacked_images          processed_images = reorder_images(processed_images_grouped, groupe...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         processed_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `reorder_images`

Occurrences: 2

Context: ...rt BaseImageProcessorFast, group_images_by_shape, reorder_images from ...image_utils import (     IMAGENET_STANDAR...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `requires`

Occurrences: 2

Context: ...res_backends, ) from ...utils.import_utils import requires   if TYPE_CHECKING:     from .modeling_depth_pro ...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ... TensorType,     auto_docstring,     logging,     requires_backends, ) from ...utils.import_utils import requires   i...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...e and normalize             stacked_images = self.rescale_and_normalize(                 stacked_images, do_rescale, resc...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...size: SizeDict,         do_rescale: bool,         rescale_factor: float,         do_normalize: bool,         image...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...        disable_grouping: Optional[bool],         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `stacked_images`

Occurrences: 6

Context: ... processed_images_grouped = {}         for shape, stacked_images in grouped_images.items():             # Fused re...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `target_size`

Occurrences: 4

Context: ...e else target_sizes         for depth, fov_value, target_size in zip(predicted_depth, fov, target_sizes):      ...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `target_sizes`

Occurrences: 9

Context: ... outputs: "DepthProDepthEstimatorOutput",         target_sizes: Optional[Union[TensorType, list[tuple[int, int]]...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...hFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors)      # Copied from transformers.m...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `torch`

Occurrences: 9

Context: ...ing import TYPE_CHECKING, Optional, Union  import torch  from ...image_processing_base import BatchFeatur...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ...th_pro import DepthProDepthEstimatorOutput   from torchvision.transforms.v2 import functional as F   logger = logging.get_log...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `transformers.models.depth_pro.image_processing_depth_pro.DepthProImageProcessor.post_process_depth_estimation`

Occurrences: 1

Context: ...}, tensor_type=return_tensors)      # Copied from transformers.models.depth_pro.image_processing_depth_pro.DepthProImageProcessor.post_process_depth_estimation     def post_process_depth_estimation(         se...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...Fast Image processor class for DepthPro."""  from typing import TYPE_CHECKING, Optional, Union  import tor...

[View in documentation](image_processing_depth_pro_fast.py_docs.md)

