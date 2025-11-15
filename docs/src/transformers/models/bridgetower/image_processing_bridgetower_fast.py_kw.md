# Keywords: image_processing_bridgetower_fast.py

**File**: `src/transformers/models/bridgetower/image_processing_bridgetower_fast.py`
**Keywords extracted**: 83

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... from ...image_processing_utils_fast import (     BaseImageProcessorFast,     BatchFeature,     ImageInput,     SizeDict, ...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `BatchFeature`

Occurrences: 4

Context: ...ils_fast import (     BaseImageProcessorFast,     BatchFeature,     ImageInput,     SizeDict,     TensorType,   ...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `BridgeTower`

Occurrences: 1

Context: ...er the License. """Fast Image processor class for BridgeTower."""  from collections.abc import Iterable from ty...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `BridgeTowerImageProcessorFast`

Occurrences: 2

Context: ...urn new_height, new_width   @auto_docstring class BridgeTowerImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `BridgeTowerImageProcessorKwargs`

Occurrences: 4

Context: ...cstring from .image_processing_bridgetower import BridgeTowerImageProcessorKwargs   def make_pixel_mask(     image: "torch.Tensor",...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... Authors, The Microsoft Research Team Authors and HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...    BaseImageProcessorFast,     BatchFeature,     ImageInput,     SizeDict,     TensorType,     Unpack,     gr...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 7

Context: ...sor: int = 32,         interpolation: Optional["F.InterpolationMode"] = None,         antialias: bool = True,        ...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `Iterable`

Occurrences: 2

Context: ... for BridgeTower."""  from collections.abc import Iterable from typing import Optional, Union  import torch ...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `OPENAI_CLIP_MEAN`

Occurrences: 2

Context: ...     reorder_images, ) from ...image_utils import OPENAI_CLIP_MEAN, OPENAI_CLIP_STD, PILImageResampling from ...util...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `Optional`

Occurrences: 8

Context: ...ollections.abc import Iterable from typing import Optional, Union  import torch from torchvision.transforms....

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `SizeDict`

Occurrences: 6

Context: ...cessorFast,     BatchFeature,     ImageInput,     SizeDict,     TensorType,     Unpack,     group_images_by_...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...  BatchFeature,     ImageInput,     SizeDict,     TensorType,     Unpack,     group_images_by_shape,     reord...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...     if not size.shortest_edge:             raise ValueError(f"The `size` dictionary must contain the key `sho...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...t_names = ["pixel_values", "pixel_mask"]      def __init__(self, **kwargs: Unpack[BridgeTowerImageProcessorK...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `_pad_image`

Occurrences: 1

Context: ...t_size),             **kwargs,         )      def _pad_image(         self,         image: "torch.Tensor",    ...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...s,         )         return padded_image      def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...CLIP_STD, PILImageResampling from ...utils import auto_docstring from .image_processing_bridgetower import BridgeT...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ... input_height, input_width = image.shape[-2:]     batch_size = image.size(0)     mask = torch.zeros((batch_siz...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `center_crop`

Occurrences: 3

Context: ...          antialias=antialias,         )      def center_crop(         self,         image: "torch.Tensor",    ...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...t Image processor class for BridgeTower."""  from collections.abc import Iterable from typing import Optional, Unio...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `constant_values`

Occurrences: 2

Context: ...r",         output_size: tuple[int, int],         constant_values: Union[float, Iterable[float]] = 0,     ) -> "tor...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `crop_size`

Occurrences: 5

Context: ...est_edge": 288}     default_to_square = False     crop_size = {"shortest_edge": 288}     do_resize = True    ...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `default_to_square`

Occurrences: 1

Context: ...AI_CLIP_STD     size = {"shortest_edge": 288}     default_to_square = False     crop_size = {"shortest_edge": 288}   ...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `disable_grouping`

Occurrences: 7

Context: ...std: Optional[Union[float, list[float]]],         disable_grouping: Optional[bool],         return_tensors: Optional...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `do_center_crop`

Occurrences: 3

Context: ...= {"shortest_edge": 288}     do_resize = True     do_center_crop = True     do_rescale = True     do_normalize = T...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...  do_center_crop = True     do_rescale = True     do_normalize = True     do_pad = True     size_divisor = 32   ...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `do_pad`

Occurrences: 3

Context: ...    do_rescale = True     do_normalize = True     do_pad = True     size_divisor = 32     valid_kwargs = B...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...   do_resize = True     do_center_crop = True     do_rescale = True     do_normalize = True     do_pad = True ...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `do_resize`

Occurrences: 4

Context: ... False     crop_size = {"shortest_edge": 288}     do_resize = True     do_center_crop = True     do_rescale =...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `encoder_dict`

Occurrences: 4

Context: ...e=return_tensors)      def to_dict(self):         encoder_dict = super().to_dict()         encoder_dict.pop("_va...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `functional`

Occurrences: 1

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils_fast import ...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 2

Context: ...t_height, :input_width] = 1     return mask   def get_resize_output_image_size(     input_image: "torch.Tensor",     shorter: in...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 3

Context: ...ut,     SizeDict,     TensorType,     Unpack,     group_images_by_shape,     reorder_images, ) from ...image_utils import...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `grouped_images`

Occurrences: 4

Context: ...Group images by size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 4

Context: ...size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...t):     resample = PILImageResampling.BICUBIC     image_mean = OPENAI_CLIP_MEAN     image_std = OPENAI_CLIP_ST...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `image_processing_bridgetower`

Occurrences: 1

Context: ...ampling from ...utils import auto_docstring from .image_processing_bridgetower import BridgeTowerImageProcessorKwargs   def make...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils_fast import (     BaseImageProcessorFast,     BatchFea...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...ing.BICUBIC     image_mean = OPENAI_CLIP_MEAN     image_std = OPENAI_CLIP_STD     size = {"shortest_edge": 28...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...up_images_by_shape,     reorder_images, ) from ...image_utils import OPENAI_CLIP_MEAN, OPENAI_CLIP_STD, PILImag...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `input_height`

Occurrences: 8

Context: ...             Output size of the mask.     """     input_height, input_width = image.shape[-2:]     batch_size = ...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `input_image`

Occurrences: 2

Context: ...turn mask   def get_resize_output_image_size(     input_image: "torch.Tensor",     shorter: int = 800,     long...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `input_width`

Occurrences: 8

Context: ...utput size of the mask.     """     input_height, input_width = image.shape[-2:]     batch_size = image.size(0)...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `make_pixel_mask`

Occurrences: 1

Context: ...ower import BridgeTowerImageProcessorKwargs   def make_pixel_mask(     image: "torch.Tensor",     output_size: tupl...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `max_size`

Occurrences: 3

Context: ...nput_width = input_image.shape[-2:]     min_size, max_size = shorter, longer      scale = min_size / min(inp...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `min_size`

Occurrences: 4

Context: ..._height, input_width = input_image.shape[-2:]     min_size, max_size = shorter, longer      scale = min_size...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...alid_kwargs = BridgeTowerImageProcessorKwargs     model_input_names = ["pixel_values", "pixel_mask"]      def __init_...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `new_height`

Occurrences: 11

Context: ...idth)      if input_height < input_width:         new_height = min_size         new_width = scale * input_widt...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `new_width`

Occurrences: 11

Context: ...nput_width:         new_height = min_size         new_width = scale * input_width     else:         new_heigh...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `output_height`

Occurrences: 4

Context: ...       longer = int(1333 / 800 * shorter)         output_height, output_width = get_resize_output_image_size(    ...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `output_size`

Occurrences: 9

Context: ...f make_pixel_mask(     image: "torch.Tensor",     output_size: tuple[int, int], ) -> "torch.Tensor":     """   ...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `output_width`

Occurrences: 4

Context: ... int(1333 / 800 * shorter)         output_height, output_width = get_resize_output_image_size(             image...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `pad_bottom`

Occurrences: 2

Context: ...utput_height, output_width = output_size          pad_bottom = output_height - input_height         pad_right ...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `pad_right`

Occurrences: 2

Context: ...pad_bottom = output_height - input_height         pad_right = output_width - input_width         padding = (0...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `padded_image`

Occurrences: 2

Context: ...  padding = (0, 0, pad_right, pad_bottom)         padded_image = F.pad(             image,             padding, ...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `pixel_mask`

Occurrences: 2

Context: ...rKwargs     model_input_names = ["pixel_values", "pixel_mask"]      def __init__(self, **kwargs: Unpack[Bridge...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...werImageProcessorKwargs     model_input_names = ["pixel_values", "pixel_mask"]      def __init__(self, **kwargs:...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `preprocess`

Occurrences: 2

Context: ...).__init__(**kwargs)      @auto_docstring     def preprocess(self, images: ImageInput, **kwargs: Unpack[Bridge...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `processed_images`

Occurrences: 7

Context: ...d_images_grouped[shape] = stacked_images          processed_images = reorder_images(processed_images_grouped, groupe...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         processed_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `processed_masks`

Occurrences: 5

Context: ...         if do_pad:             processed_images, processed_masks = self.pad(                 processed_images, ret...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `reorder_images`

Occurrences: 3

Context: ...rType,     Unpack,     group_images_by_shape,     reorder_images, ) from ...image_utils import OPENAI_CLIP_MEAN, O...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...e and normalize             stacked_images = self.rescale_and_normalize(                 stacked_images, do_rescale, resc...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...size: SizeDict,         do_rescale: bool,         rescale_factor: float,         do_normalize: bool,         image...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `resize`

Occurrences: 5

Context: ...urn super().preprocess(images, **kwargs)      def resize(         self,         image: "torch.Tensor",    ...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `resized_images`

Occurrences: 2

Context: ...ed_images_grouped[shape] = stacked_images         resized_images = reorder_images(resized_images_grouped, grouped_...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `resized_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         resized_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `return_mask`

Occurrences: 1

Context: ...sks = self.pad(                 processed_images, return_mask=True, disable_grouping=disable_grouping          ...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...        disable_grouping: Optional[bool],         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `shortest_edge`

Occurrences: 8

Context: ...MEAN     image_std = OPENAI_CLIP_STD     size = {"shortest_edge": 288}     default_to_square = False     crop_siz...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `size_divisor`

Occurrences: 13

Context: ...  shorter: int = 800,     longer: int = 1333,     size_divisor: int = 32, ) -> tuple[int, int]:     input_height...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `stacked_images`

Occurrences: 10

Context: ...   resized_images_grouped = {}         for shape, stacked_images in grouped_images.items():             if do_resi...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...ed_images          return BatchFeature(data=data, tensor_type=return_tensors)      def to_dict(self):         e...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...e(data=data, tensor_type=return_tensors)      def to_dict(self):         encoder_dict = super().to_dict()  ...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `torch`

Occurrences: 18

Context: ...erable from typing import Optional, Union  import torch from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ... typing import Optional, Union  import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...er."""  from collections.abc import Iterable from typing import Optional, Union  import torch from torchvi...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ... True     do_pad = True     size_divisor = 32     valid_kwargs = BridgeTowerImageProcessorKwargs     model_input...

[View in documentation](image_processing_bridgetower_fast.py_docs.md)

