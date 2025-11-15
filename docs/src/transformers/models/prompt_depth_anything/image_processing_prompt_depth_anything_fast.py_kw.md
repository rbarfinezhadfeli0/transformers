# Keywords: image_processing_prompt_depth_anything_fast.py

**File**: `src/transformers/models/prompt_depth_anything/image_processing_prompt_depth_anything_fast.py`
**Keywords extracted**: 106

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... from ...image_processing_utils_fast import (     BaseImageProcessorFast,     group_images_by_shape,     reorder_images, )...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `BatchFeature`

Occurrences: 4

Context: ...nal, Union  from ...image_processing_utils import BatchFeature from ...processing_utils import Unpack   if TYPE_...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `ChannelDimension`

Occurrences: 2

Context: ...NET_STANDARD_MEAN,     IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     Size...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `DepthEstimatorOutput`

Occurrences: 4

Context: ...YPE_CHECKING:     from ...modeling_outputs import DepthEstimatorOutput import torch from torchvision.transforms.v2 impor...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `ImageInput`

Occurrences: 6

Context: ... IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     SizeDict, ) from ......

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 3

Context: ...e_of: int = 1,         interpolation: Optional["F.InterpolationMode"] = None,     ) -> "torch.Tensor":         """   ...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `PromptDepthAnything`

Occurrences: 2

Context: ...er the License. """Fast Image processor class for PromptDepthAnything."""  import math from typing import TYPE_CHECKING...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `PromptDepthAnythingImageProcessorFast`

Occurrences: 2

Context: ...n (new_height, new_width)   @auto_docstring class PromptDepthAnythingImageProcessorFast(BaseImageProcessorFast):     model_input_names = ...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `PromptDepthAnythingImageProcessorKwargs`

Occurrences: 5

Context: ...om .image_processing_prompt_depth_anything import PromptDepthAnythingImageProcessorKwargs   def _constrain_to_multiple_of(val, multiple, mi...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...ge.shape[-2:]          # Match slow processor and PyTorch convention: width->left/right, height->top/bottom...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `SizeDict`

Occurrences: 4

Context: ...sion,     ImageInput,     PILImageResampling,     SizeDict, ) from ...utils import (     TensorType,     aut...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...DepthAnything."""  import math from typing import TYPE_CHECKING, Optional, Union  from ...image_processing_utils ...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `TensorType`

Occurrences: 7

