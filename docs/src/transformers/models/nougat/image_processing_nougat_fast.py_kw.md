# Keywords: image_processing_nougat_fast.py

**File**: `src/transformers/models/nougat/image_processing_nougat_fast.py`
**Keywords extracted**: 94

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... from ...image_processing_utils_fast import (     BaseImageProcessorFast,     group_images_by_shape,     reorder_images, )...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `BatchFeature`

Occurrences: 4

Context: ...ional as F  from ...image_processing_utils import BatchFeature from ...image_processing_utils_fast import (     ...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `BoundingRect`

Occurrences: 1

Context: ...ates):         """This is a reimplementation of a BoundingRect function equivalent to cv2."""          min_value...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `ChannelDimension`

Occurrences: 2

Context: ...GENET_DEFAULT_MEAN,     IMAGENET_DEFAULT_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     Size...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...  IMAGENET_DEFAULT_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     SizeDict, ) from ......

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 8

Context: ... return F.resize(image, new_size, interpolation=F.InterpolationMode.BICUBIC)      def pad_images(         self,      ...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `NougatImageProcessorFast`

Occurrences: 2

Context: ...ougatImageProcessorKwargs   @auto_docstring class NougatImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `NougatImageProcessorKwargs`

Occurrences: 4

Context: ...docstring, ) from .image_processing_nougat import NougatImageProcessorKwargs   @auto_docstring class NougatImageProcessorFast(...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...rocessor class for Nougat."""  from typing import Optional, Union  import torch from torchvision.transforms....

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `SizeDict`

Occurrences: 8

Context: ...sion,     ImageInput,     PILImageResampling,     SizeDict, ) from ...processing_utils import Unpack from .....

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...ng_utils import Unpack from ...utils import (     TensorType,     auto_docstring, ) from .image_processing_nou...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...,     SizeDict, ) from ...processing_utils import Unpack from ...utils import (     TensorType,     auto_d...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...alid_kwargs = NougatImageProcessorKwargs      def __init__(self, **kwargs: Unpack[NougatImageProcessorKwargs...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...tion=interpolation, antialias=antialias)      def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `align_long_axis`

Occurrences: 2

Context: ...n : x_min + width]          return image      def align_long_axis(         self,         image: "torch.Tensor",    ...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `as_tuple`

Occurrences: 1

Context: ...          non_zero_indices = torch.nonzero(image, as_tuple=False)         idxvec = non_zero_indices[:, [2, 1...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...Unpack from ...utils import (     TensorType,     auto_docstring, ) from .image_processing_nougat import NougatIma...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `crop_margin`

Occurrences: 2

Context: ...      return x_min, y_min, width, height      def crop_margin(         self,         image: "torch.Tensor",    ...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...tionMode"],         do_center_crop: bool,         crop_size: SizeDict,         do_rescale: bool,         resc...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `default_to_square`

Occurrences: 1

Context: ...mage_size(             image, size=shortest_edge, default_to_square=False, input_data_format=ChannelDimension.FIRST  ...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `delta_height`

Occurrences: 3

Context: ... delta_width = output_width - input_width         delta_height = output_height - input_height          pad_top =...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `delta_width`

Occurrences: 3

Context: ..., output_width = size.height, size.width          delta_width = output_width - input_width         delta_height...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `disable_grouping`

Occurrences: 5

Context: ...std: Optional[Union[float, list[float]]],         disable_grouping: bool,         return_tensors: Optional[Union[str...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `do_align_long_axis`

Occurrences: 3

Context: ...ze: bool = True     do_thumbnail: bool = True     do_align_long_axis: bool = False     do_pad: bool = True     do_resc...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `do_center_crop`

Occurrences: 1

Context: ...olation: Optional["F.InterpolationMode"],         do_center_crop: bool,         crop_size: SizeDict,         do_re...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `do_crop_margin`

Occurrences: 2

Context: ...    do_pad: bool = True     do_rescale = True     do_crop_margin: bool = True     valid_kwargs = NougatImageProces...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ..., "width": 672}     do_resize: bool = (True,)     do_normalize: bool = True     do_thumbnail: bool = True     do...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `do_pad`

Occurrences: 3

Context: ...l = True     do_align_long_axis: bool = False     do_pad: bool = True     do_rescale = True     do_crop_ma...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...ng_axis: bool = False     do_pad: bool = True     do_rescale = True     do_crop_margin: bool = True     valid_...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `do_resize`

Occurrences: 4

Context: ..._STD     size = {"height": 896, "width": 672}     do_resize: bool = (True,)     do_normalize: bool = True    ...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `do_thumbnail`

Occurrences: 3

Context: ... bool = (True,)     do_normalize: bool = True     do_thumbnail: bool = True     do_align_long_axis: bool = False...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `functional`

Occurrences: 1

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils import Batch...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 2

Context: ...r_images, ) from ...image_transforms import (     get_resize_output_image_size, ) from ...image_utils import (     IMAGENET_DEFA...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `gray_threshold`

Occurrences: 3

Context: ...     self,         image: "torch.Tensor",         gray_threshold: int = 200,     ) -> "torch.Tensor":         """ ...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 3

Context: ...ils_fast import (     BaseImageProcessorFast,     group_images_by_shape,     reorder_images, ) from ...image_transforms i...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `grouped_images`

Occurrences: 4

Context: ...Group images by size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 4

Context: ...size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...):     resample = PILImageResampling.BILINEAR     image_mean = IMAGENET_DEFAULT_MEAN     image_std = IMAGENET_...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `image_processing_nougat`

