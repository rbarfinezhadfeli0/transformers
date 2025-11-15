# Keywords: image_processing_dpt_fast.py

**File**: `src/transformers/models/dpt/image_processing_dpt_fast.py`
**Keywords extracted**: 118

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ...eature from ...image_processing_utils_fast import BaseImageProcessorFast from ...image_transforms import group_images_by_s...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `BatchFeature`

Occurrences: 5

Context: ...tional as F  from ...image_processing_base import BatchFeature from ...image_processing_utils_fast import BaseIm...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `ChannelDimension`

Occurrences: 3

Context: ...NET_STANDARD_MEAN,     IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     Size...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `DPTImageProcessorFast`

Occurrences: 2

Context: ..._height, width=new_width)   @auto_docstring class DPTImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `DPTImageProcessorKwargs`

Occurrences: 5

Context: ...quires_backends from .image_processing_dpt import DPTImageProcessorKwargs   if TYPE_CHECKING:     from ...modeling_outputs ...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `DepthEstimatorOutput`

Occurrences: 4

Context: ...YPE_CHECKING:     from ...modeling_outputs import DepthEstimatorOutput   def get_resize_output_image_size(     input_ima...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2025 HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `ImageInput`

Occurrences: 6

Context: ... IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     SizeDict,     is_tor...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 6

Context: ...ize: SizeDict,         interpolation: Optional["F.InterpolationMode"],         do_center_crop: bool,         crop_siz...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `Iterable`

Occurrences: 2

Context: ...License.  import math from collections.abc import Iterable from typing import TYPE_CHECKING, Optional, Union...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions and depth PIL images.         Only supports PyTorch.          Args:             outputs ([`DepthEstim...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `SizeDict`

Occurrences: 7

Context: ...sion,     ImageInput,     PILImageResampling,     SizeDict,     is_torch_tensor, ) from ...processing_utils ...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...ollections.abc import Iterable from typing import TYPE_CHECKING, Optional, Union  import torch from torchvision.t...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `TensorType`

Occurrences: 6

Context: ...ocessing_utils import Unpack from ...utils import TensorType, auto_docstring, requires_backends from .image_pr...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ...s_torch_tensor, ) from ...processing_utils import Unpack from ...utils import TensorType, auto_docstring, ...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...gits) != len(target_sizes):                 raise ValueError(                     "Make sure that you pass in ...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ple_of = 1     keep_aspect_ratio = False      def __init__(self, **kwargs: Unpack[DPTImageProcessorKwargs]):...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `_get_pad`

Occurrences: 3

Context: ...    height, width = image.shape[-2:]          def _get_pad(size, size_divisor):             new_size = math....

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `_preprocess`

Occurrences: 3

Context: ...uce_labels"] = False         batch_feature = self._preprocess(images, **images_kwargs)          if segmentation...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `_preprocess_image_like_inputs`

Occurrences: 1

Context: ...ess(images, segmentation_maps, **kwargs)      def _preprocess_image_like_inputs(         self,         images: ImageInput,       ...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `align_corners`

Occurrences: 2

Context: ...(dim=0), size=target_sizes[idx], mode="bilinear", align_corners=False                 )                 semantic_...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...ls import Unpack from ...utils import TensorType, auto_docstring, requires_backends from .image_processing_dpt imp...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `batch_feature`

Occurrences: 3

Context: ...images_kwargs["do_reduce_labels"] = False         batch_feature = self._preprocess(images, **images_kwargs)      ...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...           target_sizes (`list[Tuple]` of length `batch_size`, *optional*):                 List of tuples cor...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...enter_crop:                 stacked_images = self.center_crop(stacked_images, crop_size)             if do_pad:...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... limitations under the License.  import math from collections.abc import Iterable from typing import TYPE_CHECKING,...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `constrain_to_multiple_of`

Occurrences: 3

Context: ...: bool,     multiple: int, ) -> SizeDict:     def constrain_to_multiple_of(val, multiple, min_val=0, max_val=None):         ...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `crop_size`

Occurrences: 3

Context: ...4, "width": 384}     default_to_square = True     crop_size = None     do_resize = True     do_center_crop = ...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `default_to_square`

Occurrences: 1

Context: ..._STD     size = {"height": 384, "width": 384}     default_to_square = True     crop_size = None     do_resize = True ...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `disable_grouping`

Occurrences: 5

Context: ...ool,         size_divisor: Optional[int],         disable_grouping: Optional[bool],         return_tensors: Optional...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `do_center_crop`

Occurrences: 3

Context: ...rue     crop_size = None     do_resize = True     do_center_crop = None     do_rescale = True     do_normalize = T...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `do_convert_rgb`

Occurrences: 4

Context: ... segmentation_maps: Optional[ImageInput],         do_convert_rgb: bool,         input_data_format: ChannelDimensio...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `do_normalize`

Occurrences: 4

Context: ...  do_center_crop = None     do_rescale = True     do_normalize = True     do_reduce_labels = None      valid_kwa...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `do_pad`

Occurrences: 3

Context: ...e      valid_kwargs = DPTImageProcessorKwargs     do_pad = False     rescale_factor = 1 / 255     ensure_m...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `do_reduce_labels`

Occurrences: 4

Context: ...    do_rescale = True     do_normalize = True     do_reduce_labels = None      valid_kwargs = DPTImageProcessorKwarg...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `do_rescale`

Occurrences: 4

Context: ...   do_resize = True     do_center_crop = None     do_rescale = True     do_normalize = True     do_reduce_labe...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...default_to_square = True     crop_size = None     do_resize = True     do_center_crop = None     do_rescale =...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `ensure_multiple_of`

Occurrences: 7

Context: ...  do_pad = False     rescale_factor = 1 / 255     ensure_multiple_of = 1     keep_aspect_ratio = False      def __init...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `expected_ndims`

Occurrences: 1

Context: ...        images=segmentation_maps,                 expected_ndims=2,                 do_convert_rgb=False,         ...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `functional`

Occurrences: 3

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_base import BatchF...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 2

Context: ...odeling_outputs import DepthEstimatorOutput   def get_resize_output_image_size(     input_image: "torch.Tensor",     output_size...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 3

Context: ...mageProcessorFast from ...image_transforms import group_images_by_shape, reorder_images from ...image_utils import (     ...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `grouped_images`

Occurrences: 4

Context: ...Group images by size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 4

Context: ...size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...t):     resample = PILImageResampling.BICUBIC     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `image_processing_base`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_base import BatchFeature from ...image_processing_util...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `image_processing_dpt`

Occurrences: 1

Context: ...nsorType, auto_docstring, requires_backends from .image_processing_dpt import DPTImageProcessorKwargs   if TYPE_CHECKING...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...image_processing_base import BatchFeature from ...image_processing_utils_fast import BaseImageProcessorFast from ...image_trans...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...CUBIC     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET_STANDARD_STD     size = {"height": 384...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ..._utils_fast import BaseImageProcessorFast from ...image_transforms import group_images_by_shape, reorder_images from...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ort group_images_by_shape, reorder_images from ...image_utils import (     IMAGENET_STANDARD_MEAN,     IMAGENET...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `images_kwargs`

Occurrences: 3

Context: ...nput_data_format, device=device         )         images_kwargs = kwargs.copy()         images_kwargs["do_reduce_...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `input_data_format`

Occurrences: 4

Context: ...mageInput],         do_convert_rgb: bool,         input_data_format: ChannelDimension,         device: Optional[Union...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `input_height`

Occurrences: 3

Context: ...val / multiple) * multiple          return x      input_height, input_width = input_image.shape[-2:]     output_...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `input_image`

Occurrences: 2

Context: ...torOutput   def get_resize_output_image_size(     input_image: "torch.Tensor",     output_size: Union[int, Iter...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `input_width`

Occurrences: 3

Context: ...) * multiple          return x      input_height, input_width = input_image.shape[-2:]     output_height, outpu...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `is_torch_tensor`

Occurrences: 2

Context: ...eInput,     PILImageResampling,     SizeDict,     is_torch_tensor, ) from ...processing_utils import Unpack from .....

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `keep_aspect_ratio`

Occurrences: 10

Context: ...,     output_size: Union[int, Iterable[int]],     keep_aspect_ratio: bool,     multiple: int, ) -> SizeDict:     def ...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `math`

Occurrences: 4

Context: ...ions and # limitations under the License.  import math from collections.abc import Iterable from typing ...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `max_val`

Occurrences: 3

Context: ...onstrain_to_multiple_of(val, multiple, min_val=0, max_val=None):         x = round(val / multiple) * multip...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `min_val`

Occurrences: 2

Context: ...:     def constrain_to_multiple_of(val, multiple, min_val=0, max_val=None):         x = round(val / multipl...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...geProcessorKwargs   if TYPE_CHECKING:     from ...modeling_outputs import DepthEstimatorOutput   def get_resize_outp...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `modular_dpt`

Occurrences: 2

Context: ...ically generated from src/transformers/models/dpt/modular_dpt.py. #               Do NOT edit this file manuall...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `new_height`

Occurrences: 2

Context: ...eight             scale_width = scale_height      new_height = constrain_to_multiple_of(scale_height * input_h...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `new_size`

Occurrences: 2

Context: ...    def _get_pad(size, size_divisor):             new_size = math.ceil(size / size_divisor) * size_divisor  ...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...ale_height * input_height, multiple=multiple)     new_width = constrain_to_multiple_of(scale_width * input_wi...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `output_height`

Occurrences: 2

Context: ..._height, input_width = input_image.shape[-2:]     output_height, output_width = output_size      # determine new ...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `output_size`

Occurrences: 5

Context: ..._image_size(     input_image: "torch.Tensor",     output_size: Union[int, Iterable[int]],     keep_aspect_ratio...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `output_width`

Occurrences: 2

Context: ...width = input_image.shape[-2:]     output_height, output_width = output_size      # determine new height and wid...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `pad_bottom`

Occurrences: 2

Context: ...n pad_size_left, pad_size_right          pad_top, pad_bottom = _get_pad(height, size_divisor)         pad_left...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `pad_image`

Occurrences: 2

Context: ... if do_pad:                 stacked_images = self.pad_image(stacked_images, size_divisor)             # Fused...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `pad_left`

Occurrences: 2

Context: ...d_bottom = _get_pad(height, size_divisor)         pad_left, pad_right = _get_pad(width, size_divisor)       ...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `pad_right`

Occurrences: 2

Context: ... _get_pad(height, size_divisor)         pad_left, pad_right = _get_pad(width, size_divisor)         padding =...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `pad_size`

Occurrences: 3

Context: ...l(size / size_divisor) * size_divisor             pad_size = new_size - size             pad_size_left = pad...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `pad_size_left`

Occurrences: 3

Context: ...           pad_size = new_size - size             pad_size_left = pad_size // 2             pad_size_right = pad_...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `pad_size_right`

Occurrences: 2

Context: ...        pad_size_left = pad_size // 2             pad_size_right = pad_size - pad_size_left             return pad...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `pad_top`

Occurrences: 2

Context: ...    return pad_size_left, pad_size_right          pad_top, pad_bottom = _get_pad(height, size_divisor)     ...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...on_maps, **segmentation_maps_kwargs             ).pixel_values             batch_feature["labels"] = processed_s...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `post_process_depth_estimation`

Occurrences: 1

Context: ...om)         return F.pad(image, padding)      def post_process_depth_estimation(         self,         outputs: "DepthEstimatorOu...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `post_process_semantic_segmentation`

Occurrences: 1

Context: ...data={"pixel_values": processed_images})      def post_process_semantic_segmentation(self, outputs, target_sizes: Optional[list[tuple]...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `predicted_depth`

Occurrences: 6

Context: ...        requires_backends(self, "torch")          predicted_depth = outputs.predicted_depth          if (target_siz...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `preprocess`

Occurrences: 3

Context: ...        return label      @auto_docstring     def preprocess(         self,         images: ImageInput,       ...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `processed_images`

Occurrences: 5

Context: ...d_images_grouped[shape] = stacked_images          processed_images = reorder_images(processed_images_grouped, groupe...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         processed_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `processed_segmentation_maps`

Occurrences: 4

Context: ...    if segmentation_maps is not None:             processed_segmentation_maps = self._prepare_image_like_inputs(               ...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ing,     SizeDict,     is_torch_tensor, ) from ...processing_utils import Unpack from ...utils import TensorType, au...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `reduce_label`

Occurrences: 2

Context: ...gs]):         super().__init__(**kwargs)      def reduce_label(self, labels: list["torch.Tensor"]):         for ...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `reorder_images`

Occurrences: 3

Context: ......image_transforms import group_images_by_shape, reorder_images from ...image_utils import (     IMAGENET_STANDAR...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ... from ...utils import TensorType, auto_docstring, requires_backends from .image_processing_dpt import DPTImageProcess...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...e and normalize             stacked_images = self.rescale_and_normalize(                 stacked_images, do_rescale, resc...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `rescale_factor`

Occurrences: 3

Context: ... = DPTImageProcessorKwargs     do_pad = False     rescale_factor = 1 / 255     ensure_multiple_of = 1     keep_asp...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `resize`

Occurrences: 5

Context: ... do_resize:                 stacked_images = self.resize(                     image=stacked_images,       ...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `resized_images`

Occurrences: 2

Context: ...ed_images_grouped[shape] = stacked_images         resized_images = reorder_images(resized_images_grouped, grouped_...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `resized_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         resized_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `resized_logits`

Occurrences: 2

Context: ...   for idx in range(len(logits)):                 resized_logits = torch.nn.functional.interpolate(               ...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...        disable_grouping: Optional[bool],         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `scale_height`

Occurrences: 5

Context: ...ut_size      # determine new height and width     scale_height = output_height / input_height     scale_width = ...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `scale_width`

Occurrences: 5

Context: ...  scale_height = output_height / input_height     scale_width = output_width / input_width      if keep_aspect_...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `segmentation_maps`

Occurrences: 6

Context: ...        self,         images: ImageInput,         segmentation_maps: Optional[ImageInput] = None,         **kwargs: U...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `segmentation_maps_kwargs`

Occurrences: 3

Context: ...hannelDimension.FIRST,             )              segmentation_maps_kwargs = kwargs.copy()             segmentation_maps_kwa...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `semantic_map`

Occurrences: 2

Context: ...n_corners=False                 )                 semantic_map = resized_logits[0].argmax(dim=0)                ...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `semantic_segmentation`

Occurrences: 8

Context: ...ill not be resized.          Returns:             semantic_segmentation: `list[torch.Tensor]` of length `batch_size`, whe...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `size_divisor`

Occurrences: 10

Context: ..._of: Optional[int],         do_pad: bool,         size_divisor: Optional[int],         disable_grouping: Optiona...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `stacked_images`

Occurrences: 12

Context: ...   resized_images_grouped = {}         for shape, stacked_images in grouped_images.items():             if do_resi...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `target_size`

Occurrences: 3

Context: ...izes is None else target_sizes         for depth, target_size in zip(predicted_depth, target_sizes):           ...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `target_sizes`

Occurrences: 18

Context: ...post_process_semantic_segmentation(self, outputs, target_sizes: Optional[list[tuple]] = None):         """      ...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `torch`

Occurrences: 23

Context: ...ing import TYPE_CHECKING, Optional, Union  import torch from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ...TYPE_CHECKING, Optional, Union  import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt math from collections.abc import Iterable from typing import TYPE_CHECKING, Optional, Union  import tor...

[View in documentation](image_processing_dpt_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...normalize = True     do_reduce_labels = None      valid_kwargs = DPTImageProcessorKwargs     do_pad = False     ...

[View in documentation](image_processing_dpt_fast.py_docs.md)

