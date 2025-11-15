# Keywords: image_processing_phi4_multimodal_fast.py

**File**: `src/transformers/models/phi4_multimodal/image_processing_phi4_multimodal_fast.py`
**Keywords extracted**: 88

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... from ...image_processing_utils_fast import (     BaseImageProcessorFast,     BatchFeature,     Unpack, ) from ...image_ut...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...ils_fast import (     BaseImageProcessorFast,     BatchFeature,     Unpack, ) from ...image_utils import ImageIn...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 Microsoft and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...Feature,     Unpack, ) from ...image_utils import ImageInput, PILImageResampling, SizeDict from ...processing_...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...ampling, SizeDict from ...processing_utils import ImagesKwargs from ...utils import (     TensorType,     auto_d...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 1

Context: ...ize: SizeDict,         interpolation: Optional["F.InterpolationMode"],         patch_size: int,         dynamic_hd: i...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...nder the License.  import math from typing import Optional, Union  import torch from torchvision.transforms....

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `Phi4MultimodalImageProcessorFast`

Occurrences: 2

Context: ...: int     dynamic_hd: int   @auto_docstring class Phi4MultimodalImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `Phi4MultimodalImageProcessorKwargs`

Occurrences: 4

Context: ...)   logger = logging.get_logger(__name__)   class Phi4MultimodalImageProcessorKwargs(ImagesKwargs, total=False):     r"""     patch_si...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `SizeDict`

Occurrences: 2

Context: ...mage_utils import ImageInput, PILImageResampling, SizeDict from ...processing_utils import ImagesKwargs from...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...ls import ImagesKwargs from ...utils import (     TensorType,     auto_docstring,     logging, )   logger = lo...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...ew_size[0], target_width) < 10:             raise ValueError(f"the aspect ratio is very extreme {new_size}")  ...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..., "image_sizes", "image_attention_mask"]      def __init__(self, **kwargs: Unpack[Phi4MultimodalImageProcess...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...urn super().preprocess(images, **kwargs)      def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `aspect_ratio`

Occurrences: 4

Context: ...*kwargs)      def find_closest_aspect_ratio(self, aspect_ratio, target_ratios, width, height, image_size):      ...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `attention_mask`

Occurrences: 7

Context: ...o_height)             padding_height = 0          attention_mask = torch.ones((int(mask_size * target_aspect_ratio...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `attention_mask_reshape`

Occurrences: 7

Context: ...ize.height, size.width).contiguous()              attention_mask_reshape = attention_mask.reshape(                 mask_he...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...Kwargs from ...utils import (     TensorType,     auto_docstring,     logging, )   logger = logging.get_logger(__n...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `best_ratio`

Occurrences: 4

Context: ...):         best_ratio_diff = float("inf")         best_ratio = (1, 1)         area = width * height         fo...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `best_ratio_diff`

Occurrences: 4

Context: ...arget_ratios, width, height, image_size):         best_ratio_diff = float("inf")         best_ratio = (1, 1)       ...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `do_convert_rgb`

Occurrences: 1

Context: ...    do_rescale = True     do_normalize = True     do_convert_rgb = True     valid_kwargs = Phi4MultimodalImageProc...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...5]     do_resize = True     do_rescale = True     do_normalize = True     do_convert_rgb = True     valid_kwargs...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...ge_std = [0.5, 0.5, 0.5]     do_resize = True     do_rescale = True     do_normalize = True     do_convert_rgb...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ....5, 0.5, 0.5]     image_std = [0.5, 0.5, 0.5]     do_resize = True     do_rescale = True     do_normalize = T...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `downsample_attention_mask`

Occurrences: 13

Context: ..., mask_size, mask_size).contiguous()              downsample_attention_mask = attention_mask_reshape[:, 0::2, 0::2]          ...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `dynamic_hd`

Occurrences: 5

Context: ..., *optional*):         The size of the patch.     dynamic_hd (`int`, *optional*):         The maximum number o...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `dynamic_preprocess`

Occurrences: 2

Context: ..._ratio = ratio         return best_ratio      def dynamic_preprocess(self, image, image_size, patch_size, mask_size, m...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `find_closest_aspect_ratio`

Occurrences: 2

Context: ...gs]):         super().__init__(**kwargs)      def find_closest_aspect_ratio(self, aspect_ratio, target_ratios, width, height,...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `functional`

Occurrences: 1

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils_fast import ...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...auto_docstring,     logging, )   logger = logging.get_logger(__name__)   class Phi4MultimodalImageProcessorKwa...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `global_attention_mask`

Occurrences: 2

Context: ...ask_width = attention_mask.shape[-2:]             global_attention_mask = torch.ones((1, mask_size, mask_size))          ...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `global_image`

Occurrences: 2

Context: ..., image_mean, image_std             )             global_image = self.resize(processed_image, size, interpolatio...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `h_crop_num`

Occurrences: 4

Context: ...math.ceil(orig_width / float(image_size))         h_crop_num = math.ceil(orig_height / float(image_size))     ...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `hd_attention_mask_reshape`

Occurrences: 2

Context: ...squeeze(0), hd_image_reshape], dim=0)             hd_attention_mask_reshape = torch.cat([global_attention_mask, attention_mas...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `hd_image_reshape`

Occurrences: 9

Context: ...orch.ones((1, mask_size, mask_size))              hd_image_reshape = processed_image.reshape(                 1, 3, ...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `image_attention_mask`

Occurrences: 2

Context: ...ut_names = ["image_pixel_values", "image_sizes", "image_attention_mask"]      def __init__(self, **kwargs: Unpack[Phi4Mu...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ... 448}     patch_size = 14     dynamic_hd = 36     image_mean = [0.5, 0.5, 0.5]     image_std = [0.5, 0.5, 0.5]...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `image_pixel_values`

Occurrences: 2

Context: ...dalImageProcessorKwargs     model_input_names = ["image_pixel_values", "image_sizes", "image_attention_mask"]      def...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils_fast import (     BaseImageProcessorFast,     BatchFea...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `image_size`

Occurrences: 11

Context: ...self, aspect_ratio, target_ratios, width, height, image_size):         best_ratio_diff = float("inf")         ...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `image_sizes`

Occurrences: 7

Context: ...s     model_input_names = ["image_pixel_values", "image_sizes", "image_attention_mask"]      def __init__(self,...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...amic_hd = 36     image_mean = [0.5, 0.5, 0.5]     image_std = [0.5, 0.5, 0.5]     do_resize = True     do_res...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ssorFast,     BatchFeature,     Unpack, ) from ...image_utils import ImageInput, PILImageResampling, SizeDict f...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `images_tokens`

Occurrences: 3

Context: ...ormed = []         masks_transformed = []         images_tokens = []         image_sizes = []         for image i...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `images_transformed`

Occurrences: 8

Context: ...    mask_size = size.height // patch_size         images_transformed = []         masks_transformed = []         image...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `mask_height`

Occurrences: 3

Context: ...t, width = processed_image.shape[-2:]             mask_height, mask_width = attention_mask.shape[-2:]          ...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `mask_size`

Occurrences: 19

Context: ...c_preprocess(self, image, image_size, patch_size, mask_size, max_num=36, min_num=1):         orig_height, ori...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `mask_width`

Occurrences: 3

Context: ...ocessed_image.shape[-2:]             mask_height, mask_width = attention_mask.shape[-2:]             global_at...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `masks_transformed`

Occurrences: 7

Context: ...atch_size         images_transformed = []         masks_transformed = []         images_tokens = []         image_siz...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `math`

Occurrences: 5

Context: ...ions and # limitations under the License.  import math from typing import Optional, Union  import torch ...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `max_crops`

Occurrences: 11

Context: ..._mask      def pad_to_max_num_crops(self, images, max_crops=5):         """         images: B x 3 x H x W, B<...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `max_num`

