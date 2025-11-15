# Keywords: image_processing_glm4v.py

**File**: `src/transformers/models/glm4v/image_processing_glm4v.py`
**Keywords extracted**: 87

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature from ...image_transforms import (  ...

[View in documentation](image_processing_glm4v.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature from ...image_transforms import (     convert_to_...

[View in documentation](image_processing_glm4v.py_docs.md)

### `ChannelDimension`

Occurrences: 25

Context: ... (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     get_...

[View in documentation](image_processing_glm4v.py_docs.md)

### `Glm4vImageProcessor`

Occurrences: 2

Context: ...factor) * factor      return h_bar, w_bar   class Glm4vImageProcessor(BaseImageProcessor):     r"""     Constructs a GL...

[View in documentation](image_processing_glm4v.py_docs.md)

### `Glm4vImageProcessorKwargs`

Occurrences: 2

Context: ...t   logger = logging.get_logger(__name__)   class Glm4vImageProcessorKwargs(ImagesKwargs, total=False):     """     patch_siz...

[View in documentation](image_processing_glm4v.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...=utf-8 # Copyright 2025 The ZhipuAI Inc. team and HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_glm4v.py_docs.md)

### `ImageInput`

Occurrences: 5

Context: ...N,     OPENAI_CLIP_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     get_image_size,     ...

[View in documentation](image_processing_glm4v.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...cess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorType, logging from ......

[View in documentation](image_processing_glm4v.py_docs.md)

### `Optional`

Occurrences: 34

Context: ... for GLM-4.1V."""  import math from typing import Optional, Union  import numpy as np  from ...image_process...

[View in documentation](image_processing_glm4v.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ...ng_utils import ImagesKwargs from ...utils import TensorType, logging from ...video_utils import VideoInput   ...

[View in documentation](image_processing_glm4v.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...   if num_frames < temporal_factor:         raise ValueError(f"t:{num_frames} must be larger than temporal_fac...

[View in documentation](image_processing_glm4v.py_docs.md)

### `VideoInput`

Occurrences: 2

Context: ...rt TensorType, logging from ...video_utils import VideoInput   logger = logging.get_logger(__name__)   class G...

[View in documentation](image_processing_glm4v.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...valid_kwargs = Glm4vImageProcessorKwargs      def __init__(         self,         do_resize: bool = True,   ...

[View in documentation](image_processing_glm4v.py_docs.md)

### `_preprocess`

Occurrences: 2

Context: ...    self.do_convert_rgb = do_convert_rgb      def _preprocess(         self,         images: Union[ImageInput, ...

[View in documentation](image_processing_glm4v.py_docs.md)

### `channel_dim`

Occurrences: 1

Context: ...        height, width = get_image_size(images[0], channel_dim=input_data_format)         resized_height, resize...

[View in documentation](image_processing_glm4v.py_docs.md)

### `channels_first`

Occurrences: 4

Context: ... output image. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_glm4v.py_docs.md)

### `channels_last`

Occurrences: 4

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_glm4v.py_docs.md)

### `convert_to_rgb`

Occurrences: 2

Context: ...atchFeature from ...image_transforms import (     convert_to_rgb,     resize,     to_channel_dimension_format, ) f...

[View in documentation](image_processing_glm4v.py_docs.md)

### `data_format`

Occurrences: 8

Context: ...   do_convert_rgb: Optional[bool] = None,         data_format: Optional[ChannelDimension] = ChannelDimension.FI...

[View in documentation](image_processing_glm4v.py_docs.md)

### `do_convert_rgb`

Occurrences: 17

Context: ... of floats for each channel in the image.         do_convert_rgb (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_glm4v.py_docs.md)

### `do_normalize`

Occurrences: 21

Context: ...ale factor to use if rescaling the image.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_glm4v.py_docs.md)

### `do_rescale`

Occurrences: 22

Context: ...ng filter to use when resizing the image.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_glm4v.py_docs.md)

### `do_resize`

Occurrences: 20

Context: ... based on the original images.      Args:         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_glm4v.py_docs.md)

### `fetch_images`

Occurrences: 1

Context: ... if images is not None:             images = self.fetch_images(images)             images = make_flat_list_of_im...

[View in documentation](image_processing_glm4v.py_docs.md)

### `flatten_patches`

Occurrences: 2

Context: ...ches.transpose(0, 3, 6, 4, 7, 2, 1, 5, 8)         flatten_patches = patches.reshape(             grid_t * grid_h * ...

[View in documentation](image_processing_glm4v.py_docs.md)

### `get_image_size`

Occurrences: 2

Context: ...sion,     ImageInput,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scale...

[View in documentation](image_processing_glm4v.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ....video_utils import VideoInput   logger = logging.get_logger(__name__)   class Glm4vImageProcessorKwargs(Image...

[View in documentation](image_processing_glm4v.py_docs.md)

### `get_number_of_image_patches`

Occurrences: 1

Context: ...e(data=data, tensor_type=return_tensors)      def get_number_of_image_patches(self, height: int, width: int, images_kwargs=None...

[View in documentation](image_processing_glm4v.py_docs.md)

### `grid_h`

Occurrences: 6

Context: ...= patches.shape[0] // temporal_patch_size         grid_h, grid_w = resized_height // patch_size, resized_w...

[View in documentation](image_processing_glm4v.py_docs.md)

### `grid_t`

Occurrences: 4

Context: ...xis=0)         channel = patches.shape[1]         grid_t = patches.shape[0] // temporal_patch_size        ...

[View in documentation](image_processing_glm4v.py_docs.md)

### `grid_w`

Occurrences: 6

Context: ...s.shape[0] // temporal_patch_size         grid_h, grid_w = resized_height // patch_size, resized_width // ...

[View in documentation](image_processing_glm4v.py_docs.md)

### `h_bar`

Occurrences: 6

Context: ...ight, width) / min(height, width)}"         )     h_bar = round(height / factor) * factor     w_bar = rou...

[View in documentation](image_processing_glm4v.py_docs.md)

### `image_grid_thw`

Occurrences: 4

Context: ...   """      model_input_names = ["pixel_values", "image_grid_thw"]     valid_kwargs = Glm4vImageProcessorKwargs   ...

[View in documentation](image_processing_glm4v.py_docs.md)

### `image_mean`

Occurrences: 20

Context: ...          Whether to normalize the image.         image_mean (`float` or `List[float]`, *optional*, defaults t...

[View in documentation](image_processing_glm4v.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature from ...i...

[View in documentation](image_processing_glm4v.py_docs.md)

### `image_std`

Occurrences: 20

Context: ... of floats for each channel in the image.         image_std (`float` or `List[float]`, *optional*, defaults t...

[View in documentation](image_processing_glm4v.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...s import BaseImageProcessor, BatchFeature from ...image_transforms import (     convert_to_rgb,     resize,     to_c...

[View in documentation](image_processing_glm4v.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...esize,     to_channel_dimension_format, ) from ...image_utils import (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_ST...

[View in documentation](image_processing_glm4v.py_docs.md)

### `images_kwargs`

Occurrences: 5

Context: ...r_of_image_patches(self, height: int, width: int, images_kwargs=None):         """         A utility that returns...

[View in documentation](image_processing_glm4v.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 2

Context: ...,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](image_processing_glm4v.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...= to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format)             processed_images.a...

[View in documentation](image_processing_glm4v.py_docs.md)

### `input_data_format`

Occurrences: 16

Context: ...annelDimension] = ChannelDimension.FIRST,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_glm4v.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...age_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_glm4v.py_docs.md)

### `longest_edge`

Occurrences: 13

Context: ...onal*, defaults to `{"shortest_edge": 112 * 112, "longest_edge": 28 * 28 * 15000}`):             Size of the ima...

[View in documentation](image_processing_glm4v.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 3

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_glm4v.py_docs.md)

### `math`

Occurrences: 7

Context: ..."""Image processor class for GLM-4.1V."""  import math from typing import Optional, Union  import numpy ...

[View in documentation](image_processing_glm4v.py_docs.md)

### `max_height`

Occurrences: 2

Context: ... or equal to `longest_edge`.                 - `{"max_height": int, "max_width": int}`: The image will be resi...

[View in documentation](image_processing_glm4v.py_docs.md)

### `max_pixels`

Occurrences: 5

Context: ...r: int = 28,     min_pixels: int = 112 * 112,     max_pixels: int = 14 * 14 * 2 * 2 * 2 * 6144, ):     if num_...

[View in documentation](image_processing_glm4v.py_docs.md)

### `max_width`

Occurrences: 2

Context: ...st_edge`.                 - `{"max_height": int, "max_width": int}`: The image will be resized to the maximum...

[View in documentation](image_processing_glm4v.py_docs.md)

### `merge_size`

Occurrences: 27

Context: ...he temporal patch size of the vision encoder.     merge_size (`int`, *optional*, defaults to 2):         The m...

[View in documentation](image_processing_glm4v.py_docs.md)

### `min_pixels`

Occurrences: 5

Context: ...mporal_factor: int = 2,     factor: int = 28,     min_pixels: int = 112 * 112,     max_pixels: int = 14 * 14 *...

[View in documentation](image_processing_glm4v.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...f the vision encoder to llm encoder.     """      model_input_names = ["pixel_values", "image_grid_thw"]     valid_kw...

[View in documentation](image_processing_glm4v.py_docs.md)

### `num_channels`

Occurrences: 8

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                 - `"chann...

[View in documentation](image_processing_glm4v.py_docs.md)

### `num_frames`

Occurrences: 8

Context: ...: int     merge_size: int   def smart_resize(     num_frames: int,     height: int,     width: int,     tempor...

[View in documentation](image_processing_glm4v.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...t math from typing import Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_glm4v.py_docs.md)

### `patch_size`

Occurrences: 31

Context: ...sorKwargs(ImagesKwargs, total=False):     """     patch_size (`int`, *optional*, defaults to 14):         The ...

[View in documentation](image_processing_glm4v.py_docs.md)

### `pixel_values`

Occurrences: 7

Context: ...o llm encoder.     """      model_input_names = ["pixel_values", "image_grid_thw"]     valid_kwargs = Glm4vImage...

[View in documentation](image_processing_glm4v.py_docs.md)

### `preprocess`

Occurrences: 5

Context: ...idden by the `size` parameter             in the `preprocess` method. Available options are:                 -...

[View in documentation](image_processing_glm4v.py_docs.md)

### `processed_images`

Occurrences: 3

Context: ...zed_height, resized_width = height, width         processed_images = []         for image in images:             if ...

[View in documentation](image_processing_glm4v.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ges,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorTy...

[View in documentation](image_processing_glm4v.py_docs.md)

### `rescale_factor`

Occurrences: 20

Context: ...ther to rescale the image by the specified scale `rescale_factor`.         rescale_factor (`int` or `float`, *opti...

[View in documentation](image_processing_glm4v.py_docs.md)

### `resized_height`

Occurrences: 6

Context: ...images[0], channel_dim=input_data_format)         resized_height, resized_width = height, width         processed_...

[View in documentation](image_processing_glm4v.py_docs.md)

### `resized_width`

Occurrences: 6

Context: ...el_dim=input_data_format)         resized_height, resized_width = height, width         processed_images = []    ...

[View in documentation](image_processing_glm4v.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...   do_convert_rgb: Optional[bool] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_glm4v.py_docs.md)

### `shortest_edge`

Occurrences: 14

Context: ...size (`Dict[str, int]` *optional*, defaults to `{"shortest_edge": 112 * 112, "longest_edge": 28 * 28 * 15000}`): ...

[View in documentation](image_processing_glm4v.py_docs.md)

### `smart_resize`

Occurrences: 3

Context: ...emporal_patch_size: int     merge_size: int   def smart_resize(     num_frames: int,     height: int,     width:...

[View in documentation](image_processing_glm4v.py_docs.md)

### `t_bar`

Occurrences: 3

Context: ...or     w_bar = round(width / factor) * factor     t_bar = round(num_frames / temporal_factor) * temporal_...

[View in documentation](image_processing_glm4v.py_docs.md)

### `temporal_factor`

Occurrences: 8

Context: ...frames: int,     height: int,     width: int,     temporal_factor: int = 2,     factor: int = 28,     min_pixels: i...

[View in documentation](image_processing_glm4v.py_docs.md)

### `temporal_patch_size`

Occurrences: 28

Context: ...The spatial patch size of the vision encoder.     temporal_patch_size (`int`, *optional*, defaults to 2):         The t...

[View in documentation](image_processing_glm4v.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...id_thws})          return BatchFeature(data=data, tensor_type=return_tensors)      def get_number_of_image_patc...

[View in documentation](image_processing_glm4v.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 2

Context: ...orms import (     convert_to_rgb,     resize,     to_channel_dimension_format, ) from ...image_utils import (     OPENAI_CLIP_M...

[View in documentation](image_processing_glm4v.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...s_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_glm4v.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rocessor class for GLM-4.1V."""  import math from typing import Optional, Union  import numpy as np  from ...

[View in documentation](image_processing_glm4v.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...pro...

[View in documentation](image_processing_glm4v.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...ut_names = ["pixel_values", "image_grid_thw"]     valid_kwargs = Glm4vImageProcessorKwargs      def __init__(   ...

[View in documentation](image_processing_glm4v.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_glm4v.py_docs.md)

### `video_utils`

Occurrences: 1

Context: ... from ...utils import TensorType, logging from ...video_utils import VideoInput   logger = logging.get_logger(_...

[View in documentation](image_processing_glm4v.py_docs.md)

### `vision_grid_thws`

Occurrences: 5

Context: ... if images is not None:             pixel_values, vision_grid_thws = [], []             for image in images:        ...

[View in documentation](image_processing_glm4v.py_docs.md)

### `vision_info`

Occurrences: 1

Context: ... from 0 to 1, set `do_rescale=False`.             vision_info (`List[Dict]`, *optional*):                 Optio...

[View in documentation](image_processing_glm4v.py_docs.md)

### `w_bar`

Occurrences: 6

Context: ...)     h_bar = round(height / factor) * factor     w_bar = round(width / factor) * factor     t_bar = roun...

[View in documentation](image_processing_glm4v.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...nd is_scaled_image(images[0]):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_glm4v.py_docs.md)

