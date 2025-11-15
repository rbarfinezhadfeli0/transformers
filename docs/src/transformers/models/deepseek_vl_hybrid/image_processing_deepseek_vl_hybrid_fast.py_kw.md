# Keywords: image_processing_deepseek_vl_hybrid_fast.py

**File**: `src/transformers/models/deepseek_vl_hybrid/image_processing_deepseek_vl_hybrid_fast.py`
**Keywords extracted**: 87

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... from ...image_processing_utils_fast import (     BaseImageProcessorFast,     BatchFeature,     get_size_dict,     group_i...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...ils_fast import (     BaseImageProcessorFast,     BatchFeature,     get_size_dict,     group_images_by_shape,   ...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `ChannelDimension`

Occurrences: 3

Context: ... (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_STD,     ChannelDimension,     PILImageResampling,     SizeDict,     pil_to...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `DeepseekVLHybridImageProcessorFast`

Occurrences: 2

Context: ...ybridImageProcessorKwargs   @auto_docstring class DeepseekVLHybridImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `DeepseekVLHybridImageProcessorKwargs`

Occurrences: 3

Context: ... from .image_processing_deepseek_vl_hybrid import DeepseekVLHybridImageProcessorKwargs   @auto_docstring class DeepseekVLHybridImageProc...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # Copyright 2025 Deepseek AI and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 3

Context: ...min_size: int,         interpolation: Optional["F.InterpolationMode"] = None,         antialias: bool = True,        ...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `Optional`

Occurrences: 18

Context: ...imitations under the License.  from typing import Optional, Union  import torch from torchvision.transforms....

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `SizeDict`

Occurrences: 9

Context: ...    ChannelDimension,     PILImageResampling,     SizeDict,     pil_torch_interpolation_mapping, ) from ...p...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TensorType, auto_docstring from .image_processing_deepseek_v...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...lation_mapping, ) from ...processing_utils import Unpack from ...utils import TensorType, auto_docstring f...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...e or size.height != size.width:             raise ValueError(                 f"Output height and width must b...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..."pixel_values", "high_res_pixel_values"]      def __init__(self, **kwargs: Unpack[DeepseekVLHybridImageProce...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `_further_process_kwargs`

Occurrences: 1

Context: ...   tensor_type=return_tensors,         )      def _further_process_kwargs(         self,         size: Optional[SizeDict] =...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...] = images          return padded_images      def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...ls import Unpack from ...utils import TensorType, auto_docstring from .image_processing_deepseek_vl_hybrid import ...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `background_color`

Occurrences: 16

Context: ... if kwargs.get("image_mean") is None:             background_color = (127, 127, 127)         else:             backg...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...:]         num_channels = images.shape[1]         batch_size = images.shape[0]          if height == width:   ...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `data_format`

Occurrences: 5

Context: ...tional[Union[float, list[float]]] = None,         data_format: Optional[ChannelDimension] = None,         **kwa...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `deepseek_vl_hybrid`

Occurrences: 1

Context: ...omatically generated from src/transformers/models/deepseek_vl_hybrid/modular_deepseek_vl_hybrid.py. #               Do...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `default_to_square`

Occurrences: 5

Context: ...high_res_size: Optional[SizeDict] = None,         default_to_square: Optional[bool] = None,         image_mean: Optio...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `disable_grouping`

Occurrences: 7

Context: ...std: Optional[Union[float, list[float]]],         disable_grouping: Optional[bool],         return_tensors: Optional...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `do_normalize`

Occurrences: 4

Context: ...14     do_resize = True     do_rescale = True     do_normalize = True     do_pad = True     valid_kwargs = Deeps...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `do_pad`

Occurrences: 4

Context: ...    do_rescale = True     do_normalize = True     do_pad = True     valid_kwargs = DeepseekVLHybridImagePr...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `do_rescale`

Occurrences: 4

Context: ...: 384}     min_size = 14     do_resize = True     do_rescale = True     do_normalize = True     do_pad = True ...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `do_resize`

Occurrences: 5

Context: ...height": 384, "width": 384}     min_size = 14     do_resize = True     do_rescale = True     do_normalize = T...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `functional`

Occurrences: 1

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils_fast import ...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `get_size_dict`