Context: ...pling,     SizeDict, ) from ...utils import (     TensorType,     auto_docstring,     requires_backends, ) fro...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ...port BatchFeature from ...processing_utils import Unpack   if TYPE_CHECKING:     from ...modeling_outputs ...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...mpt_depths) != len(images):                 raise ValueError(                     f"Number of prompt depth ima...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... PromptDepthAnythingImageProcessorKwargs      def __init__(self, **kwargs: Unpack[PromptDepthAnythingImagePr...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `_constrain_to_multiple_of`

Occurrences: 3

Context: ...ort PromptDepthAnythingImageProcessorKwargs   def _constrain_to_multiple_of(val, multiple, min_val=0, max_val=None):     """C...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `_get_pad`

Occurrences: 3

Context: ...ultiple of size_divisor.         """          def _get_pad(size, size_divisor):             new_size = math....

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `_get_resize_output_image_size`

Occurrences: 2

Context: ...il(val / multiple) * multiple      return x   def _get_resize_output_image_size(     input_image: "torch.Tensor",     output_size...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `_preprocess`

Occurrences: 3

Context: ...the standard pipeline         pixel_values = self._preprocess(images, return_tensors=return_tensors, **kwargs) ...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `_preprocess_image_like_inputs`

Occurrences: 1

Context: ...ng=padding)          return padded_image      def _preprocess_image_like_inputs(         self,         images: ImageInput,       ...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...).unsqueeze(1), size=target_size, mode="bicubic", align_corners=False                 ).squeeze()              re...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...ict, ) from ...utils import (     TensorType,     auto_docstring,     requires_backends, ) from .image_processing_...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ...`, *optional*):                 Tensor of shape `(batch_size, 2)` or list of tuples (`tuple[int, int]`) contai...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `disable_grouping`

Occurrences: 5

Context: ...float]]],         do_pad: Optional[bool],         disable_grouping: Optional[bool],         ensure_multiple_of: Opti...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `do_convert_rgb`

Occurrences: 3

Context: ...are_image_like_inputs(             images=images, do_convert_rgb=False, input_data_format=input_data_format, devic...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...4}     do_resize = True     do_rescale = True     do_normalize = True     keep_aspect_ratio = False     ensure_m...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `do_pad`

Occurrences: 3

Context: ...pect_ratio = False     ensure_multiple_of = 1     do_pad = False     size_divisor = None     prompt_scale_...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...ght": 384, "width": 384}     do_resize = True     do_rescale = True     do_normalize = True     keep_aspect_ra...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `do_resize`

Occurrences: 3

Context: ..._STD     size = {"height": 384, "width": 384}     do_resize = True     do_rescale = True     do_normalize = T...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `ensure_multiple_of`

Occurrences: 7

Context: ...ormalize = True     keep_aspect_ratio = False     ensure_multiple_of = 1     do_pad = False     size_divisor = None   ...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `expected_ndims`

Occurrences: 1

Context: ...[0].device if images else device,                 expected_ndims=2,             )              # Validate prompt_d...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `final_prompt_depths`

Occurrences: 5

Context: ...s ({len(images)})"                 )              final_prompt_depths = []             for depth in processed_prompt_de...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `functional`

Occurrences: 2

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils_fast import ...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 3

Context: ...ils_fast import (     BaseImageProcessorFast,     group_images_by_shape,     reorder_images, ) from ...image_utils import...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `grouped_images`

Occurrences: 4

Context: ...omptDepthAnything parameters.         """         grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 4

Context: ...g parameters.         """         grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `height_pad`

Occurrences: 2

Context: ...forms.Pad.html         # So: (left=width_pad, top=height_pad, right=width_pad, bottom=height_pad)         padd...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ..."]      resample = PILImageResampling.BICUBIC     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `image_processing_prompt_depth_anything`

Occurrences: 1

Context: ...   auto_docstring,     requires_backends, ) from .image_processing_prompt_depth_anything import PromptDepthAnythingImageProcessorKwargs   ...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ng import TYPE_CHECKING, Optional, Union  from ...image_processing_utils import BatchFeature from ...processing_utils impo...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils_fast import (     BaseImageProcessorFast,     group_im...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...CUBIC     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET_STANDARD_STD     size = {"height": 384...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...up_images_by_shape,     reorder_images, ) from ...image_utils import (     IMAGENET_STANDARD_MEAN,     IMAGENET...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `input_data_format`

Occurrences: 5

Context: ...      prompt_depth: Optional[ImageInput],         input_data_format: ChannelDimension,         device: Optional[Union...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `input_height`

Occurrences: 3

Context: ...Get the output size for resizing an image."""     input_height, input_width = input_image.shape[-2:]     output_...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `input_image`

Occurrences: 2

Context: ...return x   def _get_resize_output_image_size(     input_image: "torch.Tensor",     output_size: tuple[int, int]...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `input_width`

Occurrences: 3

Context: ... size for resizing an image."""     input_height, input_width = input_image.shape[-2:]     output_height, outpu...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `keep_aspect_ratio`

Occurrences: 9

Context: ...ch.Tensor",     output_size: tuple[int, int],     keep_aspect_ratio: bool,     multiple: int, ) -> tuple[int, int]:  ...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `math`

Occurrences: 4

Context: ...ocessor class for PromptDepthAnything."""  import math from typing import TYPE_CHECKING, Optional, Union...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `max_val`

Occurrences: 3

Context: ...onstrain_to_multiple_of(val, multiple, min_val=0, max_val=None):     """Constrain a value to be a multiple ...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `min_val`

Occurrences: 2

Context: ...gs   def _constrain_to_multiple_of(val, multiple, min_val=0, max_val=None):     """Constrain a value to be ...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...ngImageProcessorFast(BaseImageProcessorFast):     model_input_names = ["pixel_values", "prompt_depth"]      resample ...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...ils import Unpack   if TYPE_CHECKING:     from ...modeling_outputs import DepthEstimatorOutput import torch from tor...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `new_height`

Occurrences: 2

Context: ...eight             scale_width = scale_height      new_height = _constrain_to_multiple_of(scale_height * input_...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `new_size`

Occurrences: 2

Context: ...    def _get_pad(size, size_divisor):             new_size = math.ceil(size / size_divisor) * size_divisor  ...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...ale_height * input_height, multiple=multiple)     new_width = _constrain_to_multiple_of(scale_width * input_w...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `output_height`

Occurrences: 2

Context: ..._height, input_width = input_image.shape[-2:]     output_height, output_width = output_size      # determine new ...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `output_size`

Occurrences: 6

Context: ..._image_size(     input_image: "torch.Tensor",     output_size: tuple[int, int],     keep_aspect_ratio: bool,   ...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `output_width`

Occurrences: 2

Context: ...width = input_image.shape[-2:]     output_height, output_width = output_size      # determine new height and wid...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `pad_image`

Occurrences: 2

Context: ...  interpolation=interpolation,         )      def pad_image(         self,         image: "torch.Tensor",    ...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `pad_size`

Occurrences: 3

Context: ...l(size / size_divisor) * size_divisor             pad_size = new_size - size             pad_size_left = pad...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `pad_size_bottom`

Occurrences: 2

Context: ...et_pad(width, size_divisor)         pad_size_top, pad_size_bottom = _get_pad(height, size_divisor)          # Use t...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `pad_size_left`

Occurrences: 5

Context: ...           pad_size = new_size - size             pad_size_left = pad_size // 2             pad_size_right = pad_...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `pad_size_right`

Occurrences: 4

Context: ...        pad_size_left = pad_size // 2             pad_size_right = pad_size - pad_size_left             return pad...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `pad_size_top`

Occurrences: 2

Context: ...ize_right = _get_pad(width, size_divisor)         pad_size_top, pad_size_bottom = _get_pad(height, size_divisor)...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `padded_image`

Occurrences: 2

Context: ...ize_top, pad_size_right, pad_size_bottom]         padded_image = F.pad(image, padding=padding)          return p...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ...aseImageProcessorFast):     model_input_names = ["pixel_values", "prompt_depth"]      resample = PILImageResampl...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `post_process_depth_estimation`

Occurrences: 1

Context: ... dim=0)          return processed_images      def post_process_depth_estimation(         self,         outputs: "DepthEstimatorOu...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `predicted_depth`

Occurrences: 6

Context: ...        requires_backends(self, "torch")          predicted_depth = outputs.predicted_depth          if (target_siz...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `preprocess`

Occurrences: 3

Context: ...).__init__(**kwargs)      @auto_docstring     def preprocess(         self,         images: ImageInput,       ...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `processed_images`

Occurrences: 4

Context: ...d_images_grouped[shape] = stacked_images          processed_images = reorder_images(processed_images_grouped, groupe...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         processed_images_grouped = {}          for shape, stacked_images in groupe...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `processed_prompt_depths`

Occurrences: 4

Context: ...         if prompt_depth is not None:             processed_prompt_depths = self._prepare_image_like_inputs(               ...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...processing_utils import Unpack   if TYPE_CHECKING:     from ...mod...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `prompt_depth`

Occurrences: 8

Context: ...rFast):     model_input_names = ["pixel_values", "prompt_depth"]      resample = PILImageResampling.BICUBIC     ...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `prompt_depths`

Occurrences: 1

Context: ...ed_ndims=2,             )              # Validate prompt_depths has same length as images as in slow processor   ...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `prompt_scale_to_meter`

Occurrences: 3

Context: ... 1     do_pad = False     size_divisor = None     prompt_scale_to_meter = 0.001     valid_kwargs = PromptDepthAnythingIma...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `reorder_images`

Occurrences: 3

Context: ...mageProcessorFast,     group_images_by_shape,     reorder_images, ) from ...image_utils import (     IMAGENET_STAN...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ... import (     TensorType,     auto_docstring,     requires_backends, ) from .image_processing_prompt_depth_anything i...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...images.items():             stacked_images = self.rescale_and_normalize(                 stacked_images, do_rescale, resc...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...polationMode"],         do_rescale: bool,         rescale_factor: float,         do_normalize: bool,         image...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `resize_with_aspect_ratio`

Occurrences: 2

Context: ...eprocess(images, prompt_depth, **kwargs)      def resize_with_aspect_ratio(         self,         image: "torch.Tensor",    ...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `resized_images`

Occurrences: 2

Context: ...d_images_grouped[shape] = stacked_images          resized_images = reorder_images(resized_images_grouped, grouped_...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `resized_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         resized_images_grouped = {}          for shape, stacked_images in groupe...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `return_tensors`