Occurrences: 5

Context: ...s(self, image, image_size, patch_size, mask_size, max_num=36, min_num=1):         orig_height, orig_width =...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `min_num`

Occurrences: 3

Context: ...e, image_size, patch_size, mask_size, max_num=36, min_num=1):         orig_height, orig_width = image.shape...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...d_kwargs = Phi4MultimodalImageProcessorKwargs     model_input_names = ["image_pixel_values", "image_sizes", "image_at...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `new_size`

Occurrences: 7

Context: ...       if ratio_width < ratio_height:             new_size = (target_width, int(orig_height * ratio_width)) ...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `num_img_tokens`

Occurrences: 3

Context: ...ttention_mask.size(3),             )              num_img_tokens = (                 256                 + 1      ...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `orig_height`

Occurrences: 7

Context: ..._size, mask_size, max_num=36, min_num=1):         orig_height, orig_width = image.shape[-2:]          w_crop_nu...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `orig_width`

Occurrences: 7

Context: ...ize, max_num=36, min_num=1):         orig_height, orig_width = image.shape[-2:]          w_crop_num = math.cei...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `pad_mask_to_max_num_crops`

Occurrences: 2

Context: ...ages, pad], dim=0)         return images      def pad_mask_to_max_num_crops(self, masks, max_crops=5):         B, H, W = mask...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `pad_to_max_num_crops`