Occurrences: 3

Context: ...    BaseImageProcessorFast,     BatchFeature,     get_size_dict,     group_images_by_shape,     reorder_images, )...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 4

Context: ...sorFast,     BatchFeature,     get_size_dict,     group_images_by_shape,     reorder_images, ) from ...image_utils import...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `grouped_high_res_images`

Occurrences: 2

Context: ...esize returns images with different sizes         grouped_high_res_images, grouped_high_res_images_index = group_images_by_...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `grouped_high_res_images_index`

Occurrences: 3

Context: ... different sizes         grouped_high_res_images, grouped_high_res_images_index = group_images_by_shape(             high_res_res...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `grouped_images`

Occurrences: 2

Context: ...Group images by size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 2

Context: ...size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `grouped_resized_images`

Occurrences: 2

Context: ..._grouped, grouped_high_res_images_index)          grouped_resized_images, grouped_resized_images_index = group_images_by_s...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `grouped_resized_images_index`

Occurrences: 2

Context: ...es_images_index)          grouped_resized_images, grouped_resized_images_index = group_images_by_shape(             resized_imag...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `high_res_background_color`

Occurrences: 5

Context: ...s.get("high_res_image_mean") is None:             high_res_background_color = (127, 127, 127)         else:             high_...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `high_res_image_mean`

Occurrences: 11

Context: ...kwargs = DeepseekVLHybridImageProcessorKwargs     high_res_image_mean = OPENAI_CLIP_MEAN     high_res_image_std = OPENA...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `high_res_image_std`

Occurrences: 9

Context: ...gs     high_res_image_mean = OPENAI_CLIP_MEAN     high_res_image_std = OPENAI_CLIP_STD     high_res_size = {"height": ...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `high_res_interpolation`

Occurrences: 3

Context: ...olation: Optional["F.InterpolationMode"],         high_res_interpolation: Optional["F.InterpolationMode"],         do_resc...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `high_res_padded_images`

Occurrences: 3

Context: ...sable_grouping=disable_grouping         )         high_res_padded_images = {}         high_res_processed_images_grouped = ...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `high_res_pixel_values`

Occurrences: 2

Context: ...BICUBIC     model_input_names = ["pixel_values", "high_res_pixel_values"]      def __init__(self, **kwargs: Unpack[Deepse...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `high_res_processed_images`

Occurrences: 5

Context: ..._grouped[shape] = stacked_high_res_images         high_res_processed_images = reorder_images(high_res_processed_images_groupe...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `high_res_processed_images_grouped`

Occurrences: 3

Context: ...    )         high_res_padded_images = {}         high_res_processed_images_grouped = {}         for shape, stacked_high_res_images i...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `high_res_resample`

Occurrences: 6

Context: ...gh_res_size = {"height": 1024, "width": 1024}     high_res_resample = PILImageResampling.BICUBIC     model_input_name...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `high_res_resized_images`

Occurrences: 2

Context: ..._grouped[shape] = stacked_high_res_images         high_res_resized_images = reorder_images(high_res_resized_images_grouped,...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `high_res_resized_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         high_res_resized_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `high_res_size`

Occurrences: 9

Context: ...MEAN     high_res_image_std = OPENAI_CLIP_STD     high_res_size = {"height": 1024, "width": 1024}     high_res_re...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `image_mean`

Occurrences: 11

Context: ...t):     resample = PILImageResampling.BICUBIC     image_mean = OPENAI_CLIP_MEAN     image_std = OPENAI_CLIP_ST...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `image_processing_deepseek_vl_hybrid`

Occurrences: 1

Context: ... ...utils import TensorType, auto_docstring from .image_processing_deepseek_vl_hybrid import DeepseekVLHybridImageProcessorKwargs   @au...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils_fast import (     BaseImageProcessorFast,     BatchFea...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `image_std`

Occurrences: 9

Context: ...ing.BICUBIC     image_mean = OPENAI_CLIP_MEAN     image_std = OPENAI_CLIP_STD     size = {"height": 384, "wid...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...up_images_by_shape,     reorder_images, ) from ...image_utils import (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_ST...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `low_res_resample`

Occurrences: 4

Context: ...        else high_res_resample         )          low_res_resample = kwargs.pop("resample")         kwargs["interpol...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `max_dim`

Occurrences: 5

Context: ...ight == width:             return images          max_dim = max(height, width)          # Ensure background...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `max_size`

Occurrences: 2

Context: ...         height, width = image.shape[-2:]         max_size = max(height, width)          delta = size / max_...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `min_size`

Occurrences: 9

Context: ..._STD     size = {"height": 384, "width": 384}     min_size = 14     do_resize = True     do_rescale = True  ...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...igh_res_resample = PILImageResampling.BICUBIC     model_input_names = ["pixel_values", "high_res_pixel_values"]      ...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `modular_deepseek_vl_hybrid`

Occurrences: 2

Context: ...d from src/transformers/models/deepseek_vl_hybrid/modular_deepseek_vl_hybrid.py. #               Do NOT edit this file manuall...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...        height, width = images.shape[-2:]         num_channels = images.shape[1]         batch_size = images.sha...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `output_size_nonpadded`

Occurrences: 2

Context: ... is scaled according to the aspect ratio.         output_size_nonpadded = SizeDict(             height=max(int(height * d...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `pad_to_square`

Occurrences: 3

Context: ...tion=interpolation, antialias=antialias)      def pad_to_square(         self,         images: "torch.Tensor",   ...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `padded_images`

Occurrences: 5

Context: ...ch the number of channels"             )          padded_images = torch.zeros(             (batch_size, num_chann...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `pil_torch_interpolation_mapping`

Occurrences: 3

Context: ...ension,     PILImageResampling,     SizeDict,     pil_torch_interpolation_mapping, ) from ...processing_utils import Unpack from .....

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...ImageResampling.BICUBIC     model_input_names = ["pixel_values", "high_res_pixel_values"]      def __init__(self...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `processed_images`

Occurrences: 5

Context: ...ed_images_grouped[shape] = stacked_images         processed_images = reorder_images(processed_images_grouped, groupe...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 3

Context: ...sable_grouping=disable_grouping         )         processed_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...t,     pil_torch_interpolation_mapping, ) from ...processing_utils import Unpack from ...utils import TensorType, au...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `reorder_images`

Occurrences: 5

Context: ...    get_size_dict,     group_images_by_shape,     reorder_images, ) from ...image_utils import (     OPENAI_CLIP_M...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 2

Context: ...malize             stacked_high_res_images = self.rescale_and_normalize(                 stacked_high_res_images,        ...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `rescale_factor`

Occurrences: 3

Context: ...polationMode"],         do_rescale: bool,         rescale_factor: float,         do_normalize: bool,         image...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `resize`

Occurrences: 5

Context: ...color = tuple(high_res_background_color)      def resize(         self,         image: "torch.Tensor",    ...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `resized_images`

Occurrences: 2

Context: ...ed_images_grouped[shape] = stacked_images         resized_images = reorder_images(resized_images_grouped, grouped_...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `resized_images_grouped`

Occurrences: 3

Context: ...else high_res_processed_images         )          resized_images_grouped = {}         for shape, stacked_high_res_padded_i...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...        disable_grouping: Optional[bool],         return_tensors: Optional[Union[str, TensorType]],         do_pad...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `stacked_high_res_images`

Occurrences: 9

Context: ...tems():             if do_resize:                 stacked_high_res_images = self.resize(                     image=stacked_...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `stacked_high_res_padded_images`

Occurrences: 2

Context: ...   resized_images_grouped = {}         for shape, stacked_high_res_padded_images in high_res_padded_images.items():             if...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `stacked_images`

Occurrences: 10

Context: ...es_resized_images_grouped = {}         for shape, stacked_images in grouped_images.items():             if do_resi...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ..._values": high_res_processed_images},             tensor_type=return_tensors,         )      def _further_proce...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `torch`

Occurrences: 11

Context: ...ense.  from typing import Optional, Union  import torch from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ... typing import Optional, Union  import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional, Union  import torch from torchvi...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...rue     do_normalize = True     do_pad = True     valid_kwargs = DeepseekVLHybridImageProcessorKwargs     high_r...

[View in documentation](image_processing_deepseek_vl_hybrid_fast.py_docs.md)

