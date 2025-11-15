# Keywords: image_processing_flava.py

**File**: `src/transformers/models/flava/image_processing_flava.py`
**Keywords extracted**: 117

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transf...

[View in documentation](image_processing_flava.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import re...

[View in documentation](image_processing_flava.py_docs.md)

### `CLIP`

Occurrences: 1

Context: ..._logger(__name__)   # These values are taken from CLIP FLAVA_IMAGE_MEAN = OPENAI_CLIP_MEAN FLAVA_IMAGE_S...

[View in documentation](image_processing_flava.py_docs.md)

### `ChannelDimension`

Occurrences: 25

Context: ... (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     infe...

[View in documentation](image_processing_flava.py_docs.md)

### `FlavaImageProcessor`

Occurrences: 3

Context: ...turn mask   @requires(backends=("vision",)) class FlavaImageProcessor(BaseImageProcessor):     r"""     Constructs a Fl...

[View in documentation](image_processing_flava.py_docs.md)

### `FlavaImageProcessorKwargs`

Occurrences: 2

Context: ... 1.0, 1.0] LOGIT_LAPLACE_EPS: float = 0.1   class FlavaImageProcessorKwargs(ImagesKwargs, total=False):     """     return_im...

[View in documentation](image_processing_flava.py_docs.md)

### `FlavaMaskingGenerator`

Occurrences: 3

Context: ...unilm/blob/master/beit/masking_generator.py class FlavaMaskingGenerator:     def __init__(         self,         input_si...

[View in documentation](image_processing_flava.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_flava.py_docs.md)

### `ImageInput`

Occurrences: 4

Context: ...N,     OPENAI_CLIP_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     infer_channel_dimens...

[View in documentation](image_processing_flava.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...cess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorType, filter_out_non_s...

[View in documentation](image_processing_flava.py_docs.md)

### `Iterable`

Occurrences: 13

Context: ...rt math import random from collections.abc import Iterable from functools import lru_cache from typing impor...

[View in documentation](image_processing_flava.py_docs.md)

### `MaskingGenerator`

Occurrences: 1

Context: ...io))      def __repr__(self):         repr_str = "MaskingGenerator(%d, %d -> [%d ~ %d], max = %d, %.3f ~ %.3f)" % ( ...

[View in documentation](image_processing_flava.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ...ng_utils import ImagesKwargs from ...utils import TensorType, filter_out_non_signature_kwargs, is_vision_avail...

[View in documentation](image_processing_flava.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...in size or "width" not in size:             raise ValueError(f"The `size` dictionary must contain the keys `he...

[View in documentation](image_processing_flava.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...              break         return delta      def __call__(self):         mask = np.zeros(shape=self.get_sha...

[View in documentation](image_processing_flava.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...generator.py class FlavaMaskingGenerator:     def __init__(         self,         input_size: Union[int, tup...

[View in documentation](image_processing_flava.py_docs.md)

### `__repr__`

Occurrences: 1

Context: ..., math.log(mask_group_max_aspect_ratio))      def __repr__(self):         repr_str = "MaskingGenerator(%d, %...

[View in documentation](image_processing_flava.py_docs.md)

### `_mask`

Occurrences: 2

Context: ...:         return self.height, self.width      def _mask(self, mask, max_mask_patches):         delta = 0 ...

[View in documentation](image_processing_flava.py_docs.md)

### `_preprocess_image`

Occurrences: 3

Context: ...LAPLACE_EPS) * image + LOGIT_LAPLACE_EPS      def _preprocess_image(         self,         image: ImageInput,        ...

[View in documentation](image_processing_flava.py_docs.md)

### `aspect_ratio`

Occurrences: 3

Context: ..._group_min_patches, max_mask_patches)             aspect_ratio = math.exp(random.uniform(*self.log_aspect_ratio)...

[View in documentation](image_processing_flava.py_docs.md)

### `bool_masked_pos`

Occurrences: 1

Context: ...sk_generator() for _ in images]             data["bool_masked_pos"] = masks          return BatchFeature(data=data,...

[View in documentation](image_processing_flava.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...      if do_center_crop:             image = self.center_crop(image=image, size=crop_size, input_data_format=in...

[View in documentation](image_processing_flava.py_docs.md)

### `channels_first`

Occurrences: 3

Context: ...image is used. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_flava.py_docs.md)

### `channels_last`

Occurrences: 3

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_flava.py_docs.md)

### `codebook_crop_size`

Occurrences: 30

Context: ...enter. If the input size is smaller than         `codebook_crop_size` along any edge, the image is padded with 0's and...

[View in documentation](image_processing_flava.py_docs.md)

### `codebook_do_center_crop`

Occurrences: 17

Context: ..._resample`         parameter in `preprocess`.     codebook_do_center_crop (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_flava.py_docs.md)

### `codebook_do_map_pixels`

Occurrences: 16

Context: ...ok_rescale_factor` parameter in `preprocess`.     codebook_do_map_pixels (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_flava.py_docs.md)

### `codebook_do_normalize`

Occurrences: 18

Context: ...ook_do_map_pixels` parameter in `preprocess`.     codebook_do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_flava.py_docs.md)

### `codebook_do_rescale`

Occurrences: 17

Context: ...odebook_crop_size` parameter in `preprocess`.     codebook_do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_flava.py_docs.md)

### `codebook_do_resize`

Occurrences: 17

Context: ... Whether to return the codebook pixel values.     codebook_do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_flava.py_docs.md)

### `codebook_image_mean`

Occurrences: 21

Context: ... or not to normalize the input for codebook with `codebook_image_mean` and `codebook_image_std`. Can         be overrid...

[View in documentation](image_processing_flava.py_docs.md)

### `codebook_image_std`

Occurrences: 19

Context: ...nput for codebook with `codebook_image_mean` and `codebook_image_std`. Can         be overridden by the `codebook_do_n...

[View in documentation](image_processing_flava.py_docs.md)

### `codebook_images`

Occurrences: 2

Context: ...}          if return_codebook_pixels:             codebook_images = [                 self._preprocess_image(      ...

[View in documentation](image_processing_flava.py_docs.md)

### `codebook_pixel_values`

Occurrences: 1

Context: ...for img in images             ]             data["codebook_pixel_values"] = codebook_images          if return_image_mask...

[View in documentation](image_processing_flava.py_docs.md)

### `codebook_resample`

Occurrences: 16

Context: ...book_size` parameter in         `preprocess`.     codebook_resample (`PILImageResampling`, *optional*, defaults to `P...

[View in documentation](image_processing_flava.py_docs.md)

### `codebook_rescale_factor`

Occurrences: 18

Context: ...le the input for codebook by the specified scale `codebook_rescale_factor`. Can be         overridden by the `codebook_do_r...

[View in documentation](image_processing_flava.py_docs.md)

### `codebook_size`

Occurrences: 31

Context: ...ok_do_resize`         parameter in `preprocess`. `codebook_size`.     codebook_size (`dict[str, int]`, *optional*...

[View in documentation](image_processing_flava.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ass for Flava."""  import math import random from collections.abc import Iterable from functools import lru_cache f...

[View in documentation](image_processing_flava.py_docs.md)

### `crop_size`

Occurrences: 30

Context: ...o_center_crop` parameter in `preprocess`.         crop_size (`dict[str, int]` *optional*, defaults to `{"heig...

[View in documentation](image_processing_flava.py_docs.md)

### `data_format`

Occurrences: 13

Context: ...eResampling = PILImageResampling.BICUBIC,         data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_flava.py_docs.md)

### `do_center_crop`

Occurrences: 20

Context: ...e` parameter in             `preprocess`.         do_center_crop (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_flava.py_docs.md)

### `do_map_pixels`

Occurrences: 4

Context: ...tional[Union[float, list[float]]] = None,         do_map_pixels: Optional[bool] = None,         data_format: Opti...

[View in documentation](image_processing_flava.py_docs.md)

### `do_normalize`

Occurrences: 19

Context: ...r` parameter in             `preprocess`.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_flava.py_docs.md)

### `do_rescale`

Occurrences: 23

Context: ...   `crop_size` parameter in `preprocess`.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_flava.py_docs.md)

### `do_resize`

Occurrences: 20

Context: ...ructs a Flava image processor.      Args:         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_flava.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 2

Context: ...ort ImagesKwargs from ...utils import TensorType, filter_out_non_signature_kwargs, is_vision_available, logging from ...utils.impor...

[View in documentation](image_processing_flava.py_docs.md)

### `from_dict`

Occurrences: 4

Context: ...else FLAVA_CODEBOOK_STD      @classmethod     def from_dict(cls, image_processor_dict: dict[str, Any], **kwar...

[View in documentation](image_processing_flava.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...ng from_dict and kwargs e.g. `FlavaImageProcessor.from_pretrained(checkpoint, codebook_size=600)`         """      ...

[View in documentation](image_processing_flava.py_docs.md)

### `functools`

Occurrences: 1

Context: ... random from collections.abc import Iterable from functools import lru_cache from typing import Any, Optional...

[View in documentation](image_processing_flava.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...on_available():     import PIL   logger = logging.get_logger(__name__)   # These values are taken from CLIP FL...

[View in documentation](image_processing_flava.py_docs.md)

### `get_shape`

Occurrences: 2

Context: ...io[1],         )         return repr_str      def get_shape(self):         return self.height, self.width    ...

[View in documentation](image_processing_flava.py_docs.md)

### `get_size_dict`

Occurrences: 10

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import resize, to_channe...

[View in documentation](image_processing_flava.py_docs.md)

### `https`

Occurrences: 1

Context: ...: Union[float, Iterable[float]]   # Inspired from https://github.com/microsoft/unilm/blob/master/beit/mas...

[View in documentation](image_processing_flava.py_docs.md)

### `image_mean`

Occurrences: 20

Context: ...`do_normalize` parameter in `preprocess`.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_flava.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...Any, Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size...

[View in documentation](image_processing_flava.py_docs.md)

### `image_processing_vit`

Occurrences: 1

Context: ...     )      # Copied from transformers.models.vit.image_processing_vit.ViTImageProcessor.resize with PILImageResampling....

[View in documentation](image_processing_flava.py_docs.md)

### `image_processor_dict`

Occurrences: 6

Context: ...BOOK_STD      @classmethod     def from_dict(cls, image_processor_dict: dict[str, Any], **kwargs):         """         O...

[View in documentation](image_processing_flava.py_docs.md)

### `image_std`

Occurrences: 20

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_flava.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ageProcessor, BatchFeature, get_size_dict from ...image_transforms import resize, to_channel_dimension_format from ....

[View in documentation](image_processing_flava.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...mport resize, to_channel_dimension_format from ...image_utils import (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_ST...

[View in documentation](image_processing_flava.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...wargs, is_vision_available, logging from ...utils.import_utils import requires   if is_vision_available():     i...

[View in documentation](image_processing_flava.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 2

Context: ...sion,     ImageInput,     PILImageResampling,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](image_processing_flava.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...= to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format)         return image      @fil...

[View in documentation](image_processing_flava.py_docs.md)

### `input_data_format`

Occurrences: 22

Context: ...nal[Union[str, ChannelDimension]] = None,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_flava.py_docs.md)

### `input_size`

Occurrences: 6

Context: ...enerator:     def __init__(         self,         input_size: Union[int, tuple[int, int]] = 14,         total_...

[View in documentation](image_processing_flava.py_docs.md)

### `input_size_patches`

Occurrences: 19

Context: ...return_image_mask` parameter in `preprocess`.     input_size_patches (`int`, *optional*, defaults to 14):         Numb...

[View in documentation](image_processing_flava.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...sampling,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_flava.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...port TensorType, filter_out_non_signature_kwargs, is_vision_available, logging from ...utils.import_utils import requir...

[View in documentation](image_processing_flava.py_docs.md)

### `log_aspect_ratio`

Occurrences: 4

Context: ...o or 1 / mask_group_min_aspect_ratio         self.log_aspect_ratio = (math.log(mask_group_min_aspect_ratio), math.lo...

[View in documentation](image_processing_flava.py_docs.md)

### `lru_cache`

Occurrences: 2

Context: ...ections.abc import Iterable from functools import lru_cache from typing import Any, Optional, Union  import n...

[View in documentation](image_processing_flava.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_flava.py_docs.md)

### `map_pixels`

Occurrences: 2

Context: ..._format,             **kwargs,         )      def map_pixels(self, image: np.ndarray) -> np.ndarray:         r...

[View in documentation](image_processing_flava.py_docs.md)

### `mask_count`

Occurrences: 4

Context: ....zeros(shape=self.get_shape(), dtype=int)         mask_count = 0         while mask_count < self.total_mask_pa...

[View in documentation](image_processing_flava.py_docs.md)

### `mask_generator`

Occurrences: 2

Context: ...images          if return_image_mask:             mask_generator = self.masking_generator(                 input_s...

[View in documentation](image_processing_flava.py_docs.md)

### `mask_group_max_aspect_ratio`

Occurrences: 24

Context: ...ect_ratio` parameter         in `preprocess`.     mask_group_max_aspect_ratio (`float`, *optional*):         Maximum aspect rat...

[View in documentation](image_processing_flava.py_docs.md)

### `mask_group_max_patches`

Occurrences: 26

Context: ...n_patches`         parameter in `preprocess`.     mask_group_max_patches (`int`, *optional*):         Maximum number of pa...

[View in documentation](image_processing_flava.py_docs.md)

### `mask_group_min_aspect_ratio`

Occurrences: 23

Context: ...x_patches`         parameter in `preprocess`.     mask_group_min_aspect_ratio (`float`, *optional*, defaults to 0.3):         M...

[View in documentation](image_processing_flava.py_docs.md)

### `mask_group_min_patches`

Occurrences: 25

Context: ...k_patches` parameter in         `preprocess`.     mask_group_min_patches (`int`, *optional*, defaults to 16):         Mini...

[View in documentation](image_processing_flava.py_docs.md)

### `masking_generator`

Occurrences: 3

Context: ...tps://github.com/microsoft/unilm/blob/master/beit/masking_generator.py class FlavaMaskingGenerator:     def __init__(...

[View in documentation](image_processing_flava.py_docs.md)

### `math`

Occurrences: 6

Context: ...e. """Image processor class for Flava."""  import math import random from collections.abc import Iterabl...

[View in documentation](image_processing_flava.py_docs.md)

### `max_mask_patches`

Occurrences: 7

Context: ...elf.height, self.width      def _mask(self, mask, max_mask_patches):         delta = 0         for _attempt in range...

[View in documentation](image_processing_flava.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...mage_std` parameter in `preprocess`.     """      model_input_names = ["pixel_values"]     valid_kwargs = FlavaImageP...

[View in documentation](image_processing_flava.py_docs.md)

### `num_channels`

Occurrences: 8

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                 - `"chann...

[View in documentation](image_processing_flava.py_docs.md)

### `num_masked`

Occurrences: 2

Context: ...m.randint(0, self.width - width)                  num_masked = mask[top : top + height, left : left + width].s...

[View in documentation](image_processing_flava.py_docs.md)

### `num_patches`

Occurrences: 1

Context: ...elf.height, self.width = input_size          self.num_patches = self.height * self.width         self.total_mas...

[View in documentation](image_processing_flava.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...e from typing import Any, Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_flava.py_docs.md)

### `output_size`

Occurrences: 2

Context: ...`height` and `width`. Got {size.keys()}")         output_size = (size["height"], size["width"])         return ...

[View in documentation](image_processing_flava.py_docs.md)

### `param_name`

Occurrences: 6

Context: ...224}         crop_size = get_size_dict(crop_size, param_name="crop_size")          codebook_size = codebook_si...

[View in documentation](image_processing_flava.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ... `preprocess`.     """      model_input_names = ["pixel_values"]     valid_kwargs = FlavaImageProcessorKwargs   ...

[View in documentation](image_processing_flava.py_docs.md)

### `preprocess`

Occurrences: 48

Context: ...erridden by the `return_image_mask` parameter in `preprocess`.     input_size_patches (`int`, *optional*, defa...

[View in documentation](image_processing_flava.py_docs.md)

### `processed_images`

Occurrences: 2

Context: ....Image, numpy.ndarray, or torch.Tensor")          processed_images = [             self._preprocess_image(          ...

[View in documentation](image_processing_flava.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ges,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorTy...

[View in documentation](image_processing_flava.py_docs.md)

### `random`

Occurrences: 5

Context: ...processor class for Flava."""  import math import random from collections.abc import Iterable from functoo...

[View in documentation](image_processing_flava.py_docs.md)

### `repr_str`

Occurrences: 2

Context: ...x_aspect_ratio))      def __repr__(self):         repr_str = "MaskingGenerator(%d, %d -> [%d ~ %d], max = %d...

[View in documentation](image_processing_flava.py_docs.md)

### `requires`

Occurrences: 2

Context: ...ilable, logging from ...utils.import_utils import requires   if is_vision_available():     import PIL   logg...

[View in documentation](image_processing_flava.py_docs.md)

### `rescale_factor`

Occurrences: 20

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by the `do_rescale`          ...

[View in documentation](image_processing_flava.py_docs.md)

### `resize`

Occurrences: 11

Context: ...re, get_size_dict from ...image_transforms import resize, to_channel_dimension_format from ...image_utils ...

[View in documentation](image_processing_flava.py_docs.md)

### `return_codebook_pixels`

Occurrences: 13

Context: ...ect_ratio` parameter         in `preprocess`.     return_codebook_pixels (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](image_processing_flava.py_docs.md)

### `return_image_mask`

Occurrences: 16

Context: ...sorKwargs(ImagesKwargs, total=False):     """     return_image_mask (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](image_processing_flava.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...ge_std: Optional[Iterable[float]] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_flava.py_docs.md)

### `target_area`

Occurrences: 3

Context: ... 0         for _attempt in range(10):             target_area = random.uniform(self.mask_group_min_patches, max...

[View in documentation](image_processing_flava.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...] = masks          return BatchFeature(data=data, tensor_type=return_tensors)   __all__ = ["FlavaImageProcessor...

[View in documentation](image_processing_flava.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 2

Context: ...size_dict from ...image_transforms import resize, to_channel_dimension_format from ...image_utils import (     OPENAI_CLIP_MEAN...

[View in documentation](image_processing_flava.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...s_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_flava.py_docs.md)

### `total_mask_patches`

Occurrences: 27

Context: ...nput_size_patches` parameter in `preprocess`.     total_mask_patches (`int`, *optional*, defaults to 75):         Tota...

[View in documentation](image_processing_flava.py_docs.md)

### `transformers.models.vit.image_processing_vit.ViTImageProcessor.resize`

Occurrences: 1

Context: ...up_max_aspect_ratio,         )      # Copied from transformers.models.vit.image_processing_vit.ViTImageProcessor.resize with PILImageResampling.BILINEAR->PILImageResampl...

[View in documentation](image_processing_flava.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ort Iterable from functools import lru_cache from typing import Any, Optional, Union  import numpy as np  ...

[View in documentation](image_processing_flava.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...pro...

[View in documentation](image_processing_flava.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ..."""      model_input_names = ["pixel_values"]     valid_kwargs = FlavaImageProcessorKwargs      def __init__(   ...

[View in documentation](image_processing_flava.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_flava.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...le and is_scaled_image(image):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_flava.py_docs.md)

