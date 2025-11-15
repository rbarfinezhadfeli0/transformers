# Keywords: image_processing_utils_fast.py

**File**: `src/transformers/image_processing_utils_fast.py`
**Keywords extracted**: 158

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...e_typed_dict  from .image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from .image_transfor...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `BaseImageProcessorFast`

Occurrences: 1

Context: ...atch)      return patches   @auto_docstring class BaseImageProcessorFast(BaseImageProcessor):     resample = None     imag...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `BatchFeature`

Occurrences: 5

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from .image_transforms import (   ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `ChannelDimension`

Occurrences: 15

Context: ... reorder_images, ) from .image_utils import (     ChannelDimension,     ImageInput,     ImageType,     SizeDict,    ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `ImageInput`

Occurrences: 14

Context: ...m .image_utils import (     ChannelDimension,     ImageInput,     ImageType,     SizeDict,     get_image_size,...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `ImageProcessorFast`

Occurrences: 2

Context: ...hecks validity of typically used arguments in an `ImageProcessorFast` `preprocess` method.     Raises `ValueError` if ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `ImageType`

Occurrences: 6

Context: ...mport (     ChannelDimension,     ImageInput,     ImageType,     SizeDict,     get_image_size,     get_image_...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `ImagesKwargs`

Occurrences: 5

Context: ...rocess_arguments, ) from .processing_utils import ImagesKwargs, Unpack from .utils import (     TensorType,     ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 10

Context: ...[SizeDict] = None,     interpolation: Optional["F.InterpolationMode"] = None,     return_tensors: Optional[Union[str,...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `Iterable`

Occurrences: 6

Context: ...s under the License.  from collections.abc import Iterable from copy import deepcopy from functools import l...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `PILImageResampling`

Occurrences: 5

Context: ..._vision_available():     from .image_utils import PILImageResampling  if is_torch_available():     import torch  if is...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...!= "pt":         raise ValueError("Only returning PyTorch tensors is currently supported.")      if data_fo...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `SizeDict`

Occurrences: 19

Context: ...nnelDimension,     ImageInput,     ImageType,     SizeDict,     get_image_size,     get_image_size_for_max_h...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `TensorType`

Occurrences: 4

Context: ...ort ImagesKwargs, Unpack from .utils import (     TensorType,     auto_docstring,     is_torch_available,     ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `TorchVision`

Occurrences: 1

Context: ...cessor is a fast processor (backed by PyTorch and TorchVision).         """         return True      def pad(  ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...Checking PILImageResampling will fail with error `TypeError: isinstance() arg 2 must be a type or tuple of ty...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `ValueError`

Occurrences: 9

Context: ...geProcessorFast` `preprocess` method.     Raises `ValueError` if arguments incompatibility is caught.     """ ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... = ImagesKwargs     unused_kwargs = None      def __init__(self, **kwargs: Unpack[ImagesKwargs]):         su...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `_further_process_kwargs`

Occurrences: 2

Context: ...images]          return processed_images      def _further_process_kwargs(         self,         size: Optional[SizeDict] =...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `_fuse_mean_std_and_rescale_factor`

Occurrences: 2

Context: ...e, mean, std)      @lru_cache(maxsize=10)     def _fuse_mean_std_and_rescale_factor(         self,         do_normalize: Optional[boo...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `_prepare_image_like_inputs`

Occurrences: 2

Context: ...= image.to(device)          return image      def _prepare_image_like_inputs(         self,         images: ImageInput,       ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `_prepare_images_structure`

Occurrences: 2

Context: ...gs.pop(kwarg_name)         return kwargs      def _prepare_images_structure(         self,         images: ImageInput,       ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `_preprocess`

Occurrences: 4

Context: ...lidated, but their order in the `preprocess` and `_preprocess` signatures must be the same         validate_kwa...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `_preprocess_image_like_inputs`

Occurrences: 2

Context: ...   kwargs.pop("data_format")          return self._preprocess_image_like_inputs(             images, *args, do_convert_rgb=do_con...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `_process_image`

Occurrences: 2

Context: ...s(images, expected_ndims=expected_ndims)      def _process_image(         self,         image: ImageInput,        ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `_validate_preprocess_kwargs`

Occurrences: 2

Context: ...esample         )          return kwargs      def _validate_preprocess_kwargs(         self,         do_rescale: Optional[bool]...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ..., Unpack from .utils import (     TensorType,     auto_docstring,     is_torch_available,     is_torchvision_avail...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `captured_kwargs`

Occurrences: 1

Context: ...gnatures must be the same         validate_kwargs(captured_kwargs=kwargs.keys(), valid_processor_keys=self._valid_k...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `center_crop`

Occurrences: 3

Context: ..., rescale_factor)          return images      def center_crop(         self,         image: "torch.Tensor",    ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `channel_dim`

Occurrences: 1

Context: ...es = []     height, width = get_image_size(image, channel_dim=ChannelDimension.FIRST)     for i in range(0, hei...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from collections.abc import Iterable from copy import deepcopy from fu...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `compile_friendly_resize`

Occurrences: 2

Context: ...) and is_rocm_platform():             return self.compile_friendly_resize(image, new_size, interpolation, antialias)       ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `convert_to_rgb`

Occurrences: 4

Context: ...get_size_dict from .image_transforms import (     convert_to_rgb,     get_resize_output_image_size,     get_size_w...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `copy`

Occurrences: 2

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `crop_height`

Occurrences: 9

Context: ...ge_height, image_width = image.shape[-2:]         crop_height, crop_width = size.height, size.width          if...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `crop_left`

Occurrences: 2

Context: ...= int((image_height - crop_height) / 2.0)         crop_left = int((image_width - crop_width) / 2.0)         r...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `crop_size`

Occurrences: 24

Context: ...e,     do_center_crop: Optional[bool] = None,     crop_size: Optional[SizeDict] = None,     do_resize: Option...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `crop_top`

Occurrences: 2

Context: ...age_height:                 return image          crop_top = int((image_height - crop_height) / 2.0)        ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `crop_width`

Occurrences: 9

Context: ...age_width = image.shape[-2:]         crop_height, crop_width = size.height, size.width          if crop_width ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `data_format`

Occurrences: 12

Context: ...ors: Optional[Union[str, TensorType]] = None,     data_format: ChannelDimension = ChannelDimension.FIRST, ):   ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `deepcopy`

Occurrences: 2

Context: ... collections.abc import Iterable from copy import deepcopy from functools import lru_cache, partial from typ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `default_to_square`

Occurrences: 8

Context: ...n = None     image_std = None     size = None     default_to_square = True     crop_size = None     do_resize = None ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `disable_grouping`

Occurrences: 11

Context: ...tant",         return_mask: bool = False,         disable_grouping: Optional[bool] = False,         is_nested: Optio...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `divide_to_patches`

Occurrences: 1

Context: ...mages])      return (max_height, max_width)   def divide_to_patches(     image: Union[np.ndarray, "torch.Tensor"], pa...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `do_center_crop`

Occurrences: 9

Context: ...: Optional[Union[float, list[float]]] = None,     do_center_crop: Optional[bool] = None,     crop_size: Optional[S...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `do_convert_rgb`

Occurrences: 14

Context: ...cale_factor = 1 / 255     do_normalize = None     do_convert_rgb = None     return_tensors = None     data_format ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `do_normalize`

Occurrences: 15

Context: ...,     rescale_factor: Optional[float] = None,     do_normalize: Optional[bool] = None,     image_mean: Optional[...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `do_pad`

Occurrences: 3

Context: ...   do_resize = None     do_center_crop = None     do_pad = None     pad_size = None     do_rescale = None ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `do_rescale`

Occurrences: 18

Context: ...e=10) def validate_fast_preprocess_arguments(     do_rescale: Optional[bool] = None,     rescale_factor: Optio...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `do_resize`

Occurrences: 10

Context: ...ne,     crop_size: Optional[SizeDict] = None,     do_resize: Optional[bool] = None,     size: Optional[SizeDi...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `encoder_dict`

Occurrences: 4

Context: ...e=return_tensors)      def to_dict(self):         encoder_dict = super().to_dict()         encoder_dict.pop("_va...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `expected_ndims`

Occurrences: 7

Context: ...        self,         images: ImageInput,         expected_ndims: int = 3,     ) -> ImageInput:         """       ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `fetch_images`

Occurrences: 1

Context: ...and optionally loads images         images = self.fetch_images(images)         return make_flat_list_of_images(i...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `fill_value`

Occurrences: 3

Context: ...sor"],         pad_size: SizeDict = None,         fill_value: Optional[int] = 0,         padding_mode: Optiona...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `filter_out_unused_kwargs`

Occurrences: 2

Context: ... super().__init__(**kwargs)         kwargs = self.filter_out_unused_kwargs(kwargs)         size = kwargs.pop("size", self.si...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ... (C, H, W) numpy arrays             image = torch.from_numpy(image).contiguous()          # If the image is 2D...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `functional`

Occurrences: 2

Context: ...able():     from torchvision.transforms.v2 import functional as F      from .image_utils import pil_torch_inte...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `functools`

Occurrences: 1

Context: ...bc import Iterable from copy import deepcopy from functools import lru_cache, partial from typing import Any,...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `get_image_size`

Occurrences: 2

Context: ...     ImageInput,     ImageType,     SizeDict,     get_image_size,     get_image_size_for_max_height_width,     get...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `get_image_size_for_max_height_width`

Occurrences: 2

Context: ... ImageType,     SizeDict,     get_image_size,     get_image_size_for_max_height_width,     get_image_type,     infer_channel_dimension_...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `get_image_type`

Occurrences: 2

Context: ...ize,     get_image_size_for_max_height_width,     get_image_type,     infer_channel_dimension_format,     make_fla...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...h_interpolation_mapping = None   logger = logging.get_logger(__name__)   @lru_cache(maxsize=10) def validate_f...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `get_max_height_width`

Occurrences: 2

Context: ...max(values_i) for values_i in zip(*values)]   def get_max_height_width(images: list["torch.Tensor"]) -> tuple[int, ...]:...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 2

Context: ...image_transforms import (     convert_to_rgb,     get_resize_output_image_size,     get_size_with_aspect_ratio,     group_images...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `get_size_dict`

Occurrences: 7

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_size_dict from .image_transforms import (     convert_to_rg...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `get_size_with_aspect_ratio`

Occurrences: 2

Context: ...ert_to_rgb,     get_resize_output_image_size,     get_size_with_aspect_ratio,     group_images_by_shape,     reorder_images, )...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 4

Context: ...t_image_size,     get_size_with_aspect_ratio,     group_images_by_shape,     reorder_images, ) from .image_utils import (...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `grouped_images`

Occurrences: 6

Context: ... pad_size = get_max_height_width(images)          grouped_images, grouped_images_index = group_images_by_shape(   ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 7

Context: ...max_height_width(images)          grouped_images, grouped_images_index = group_images_by_shape(             images, disa...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `has_nested_structure`

Occurrences: 2

Context: ...cture, assuming the nesting is consistent         has_nested_structure = len(images) > 0 and isinstance(images[0], (list...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ort Any, Optional, Union  import numpy as np from huggingface_hub.dataclasses import validate_typed_dict  from .ima...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `huggingface_hub.dataclasses`

Occurrences: 1

Context: ...ort Any, Optional, Union  import numpy as np from huggingface_hub.dataclasses import validate_typed_dict  from .image_processin...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `image_height`

Occurrences: 9

Context: ...'height' and 'width'. Got {size.keys()}")         image_height, image_width = image.shape[-2:]         crop_heig...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `image_mean`

Occurrences: 25

Context: ...one,     do_normalize: Optional[bool] = None,     image_mean: Optional[Union[float, list[float]]] = None,     ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...hub.dataclasses import validate_typed_dict  from .image_processing_utils import BaseImageProcessor, BatchFeature, get_size...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `image_seq_length`

Occurrences: 1

Context: ...None     model_input_names = ["pixel_values"]     image_seq_length = None     valid_kwargs = ImagesKwargs     unused...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `image_size`

Occurrences: 8

Context: ...ked_images in grouped_images.items():             image_size = stacked_images.shape[-2:]             padding_h...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `image_std`

Occurrences: 25

Context: ...: Optional[Union[float, list[float]]] = None,     image_std: Optional[Union[float, list[float]]] = None,     ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ImageProcessor, BatchFeature, get_size_dict from .image_transforms import (     convert_to_rgb,     get_resize_outpu...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `image_type`

Occurrences: 5

Context: ...device"] = None,     ) -> "torch.Tensor":         image_type = get_image_type(image)         if image_type not...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `image_utils`

Occurrences: 3

Context: ...roup_images_by_shape,     reorder_images, ) from .image_utils import (     ChannelDimension,     ImageInput,   ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `image_width`

Occurrences: 9

Context: ...width'. Got {size.keys()}")         image_height, image_width = image.shape[-2:]         crop_height, crop_widt...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...  is_vision_available,     logging, ) from .utils.import_utils import is_rocm_platform   if is_vision_available(...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 2

Context: ...ize_for_max_height_width,     get_image_type,     infer_channel_dimension_format,     make_flat_list_of_images,     validate_kwarg...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `input_data_format`

Occurrences: 17

Context: ...None     data_format = ChannelDimension.FIRST     input_data_format = None     device = None     model_input_names = ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `is_compiling`

Occurrences: 1

Context: ...vision==0.22.0+9eb57cd)         if torch.compiler.is_compiling() and is_rocm_platform():             return self...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `is_fast`

Occurrences: 1

Context: ...gs.__annotations__.keys())      @property     def is_fast(self) -> bool:         """         `bool`: Whethe...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `is_nested`

Occurrences: 7

Context: ...disable_grouping: Optional[bool] = False,         is_nested: Optional[bool] = False,         **kwargs,     ) ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `is_rocm_platform`

Occurrences: 2

Context: ...e,     logging, ) from .utils.import_utils import is_rocm_platform   if is_vision_available():     from .image_utils...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ... import (     TensorType,     auto_docstring,     is_torch_available,     is_torchvision_available,     is_vision_avai...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `is_torchvision_available`

Occurrences: 2

Context: ...,     auto_docstring,     is_torch_available,     is_torchvision_available,     is_vision_available,     logging, ) from .ut...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...orch_available,     is_torchvision_available,     is_vision_available,     logging, ) from .utils.import_utils import i...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `kwarg_name`

Occurrences: 7

Context: ...s is None:             return kwargs          for kwarg_name in self.unused_kwargs:             if kwarg_name ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `longest_edge`

Occurrences: 2

Context: ...e.BILINEAR         if size.shortest_edge and size.longest_edge:             # Resize the image so that the short...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `lru_cache`

Occurrences: 3

Context: ...e from copy import deepcopy from functools import lru_cache, partial from typing import Any, Optional, Union ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...age_type,     infer_channel_dimension_format,     make_flat_list_of_images,     validate_kwargs,     validate_preprocess_arg...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `max_across_indices`

Occurrences: 2

Context: ...   except ValueError:         return tensor   def max_across_indices(values: Iterable[Any]) -> list[Any]:     """     ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `max_height`

Occurrences: 5

Context: ...dth across all images in a batch.     """      _, max_height, max_width = max_across_indices([img.shape for im...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `max_width`

Occurrences: 5

Context: ...ll images in a batch.     """      _, max_height, max_width = max_across_indices([img.shape for img in images...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...   input_data_format = None     device = None     model_input_names = ["pixel_values"]     image_seq_length = None   ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `nested_list`

Occurrences: 2

Context: ..._images = [[process_image_partial(img) for img in nested_list] for nested_list in images]         else:        ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `new_size`

Occurrences: 9

Context: ...e aspect ratio of the original image.             new_size = get_size_with_aspect_ratio(                 ima...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `normalize`

Occurrences: 8

Context: ...        """         return image * scale      def normalize(         self,         image: "torch.Tensor",    ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...l from typing import Any, Optional, Union  import numpy as np from huggingface_hub.dataclasses import val...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `pad_size`

Occurrences: 37

Context: ...e     do_center_crop = None     do_pad = None     pad_size = None     do_rescale = None     rescale_factor =...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `padding_height`

Occurrences: 3

Context: ...mage_size = stacked_images.shape[-2:]             padding_height = pad_size[0] - image_size[0]             padding...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `padding_ltrb`

Occurrences: 2

Context: ..._width or crop_height > image_height:             padding_ltrb = [                 (crop_width - image_width) //...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `padding_mode`

Occurrences: 4

Context: ...e,         fill_value: Optional[int] = 0,         padding_mode: Optional[str] = "constant",         return_mask:...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `padding_width`

Occurrences: 3

Context: ..._height = pad_size[0] - image_size[0]             padding_width = pad_size[1] - image_size[1]             if padd...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `param_name`

Occurrences: 4

Context: ...        self.crop_size = get_size_dict(crop_size, param_name="crop_size") if crop_size is not None else None  ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `patch_size`

Occurrences: 6

Context: ...es(     image: Union[np.ndarray, "torch.Tensor"], patch_size: int ) -> list[Union[np.ndarray, "torch.Tensor"]]...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `pil_to_tensor`

Occurrences: 1

Context: ...mage_type == ImageType.PIL:             image = F.pil_to_tensor(image)         elif image_type == ImageType.NUMPY...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `pil_torch_interpolation_mapping`

Occurrences: 3

Context: ...ort functional as F      from .image_utils import pil_torch_interpolation_mapping  else:     pil_torch_interpolation_mapping = None...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ... None     device = None     model_input_names = ["pixel_values"]     image_seq_length = None     valid_kwargs = ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `preprocess`

Occurrences: 4

Context: ...ically used arguments in an `ImageProcessorFast` `preprocess` method.     Raises `ValueError` if arguments inc...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `process_image_partial`

Occurrences: 3

Context: ...e(images, expected_ndims=expected_ndims)          process_image_partial = partial(             self._process_image, do_co...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `processed_images`

Occurrences: 13

Context: ...sed_masks_grouped[shape] = stacked_masks          processed_images = reorder_images(processed_images_grouped, groupe...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 6

Context: ...e_grouping, is_nested=is_nested         )         processed_images_grouped = {}         processed_masks_grouped = {}        ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `processed_masks`

Occurrences: 2

Context: ...ed=is_nested)         if return_mask:             processed_masks = reorder_images(processed_masks_grouped, grouped...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `processed_masks_grouped`

Occurrences: 3

Context: ...  )         processed_images_grouped = {}         processed_masks_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...wargs,     validate_preprocess_arguments, ) from .processing_utils import ImagesKwargs, Unpack from .utils import ( ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `reorder_images`

Occurrences: 5

Context: ...with_aspect_ratio,     group_images_by_shape,     reorder_images, ) from .image_utils import (     ChannelDimensio...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `rescale`

Occurrences: 7

Context: ...ntialias=antialias)         return image      def rescale(         self,         image: "torch.Tensor",    ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 2

Context: ...return image_mean, image_std, do_rescale      def rescale_and_normalize(         self,         images: "torch.Tensor",   ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `rescale_factor`

Occurrences: 16

Context: ...ments(     do_rescale: Optional[bool] = None,     rescale_factor: Optional[float] = None,     do_normalize: Option...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `resize`

Occurrences: 9

Context: ...d_masks          return processed_images      def resize(         self,         image: "torch.Tensor",    ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `resized_images`

Occurrences: 2

Context: ...ed_images_grouped[shape] = stacked_images         resized_images = reorder_images(resized_images_grouped, grouped_...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `resized_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         resized_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `return_mask`

Occurrences: 5

Context: ...padding_mode: Optional[str] = "constant",         return_mask: bool = False,         disable_grouping: Optional...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `return_tensors`

Occurrences: 10

Context: ...tion: Optional["F.InterpolationMode"] = None,     return_tensors: Optional[Union[str, TensorType]] = None,     dat...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `safe_squeeze`

Occurrences: 1

Context: ...first data format is currently supported.")   def safe_squeeze(tensor: "torch.Tensor", axis: Optional[int] = Non...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `self.`

Occurrences: 33

Context: ...      super().__init__(**kwargs)         kwargs = self.filter_out_unused_kwargs(kwargs)         size = kw...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `shortest_edge`

Occurrences: 5

Context: ...else F.InterpolationMode.BILINEAR         if size.shortest_edge and size.longest_edge:             # Resize the i...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `stacked_images`

Occurrences: 16

Context: ...  processed_masks_grouped = {}         for shape, stacked_images in grouped_images.items():             image_size...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `stacked_masks`

Occurrences: 3

Context: ...e channel dimension in pixel mask                 stacked_masks = torch.zeros_like(stacked_images, dtype=torch.in...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...hFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors)      def to_dict(self):         e...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...sed_images}, tensor_type=return_tensors)      def to_dict(self):         encoder_dict = super().to_dict()  ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `to_tensor`

Occurrences: 1

Context: ...ype == ImageType.NUMPY:             # not using F.to_tensor as it doesn't handle (C, H, W) numpy arrays      ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `torch`

Occurrences: 69

Context: ...geResampling  if is_torch_available():     import torch  if is_torchvision_available():     from torchvis...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ...rt torch  if is_torchvision_available():     from torchvision.transforms.v2 import functional as F      from .image_utils imp...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...opy from functools import lru_cache, partial from typing import Any, Optional, Union  import numpy as np f...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `unused_kwargs`

Occurrences: 3

Context: ...length = None     valid_kwargs = ImagesKwargs     unused_kwargs = None      def __init__(self, **kwargs: Unpack[I...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 4

Context: ... ["pixel_values"]     image_seq_length = None     valid_kwargs = ImagesKwargs     unused_kwargs = None      def ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `valid_processor_keys`

Occurrences: 1

Context: ...   validate_kwargs(captured_kwargs=kwargs.keys(), valid_processor_keys=self._valid_kwargs_names)          # Perform type...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `validate_fast_preprocess_arguments`

Occurrences: 2

Context: ...get_logger(__name__)   @lru_cache(maxsize=10) def validate_fast_preprocess_arguments(     do_rescale: Optional[bool] = None,     resca...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `validate_kwargs`

Occurrences: 2

Context: ...mension_format,     make_flat_list_of_images,     validate_kwargs,     validate_preprocess_arguments, ) from .proce...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...ake_flat_list_of_images,     validate_kwargs,     validate_preprocess_arguments, ) from .processing_utils import ImagesKwargs, Un...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `validate_typed_dict`

Occurrences: 2

Context: ...mpy as np from huggingface_hub.dataclasses import validate_typed_dict  from .image_processing_utils import BaseImagePro...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `values_i`

Occurrences: 2

Context: ...of an iterable of values.     """     return [max(values_i) for values_i in zip(*values)]   def get_max_heig...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...  if kwarg_name in kwargs:                 logger.warning_once(f"This processor does not use the `{kwarg_name}` ...

[View in documentation](image_processing_utils_fast.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ... pixel mask                 stacked_masks = torch.zeros_like(stacked_images, dtype=torch.int64)[..., 0, :, :] ...

[View in documentation](image_processing_utils_fast.py_docs.md)