Occurrences: 1

Context: ...ort (     TensorType,     auto_docstring, ) from .image_processing_nougat import NougatImageProcessorKwargs   @auto_docstri...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils import BatchFeature from ...image_processing_util...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_processing_utils_fast import (     BaseImageProcessorFast,     group_im...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...LINEAR     image_mean = IMAGENET_DEFAULT_MEAN     image_std = IMAGENET_DEFAULT_STD     size = {"height": 896,...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...up_images_by_shape,     reorder_images, ) from ...image_transforms import (     get_resize_output_image_size, ) from...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ort (     get_resize_output_image_size, ) from ...image_utils import (     IMAGENET_DEFAULT_MEAN,     IMAGENET_...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `input_data_format`

Occurrences: 1

Context: ...age, size=shortest_edge, default_to_square=False, input_data_format=ChannelDimension.FIRST         )         return F...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `input_height`

Occurrences: 12

Context: ...h.Tensor`: The aligned image.         """         input_height, input_width = image.shape[-2:]         output_he...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `input_width`

Occurrences: 12

Context: ... aligned image.         """         input_height, input_width = image.shape[-2:]         output_height, output_...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `max_val`

Occurrences: 3

Context: ..._grayscale(image, num_output_channels=1)          max_val = torch.max(data)         min_val = torch.min(dat...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `max_values`

Occurrences: 3

Context: ...n(coordinates, axis=(0, 1)).to(torch.int)         max_values = torch.amax(coordinates, axis=(0, 1)).to(torch.i...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `min_val`

Occurrences: 4

Context: ...els=1)          max_val = torch.max(data)         min_val = torch.min(data)          if max_val == min_val:...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `min_values`

Occurrences: 3

Context: ...ndingRect function equivalent to cv2."""          min_values = torch.amin(coordinates, axis=(0, 1)).to(torch.i...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `new_size`

Occurrences: 4

Context: ... int(input_height * width / input_width)          new_size = (height, width)          return F.resize(image,...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `non_zero_indices`

Occurrences: 2

Context: ...ndNonZero function equivalent to cv2."""          non_zero_indices = torch.nonzero(image, as_tuple=False)         id...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `num_output_channels`

Occurrences: 1

Context: ...     """         data = F.rgb_to_grayscale(image, num_output_channels=1)          max_val = torch.max(data)         min...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `output_height`

Occurrences: 7

Context: ...ut_height, input_width = image.shape[-2:]         output_height, output_width = size.height, size.width          ...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `output_width`

Occurrences: 7

Context: ...t_width = image.shape[-2:]         output_height, output_width = size.height, size.width          if (output_wid...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `pad_bottom`

Occurrences: 2

Context: ...// 2         pad_left = delta_width // 2          pad_bottom = delta_height - pad_top         pad_right = delt...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `pad_images`

Occurrences: 2

Context: ...terpolation=F.InterpolationMode.BICUBIC)      def pad_images(         self,         image: "torch.Tensor",    ...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `pad_left`

Occurrences: 3

Context: ...ight          pad_top = delta_height // 2         pad_left = delta_width // 2          pad_bottom = delta_he...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `pad_right`

Occurrences: 2

Context: ...      pad_bottom = delta_height - pad_top         pad_right = delta_width - pad_left          padding = (pad_...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `pad_top`

Occurrences: 3

Context: ...ta_height = output_height - input_height          pad_top = delta_height // 2         pad_left = delta_widt...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...cessed_images          return BatchFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors) ...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `preprocess`

Occurrences: 2

Context: ...).__init__(**kwargs)      @auto_docstring     def preprocess(self, images: ImageInput, **kwargs: Unpack[Nougat...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `processed_images`

Occurrences: 5

Context: ...d_images_grouped[shape] = stacked_images          processed_images = reorder_images(processed_images_grouped, groupe...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         processed_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...,     PILImageResampling,     SizeDict, ) from ...processing_utils import Unpack from ...utils import (     TensorTy...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `python_bounding_rect`

Occurrences: 2

Context: ....reshape(-1, 1, 2)         return idxvec      def python_bounding_rect(self, coordinates):         """This is a reimplem...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `python_find_non_zero`

Occurrences: 2

Context: ...urn super().preprocess(images, **kwargs)      def python_find_non_zero(         self,         image: "torch.Tensor",    ...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `reorder_images`

Occurrences: 3

Context: ...mageProcessorFast,     group_images_by_shape,     reorder_images, ) from ...image_transforms import (     get_resi...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...e and normalize             stacked_images = self.rescale_and_normalize(                 stacked_images, do_rescale, resc...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...size: SizeDict,         do_rescale: bool,         rescale_factor: float,         do_normalize: bool,         do_cr...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `resize`

Occurrences: 8

Context: ...          The size `{"height": h, "width": w}` to resize the image to.         """          input_height, ...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `resized_images`

Occurrences: 2

Context: ...ed_images_grouped[shape] = stacked_images         resized_images = reorder_images(resized_images_grouped, grouped_...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `resized_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         resized_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...float]]],         disable_grouping: bool,         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `rgb_to_grayscale`

