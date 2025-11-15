# Keywords: image_processing_glpn_fast.py

**File**: `src/transformers/models/glpn/image_processing_glpn_fast.py`
**Keywords extracted**: 55

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ...eature from ...image_processing_utils_fast import BaseImageProcessorFast, group_images_by_shape, reorder_images from ...im...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...ional as F  from ...image_processing_utils import BatchFeature from ...image_processing_utils_fast import BaseIm...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `GLPNImageProcessorFast`

Occurrences: 2

Context: ... GLPNImageProcessorKwargs   @auto_docstring class GLPNImageProcessorFast(BaseImageProcessorFast):     do_resize = True    ...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `GLPNImageProcessorKwargs`

Occurrences: 2

Context: ...es_backends, ) from .image_processing_glpn import GLPNImageProcessorKwargs   @auto_docstring class GLPNImageProcessorFast(Ba...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 6

Context: ..._divisor: int,         interpolation: Optional["F.InterpolationMode"] = None,         antialias: bool = True,        ...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `Optional`

Occurrences: 10

Context: ... processor class for GLPN."""  from typing import Optional, Union  import torch from torchvision.transforms....

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...nal depth predictions.         Mirrors slow GLPN: PyTorch interpolate w/ bicubic, align_corners=False.     ...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `SizeDict`

Occurrences: 3

Context: ....image_utils import (     PILImageResampling,     SizeDict, ) from ...utils import (     TensorType,     aut...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...pling,     SizeDict, ) from ...utils import (     TensorType,     auto_docstring,     requires_backends, ) fro...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...rpolation, antialias=antialias         )      def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `_validate_preprocess_kwargs`

Occurrences: 2

Context: ... valid_kwargs = GLPNImageProcessorKwargs      def _validate_preprocess_kwargs(self, **kwargs):         # pop `do_resize` to not...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `align_corners`

Occurrences: 2

Context: ...irrors slow GLPN: PyTorch interpolate w/ bicubic, align_corners=False.         """         requires_backends(self...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...ict, ) from ...utils import (     TensorType,     auto_docstring,     requires_backends, ) from .image_processing_...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `disable_grouping`

Occurrences: 3

Context: ...tional[Union[float, list[float]]] = None,         disable_grouping: Optional[bool] = None,         return_tensors: O...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `do_normalize`

Occurrences: 2

Context: ...escale_factor: Optional[float] = 1 / 255,         do_normalize: bool = False,         image_mean: Optional[Union...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...BaseImageProcessorFast):     do_resize = True     do_rescale = True     rescale_factor = 1 / 255     resample ...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `do_resize`

Occurrences: 5

Context: ...PNImageProcessorFast(BaseImageProcessorFast):     do_resize = True     do_rescale = True     rescale_factor =...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `functional`

Occurrences: 2

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils import Batch...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 2

Context: ...cessing_utils_fast import BaseImageProcessorFast, group_images_by_shape, reorder_images from ...image_utils import (     ...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `grouped_images`

Occurrences: 2

Context: ...         **kwargs,     ) -> BatchFeature:         grouped_images, grouped_index = group_images_by_shape(images, di...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `grouped_index`

Occurrences: 2

Context: ...s,     ) -> BatchFeature:         grouped_images, grouped_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `image_mean`

Occurrences: 2

Context: ... 255,         do_normalize: bool = False,         image_mean: Optional[Union[float, list[float]]] = None,     ...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `image_processing_glpn`

Occurrences: 1

Context: ...   auto_docstring,     requires_backends, ) from .image_processing_glpn import GLPNImageProcessorKwargs   @auto_docstring...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils import BatchFeature from ...image_processing_util...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_processing_utils_fast import BaseImageProcessorFast, group_images_by_sh...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `image_std`

Occurrences: 2

Context: ...tional[Union[float, list[float]]] = None,         image_std: Optional[Union[float, list[float]]] = None,     ...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...st, group_images_by_shape, reorder_images from ...image_utils import (     PILImageResampling,     SizeDict, ) ...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `new_h`

Occurrences: 2

Context: ...n to the closest multiple of size_divisor         new_h = height // size_divisor * size_divisor         n...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `new_w`

Occurrences: 2

Context: ...h = height // size_divisor * size_divisor         new_w = width // size_divisor * size_divisor         re...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...ocessed_images         return BatchFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors) ...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `post_process_depth_estimation`

Occurrences: 1

Context: ...sed_images}, tensor_type=return_tensors)      def post_process_depth_estimation(self, outputs, target_sizes=None):         """   ...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `predicted_depth`

Occurrences: 5

Context: ...         requires_backends(self, "torch")         predicted_depth = outputs.predicted_depth          results = []  ...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `processed_groups`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         processed_groups = {}          for shape, stacked_images in groupe...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `processed_images`

Occurrences: 5

Context: ...processed_groups[shape] = stacked_images          processed_images = reorder_images(processed_groups, grouped_index)...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `reorder_images`

Occurrences: 2

Context: ...rt BaseImageProcessorFast, group_images_by_shape, reorder_images from ...image_utils import (     PILImageResampli...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ... import (     TensorType,     auto_docstring,     requires_backends, ) from .image_processing_glpn import GLPNImagePr...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...=interpolation)             stacked_images = self.rescale_and_normalize(                 stacked_images, do_rescale, resc...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `rescale_factor`

Occurrences: 3

Context: ...):     do_resize = True     do_rescale = True     rescale_factor = 1 / 255     resample = PILImageResampling.BILIN...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `resize`

Occurrences: 4

Context: ...()._validate_preprocess_kwargs(**kwargs)      def resize(         self,         image: "torch.Tensor",    ...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ... disable_grouping: Optional[bool] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `size_divisor`

Occurrences: 10

Context: ...55     resample = PILImageResampling.BILINEAR     size_divisor = 32     valid_kwargs = GLPNImageProcessorKwargs ...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `stacked_images`

Occurrences: 6

Context: ...        processed_groups = {}          for shape, stacked_images in grouped_images.items():             if do_resi...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `target_size`

Occurrences: 3

Context: ...ne] * predicted_depth.shape[0]         for depth, target_size in zip(predicted_depth, target_sizes):           ...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `target_sizes`

Occurrences: 4

Context: ... def post_process_depth_estimation(self, outputs, target_sizes=None):         """         Convert raw model outp...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...hFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors)      def post_process_depth_estim...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `torch`

Occurrences: 9

Context: ...N."""  from typing import Optional, Union  import torch from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ... typing import Optional, Union  import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ... """Fast Image processor class for GLPN."""  from typing import Optional, Union  import torch from torchvi...

[View in documentation](image_processing_glpn_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...mageResampling.BILINEAR     size_divisor = 32     valid_kwargs = GLPNImageProcessorKwargs      def _validate_pre...

[View in documentation](image_processing_glpn_fast.py_docs.md)

