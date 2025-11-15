# Keywords: image_processing_emu3.py

**File**: `src/transformers/models/emu3/image_processing_emu3.py`
**Keywords extracted**: 86

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature from ...image_transforms import con...

[View in documentation](image_processing_emu3.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature from ...image_transforms import convert_to_rgb, p...

[View in documentation](image_processing_emu3.py_docs.md)

### `ChannelDimension`

Occurrences: 43

Context: ... (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     get_...

[View in documentation](image_processing_emu3.py_docs.md)

### `Emu3ImageProcessor`

Occurrences: 2

Context: ... factor) * factor     return h_bar, w_bar   class Emu3ImageProcessor(BaseImageProcessor):     r"""     Constructs a Em...

[View in documentation](image_processing_emu3.py_docs.md)

### `Emu3ImageProcessorKwargs`

Occurrences: 2

Context: ...ge  logger = logging.get_logger(__name__)   class Emu3ImageProcessorKwargs(ImagesKwargs, total=False):     ratio: str     im...

[View in documentation](image_processing_emu3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](image_processing_emu3.py_docs.md)

### `Image`

Occurrences: 19

Context: ...g   if is_vision_available():     from PIL import Image  logger = logging.get_logger(__name__)   class Em...

[View in documentation](image_processing_emu3.py_docs.md)

### `ImageInput`

Occurrences: 7

Context: ...N,     OPENAI_CLIP_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     get_image_size,     ...

[View in documentation](image_processing_emu3.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...cess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorType, is_vision_availa...

[View in documentation](image_processing_emu3.py_docs.md)

### `Iterable`

Occurrences: 7

Context: ...License.  import math from collections.abc import Iterable from typing import Optional, Union  import numpy ...

[View in documentation](image_processing_emu3.py_docs.md)

### `Optional`

Occurrences: 35

Context: ...ollections.abc import Iterable from typing import Optional, Union  import numpy as np  from ...image_process...

[View in documentation](image_processing_emu3.py_docs.md)

### `TensorType`

Occurrences: 9

Context: ...ng_utils import ImagesKwargs from ...utils import TensorType, is_vision_available, logging   if is_vision_avai...

[View in documentation](image_processing_emu3.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ... width) / min(height, width) > 200:         raise ValueError(             f"absolute aspect ratio must be smal...

[View in documentation](image_processing_emu3.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... valid_kwargs = Emu3ImageProcessorKwargs      def __init__(         self,         do_resize: bool = True,   ...

[View in documentation](image_processing_emu3.py_docs.md)

### `_pad_for_batching`

Occurrences: 2

Context: ...(processed_images)         return images      def _pad_for_batching(         self,         pixel_values: list[np.ndar...

[View in documentation](image_processing_emu3.py_docs.md)

### `_preprocess`

Occurrences: 2

Context: ...    self.do_convert_rgb = do_convert_rgb      def _preprocess(         self,         images: ImageInput,       ...

[View in documentation](image_processing_emu3.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...n array of pixel values of each images of shape (`batch_size`, `num_patches`, `image_in_3D`)             image...

[View in documentation](image_processing_emu3.py_docs.md)

### `channel_dim`

Occurrences: 1

Context: ...        height, width = get_image_size(images[0], channel_dim=input_data_format)         resized_height, resize...

[View in documentation](image_processing_emu3.py_docs.md)

### `channels_first`

Occurrences: 8

Context: ... output image. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_emu3.py_docs.md)

### `channels_last`

Occurrences: 8

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_emu3.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... limitations under the License.  import math from collections.abc import Iterable from typing import Optional, Unio...

[View in documentation](image_processing_emu3.py_docs.md)

### `convert_to_rgb`

Occurrences: 2

Context: ...sor, BatchFeature from ...image_transforms import convert_to_rgb, pad, resize, to_channel_dimension_format from .....

[View in documentation](image_processing_emu3.py_docs.md)

### `data_format`

Occurrences: 11

Context: ...   do_convert_rgb: Optional[bool] = None,         data_format: Optional[ChannelDimension] = ChannelDimension.FI...

[View in documentation](image_processing_emu3.py_docs.md)

### `do_convert_rgb`

Occurrences: 17

Context: ... of floats for each channel in the image.         do_convert_rgb (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_emu3.py_docs.md)

### `do_normalize`

Occurrences: 32

Context: ...ale factor to use if rescaling the image.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_emu3.py_docs.md)

### `do_pad`

Occurrences: 9

Context: ...     Whether to convert the image to RGB.         do_pad (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_emu3.py_docs.md)

### `do_rescale`

Occurrences: 32

Context: ...ng filter to use when resizing the image.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_emu3.py_docs.md)

### `do_resize`

Occurrences: 20

Context: ... based on the original images.      Args:         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_emu3.py_docs.md)

### `fetch_images`

Occurrences: 1

Context: ... if images is not None:             images = self.fetch_images(images)             images = make_nested_list_of_...

[View in documentation](image_processing_emu3.py_docs.md)

### `get_image_size`

Occurrences: 2

Context: ...sion,     ImageInput,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scale...

[View in documentation](image_processing_emu3.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...le():     from PIL import Image  logger = logging.get_logger(__name__)   class Emu3ImageProcessorKwargs(Images...

[View in documentation](image_processing_emu3.py_docs.md)

### `h_bar`

Occurrences: 6

Context: ...ight, width) / min(height, width)}"         )     h_bar = round(height / factor) * factor     w_bar = rou...

[View in documentation](image_processing_emu3.py_docs.md)

### `image_area`

Occurrences: 1

Context: ...gs(ImagesKwargs, total=False):     ratio: str     image_area: int   def smart_resize(     height: int, width: ...

[View in documentation](image_processing_emu3.py_docs.md)

### `image_mean`

Occurrences: 38

Context: ...          Whether to normalize the image.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_emu3.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature from ...i...

[View in documentation](image_processing_emu3.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...orch.Tensor` of shape `(batch_size, num_channels, image_size, image_size)` or `(num_channels, image_size, imag...

[View in documentation](image_processing_emu3.py_docs.md)

### `image_sizes`

Occurrences: 10

Context: ...   """      model_input_names = ["pixel_values", "image_sizes"]     valid_kwargs = Emu3ImageProcessorKwargs    ...

[View in documentation](image_processing_emu3.py_docs.md)

### `image_std`

Occurrences: 39

Context: ... of floats for each channel in the image.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_emu3.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...s import BaseImageProcessor, BatchFeature from ...image_transforms import convert_to_rgb, pad, resize, to_channel_di...

[View in documentation](image_processing_emu3.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ... pad, resize, to_channel_dimension_format from ...image_utils import (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_ST...

[View in documentation](image_processing_emu3.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 3

Context: ...,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](image_processing_emu3.py_docs.md)

### `input_channel_dim`

Occurrences: 2

Context: ...= to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format)             processed_images.a...

[View in documentation](image_processing_emu3.py_docs.md)

### `input_data_format`

Occurrences: 33

Context: ...annelDimension] = ChannelDimension.FIRST,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_emu3.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...age_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     make_nested_li...

[View in documentation](image_processing_emu3.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ort ImagesKwargs from ...utils import TensorType, is_vision_available, logging   if is_vision_available():     from PIL...

[View in documentation](image_processing_emu3.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 3

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     make_nested_list_of_images,     to_numpy_arr...

[View in documentation](image_processing_emu3.py_docs.md)

### `make_nested_list_of_images`

Occurrences: 2

Context: ...s_scaled_image,     make_flat_list_of_images,     make_nested_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_emu3.py_docs.md)

### `math`

Occurrences: 7

Context: ...ions and # limitations under the License.  import math from collections.abc import Iterable from typing ...

[View in documentation](image_processing_emu3.py_docs.md)

### `max_pixels`

Occurrences: 12

Context: ...int, factor: int = 28, min_pixels: int = 56 * 56, max_pixels: int = 14 * 14 * 4 * 1280 ):     """Rescales the ...

[View in documentation](image_processing_emu3.py_docs.md)

### `max_shape`

Occurrences: 3

Context: ...darray`]: The padded images.         """          max_shape = (             max(size[0] for size in image_siz...

[View in documentation](image_processing_emu3.py_docs.md)

### `min_pixels`

Occurrences: 12

Context: ...e(     height: int, width: int, factor: int = 28, min_pixels: int = 56 * 56, max_pixels: int = 14 * 14 * 4 * 1...

[View in documentation](image_processing_emu3.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...nsampled in feature extracting phase     """      model_input_names = ["pixel_values", "image_sizes"]     valid_kwarg...

[View in documentation](image_processing_emu3.py_docs.md)

### `num_channels`

Occurrences: 25

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                 - `"chann...

[View in documentation](image_processing_emu3.py_docs.md)

### `num_of_patches`

Occurrences: 1

Context: ...e,     ):         """         Pads images on the `num_of_patches` dimension with zeros to form a batch of same num...

[View in documentation](image_processing_emu3.py_docs.md)

### `num_patches`

Occurrences: 1

Context: ...el values of each images of shape (`batch_size`, `num_patches`, `image_in_3D`)             image_sizes (`list[l...

[View in documentation](image_processing_emu3.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...erable from typing import Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_emu3.py_docs.md)

### `pixel_values`

Occurrences: 21

Context: ...tracting phase     """      model_input_names = ["pixel_values", "image_sizes"]     valid_kwargs = Emu3ImageProc...

[View in documentation](image_processing_emu3.py_docs.md)

### `postprocess`

Occurrences: 3

Context: ...s}, tensor_type=return_tensors         )      def postprocess(         self,         images: ImageInput,       ...

[View in documentation](image_processing_emu3.py_docs.md)

### `preprocess`

Occurrences: 5

Context: ...ut`):                 Image or batch of images to preprocess. Expects pixel values ranging from 0 to 255. If p...

[View in documentation](image_processing_emu3.py_docs.md)

### `processed_images`

Occurrences: 3

Context: ...zed_height, resized_width = height, width         processed_images = []         for image in images:             if ...

[View in documentation](image_processing_emu3.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ges,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorTy...

[View in documentation](image_processing_emu3.py_docs.md)

### `rescale_factor`

Occurrences: 28

Context: ...ther to rescale the image by the specified scale `rescale_factor`.         rescale_factor (`int` or `float`, *opti...

[View in documentation](image_processing_emu3.py_docs.md)

### `resized_height`

Occurrences: 3

Context: ...images[0], channel_dim=input_data_format)         resized_height, resized_width = height, width         processed_...

[View in documentation](image_processing_emu3.py_docs.md)

### `resized_width`

Occurrences: 3

Context: ...el_dim=input_data_format)         resized_height, resized_width = height, width         processed_images = []    ...

[View in documentation](image_processing_emu3.py_docs.md)

### `return_tensors`

Occurrences: 10

Context: ...ool] = None,         do_pad: bool = True,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_emu3.py_docs.md)

### `rev_image_mean`

Occurrences: 2

Context: ...  image_std = [image_std] * num_channels          rev_image_mean = tuple(-mean / std for mean, std in zip(image_me...

[View in documentation](image_processing_emu3.py_docs.md)

### `rev_image_std`

Occurrences: 2

Context: ... mean, std in zip(image_mean, image_std))         rev_image_std = tuple(1 / std for std in image_std)         ima...

[View in documentation](image_processing_emu3.py_docs.md)

### `shortest_edge`

Occurrences: 1

Context: ...g. Shortest edge of the image is resized to size["shortest_edge"], with                 the longest edge resized ...

[View in documentation](image_processing_emu3.py_docs.md)

### `smart_resize`

Occurrences: 2

Context: ...=False):     ratio: str     image_area: int   def smart_resize(     height: int, width: int, factor: int = 28, m...

[View in documentation](image_processing_emu3.py_docs.md)

### `spatial_factor`

Occurrences: 5

Context: ... pixels of the image to resize the image.         spatial_factor (`int`, *optional*, defaults to 8):             T...

[View in documentation](image_processing_emu3.py_docs.md)

### `tensor_type`

Occurrences: 2

Context: ...lues": pixel_values, "image_sizes": image_sizes}, tensor_type=return_tensors         )      def postprocess(   ...

[View in documentation](image_processing_emu3.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 3

Context: ...ge_transforms import convert_to_rgb, pad, resize, to_channel_dimension_format from ...image_utils import (     OPENAI_CLIP_MEAN...

[View in documentation](image_processing_emu3.py_docs.md)

### `to_numpy_array`

Occurrences: 3

Context: ...st_of_images,     make_nested_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_emu3.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt math from collections.abc import Iterable from typing import Optional, Union  import numpy as np  from ...

[View in documentation](image_processing_emu3.py_docs.md)

### `unnormalize`

Occurrences: 2

Context: ...    if do_normalize:                 image = self.unnormalize(                     image=image, image_mean=imag...

[View in documentation](image_processing_emu3.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...ke_nested_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...pro...

[View in documentation](image_processing_emu3.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...input_names = ["pixel_values", "image_sizes"]     valid_kwargs = Emu3ImageProcessorKwargs      def __init__(    ...

[View in documentation](image_processing_emu3.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_emu3.py_docs.md)

### `vision_info`

Occurrences: 1

Context: ... from 0 to 1, set `do_rescale=False`.             vision_info (`list[Dict]`, *optional*):                 Optio...

[View in documentation](image_processing_emu3.py_docs.md)

### `w_bar`

Occurrences: 6

Context: ...)     h_bar = round(height / factor) * factor     w_bar = round(width / factor) * factor     if h_bar * w...

[View in documentation](image_processing_emu3.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...age(images[0]) and do_rescale:             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_emu3.py_docs.md)