Occurrences: 1

Context: ...nsidered to be gray.         """         data = F.rgb_to_grayscale(image, num_output_channels=1)          max_val = ...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `shortest_edge`

Occurrences: 2

Context: ...ot None else F.InterpolationMode.BICUBIC          shortest_edge = min(size["height"], size["width"])          new...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `stacked_images`

Occurrences: 14

Context: ...   resized_images_grouped = {}         for shape, stacked_images in grouped_images.items():             if do_alig...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...hFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors)   __all__ = ["NougatImageProcesso...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `thumbnail`

Occurrences: 3

Context: ...e, 3, dims=[1, 2])          return image      def thumbnail(         self,         image: "torch.Tensor",    ...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `torch`

Occurrences: 29

Context: ...t."""  from typing import Optional, Union  import torch from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ... typing import Optional, Union  import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...""Fast Image processor class for Nougat."""  from typing import Optional, Union  import torch from torchvi...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...escale = True     do_crop_margin: bool = True     valid_kwargs = NougatImageProcessorKwargs      def __init__(se...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `x_min`

Occurrences: 6

Context: ...(coordinates, axis=(0, 1)).to(torch.int)          x_min, y_min = min_values[0], min_values[1]         wid...

[View in documentation](image_processing_nougat_fast.py_docs.md)

### `y_min`

Occurrences: 6

Context: ...nates, axis=(0, 1)).to(torch.int)          x_min, y_min = min_values[0], min_values[1]         width = ma...

[View in documentation](image_processing_nougat_fast.py_docs.md)