Occurrences: 2

Context: ...      return resized_img, attention_mask      def pad_to_max_num_crops(self, images, max_crops=5):         """         i...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `padding_height`

Occurrences: 5

Context: ...width))             padding_width = 0             padding_height = target_height - int(orig_height * ratio_width) ...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `padding_width`

Occurrences: 5

Context: ...idth, int(orig_height * ratio_width))             padding_width = 0             padding_height = target_height - ...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `patch_size`

Occurrences: 11

Context: ...orKwargs(ImagesKwargs, total=False):     r"""     patch_size (`int`, *optional*):         The size of the patc...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `preprocess`

Occurrences: 2

Context: ...        return masks      @auto_docstring     def preprocess(         self,         images: ImageInput,       ...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `processed_image`

Occurrences: 4

Context: ...ize, max_num=dynamic_hd             )             processed_image = self.rescale_and_normalize(                 res...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ImageInput, PILImageResampling, SizeDict from ...processing_utils import ImagesKwargs from ...utils import (     Te...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `ratio_diff`

Occurrences: 4

Context: ...et_aspect_ratio = ratio[0] / ratio[1]             ratio_diff = abs(aspect_ratio - target_aspect_ratio)        ...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `ratio_height`

Occurrences: 4

Context: ...  ratio_width = target_width / orig_width         ratio_height = target_height / orig_height         if ratio_wi...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `ratio_width`

Occurrences: 4

Context: ..._crop_num)          # Calculate the ratio         ratio_width = target_width / orig_width         ratio_height ...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...             )             processed_image = self.rescale_and_normalize(                 resized_image, do_rescale, resca...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...ynamic_hd: int,         do_rescale: bool,         rescale_factor: Optional[float],         do_normalize: bool,    ...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `resized_image`

Occurrences: 2

Context: ...zes = []         for image in images:             resized_image, attention_mask = self.dynamic_preprocess(       ...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `resized_img`

Occurrences: 2

Context: ...resize(image, [new_size[1], new_size[0]])         resized_img = F.pad(image, [0, 0, padding_width, padding_heig...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...tional[Union[float, list[float]]] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `target_aspect_ratio`

Occurrences: 8

Context: ...t         for ratio in target_ratios:             target_aspect_ratio = ratio[0] / ratio[1]             ratio_diff = ab...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `target_height`

Occurrences: 6

Context: ...= image_size * target_aspect_ratio[0]             target_height = image_size * target_aspect_ratio[1]         els...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `target_ratios`

Occurrences: 6

Context: ...def find_closest_aspect_ratio(self, aspect_ratio, target_ratios, width, height, image_size):         best_ratio_d...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `target_width`

Occurrences: 6

Context: ...calculate the target width and height             target_width = image_size * target_aspect_ratio[0]            ...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...        }          return BatchFeature(data=data, tensor_type=return_tensors)   __all__ = ["Phi4MultimodalImage...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `torch`

Occurrences: 14

Context: ...t math from typing import Optional, Union  import torch from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ... typing import Optional, Union  import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ... limitations under the License.  import math from typing import Optional, Union  import torch from torchvi...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...do_normalize = True     do_convert_rgb = True     valid_kwargs = Phi4MultimodalImageProcessorKwargs     model_in...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

### `w_crop_num`

Occurrences: 4

Context: ...ig_height, orig_width = image.shape[-2:]          w_crop_num = math.ceil(orig_width / float(image_size))      ...

[View in documentation](image_processing_phi4_multimodal_fast.py_docs.md)

