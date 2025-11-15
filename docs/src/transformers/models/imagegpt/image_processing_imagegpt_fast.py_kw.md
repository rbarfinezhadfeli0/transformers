# Keywords: image_processing_imagegpt_fast.py

**File**: `src/transformers/models/imagegpt/image_processing_imagegpt_fast.py`
**Keywords extracted**: 65

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... from ...image_processing_utils_fast import (     BaseImageProcessorFast, ) from ...image_transforms import group_images_b...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...ional as F  from ...image_processing_utils import BatchFeature from ...image_processing_utils_fast import (     ...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `ImageGPTImageProcessorFast`

Occurrences: 2

Context: ...rn torch.argmin(d, dim=1)   @auto_docstring class ImageGPTImageProcessorFast(BaseImageProcessorFast):     model_input_names = ...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `ImageGPTImageProcessorKwargs`

Occurrences: 3

Context: ...cstring, ) from .image_processing_imagegpt import ImageGPTImageProcessorKwargs   def squared_euclidean_distance_torch(a: torch.T...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 1

Context: ...ict[str, int],         interpolation: Optional["F.InterpolationMode"],         do_center_crop: bool,         crop_siz...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `Optional`

Occurrences: 9

Context: ...cessor class for ImageGPT."""  from typing import Optional, Union  import numpy as np import torch from torc...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `PILImageResampling`

Occurrences: 2

Context: ..._shape, reorder_images from ...image_utils import PILImageResampling from ...processing_utils import Unpack from ...ut...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...ng_utils import Unpack from ...utils import (     TensorType,     auto_docstring, ) from .image_processing_ima...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...ILImageResampling from ...processing_utils import Unpack from ...utils import (     TensorType,     auto_d...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...       if clusters is None:                 raise ValueError("Clusters must be provided for color quantization...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...id_kwargs = ImageGPTImageProcessorKwargs      def __init__(         self,         clusters: Optional[Union[l...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...().__init__(clusters=clusters, **kwargs)      def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `as_tensor`

Occurrences: 2

Context: ...preprocess`.         """         clusters = torch.as_tensor(clusters, dtype=torch.float32) if clusters is not...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...Unpack from ...utils import (     TensorType,     auto_docstring, ) from .image_processing_imagegpt import ImageGP...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...enter_crop:                 stacked_images = self.center_crop(stacked_images, crop_size)             # Fused re...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `clusters_torch`

Occurrences: 2

Context: ...usters might be passed as list/numpy)             clusters_torch = (                 torch.as_tensor(clusters, dty...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `color_quantize_torch`

Occurrences: 2

Context: ...urn d  # (N, M) tensor of squared distances   def color_quantize_torch(x: torch.Tensor, clusters: torch.Tensor) -> torch...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `crop_size`

Occurrences: 2

Context: ...tionMode"],         do_center_crop: bool,         crop_size: dict[str, int],         do_rescale: bool,       ...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `disable_grouping`

Occurrences: 7

Context: ...[list, np.ndarray, torch.Tensor]] = None,         disable_grouping: Optional[bool] = None,         return_tensors: O...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `do_center_crop`

Occurrences: 2

Context: ...olation: Optional["F.InterpolationMode"],         do_center_crop: bool,         crop_size: dict[str, int],        ...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `do_color_quantize`

Occurrences: 3

Context: ..."]     resample = PILImageResampling.BILINEAR     do_color_quantize = True     clusters = None     image_mean = [0.5,...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...e_std = [0.5, 0.5, 0.5]     do_rescale = True     do_normalize = True     valid_kwargs = ImageGPTImageProcessorK...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ....5, 0.5, 0.5]     image_std = [0.5, 0.5, 0.5]     do_rescale = True     do_normalize = True     valid_kwargs =...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `do_resize`

Occurrences: 3

Context: ...lf,         images: list["torch.Tensor"],         do_resize: bool,         size: dict[str, int],         inte...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `functional`

Occurrences: 1

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils import Batch...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 4

Context: ...eProcessorFast, ) from ...image_transforms import group_images_by_shape, reorder_images from ...image_utils import PILIma...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `grouped_images`

