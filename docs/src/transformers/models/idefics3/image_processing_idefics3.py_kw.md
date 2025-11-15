# Keywords: image_processing_idefics3.py

**File**: `src/transformers/models/idefics3/image_processing_idefics3.py`
**Keywords extracted**: 151

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature from ...image_transforms import Pad...

[View in documentation](image_processing_idefics3.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature from ...image_transforms import PaddingMode, pad,...

[View in documentation](image_processing_idefics3.py_docs.md)

### `ChannelDimension`

Occurrences: 49

Context: ...NET_STANDARD_MEAN,     IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     get_...

[View in documentation](image_processing_idefics3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_idefics3.py_docs.md)

### `Idefics3ImageProcessor`

Occurrences: 2

Context: ...nel dimension format.")      return image   class Idefics3ImageProcessor(BaseImageProcessor):     r"""     Constructs a Id...

[View in documentation](image_processing_idefics3.py_docs.md)

### `Idefics3ImageProcessorKwargs`

Occurrences: 2

Context: ...     import PIL     from PIL import Image   class Idefics3ImageProcessorKwargs(ImagesKwargs, total=False):     """     do_image_...

[View in documentation](image_processing_idefics3.py_docs.md)

### `Image`

Occurrences: 12

Context: ...n_available():     import PIL     from PIL import Image   class Idefics3ImageProcessorKwargs(ImagesKwargs...

[View in documentation](image_processing_idefics3.py_docs.md)

### `ImageInput`

Occurrences: 4

Context: ... IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     get_image_size,     ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `ImagePalette`

Occurrences: 2

Context: ...     image: np.ndarray,     palette: Optional[PIL.ImagePalette.ImagePalette] = None,     data_format: Optional[U...

[View in documentation](image_processing_idefics3.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...cess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorType, is_vision_availa...

[View in documentation](image_processing_idefics3.py_docs.md)

### `Iterable`

Occurrences: 5

Context: ...License.  import math from collections.abc import Iterable from typing import Any, Optional, Union  import n...

[View in documentation](image_processing_idefics3.py_docs.md)

### `PaddingMode`

Occurrences: 2

Context: ...sor, BatchFeature from ...image_transforms import PaddingMode, pad, to_channel_dimension_format, to_pil_image f...

[View in documentation](image_processing_idefics3.py_docs.md)

### `TensorType`

Occurrences: 9

Context: ...ng_utils import ImagesKwargs from ...utils import TensorType, is_vision_available, logging   logger = logging....

[View in documentation](image_processing_idefics3.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ... = image[h1:h2, w1:w2, :]     else:         raise ValueError("Invalid channel dimension format.")      return ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...id_kwargs = Idefics3ImageProcessorKwargs      def __init__(         self,         do_convert_rgb: bool = Tru...

[View in documentation](image_processing_idefics3.py_docs.md)

### `_crop`

Occurrences: 2

Context: ...ral crop function that isn't just centre crop def _crop(     image: np.ndarray,     w1: int,     h1: int,...

[View in documentation](image_processing_idefics3.py_docs.md)

### `_pad_image`

Occurrences: 2

Context: ...ormat, data_format=data_format         )      def _pad_image(         self,         image: np.ndarray,        ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `_resize_output_size_rescale_to_max_len`

Occurrences: 3

Context: ...ict[str, int]     return_row_col_info: bool   def _resize_output_size_rescale_to_max_len(     height: int, width: int, min_len: Optional[i...

[View in documentation](image_processing_idefics3.py_docs.md)

### `_resize_output_size_scale_below_upper_bound`

Occurrences: 3

Context: ...ax(width, min_len)     return height, width   def _resize_output_size_scale_below_upper_bound(     height: int, width: int, max_len: Optional[d...

[View in documentation](image_processing_idefics3.py_docs.md)

### `alpha_composite`

Occurrences: 5

Context: ...new("RGBA", image_rgba.size, (255, 255, 255))     alpha_composite = Image.alpha_composite(background, image_rgba)  ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `aspect_ratio`

Occurrences: 12

Context: ...eight, width) if max_len is None else max_len     aspect_ratio = width / height      if width >= height:        ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `batch_idx`

Occurrences: 4

Context: ...images)] for _ in range(batch_size)]          for batch_idx in range(batch_size):             for sample_idx,...

[View in documentation](image_processing_idefics3.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...batch, such that the returned tensor is of shape (batch_size, max_num_images, num_channels, max_height, max_wi...

[View in documentation](image_processing_idefics3.py_docs.md)

### `channel_dim`

Occurrences: 6

Context: ...    """     height, width = get_image_size(image, channel_dim=input_data_format)      # Find the output size, w...

[View in documentation](image_processing_idefics3.py_docs.md)

### `channels_first`

Occurrences: 2

Context: ... output image. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_idefics3.py_docs.md)

