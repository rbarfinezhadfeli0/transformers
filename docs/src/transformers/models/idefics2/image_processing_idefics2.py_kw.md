# Keywords: image_processing_idefics2.py

**File**: `src/transformers/models/idefics2/image_processing_idefics2.py`
**Keywords extracted**: 112

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature from ...image_transforms import Pad...

[View in documentation](image_processing_idefics2.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature from ...image_transforms import PaddingMode, pad,...

[View in documentation](image_processing_idefics2.py_docs.md)

### `ChannelDimension`

Occurrences: 32

Context: ...NET_STANDARD_MEAN,     IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     get_...

[View in documentation](image_processing_idefics2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_idefics2.py_docs.md)

### `Idefics2ImageProcessor`

Occurrences: 2

Context: ...convert("RGB")     return alpha_composite   class Idefics2ImageProcessor(BaseImageProcessor):     r"""     Constructs a Id...

[View in documentation](image_processing_idefics2.py_docs.md)

### `Idefics2ImageProcessorKwargs`

Occurrences: 2

Context: ...on_available():     from PIL import Image   class Idefics2ImageProcessorKwargs(ImagesKwargs, total=False):     """     do_image_...

[View in documentation](image_processing_idefics2.py_docs.md)

### `Image`

Occurrences: 15

Context: ...)   if is_vision_available():     from PIL import Image   class Idefics2ImageProcessorKwargs(ImagesKwargs...

[View in documentation](image_processing_idefics2.py_docs.md)

### `ImageInput`

Occurrences: 5

Context: ... IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     get_image_size,     ...

[View in documentation](image_processing_idefics2.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...cess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorType, is_vision_availa...

[View in documentation](image_processing_idefics2.py_docs.md)

### `Iterable`

Occurrences: 5

Context: ... under the License.   from collections.abc import Iterable from typing import Any, Optional, Union  import n...

[View in documentation](image_processing_idefics2.py_docs.md)

### `PaddingMode`

Occurrences: 2

Context: ...sor, BatchFeature from ...image_transforms import PaddingMode, pad, resize, to_channel_dimension_format from .....

[View in documentation](image_processing_idefics2.py_docs.md)

### `TensorType`

Occurrences: 9

Context: ...ng_utils import ImagesKwargs from ...utils import TensorType, is_vision_available, logging   logger = logging....

[View in documentation](image_processing_idefics2.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...], size["width"])         else:             raise ValueError(                 "size must be a dictionary with ...

[View in documentation](image_processing_idefics2.py_docs.md)

### `ViltImageProcessor`

Occurrences: 1

Context: ...om transformers.models.vilt.image_processing_vilt.ViltImageProcessor._pad_image     def _pad_image(         self,     ...

[View in documentation](image_processing_idefics2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...id_kwargs = Idefics2ImageProcessorKwargs      def __init__(         self,         do_convert_rgb: bool = Tru...

[View in documentation](image_processing_idefics2.py_docs.md)

### `_crop`

Occurrences: 5

Context: ... return padded_images_list, padded_masks      def _crop(         self,         im: np.ndarray,         w1...

[View in documentation](image_processing_idefics2.py_docs.md)

### `_pad_image`

Occurrences: 3

Context: ...els.vilt.image_processing_vilt.ViltImageProcessor._pad_image     def _pad_image(         self,         image: ...

[View in documentation](image_processing_idefics2.py_docs.md)

### `alpha_composite`

Occurrences: 6

Context: ...ground     # for transparent images. The call to `alpha_composite` handles this case     if image.mode == "RGB":   ...

[View in documentation](image_processing_idefics2.py_docs.md)

### `aspect_ratio`

Occurrences: 3

Context: ...est_edge"]     max_len = size["longest_edge"]     aspect_ratio = width / height      if width >= height and widt...

[View in documentation](image_processing_idefics2.py_docs.md)

### `batch_idx`

Occurrences: 4

Context: ...images)] for _ in range(batch_size)]          for batch_idx in range(batch_size):             for sample_idx,...

[View in documentation](image_processing_idefics2.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...batch, such that the returned tensor is of shape (batch_size, max_num_images, num_channels, max_height, max_wi...

[View in documentation](image_processing_idefics2.py_docs.md)

### `channel_dim`

Occurrences: 4

Context: ...    """     height, width = get_image_size(image, channel_dim=input_data_format)      min_len = size["shortest_...

[View in documentation](image_processing_idefics2.py_docs.md)

### `channels_first`

Occurrences: 2

Context: ... output image. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_idefics2.py_docs.md)

### `channels_last`

Occurrences: 2

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_idefics2.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...sions and # limitations under the License.   from collections.abc import Iterable from typing import Any, Optional,...

[View in documentation](image_processing_idefics2.py_docs.md)

### `constant_values`

Occurrences: 7

Context: ...ay,         output_size: tuple[int, int],         constant_values: Union[float, Iterable[float]] = 0,         data_...

[View in documentation](image_processing_idefics2.py_docs.md)

### `convert_to_rgb`

Occurrences: 2

Context: ... function with the one in image_transforms.py def convert_to_rgb(image: ImageInput) -> ImageInput:     """     Con...

[View in documentation](image_processing_idefics2.py_docs.md)

### `data_format`

Occurrences: 19

Context: ...Resampling = PILImageResampling.BILINEAR,         data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_idefics2.py_docs.md)

### `do_convert_rgb`

Occurrences: 12

Context: ...cts a Idefics image processor.      Args:         do_convert_rgb (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_idefics2.py_docs.md)

### `do_image_splitting`

Occurrences: 14

Context: ...sorKwargs(ImagesKwargs, total=False):     """     do_image_splitting (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](image_processing_idefics2.py_docs.md)

### `do_normalize`

Occurrences: 16

Context: ...mage by if `do_rescale` is set to `True`.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_idefics2.py_docs.md)

### `do_pad`

Occurrences: 14

Context: ...td` parameter in the `preprocess` method.         do_pad (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_idefics2.py_docs.md)

### `do_rescale`

Occurrences: 18

Context: ...ng filter to use when resizing the image.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_idefics2.py_docs.md)

### `do_resize`

Occurrences: 15

Context: ... if the input image is in the PIL format.         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_idefics2.py_docs.md)

### `empty_image`

Occurrences: 2

Context: ...data_format is None else data_format          def empty_image(size, input_data_format):             if input_da...

[View in documentation](image_processing_idefics2.py_docs.md)

### `fetch_images`

Occurrences: 1

Context: ...se self.do_image_splitting          images = self.fetch_images(images)         images_list = make_nested_list_of...

[View in documentation](image_processing_idefics2.py_docs.md)

### `first_image_in_list`

Occurrences: 3

Context: ...irst batch contains no images. See #36682         first_image_in_list = [images for images in images_list if images][0]...

[View in documentation](image_processing_idefics2.py_docs.md)

### `get_image_size`

Occurrences: 6

Context: ...sion,     ImageInput,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scale...

[View in documentation](image_processing_idefics2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..., is_vision_available, logging   logger = logging.get_logger(__name__)   if is_vision_available():     from PI...

[View in documentation](image_processing_idefics2.py_docs.md)

### `get_max_height_width`

Occurrences: 2

Context: ...max(values_i) for values_i in zip(*values)]   def get_max_height_width(     images_list: list[list[np.ndarray]], input_d...

[View in documentation](image_processing_idefics2.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 2

Context: ...mage.     """      do_image_splitting: bool   def get_resize_output_image_size(image, size, input_data_format) -> tuple[int, int...

[View in documentation](image_processing_idefics2.py_docs.md)

### `image_mean`

Occurrences: 18

Context: ...True`, the image is normalized to have a mean of `image_mean` and             a standard deviation of `image_s...

[View in documentation](image_processing_idefics2.py_docs.md)

### `image_processing_detr`

Occurrences: 2

Context: ...t, width   # Copied from transformers.models.detr.image_processing_detr.max_across_indices def max_across_indices(values:...

[View in documentation](image_processing_idefics2.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...Any, Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature from ...i...

[View in documentation](image_processing_idefics2.py_docs.md)

### `image_processing_vilt`

Occurrences: 1

Context: ...    )      # Copied from transformers.models.vilt.image_processing_vilt.ViltImageProcessor._pad_image     def _pad_image(...

[View in documentation](image_processing_idefics2.py_docs.md)

### `image_rgba`

Occurrences: 3

Context: ...if image.mode == "RGB":         return image      image_rgba = image.convert("RGBA")     background = Image.ne...

[View in documentation](image_processing_idefics2.py_docs.md)

### `image_sizes`

Occurrences: 3

Context: ..._channel_dimension_format(images_list[0][0])      image_sizes = []     for images in images_list:         for i...

[View in documentation](image_processing_idefics2.py_docs.md)

### `image_std`

Occurrences: 18

Context: ...ge_mean` and             a standard deviation of `image_std`.         image_mean (`float` or `list[float]`, *...

[View in documentation](image_processing_idefics2.py_docs.md)

### `image_transforms`

Occurrences: 2

Context: ...s import BaseImageProcessor, BatchFeature from ...image_transforms import PaddingMode, pad, resize, to_channel_dimen...

[View in documentation](image_processing_idefics2.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ... pad, resize, to_channel_dimension_format from ...image_utils import (     IMAGENET_STANDARD_MEAN,     IMAGENET...

[View in documentation](image_processing_idefics2.py_docs.md)

### `images_list`

Occurrences: 25

Context: ... in zip(*values)]   def get_max_height_width(     images_list: list[list[np.ndarray]], input_data_format: Optio...

[View in documentation](image_processing_idefics2.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 4

Context: ...,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scaled_image,     make_nested_list_of_ima...

[View in documentation](image_processing_idefics2.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...  to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format)                     for image ...

[View in documentation](image_processing_idefics2.py_docs.md)

### `input_data_format`

Occurrences: 57

Context: ...l   def get_resize_output_image_size(image, size, input_data_format) -> tuple[int, int]:     """     Get the output s...

[View in documentation](image_processing_idefics2.py_docs.md)

### `input_height`

Occurrences: 4

Context: ...             Output size of the mask.     """     input_height, input_width = get_image_size(image, channel_dim=...

[View in documentation](image_processing_idefics2.py_docs.md)

### `input_width`

Occurrences: 4

Context: ...utput size of the mask.     """     input_height, input_width = get_image_size(image, channel_dim=input_data_fo...

[View in documentation](image_processing_idefics2.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...age_size,     infer_channel_dimension_format,     is_scaled_image,     make_nested_list_of_images,     to_numpy_arr...

[View in documentation](image_processing_idefics2.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ort ImagesKwargs from ...utils import TensorType, is_vision_available, logging   logger = logging.get_logger(__name__) ...

[View in documentation](image_processing_idefics2.py_docs.md)

### `longest_edge`

Occurrences: 7

Context: ...ut image containing the keys "shortest_edge" and "longest_edge".         input_data_format (`ChannelDimension` o...

[View in documentation](image_processing_idefics2.py_docs.md)

### `make_nested_list_of_images`

Occurrences: 2

Context: ...hannel_dimension_format,     is_scaled_image,     make_nested_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_idefics2.py_docs.md)

### `make_pixel_mask`

Occurrences: 3

Context: ...om transformers.models.detr.image_processing_detr.make_pixel_mask def make_pixel_mask(     image: np.ndarray, outpu...

[View in documentation](image_processing_idefics2.py_docs.md)

### `max_across_indices`

Occurrences: 3

Context: ...om transformers.models.detr.image_processing_detr.max_across_indices def max_across_indices(values: Iterable[Any]) -> ...

[View in documentation](image_processing_idefics2.py_docs.md)

### `max_height`

Occurrences: 3

Context: ..._size(image, channel_dim=input_data_format))      max_height, max_width = max_across_indices(image_sizes)     ...

[View in documentation](image_processing_idefics2.py_docs.md)

### `max_len`

Occurrences: 5

Context: ..._format)      min_len = size["shortest_edge"]     max_len = size["longest_edge"]     aspect_ratio = width /...

[View in documentation](image_processing_idefics2.py_docs.md)

### `max_num_images`

Occurrences: 4

Context: ...that the returned tensor is of shape (batch_size, max_num_images, num_channels, max_height, max_width).         do...

[View in documentation](image_processing_idefics2.py_docs.md)

### `max_number`

Occurrences: 1

Context: ...e batch, pads the sample with empty images to the max_number of images per sample in the batch. Optionally ret...

[View in documentation](image_processing_idefics2.py_docs.md)

### `max_width`

Occurrences: 3

Context: ... channel_dim=input_data_format))      max_height, max_width = max_across_indices(image_sizes)     return (max...

[View in documentation](image_processing_idefics2.py_docs.md)

### `mid_height`

Occurrences: 5

Context: ...a_format)          mid_width = width // 2         mid_height = height // 2         return [             self._...

[View in documentation](image_processing_idefics2.py_docs.md)

### `mid_width`

Occurrences: 5

Context: ...get_image_size(image, input_data_format)          mid_width = width // 2         mid_height = height // 2    ...

[View in documentation](image_processing_idefics2.py_docs.md)

### `min_len`

Occurrences: 3

Context: ...e_size(image, channel_dim=input_data_format)      min_len = size["shortest_edge"]     max_len = size["longe...

[View in documentation](image_processing_idefics2.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...://huggingface.co/papers/2311.06607.     """      model_input_names = ["pixel_values", "pixel_attention_mask"]     va...

[View in documentation](image_processing_idefics2.py_docs.md)

### `new_images`

Occurrences: 3

Context: ...       for images in images_list:                 new_images = []                 for image in images:        ...

[View in documentation](image_processing_idefics2.py_docs.md)

### `new_images_list`

Occurrences: 3

Context: ...list)          if do_image_splitting:             new_images_list = []             for images in images_list:      ...

[View in documentation](image_processing_idefics2.py_docs.md)

### `num_channels`

Occurrences: 5

Context: ...d tensor is of shape (batch_size, max_num_images, num_channels, max_height, max_width).         do_image_splitti...

[View in documentation](image_processing_idefics2.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...e from typing import Any, Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_idefics2.py_docs.md)

### `output_height`

Occurrences: 2

Context: ...ize(image, channel_dim=input_data_format)         output_height, output_width = output_size          pad_bottom =...

[View in documentation](image_processing_idefics2.py_docs.md)

### `output_size`

Occurrences: 6

Context: ..._mask def make_pixel_mask(     image: np.ndarray, output_size: tuple[int, int], input_data_format: Optional[Uni...

[View in documentation](image_processing_idefics2.py_docs.md)

### `output_width`

Occurrences: 2

Context: ...nel_dim=input_data_format)         output_height, output_width = output_size          pad_bottom = output_height...

[View in documentation](image_processing_idefics2.py_docs.md)

### `pad_bottom`

Occurrences: 2

Context: ...utput_height, output_width = output_size          pad_bottom = output_height - input_height         pad_right ...

[View in documentation](image_processing_idefics2.py_docs.md)

### `pad_right`

Occurrences: 2

Context: ...pad_bottom = output_height - input_height         pad_right = output_width - input_width         padding = ((...

[View in documentation](image_processing_idefics2.py_docs.md)

### `pad_size`

Occurrences: 5

Context: ...rovided, it will be inferred.         """         pad_size = get_max_height_width(images, input_data_format=...

[View in documentation](image_processing_idefics2.py_docs.md)

### `padded_image`

Occurrences: 2

Context: ...dding = ((0, pad_bottom), (0, pad_right))         padded_image = pad(             image,             padding,   ...

[View in documentation](image_processing_idefics2.py_docs.md)

### `padded_images_list`

Occurrences: 3

Context: ...ror("Invalid channel dimension format.")          padded_images_list = [             [empty_image(pad_size, data_forma...

[View in documentation](image_processing_idefics2.py_docs.md)

### `padded_masks`

Occurrences: 5

Context: ...es)] for _ in range(batch_size)         ]         padded_masks = [[np.zeros(pad_size) for _ in range(max_num_ima...

[View in documentation](image_processing_idefics2.py_docs.md)

### `pixel_attention_mask`

Occurrences: 7

Context: ...   """      model_input_names = ["pixel_values", "pixel_attention_mask"]     valid_kwargs = Idefics2ImageProcessorKwargs...

[View in documentation](image_processing_idefics2.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...rs/2311.06607.     """      model_input_names = ["pixel_values", "pixel_attention_mask"]     valid_kwargs = Idef...

[View in documentation](image_processing_idefics2.py_docs.md)

### `preprocess`

Occurrences: 6

Context: ... overridden by the `image_mean` parameter in the `preprocess` method. Can be             overridden by the `im...

[View in documentation](image_processing_idefics2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ges,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorTy...

[View in documentation](image_processing_idefics2.py_docs.md)

### `rescale_factor`

Occurrences: 14

Context: ...led to have pixel values between 0 and 1.         rescale_factor (`float`, *optional*, defaults to `1/255`):      ...

[View in documentation](image_processing_idefics2.py_docs.md)

### `resize`

Occurrences: 8

Context: ...from ...image_transforms import PaddingMode, pad, resize, to_channel_dimension_format from ...image_utils ...

[View in documentation](image_processing_idefics2.py_docs.md)

### `return_pixel_mask`

Occurrences: 4

Context: ...alues: Union[float, Iterable[float]] = 0,         return_pixel_mask: bool = True,         return_tensors: Optional[Un...

[View in documentation](image_processing_idefics2.py_docs.md)

### `return_tensors`

Occurrences: 7

Context: ...,         return_pixel_mask: bool = True,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_idefics2.py_docs.md)

### `sample_idx`

Occurrences: 3

Context: ...r batch_idx in range(batch_size):             for sample_idx, image in enumerate(images[batch_idx]):          ...

[View in documentation](image_processing_idefics2.py_docs.md)

### `shortest_edge`

Occurrences: 9

Context: ...    Size of the output image containing the keys "shortest_edge" and "longest_edge".         input_data_format (`...

[View in documentation](image_processing_idefics2.py_docs.md)

### `split_image`

Occurrences: 2

Context: ...:             return im[h1:h2, w1:w2, :]      def split_image(         self,         image: np.ndarray,        ...

[View in documentation](image_processing_idefics2.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...tion_mask          return BatchFeature(data=data, tensor_type=return_tensors)   __all__ = ["Idefics2ImageProces...

[View in documentation](image_processing_idefics2.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 2

Context: ...image_transforms import PaddingMode, pad, resize, to_channel_dimension_format from ...image_utils import (     IMAGENET_STANDAR...

[View in documentation](image_processing_idefics2.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...scaled_image,     make_nested_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_idefics2.py_docs.md)

### `transformers.models.detr.image_processing_detr.make_pixel_mask`

Occurrences: 1

Context: ...   return (max_height, max_width)   # Copied from transformers.models.detr.image_processing_detr.make_pixel_mask def make_pixel_mask(     image: np.ndarray, outpu...

[View in documentation](image_processing_idefics2.py_docs.md)

### `transformers.models.detr.image_processing_detr.max_across_indices`

Occurrences: 1

Context: ...min_len)     return height, width   # Copied from transformers.models.detr.image_processing_detr.max_across_indices def max_across_indices(values: Iterable[Any]) -> ...

[View in documentation](image_processing_idefics2.py_docs.md)

### `transformers.models.vilt.image_processing_vilt.ViltImageProcessor._pad_image`

Occurrences: 1

Context: ...ata_format, **kwargs         )      # Copied from transformers.models.vilt.image_processing_vilt.ViltImageProcessor._pad_image     def _pad_image(         self,         image: ...

[View in documentation](image_processing_idefics2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ense.   from collections.abc import Iterable from typing import Any, Optional, Union  import numpy as np  ...

[View in documentation](image_processing_idefics2.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...ke_nested_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...pro...

[View in documentation](image_processing_idefics2.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...es = ["pixel_values", "pixel_attention_mask"]     valid_kwargs = Idefics2ImageProcessorKwargs      def __init__(...

[View in documentation](image_processing_idefics2.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_idefics2.py_docs.md)

### `values_i`

Occurrences: 2

Context: ...of an iterable of values.     """     return [max(values_i) for values_i in zip(*values)]   def get_max_heig...

[View in documentation](image_processing_idefics2.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...ed_image(first_image_in_list):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_idefics2.py_docs.md)

