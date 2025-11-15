# Keywords: modular_dpt.py

**File**: `src/transformers/models/dpt/modular_dpt.py`
**Keywords extracted**: 98

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ...eature from ...image_processing_utils_fast import BaseImageProcessorFast from ...image_transforms import group_images_by_s...

[View in documentation](modular_dpt.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...mport torch  from ...image_processing_base import BatchFeature from ...image_processing_utils_fast import BaseIm...

[View in documentation](modular_dpt.py_docs.md)

### `BeitImageProcessorFast`

Occurrences: 2

Context: ..., ) from ..beit.image_processing_beit_fast import BeitImageProcessorFast from .image_processing_dpt import DPTImageProcess...

[View in documentation](modular_dpt.py_docs.md)

### `DPTImageProcessorFast`

Occurrences: 2

Context: ..._height, width=new_width)   @auto_docstring class DPTImageProcessorFast(BeitImageProcessorFast):     resample = PILImageR...

[View in documentation](modular_dpt.py_docs.md)

### `DPTImageProcessorKwargs`

Occurrences: 2

Context: ...geProcessorFast from .image_processing_dpt import DPTImageProcessorKwargs   if TYPE_CHECKING:     from ...modeling_outputs ...

[View in documentation](modular_dpt.py_docs.md)

### `DepthEstimatorOutput`

Occurrences: 4

Context: ...YPE_CHECKING:     from ...modeling_outputs import DepthEstimatorOutput  from torchvision.transforms.v2 import functional...

[View in documentation](modular_dpt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](modular_dpt.py_docs.md)

### `InterpolationMode`

Occurrences: 6

Context: ...ize: SizeDict,         interpolation: Optional["F.InterpolationMode"] = None,         antialias: bool = True,        ...

[View in documentation](modular_dpt.py_docs.md)

### `Iterable`

Occurrences: 2

Context: ...License.  import math from collections.abc import Iterable from typing import TYPE_CHECKING, Optional, Union...