Occurrences: 6

Context: ...Group images by size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 6

Context: ...size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ... do_color_quantize = True     clusters = None     image_mean = [0.5, 0.5, 0.5]     image_std = [0.5, 0.5, 0.5]...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `image_processing_imagegpt`

Occurrences: 1

Context: ...ort (     TensorType,     auto_docstring, ) from .image_processing_imagegpt import ImageGPTImageProcessorKwargs   def squared...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils import BatchFeature from ...image_processing_util...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_processing_utils_fast import (     BaseImageProcessorFast, ) from ...im...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...sters = None     image_mean = [0.5, 0.5, 0.5]     image_std = [0.5, 0.5, 0.5]     do_rescale = True     do_no...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...st import (     BaseImageProcessorFast, ) from ...image_transforms import group_images_by_shape, reorder_images from...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ort group_images_by_shape, reorder_images from ...image_utils import PILImageResampling from ...processing_util...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `input_ids`

Occurrences: 7

Context: ...aseImageProcessorFast):     model_input_names = ["input_ids"]     resample = PILImageResampling.BILINEAR     ...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `input_ids_grouped`

Occurrences: 3

Context: ...   )             # Process each group             input_ids_grouped = {}              for shape, stacked_images in gr...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...PTImageProcessorFast(BaseImageProcessorFast):     model_input_names = ["input_ids"]     resample = PILImageResampling...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `n_clusters`

Occurrences: 2

Context: ... of flattened pixel RGB values         clusters: (n_clusters, 3) tensor of cluster RGB values      Returns:   ...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...T."""  from typing import Optional, Union  import numpy as np import torch from torchvision.transforms.v2...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `pixel_values`

Occurrences: 9

Context: ...d_images_grouped[shape] = stacked_images          pixel_values = reorder_images(processed_images_grouped, groupe...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         processed_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ...image_utils import PILImageResampling from ...processing_utils import Unpack from ...utils import (     TensorTy...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `reorder_images`

Occurrences: 4

Context: ......image_transforms import group_images_by_shape, reorder_images from ...image_utils import PILImageResampling fro...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...e and normalize             stacked_images = self.rescale_and_normalize(                 stacked_images, do_rescale, resc...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...dict[str, int],         do_rescale: bool,         rescale_factor: float,         do_normalize: bool,         image...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `resized_images`

Occurrences: 2

Context: ...ed_images_grouped[shape] = stacked_images         resized_images = reorder_images(resized_images_grouped, grouped_...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `resized_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         resized_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ... disable_grouping: Optional[bool] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `squared_euclidean_distance_torch`

Occurrences: 2

Context: ...magegpt import ImageGPTImageProcessorKwargs   def squared_euclidean_distance_torch(a: torch.Tensor, b: torch.Tensor) -> torch.Tensor...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `stacked_images`

Occurrences: 14

Context: ...   resized_images_grouped = {}         for shape, stacked_images in grouped_images.items():             if do_resi...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `tensor_type`

Occurrences: 2

Context: ...f return_tensors else input_ids},                 tensor_type=return_tensors,             )          pixel_valu...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...xel_values}, tensor_type=return_tensors)      def to_dict(self):         # Convert torch tensors to lists f...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `torch`

Occurrences: 25

Context: ...import Optional, Union  import numpy as np import torch from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ...onal, Union  import numpy as np import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...Fast Image processor class for ImageGPT."""  from typing import Optional, Union  import numpy as np import...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...    do_rescale = True     do_normalize = True     valid_kwargs = ImageGPTImageProcessorKwargs      def __init__(...

[View in documentation](image_processing_imagegpt_fast.py_docs.md)

