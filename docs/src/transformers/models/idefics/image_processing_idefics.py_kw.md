# Keywords: image_processing_idefics.py

**File**: `src/transformers/models/idefics/image_processing_idefics.py`
**Keywords extracted**: 53

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...port Image  from ...image_processing_utils import BaseImageProcessor, BatchFeature from ...image_transforms import res...

[View in documentation](image_processing_idefics.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature from ...image_transforms import resize, to_channe...

[View in documentation](image_processing_idefics.py_docs.md)

### `Callable`

Occurrences: 6

Context: ...lass for Idefics."""  from collections.abc import Callable from typing import Optional, Union  from PIL impo...

[View in documentation](image_processing_idefics.py_docs.md)

### `ChannelDimension`

Occurrences: 2

Context: ...dimension_format from ...image_utils import (     ChannelDimension,     ImageInput,     PILImageResampling,     make...

[View in documentation](image_processing_idefics.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_idefics.py_docs.md)

### `IdeficsImageProcessor`

Occurrences: 2

Context: ...convert("RGB")     return alpha_composite   class IdeficsImageProcessor(BaseImageProcessor):     r"""     Constructs a Id...

[View in documentation](image_processing_idefics.py_docs.md)

### `IdeficsImageProcessorKwargs`

Occurrences: 2

Context: ...TD = [0.26862954, 0.26130258, 0.27577711]   class IdeficsImageProcessorKwargs(ImagesKwargs, total=False):     """     transform...

[View in documentation](image_processing_idefics.py_docs.md)

### `Image`

Occurrences: 6

Context: ...rmissions and # limitations under the License. """Image processor class for Idefics."""  from collections...

[View in documentation](image_processing_idefics.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ......image_utils import (     ChannelDimension,     ImageInput,     PILImageResampling,     make_flat_list_of_im...

[View in documentation](image_processing_idefics.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...  valid_images, ) from ...processing_utils import ImagesKwargs from ...utils import TensorType, is_torch_availab...

[View in documentation](image_processing_idefics.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...f not is_torch_available():                 raise ImportError("To pass in `transform` torch must be installed")...

[View in documentation](image_processing_idefics.py_docs.md)

### `InterpolationMode`

Occurrences: 1

Context: ...size), scale=(0.9, 1.0), interpolation=transforms.InterpolationMode.BICUBIC),         #     transforms.ToTensor(),   ...

[View in documentation](image_processing_idefics.py_docs.md)

### `Optional`

Occurrences: 13

Context: ...ollections.abc import Callable from typing import Optional, Union  from PIL import Image  from ...image_proc...

[View in documentation](image_processing_idefics.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...          method.          Returns:             a PyTorch tensor of the processed images          """      ...

[View in documentation](image_processing_idefics.py_docs.md)

### `RandomResizedCrop`

Occurrences: 1

Context: ...   #     convert_to_rgb,         #     transforms.RandomResizedCrop((size, size), scale=(0.9, 1.0), interpolation=tra...

[View in documentation](image_processing_idefics.py_docs.md)

### `TensorType`

Occurrences: 4

Context: ...ng_utils import ImagesKwargs from ...utils import TensorType, is_torch_available   IDEFICS_STANDARD_MEAN = [0....

[View in documentation](image_processing_idefics.py_docs.md)

### `ToTensor`

Occurrences: 1

Context: ...erpolationMode.BICUBIC),         #     transforms.ToTensor(),         #     transforms.Normalize(mean=image_...

[View in documentation](image_processing_idefics.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...   if not valid_images(images):             raise ValueError("Invalid image type. Must be of type PIL.Image.Im...

[View in documentation](image_processing_idefics.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...lid_kwargs = IdeficsImageProcessorKwargs      def __init__(         self,         image_size: int = 224,    ...

[View in documentation](image_processing_idefics.py_docs.md)

### `alpha_composite`

Occurrences: 6

Context: ...ground     # for transparent images. The call to `alpha_composite` handles this case     if image.mode == "RGB":   ...

[View in documentation](image_processing_idefics.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...e. """Image processor class for Idefics."""  from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](image_processing_idefics.py_docs.md)

### `convert_to_rgb`

Occurrences: 3

Context: ...al[Callable]     image_size: dict[str, int]   def convert_to_rgb(image):     # `image.convert("RGB")` would only w...

[View in documentation](image_processing_idefics.py_docs.md)

### `do_rescale`

Occurrences: 12

Context: ...3):             Number of image channels.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_idefics.py_docs.md)

### `fetch_images`

Occurrences: 1

Context: ...= 0:             return []          images = self.fetch_images(images)         images = make_flat_list_of_images...

[View in documentation](image_processing_idefics.py_docs.md)

### `image_mean`

Occurrences: 17

Context: ...to 224):             Resize to image size         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_idefics.py_docs.md)

### `image_num_channels`

Occurrences: 11

Context: ...td` parameter in the `preprocess` method.         image_num_channels (`int`, *optional*, defaults to 3):             N...

[View in documentation](image_processing_idefics.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...t Optional, Union  from PIL import Image  from ...image_processing_utils import BaseImageProcessor, BatchFeature from ...i...

[View in documentation](image_processing_idefics.py_docs.md)

### `image_rgba`

Occurrences: 3

Context: ...if image.mode == "RGB":         return image      image_rgba = image.convert("RGBA")     background = Image.ne...

[View in documentation](image_processing_idefics.py_docs.md)

### `image_size`

Occurrences: 15

Context: ...ific transforms will be applied to the images     image_size (`dict[str, int]`, *optional*):         Resize to...

[View in documentation](image_processing_idefics.py_docs.md)

### `image_std`

Occurrences: 17

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_idefics.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...s import BaseImageProcessor, BatchFeature from ...image_transforms import resize, to_channel_dimension_format from ....

[View in documentation](image_processing_idefics.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...mport resize, to_channel_dimension_format from ...image_utils import (     ChannelDimension,     ImageInput,   ...

[View in documentation](image_processing_idefics.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ort ImagesKwargs from ...utils import TensorType, is_torch_available   IDEFICS_STANDARD_MEAN = [0.48145466, 0.4578275,...

[View in documentation](image_processing_idefics.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...sion,     ImageInput,     PILImageResampling,     make_flat_list_of_images,     to_numpy_array,     valid_images, ) from ......

[View in documentation](image_processing_idefics.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...the `preprocess`             method.     """      model_input_names = ["pixel_values"]     valid_kwargs = IdeficsImag...

[View in documentation](image_processing_idefics.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ...       method.     """      model_input_names = ["pixel_values"]     valid_kwargs = IdeficsImageProcessorKwargs ...

[View in documentation](image_processing_idefics.py_docs.md)

### `preprocess`

Occurrences: 14

Context: ... overridden by the `image_mean` parameter in the `preprocess` method. Can be             overridden by the `im...

[View in documentation](image_processing_idefics.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...,     to_numpy_array,     valid_images, ) from ...processing_utils import ImagesKwargs from ...utils import TensorTy...

[View in documentation](image_processing_idefics.py_docs.md)

### `rescale_factor`

Occurrences: 15

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by `do_rescale` in           ...

[View in documentation](image_processing_idefics.py_docs.md)

### `resize`

Occurrences: 2

Context: ...sor, BatchFeature from ...image_transforms import resize, to_channel_dimension_format from ...image_utils ...

[View in documentation](image_processing_idefics.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...  rescale_factor: Optional[float] = None,         return_tensors: Optional[Union[str, TensorType]] = TensorType.PY...

[View in documentation](image_processing_idefics.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...ges = BatchFeature(data={"pixel_values": images}, tensor_type=return_tensors)["pixel_values"]          return i...

[View in documentation](image_processing_idefics.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 2

Context: ...chFeature from ...image_transforms import resize, to_channel_dimension_format from ...image_utils import (     ChannelDimension...

[View in documentation](image_processing_idefics.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...mageResampling,     make_flat_list_of_images,     to_numpy_array,     valid_images, ) from ...processing_utils imp...

[View in documentation](image_processing_idefics.py_docs.md)

### `torch`

Occurrences: 4

Context: ...ust be of type PIL.Image.Image, numpy.ndarray, or torch.Tensor")          # For training a user needs to ...

[View in documentation](image_processing_idefics.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cs."""  from collections.abc import Callable from typing import Optional, Union  from PIL import Image  fr...

[View in documentation](image_processing_idefics.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_idefics.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ..."""      model_input_names = ["pixel_values"]     valid_kwargs = IdeficsImageProcessorKwargs      def __init__( ...

[View in documentation](image_processing_idefics.py_docs.md)