[View in documentation](modular_dpt.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions and depth PIL images.         Only supports PyTorch.          Args:             outputs ([`DepthEstim...

[View in documentation](modular_dpt.py_docs.md)

### `SizeDict`

Occurrences: 7

Context: ...MAGENET_STANDARD_STD,     PILImageResampling,     SizeDict, ) from ...utils import (     TensorType,     aut...

[View in documentation](modular_dpt.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...ollections.abc import Iterable from typing import TYPE_CHECKING, Optional, Union  import torch  from ...image_pro...

[View in documentation](modular_dpt.py_docs.md)

### `TensorType`

Occurrences: 6

Context: ...pling,     SizeDict, ) from ...utils import (     TensorType,     auto_docstring,     requires_backends, ) fro...

[View in documentation](modular_dpt.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ... size.height or not size.width:             raise ValueError(f"The size dictionary must contain the keys 'heig...

[View in documentation](modular_dpt.py_docs.md)

### `_get_pad`

Occurrences: 3

Context: ...    height, width = image.shape[-2:]          def _get_pad(size, size_divisor):             new_size = math....

[View in documentation](modular_dpt.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...om)         return F.pad(image, padding)      def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](modular_dpt.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...).unsqueeze(1), size=target_size, mode="bicubic", align_corners=False                 ).squeeze()              re...

[View in documentation](modular_dpt.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...ict, ) from ...utils import (     TensorType,     auto_docstring,     requires_backends, ) from ..beit.image_proce...

[View in documentation](modular_dpt.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ...`, *optional*):                 Tensor of shape `(batch_size, 2)` or list of tuples (`Tuple[int, int]`) contai...

[View in documentation](modular_dpt.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...enter_crop:                 stacked_images = self.center_crop(stacked_images, crop_size)             if do_pad:...

[View in documentation](modular_dpt.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... limitations under the License.  import math from collections.abc import Iterable from typing import TYPE_CHECKING,...

[View in documentation](modular_dpt.py_docs.md)

### `constrain_to_multiple_of`

Occurrences: 3

Context: ...: bool,     multiple: int, ) -> SizeDict:     def constrain_to_multiple_of(val, multiple, min_val=0, max_val=None):         ...

[View in documentation](modular_dpt.py_docs.md)

### `crop_size`

Occurrences: 3

Context: ...multiple_of = 1     keep_aspect_ratio = False     crop_size = None     do_center_crop = None     do_reduce_la...

[View in documentation](modular_dpt.py_docs.md)

### `disable_grouping`

Occurrences: 5

Context: ...ool,         size_divisor: Optional[int],         disable_grouping: Optional[bool],         return_tensors: Optional...

[View in documentation](modular_dpt.py_docs.md)

### `do_center_crop`

Occurrences: 3

Context: ...eep_aspect_ratio = False     crop_size = None     do_center_crop = None     do_reduce_labels = None      valid_kwa...

[View in documentation](modular_dpt.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...4}     do_resize = True     do_rescale = True     do_normalize = True     do_pad = False     rescale_factor = 1 ...

[View in documentation](modular_dpt.py_docs.md)

### `do_pad`

Occurrences: 3

Context: ...    do_rescale = True     do_normalize = True     do_pad = False     rescale_factor = 1 / 255     ensure_m...

[View in documentation](modular_dpt.py_docs.md)

### `do_reduce_labels`

Occurrences: 3

Context: ...   crop_size = None     do_center_crop = None     do_reduce_labels = None      valid_kwargs = DPTImageProcessorKwarg...

[View in documentation](modular_dpt.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...ght": 384, "width": 384}     do_resize = True     do_rescale = True     do_normalize = True     do_pad = False...

[View in documentation](modular_dpt.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ..._STD     size = {"height": 384, "width": 384}     do_resize = True     do_rescale = True     do_normalize = T...

[View in documentation](modular_dpt.py_docs.md)

### `ensure_multiple_of`

Occurrences: 7

Context: ...  do_pad = False     rescale_factor = 1 / 255     ensure_multiple_of = 1     keep_aspect_ratio = False     crop_size =...

[View in documentation](modular_dpt.py_docs.md)

### `functional`

Occurrences: 2

Context: ...atorOutput  from torchvision.transforms.v2 import functional as F   def get_resize_output_image_size(     inpu...

[View in documentation](modular_dpt.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 2

Context: ...vision.transforms.v2 import functional as F   def get_resize_output_image_size(     input_image: "torch.Tensor",     output_size...

[View in documentation](modular_dpt.py_docs.md)

### `group_images_by_shape`

Occurrences: 3

Context: ...mageProcessorFast from ...image_transforms import group_images_by_shape, reorder_images from ...image_utils import (     ...

[View in documentation](modular_dpt.py_docs.md)

### `grouped_images`

Occurrences: 4

Context: ...Group images by size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](modular_dpt.py_docs.md)

### `grouped_images_index`

Occurrences: 4

Context: ...size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](modular_dpt.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...t):     resample = PILImageResampling.BICUBIC     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET...

[View in documentation](modular_dpt.py_docs.md)

### `image_processing_base`

Occurrences: 1

Context: ..._CHECKING, Optional, Union  import torch  from ...image_processing_base import BatchFeature from ...image_processing_util...

[View in documentation](modular_dpt.py_docs.md)

### `image_processing_beit_fast`

Occurrences: 1

Context: ...o_docstring,     requires_backends, ) from ..beit.image_processing_beit_fast import BeitImageProcessorFast from .image_process...

[View in documentation](modular_dpt.py_docs.md)

### `image_processing_dpt`

Occurrences: 1

Context: ...ing_beit_fast import BeitImageProcessorFast from .image_processing_dpt import DPTImageProcessorKwargs   if TYPE_CHECKING...

[View in documentation](modular_dpt.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...image_processing_base import BatchFeature from ...image_processing_utils_fast import BaseImageProcessorFast from ...image_trans...

[View in documentation](modular_dpt.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...CUBIC     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET_STANDARD_STD     size = {"height": 384...

[View in documentation](modular_dpt.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ..._utils_fast import BaseImageProcessorFast from ...image_transforms import group_images_by_shape, reorder_images from...

[View in documentation](modular_dpt.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ort group_images_by_shape, reorder_images from ...image_utils import (     IMAGENET_STANDARD_MEAN,     IMAGENET...

[View in documentation](modular_dpt.py_docs.md)

### `input_height`

Occurrences: 3

Context: ...val / multiple) * multiple          return x      input_height, input_width = input_image.shape[-2:]     output_...

[View in documentation](modular_dpt.py_docs.md)

### `input_image`

Occurrences: 2

Context: ...onal as F   def get_resize_output_image_size(     input_image: "torch.Tensor",     output_size: Union[int, Iter...

[View in documentation](modular_dpt.py_docs.md)

### `input_width`

Occurrences: 3

Context: ...) * multiple          return x      input_height, input_width = input_image.shape[-2:]     output_height, outpu...

[View in documentation](modular_dpt.py_docs.md)

### `keep_aspect_ratio`

Occurrences: 10

Context: ...,     output_size: Union[int, Iterable[int]],     keep_aspect_ratio: bool,     multiple: int, ) -> SizeDict:     def ...

[View in documentation](modular_dpt.py_docs.md)

### `math`

Occurrences: 4

Context: ...ions and # limitations under the License.  import math from collections.abc import Iterable from typing ...

[View in documentation](modular_dpt.py_docs.md)

### `max_val`

Occurrences: 3

Context: ...onstrain_to_multiple_of(val, multiple, min_val=0, max_val=None):         x = round(val / multiple) * multip...

[View in documentation](modular_dpt.py_docs.md)

### `min_val`

Occurrences: 2

Context: ...:     def constrain_to_multiple_of(val, multiple, min_val=0, max_val=None):         x = round(val / multipl...

[View in documentation](modular_dpt.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...geProcessorKwargs   if TYPE_CHECKING:     from ...modeling_outputs import DepthEstimatorOutput  from torchvision.tra...

[View in documentation](modular_dpt.py_docs.md)

### `new_height`

Occurrences: 2

Context: ...eight             scale_width = scale_height      new_height = constrain_to_multiple_of(scale_height * input_h...

[View in documentation](modular_dpt.py_docs.md)

### `new_size`

Occurrences: 2

Context: ...    def _get_pad(size, size_divisor):             new_size = math.ceil(size / size_divisor) * size_divisor  ...

[View in documentation](modular_dpt.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...ale_height * input_height, multiple=multiple)     new_width = constrain_to_multiple_of(scale_width * input_wi...

[View in documentation](modular_dpt.py_docs.md)

### `output_height`

Occurrences: 2

Context: ..._height, input_width = input_image.shape[-2:]     output_height, output_width = output_size      # determine new ...

[View in documentation](modular_dpt.py_docs.md)

### `output_size`

Occurrences: 5

Context: ..._image_size(     input_image: "torch.Tensor",     output_size: Union[int, Iterable[int]],     keep_aspect_ratio...

[View in documentation](modular_dpt.py_docs.md)

### `output_width`

Occurrences: 2

Context: ...width = input_image.shape[-2:]     output_height, output_width = output_size      # determine new height and wid...

[View in documentation](modular_dpt.py_docs.md)

### `pad_bottom`

Occurrences: 2

Context: ...n pad_size_left, pad_size_right          pad_top, pad_bottom = _get_pad(height, size_divisor)         pad_left...

[View in documentation](modular_dpt.py_docs.md)

### `pad_image`

Occurrences: 2

Context: ...rpolation, antialias=antialias         )      def pad_image(         self,         image: "torch.Tensor",    ...

[View in documentation](modular_dpt.py_docs.md)

### `pad_left`

Occurrences: 2

Context: ...d_bottom = _get_pad(height, size_divisor)         pad_left, pad_right = _get_pad(width, size_divisor)       ...

[View in documentation](modular_dpt.py_docs.md)

### `pad_right`

Occurrences: 2

Context: ... _get_pad(height, size_divisor)         pad_left, pad_right = _get_pad(width, size_divisor)         padding =...

[View in documentation](modular_dpt.py_docs.md)

### `pad_size`

Occurrences: 3

Context: ...l(size / size_divisor) * size_divisor             pad_size = new_size - size             pad_size_left = pad...

[View in documentation](modular_dpt.py_docs.md)

### `pad_size_left`

Occurrences: 3

Context: ...           pad_size = new_size - size             pad_size_left = pad_size // 2             pad_size_right = pad_...

[View in documentation](modular_dpt.py_docs.md)

### `pad_size_right`

Occurrences: 2

Context: ...        pad_size_left = pad_size // 2             pad_size_right = pad_size - pad_size_left             return pad...

[View in documentation](modular_dpt.py_docs.md)

### `pad_top`

Occurrences: 2

Context: ...    return pad_size_left, pad_size_right          pad_top, pad_bottom = _get_pad(height, size_divisor)     ...

[View in documentation](modular_dpt.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...ocessed_images         return BatchFeature(data={"pixel_values": processed_images})      def post_process_depth_...

[View in documentation](modular_dpt.py_docs.md)

### `post_process_depth_estimation`

Occurrences: 1

Context: ...data={"pixel_values": processed_images})      def post_process_depth_estimation(         self,         outputs: "DepthEstimatorOu...

[View in documentation](modular_dpt.py_docs.md)

### `predicted_depth`

Occurrences: 6

Context: ...        requires_backends(self, "torch")          predicted_depth = outputs.predicted_depth          if (target_siz...

[View in documentation](modular_dpt.py_docs.md)

### `processed_images`

Occurrences: 5

Context: ...d_images_grouped[shape] = stacked_images          processed_images = reorder_images(processed_images_grouped, groupe...

[View in documentation](modular_dpt.py_docs.md)

### `processed_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         processed_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](modular_dpt.py_docs.md)

### `reduce_label`

Occurrences: 1

Context: ...   if do_reduce_labels:             images = self.reduce_label(images)          # Group images by size for batch...

[View in documentation](modular_dpt.py_docs.md)

### `reorder_images`

Occurrences: 3

Context: ......image_transforms import group_images_by_shape, reorder_images from ...image_utils import (     IMAGENET_STANDAR...

[View in documentation](modular_dpt.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ... import (     TensorType,     auto_docstring,     requires_backends, ) from ..beit.image_processing_beit_fast import ...

[View in documentation](modular_dpt.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...e and normalize             stacked_images = self.rescale_and_normalize(                 stacked_images, do_rescale, resc...

[View in documentation](modular_dpt.py_docs.md)

### `rescale_factor`

Occurrences: 3

Context: ...ue     do_normalize = True     do_pad = False     rescale_factor = 1 / 255     ensure_multiple_of = 1     keep_asp...

[View in documentation](modular_dpt.py_docs.md)

### `resize`

Occurrences: 5

Context: ...  valid_kwargs = DPTImageProcessorKwargs      def resize(         self,         image: "torch.Tensor",    ...

[View in documentation](modular_dpt.py_docs.md)

### `resized_images`

Occurrences: 2

Context: ...ed_images_grouped[shape] = stacked_images         resized_images = reorder_images(resized_images_grouped, grouped_...

[View in documentation](modular_dpt.py_docs.md)

### `resized_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         resized_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](modular_dpt.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...        disable_grouping: Optional[bool],         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](modular_dpt.py_docs.md)

### `scale_height`

Occurrences: 5

Context: ...ut_size      # determine new height and width     scale_height = output_height / input_height     scale_width = ...

[View in documentation](modular_dpt.py_docs.md)

### `scale_width`

Occurrences: 5

Context: ...  scale_height = output_height / input_height     scale_width = output_width / input_width      if keep_aspect_...

[View in documentation](modular_dpt.py_docs.md)

### `size_divisor`

Occurrences: 10

Context: ...     self,         image: "torch.Tensor",         size_divisor: int = 1,     ) -> "torch.Tensor":         r"""  ...

[View in documentation](modular_dpt.py_docs.md)

### `stacked_images`

Occurrences: 12

Context: ...   resized_images_grouped = {}         for shape, stacked_images in grouped_images.items():             if do_resi...

[View in documentation](modular_dpt.py_docs.md)

### `target_size`

Occurrences: 3

Context: ...izes is None else target_sizes         for depth, target_size in zip(predicted_depth, target_sizes):           ...

[View in documentation](modular_dpt.py_docs.md)

### `target_sizes`

Occurrences: 8

Context: ...         outputs: "DepthEstimatorOutput",         target_sizes: Optional[Union[TensorType, list[tuple[int, int]]...

[View in documentation](modular_dpt.py_docs.md)

### `torch`

Occurrences: 13

Context: ...ing import TYPE_CHECKING, Optional, Union  import torch  from ...image_processing_base import BatchFeatur...

[View in documentation](modular_dpt.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ...odeling_outputs import DepthEstimatorOutput  from torchvision.transforms.v2 import functional as F   def get_resize_output_im...

[View in documentation](modular_dpt.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt math from collections.abc import Iterable from typing import TYPE_CHECKING, Optional, Union  import tor...

[View in documentation](modular_dpt.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...nter_crop = None     do_reduce_labels = None      valid_kwargs = DPTImageProcessorKwargs      def resize(       ...

[View in documentation](modular_dpt.py_docs.md)