Occurrences: 8

Context: ...t_scale_to_meter: Optional[float] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `scale_height`

Occurrences: 5

Context: ...ut_size      # determine new height and width     scale_height = output_height / input_height     scale_width = ...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `scale_width`

Occurrences: 5

Context: ...  scale_height = output_height / input_height     scale_width = output_width / input_width      if keep_aspect_...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `size_divisor`

Occurrences: 11

Context: ...    ensure_multiple_of = 1     do_pad = False     size_divisor = None     prompt_scale_to_meter = 0.001     vali...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `stacked_images`

Occurrences: 10

Context: ...  resized_images_grouped = {}          for shape, stacked_images in grouped_images.items():             if do_resi...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `target_size`

Occurrences: 3

Context: ...izes is None else target_sizes         for depth, target_size in zip(predicted_depth, target_sizes):           ...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `target_sizes`

Occurrences: 8

Context: ...         outputs: "DepthEstimatorOutput",         target_sizes: Optional[Union[TensorType, list[tuple[int, int]]...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...pt_depths          return BatchFeature(data=data, tensor_type=return_tensors)      def _preprocess(         sel...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `torch`

Occurrences: 13

Context: ...deling_outputs import DepthEstimatorOutput import torch from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ...uts import DepthEstimatorOutput import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ass for PromptDepthAnything."""  import math from typing import TYPE_CHECKING, Optional, Union  from ...im...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...isor = None     prompt_scale_to_meter = 0.001     valid_kwargs = PromptDepthAnythingImageProcessorKwargs      de...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

### `width_pad`

Occurrences: 2

Context: ...rchvision.transforms.Pad.html         # So: (left=width_pad, top=height_pad, right=width_pad, bottom=height_p...

[View in documentation](image_processing_prompt_depth_anything_fast.py_docs.md)