### `channels_last`

Occurrences: 2

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_idefics3.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... limitations under the License.  import math from collections.abc import Iterable from typing import Any, Optional,...

[View in documentation](image_processing_idefics3.py_docs.md)

### `constant_values`

Occurrences: 7

Context: ...ay,         output_size: tuple[int, int],         constant_values: Union[float, Iterable[float]] = 0,         data_...

[View in documentation](image_processing_idefics3.py_docs.md)

### `convert_to_rgb`

Occurrences: 2

Context: ...t_height, :input_width] = 1     return mask   def convert_to_rgb(     image: np.ndarray,     palette: Optional[PIL...

[View in documentation](image_processing_idefics3.py_docs.md)

### `cropped_image`

Occurrences: 2

Context: ...             # Crop the image                     cropped_image = _crop(                         image,          ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `data_format`

Occurrences: 41

Context: ...tional[PIL.ImagePalette.ImagePalette] = None,     data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `do_convert_rgb`

Occurrences: 12

Context: ...cts a Idefics3 image processor.     Args:         do_convert_rgb (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `do_image_splitting`

Occurrences: 18

Context: ...sorKwargs(ImagesKwargs, total=False):     """     do_image_splitting (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `do_normalize`

Occurrences: 16

Context: ...mage by if `do_rescale` is set to `True`.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `do_pad`

Occurrences: 14

Context: ...td` parameter in the `preprocess` method.         do_pad (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `do_rescale`

Occurrences: 18

Context: ...ionary containing the key "longest_edge".         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `do_resize`

Occurrences: 15

Context: ... if the input image is in the PIL format.         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `empty_image`

Occurrences: 2

Context: ..."Invalid channel dimension format.")          def empty_image(size, input_data_format):             if input_da...

[View in documentation](image_processing_idefics3.py_docs.md)

### `end_x`

Occurrences: 2

Context: ... the ending point of the crop                     end_x = min(start_x + optimal_width, width)            ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `end_y`

Occurrences: 2

Context: ...art_x + optimal_width, width)                     end_y = min(start_y + optimal_height, height)          ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `expand_dims`

Occurrences: 3

Context: ... it back if necessary.         resized_image = np.expand_dims(resized_image, axis=-1) if resized_image.ndim == ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `fetch_images`

Occurrences: 1

Context: ... not None else self.do_pad          images = self.fetch_images(images)         images_list = make_nested_list_of...

[View in documentation](image_processing_idefics3.py_docs.md)

### `first_image_in_list`

Occurrences: 6

Context: ...then take first image of the first sample         first_image_in_list = [sample_images for sample_images in images if s...

[View in documentation](image_processing_idefics3.py_docs.md)

### `get_image_size`

Occurrences: 7

Context: ...sion,     ImageInput,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scale...

[View in documentation](image_processing_idefics3.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..., is_vision_available, logging   logger = logging.get_logger(__name__) MAX_IMAGE_SIZE = 4096  # 4k resolution ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `get_max_height_width`

Occurrences: 2

Context: ...max(values_i) for values_i in zip(*values)]   def get_max_height_width(     images_list: list[list[np.ndarray]], input_d...

[View in documentation](image_processing_idefics3.py_docs.md)

### `get_number_of_image_patches`

Occurrences: 1

Context: ...mages_list_cols          return encoding      def get_number_of_image_patches(self, height: int, width: int, images_kwargs=None...

[View in documentation](image_processing_idefics3.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 2

Context: ...th = max(width, 1)     return height, width   def get_resize_output_image_size(     image,     resolution_max_side: int,     inp...

[View in documentation](image_processing_idefics3.py_docs.md)

### `global_image_height`

Occurrences: 3

Context: ...image_size, for cpu memory efficiency             global_image_height, global_image_width = max_height, max_width      ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `global_image_width`

Occurrences: 3

Context: ...emory efficiency             global_image_height, global_image_width = max_height, max_width             if height != ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `image_cols`

Occurrences: 3

Context: ...]                 image_rows = []                 image_cols = []                 for image, palette in zip(im...

[View in documentation](image_processing_idefics3.py_docs.md)

### `image_mean`

Occurrences: 18

Context: ...True`, the image is normalized to have a mean of `image_mean` and             a standard deviation of `image_s...

[View in documentation](image_processing_idefics3.py_docs.md)

### `image_mode`

Occurrences: 5

Context: ...ot None else None     image = to_pil_image(image, image_mode=mode, input_data_format=input_data_format)     if...

[View in documentation](image_processing_idefics3.py_docs.md)

### `image_processing_detr`

Occurrences: 2

Context: ...t, width   # Copied from transformers.models.detr.image_processing_detr.max_across_indices def max_across_indices(values:...

[View in documentation](image_processing_idefics3.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...Any, Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature from ...i...

[View in documentation](image_processing_idefics3.py_docs.md)

### `image_rgba`

Occurrences: 3

Context: ... not None:         image.putpalette(palette)      image_rgba = image.convert("RGBA")     background = Image.ne...

[View in documentation](image_processing_idefics3.py_docs.md)

### `image_rows`

Occurrences: 3

Context: ...       split_palettes_arrays = []                 image_rows = []                 image_cols = []             ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `image_size`

Occurrences: 2

Context: ..._size)`         sub-images of the same size each (image_size, image_size). Typically, 364x364.         3) Retu...

[View in documentation](image_processing_idefics3.py_docs.md)

### `image_std`

Occurrences: 18

Context: ...ge_mean` and             a standard deviation of `image_std`.         image_mean (`float` or `list[float]`, *...

[View in documentation](image_processing_idefics3.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...s import BaseImageProcessor, BatchFeature from ...image_transforms import PaddingMode, pad, to_channel_dimension_for...

[View in documentation](image_processing_idefics3.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...to_channel_dimension_format, to_pil_image from ...image_utils import (     IMAGENET_STANDARD_MEAN,     IMAGENET...

[View in documentation](image_processing_idefics3.py_docs.md)

### `images_kwargs`

Occurrences: 5

Context: ...r_of_image_patches(self, height: int, width: int, images_kwargs=None):         """         A utility that returns...

[View in documentation](image_processing_idefics3.py_docs.md)

### `images_list`

Occurrences: 36

Context: ... in zip(*values)]   def get_max_height_width(     images_list: list[list[np.ndarray]], input_data_format: Optio...

[View in documentation](image_processing_idefics3.py_docs.md)

### `images_list_cols`

Occurrences: 4

Context: ... []             images_list_rows = []             images_list_cols = []             for images, palettes in zip(imag...

[View in documentation](image_processing_idefics3.py_docs.md)

### `images_list_rows`

Occurrences: 4

Context: ...      palettes_list_split_arrays = []             images_list_rows = []             images_list_cols = []           ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `images_list_split_arrays`

Occurrences: 3

Context: ...r images in images_list             ]             images_list_split_arrays = []             palettes_list_split_arrays = [] ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 7

Context: ...,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scaled_image,     make_nested_list_of_ima...

[View in documentation](image_processing_idefics3.py_docs.md)

### `input_channel_dim`

Occurrences: 3

Context: ...annel_dimension_format(output_array, data_format, input_channel_dim=ChannelDimension.LAST)     return output_array   ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `input_data_format`

Occurrences: 76

Context: ...ize(     image,     resolution_max_side: int,     input_data_format: Optional[Union[str, ChannelDimension]] = None, )...

[View in documentation](image_processing_idefics3.py_docs.md)

### `input_height`

Occurrences: 4

Context: ...             Output size of the mask.     """     input_height, input_width = get_image_size(image, channel_dim=...

[View in documentation](image_processing_idefics3.py_docs.md)

### `input_width`

Occurrences: 4

Context: ...utput size of the mask.     """     input_height, input_width = get_image_size(image, channel_dim=input_data_fo...

[View in documentation](image_processing_idefics3.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...age_size,     infer_channel_dimension_format,     is_scaled_image,     make_nested_list_of_images,     to_numpy_arr...

[View in documentation](image_processing_idefics3.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ort ImagesKwargs from ...utils import TensorType, is_vision_available, logging   logger = logging.get_logger(__name__) ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `longest_edge`

Occurrences: 28

Context: ...ax_image_size (`Dict`, *optional*, defaults to `{"longest_edge": 364}`):         Maximum resolution of the patch...

[View in documentation](image_processing_idefics3.py_docs.md)

### `make_nested_list_of_images`

Occurrences: 2

Context: ...hannel_dimension_format,     is_scaled_image,     make_nested_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_idefics3.py_docs.md)

### `make_pixel_mask`

Occurrences: 3

Context: ...om transformers.models.detr.image_processing_detr.make_pixel_mask def make_pixel_mask(     image: np.ndarray, outpu...

[View in documentation](image_processing_idefics3.py_docs.md)

### `math`

Occurrences: 15

Context: ...ions and # limitations under the License.  import math from collections.abc import Iterable from typing ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `max_across_indices`

Occurrences: 2

Context: ...om transformers.models.detr.image_processing_detr.max_across_indices def max_across_indices(values: Iterable[Any]) -> ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `max_height`

Occurrences: 12

Context: ...t(images_list[0][0], num_channels=(1, 3, 4))      max_height = max_width = float("-inf")     for images in ima...

[View in documentation](image_processing_idefics3.py_docs.md)

### `max_image_size`

Occurrences: 55

Context: ...tches         such that each patch has a size of `max_image_size["height"]` x `max_image_size["width"]`.     max_i...

[View in documentation](image_processing_idefics3.py_docs.md)

### `max_len`

Occurrences: 21

Context: ...ght: int, width: int, min_len: Optional[int] = 1, max_len: Optional[int] = None ) -> tuple[int, int]:     "...

[View in documentation](image_processing_idefics3.py_docs.md)

### `max_num_images`

Occurrences: 4

Context: ...that the returned tensor is of shape (batch_size, max_num_images, num_channels, max_height, max_width).     """   ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `max_number`

Occurrences: 1

Context: ...e batch, pads the sample with empty images to the max_number of images per sample in the batch. Optionally ret...

[View in documentation](image_processing_idefics3.py_docs.md)

### `max_size`

Occurrences: 2

Context: ...will be concatenated with the patches, resized to max_size.             resample (`PILImageResampling`, *opt...

[View in documentation](image_processing_idefics3.py_docs.md)

### `max_width`

Occurrences: 12

Context: ...[0][0], num_channels=(1, 3, 4))      max_height = max_width = float("-inf")     for images in images_list:   ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `min_len`

Occurrences: 5

Context: ..._rescale_to_max_len(     height: int, width: int, min_len: Optional[int] = 1, max_len: Optional[int] = None...

[View in documentation](image_processing_idefics3.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...um_channels, max_height, max_width).     """      model_input_names = ["pixel_values", "pixel_attention_mask"]     va...

[View in documentation](image_processing_idefics3.py_docs.md)

### `n_channels`

Occurrences: 4

Context: ...ata_format == ChannelDimension.FIRST:             n_channels = first_image_in_list.shape[0]         elif input...

[View in documentation](image_processing_idefics3.py_docs.md)

### `new_size`

Occurrences: 2

Context: ...coder_max_size) * vision_encoder_max_size         new_size = {"height": height, "width": width}         retu...

[View in documentation](image_processing_idefics3.py_docs.md)

### `num_channels`

Occurrences: 11

Context: ...infer_channel_dimension_format(images_list[0][0], num_channels=(1, 3, 4))      max_height = max_width = float("-...

[View in documentation](image_processing_idefics3.py_docs.md)

### `num_cols`

Occurrences: 4

Context: ...ze", self.size)          num_patches = num_rows = num_cols = 1         if do_image_splitting:             he...

[View in documentation](image_processing_idefics3.py_docs.md)

### `num_patches`

Occurrences: 3

Context: ...e = images_kwargs.get("size", self.size)          num_patches = num_rows = num_cols = 1         if do_image_spl...

[View in documentation](image_processing_idefics3.py_docs.md)

### `num_rows`

Occurrences: 4

Context: ...rgs.get("size", self.size)          num_patches = num_rows = num_cols = 1         if do_image_splitting:    ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `num_splits_h`

Occurrences: 5

Context: ...     # Calculate the number of splits             num_splits_h = math.ceil(height / max_height)             num_...

[View in documentation](image_processing_idefics3.py_docs.md)

### `num_splits_w`

Occurrences: 5

Context: ...ts_h = math.ceil(height / max_height)             num_splits_w = math.ceil(width / max_width)             # Calc...

[View in documentation](image_processing_idefics3.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...e from typing import Any, Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_idefics3.py_docs.md)

### `optimal_height`

Occurrences: 3

Context: ...l width and height for the sub-images             optimal_height = math.ceil(height / num_splits_h)             op...

[View in documentation](image_processing_idefics3.py_docs.md)

### `optimal_width`

Occurrences: 3

Context: ...ht = math.ceil(height / num_splits_h)             optimal_width = math.ceil(width / num_splits_w)              # ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `output_array`

Occurrences: 4

Context: ...a_composite = alpha_composite.convert("RGB")      output_array = np.array(alpha_composite)     # The image is al...

[View in documentation](image_processing_idefics3.py_docs.md)

### `output_height`

Occurrences: 2

Context: ...ize(image, channel_dim=input_data_format)         output_height, output_width = output_size          pad_bottom =...

[View in documentation](image_processing_idefics3.py_docs.md)

### `output_size`

Occurrences: 6

Context: ..._mask def make_pixel_mask(     image: np.ndarray, output_size: tuple[int, int], input_data_format: Optional[Uni...

[View in documentation](image_processing_idefics3.py_docs.md)

### `output_width`

Occurrences: 2

Context: ...nel_dim=input_data_format)         output_height, output_width = output_size          pad_bottom = output_height...

[View in documentation](image_processing_idefics3.py_docs.md)

### `pad_bottom`

Occurrences: 2

Context: ...utput_height, output_width = output_size          pad_bottom = output_height - input_height         pad_right ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `pad_right`

Occurrences: 2

Context: ...pad_bottom = output_height - input_height         pad_right = output_width - input_width         padding = ((...

[View in documentation](image_processing_idefics3.py_docs.md)

### `pad_size`

Occurrences: 5

Context: ...rovided, it will be inferred.         """         pad_size = get_max_height_width(images, input_data_format=...

[View in documentation](image_processing_idefics3.py_docs.md)

### `padded_image`

Occurrences: 2

Context: ...dding = ((0, pad_bottom), (0, pad_right))         padded_image = pad(             image,             padding,   ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `padded_images_list`

Occurrences: 3

Context: ...ros((*size, n_channels), dtype=np.uint8)          padded_images_list = [             [empty_image(pad_size, data_forma...

[View in documentation](image_processing_idefics3.py_docs.md)

### `padded_masks`

Occurrences: 5

Context: ...es)] for _ in range(batch_size)         ]         padded_masks = [[np.zeros(pad_size, dtype=np.int64) for _ in r...

[View in documentation](image_processing_idefics3.py_docs.md)

### `palettes_list`

Occurrences: 4

Context: ...# save the palettes for conversion to RGB         palettes_list = [             [im.getpalette() if isinstance(im...

[View in documentation](image_processing_idefics3.py_docs.md)

### `palettes_list_split_arrays`

Occurrences: 3

Context: ...        images_list_split_arrays = []             palettes_list_split_arrays = []             images_list_rows = []           ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `pixel_attention_mask`

Occurrences: 7

Context: ...   """      model_input_names = ["pixel_values", "pixel_attention_mask"]     valid_kwargs = Idefics3ImageProcessorKwargs...

[View in documentation](image_processing_idefics3.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...t, max_width).     """      model_input_names = ["pixel_values", "pixel_attention_mask"]     valid_kwargs = Idef...

[View in documentation](image_processing_idefics3.py_docs.md)

### `preprocess`

Occurrences: 6

Context: ... overridden by the `image_mean` parameter in the `preprocess` method. Can be             overridden by the `im...

[View in documentation](image_processing_idefics3.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ges,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorTy...

[View in documentation](image_processing_idefics3.py_docs.md)

### `rescale_factor`

Occurrences: 14

Context: ...led to have pixel values between 0 and 1.         rescale_factor (`float`, *optional*, defaults to `1/255`):      ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `rescaled_size`

Occurrences: 2

Context: ...io             # for size=(10, max_image_size) -> rescaled_size=(max_image_size, max_image_size)             # fo...

[View in documentation](image_processing_idefics3.py_docs.md)

### `resize`

Occurrences: 14

Context: ...       image (`np.ndarray`):             Image to resize.         resolution_max_side (`int`):            ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `resize_for_vision_encoder`

Occurrences: 2

Context: ...eturn frames, num_splits_h, num_splits_w      def resize_for_vision_encoder(         self,         image: np.ndarray,        ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `resized_height`

Occurrences: 5

Context: ... * max_image_size["longest_edge"]                 resized_height = int(width / aspect_ratio)                 resiz...

[View in documentation](image_processing_idefics3.py_docs.md)

### `resized_image`

Occurrences: 10

Context: ...de, input_data_format=input_data_format)          resized_image = image.resize((size[1], size[0]), resample=resam...

[View in documentation](image_processing_idefics3.py_docs.md)

### `resized_width`

Occurrences: 5

Context: ...              if width >= height:                 resized_width = math.ceil(width / max_image_size["longest_edge"...

[View in documentation](image_processing_idefics3.py_docs.md)

### `resolution_max_side`

Occurrences: 4

Context: ... def get_resize_output_image_size(     image,     resolution_max_side: int,     input_data_format: Optional[Union[str, ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `return_pixel_mask`

Occurrences: 4

Context: ...alues: Union[float, Iterable[float]] = 0,         return_pixel_mask: bool = True,         return_tensors: Optional[Un...

[View in documentation](image_processing_idefics3.py_docs.md)

### `return_row_col_info`

Occurrences: 5

Context: ...dictionary containing the key "longest_edge".     return_row_col_info (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `return_tensors`

Occurrences: 9

Context: ...,         return_pixel_mask: bool = True,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `sample_idx`

Occurrences: 3

Context: ...r batch_idx in range(batch_size):             for sample_idx, image in enumerate(images[batch_idx]):          ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `sample_images`

Occurrences: 3

Context: ...f the first sample         first_image_in_list = [sample_images for sample_images in images if sample_images][0][...

[View in documentation](image_processing_idefics3.py_docs.md)

### `split_image`

Occurrences: 2

Context: ...T         )         return resized_image      def split_image(         self,         image,         max_image_s...

[View in documentation](image_processing_idefics3.py_docs.md)

### `split_image_array`

Occurrences: 3

Context: ...tte in zip(images, palettes):                     split_image_array, rows, cols = self.split_image(                  ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `split_image_arrays`

Occurrences: 3

Context: ... zip(images_list, palettes_list):                 split_image_arrays = []                 split_palettes_arrays = []  ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `split_palettes_arrays`

Occurrences: 3

Context: ...          split_image_arrays = []                 split_palettes_arrays = []                 image_rows = []             ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `start_x`

Occurrences: 3

Context: ...he starting point of the crop                     start_x = c * optimal_width                     start_y =...

[View in documentation](image_processing_idefics3.py_docs.md)

### `start_y`

Occurrences: 3

Context: ...  start_x = c * optimal_width                     start_y = r * optimal_height                      # Calcu...

[View in documentation](image_processing_idefics3.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...    )          encoding = BatchFeature(data=data, tensor_type=return_tensors)          # This is needed for gen...

[View in documentation](image_processing_idefics3.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 4

Context: ...from ...image_transforms import PaddingMode, pad, to_channel_dimension_format, to_pil_image from ...image_utils import (     IM...

[View in documentation](image_processing_idefics3.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...scaled_image,     make_nested_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_idefics3.py_docs.md)

### `to_pil_image`

Occurrences: 3

Context: ...rt PaddingMode, pad, to_channel_dimension_format, to_pil_image from ...image_utils import (     IMAGENET_STANDAR...

[View in documentation](image_processing_idefics3.py_docs.md)

### `transformers.models.detr.image_processing_detr.make_pixel_mask`

Occurrences: 1

Context: ...   return (max_height, max_width)   # Copied from transformers.models.detr.image_processing_detr.make_pixel_mask def make_pixel_mask(     image: np.ndarray, outpu...

[View in documentation](image_processing_idefics3.py_docs.md)

### `transformers.models.detr.image_processing_detr.max_across_indices`

Occurrences: 1

Context: ...GE_SIZE)     return height, width   # Copied from transformers.models.detr.image_processing_detr.max_across_indices def max_across_indices(values: Iterable[Any]) -> ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt math from collections.abc import Iterable from typing import Any, Optional, Union  import numpy as np  ...

[View in documentation](image_processing_idefics3.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...ke_nested_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...pro...

[View in documentation](image_processing_idefics3.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...es = ["pixel_values", "pixel_attention_mask"]     valid_kwargs = Idefics3ImageProcessorKwargs      def __init__(...

[View in documentation](image_processing_idefics3.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_idefics3.py_docs.md)

### `values_i`

Occurrences: 2

Context: ...of an iterable of values.     """     return [max(values_i) for values_i in zip(*values)]   def get_max_heig...

[View in documentation](image_processing_idefics3.py_docs.md)

### `vision_encoder_max_size`

Occurrences: 11

Context: ...         self,         image: np.ndarray,         vision_encoder_max_size: int,         resample: PILImageResampling = PILI...

[View in documentation](image_processing_idefics3.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...ed_image(first_image_in_list):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_idefics3.py_docs.md)

