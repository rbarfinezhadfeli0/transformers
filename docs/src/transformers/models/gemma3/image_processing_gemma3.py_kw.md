# Keywords: image_processing_gemma3.py

**File**: `src/transformers/models/gemma3/image_processing_gemma3.py`
**Keywords extracted**: 82

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transf...

[View in documentation](image_processing_gemma3.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import ( ...

[View in documentation](image_processing_gemma3.py_docs.md)

### `ChannelDimension`

Occurrences: 19

Context: ...NET_STANDARD_MEAN,     IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     get_...

[View in documentation](image_processing_gemma3.py_docs.md)

### `Gemma3ImageProcessor`

Occurrences: 2

Context: ...pan_and_scan_min_ratio_to_activate: float   class Gemma3ImageProcessor(BaseImageProcessor):     r"""     Constructs a Si...

[View in documentation](image_processing_gemma3.py_docs.md)

### `Gemma3ImageProcessorKwargs`

Occurrences: 2

Context: ... if is_vision_available():     import PIL   class Gemma3ImageProcessorKwargs(ImagesKwargs, total=False):     """     do_pan_an...

[View in documentation](image_processing_gemma3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_gemma3.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ... IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     get_image_size,     ...

[View in documentation](image_processing_gemma3.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...cess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorType, filter_out_non_s...

[View in documentation](image_processing_gemma3.py_docs.md)

### `Optional`

Occurrences: 29

Context: ...  import itertools import math from typing import Optional, Union  import numpy as np  from ...image_process...

[View in documentation](image_processing_gemma3.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ...ng_utils import ImagesKwargs from ...utils import TensorType, filter_out_non_signature_kwargs, is_vision_avail...

[View in documentation](image_processing_gemma3.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...   if not valid_images(images):             raise ValueError("Invalid image type. Must be of type PIL.Image.Im...

[View in documentation](image_processing_gemma3.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...alid_kwargs = Gemma3ImageProcessorKwargs      def __init__(         self,         do_resize: bool = True,   ...

[View in documentation](image_processing_gemma3.py_docs.md)

### `_process_images_for_pan_and_scan`

Occurrences: 2

Context: ...           ]          return image_crops      def _process_images_for_pan_and_scan(         self,         images: list[np.ndarray], ...

[View in documentation](image_processing_gemma3.py_docs.md)

### `channels_first`

Occurrences: 2

Context: ... output image. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_gemma3.py_docs.md)

### `channels_last`

Occurrences: 2

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_gemma3.py_docs.md)

### `convert_to_rgb`

Occurrences: 2

Context: ...t_size_dict from ...image_transforms import (     convert_to_rgb,     resize,     to_channel_dimension_format, ) f...

[View in documentation](image_processing_gemma3.py_docs.md)

### `crop_positions_h`

Occurrences: 3

Context: ...p_size_w * i for i in range(num_crops_w)]         crop_positions_h = [crop_size_h * i for i in range(num_crops_h)]  ...

[View in documentation](image_processing_gemma3.py_docs.md)

### `crop_positions_w`

Occurrences: 3

Context: ...can_min_crop_size:             return []          crop_positions_w = [crop_size_w * i for i in range(num_crops_w)]  ...

[View in documentation](image_processing_gemma3.py_docs.md)

### `crop_size`

Occurrences: 2

Context: ...ops close to the image aspect ratio and such that crop_size > min_crop_size.             num_crops_w = int(ma...

[View in documentation](image_processing_gemma3.py_docs.md)

### `crop_size_h`

Occurrences: 5

Context: ...e_w = int(math.ceil(width / num_crops_w))         crop_size_h = int(math.ceil(height / num_crops_h))          #...

[View in documentation](image_processing_gemma3.py_docs.md)

### `crop_size_w`

Occurrences: 5

Context: ...num_crops_h)             num_crops_w = 1          crop_size_w = int(math.ceil(width / num_crops_w))         cro...

[View in documentation](image_processing_gemma3.py_docs.md)

### `data_format`

Occurrences: 10

Context: ...an_and_scan_min_ratio_to_activate: float,         data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_gemma3.py_docs.md)

### `default_to_square`

Occurrences: 2

Context: ... "width": 224}         size = get_size_dict(size, default_to_square=True)         image_mean = image_mean if image_me...

[View in documentation](image_processing_gemma3.py_docs.md)

### `do_convert_rgb`

Occurrences: 12

Context: ...td` parameter in the `preprocess` method.         do_convert_rgb (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_gemma3.py_docs.md)

### `do_normalize`

Occurrences: 17

Context: ...` in the `preprocess`             method.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_gemma3.py_docs.md)

### `do_pan_and_scan`

Occurrences: 17

Context: ...sorKwargs(ImagesKwargs, total=False):     """     do_pan_and_scan (`bool`, *optional*):         Whether to apply `p...

[View in documentation](image_processing_gemma3.py_docs.md)

### `do_rescale`

Occurrences: 19

Context: ...by `resample` in the `preprocess` method.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_gemma3.py_docs.md)

### `do_resize`

Occurrences: 16

Context: ...ucts a SigLIP image processor.      Args:         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_gemma3.py_docs.md)

### `fetch_images`

Occurrences: 1

Context: ...atio_to_activate         )          images = self.fetch_images(images)         images = make_flat_list_of_images...

[View in documentation](image_processing_gemma3.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 2

Context: ...ort ImagesKwargs from ...utils import TensorType, filter_out_non_signature_kwargs, is_vision_available, logging   logger = logging....

[View in documentation](image_processing_gemma3.py_docs.md)

### `get_image_size`

Occurrences: 2

Context: ...sion,     ImageInput,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scale...

[View in documentation](image_processing_gemma3.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..., is_vision_available, logging   logger = logging.get_logger(__name__)   if is_vision_available():     import ...

[View in documentation](image_processing_gemma3.py_docs.md)

### `get_size_dict`

Occurrences: 3

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     convert_to_...

[View in documentation](image_processing_gemma3.py_docs.md)

### `image_crops`

Occurrences: 3

Context: ...data_format == ChannelDimension.LAST:             image_crops = [                 image[pos_h : pos_h + crop_si...

[View in documentation](image_processing_gemma3.py_docs.md)

### `image_mean`

Occurrences: 18

Context: ...do_normalize` in the `preprocess` method.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_gemma3.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size...

[View in documentation](image_processing_gemma3.py_docs.md)

### `image_std`

Occurrences: 19

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_gemma3.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     convert_to_rgb,     resize,     to_c...

[View in documentation](image_processing_gemma3.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...esize,     to_channel_dimension_format, ) from ...image_utils import (     IMAGENET_STANDARD_MEAN,     IMAGENET...

[View in documentation](image_processing_gemma3.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 2

Context: ...,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](image_processing_gemma3.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...= to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format)             processed_images.a...

[View in documentation](image_processing_gemma3.py_docs.md)

### `input_data_format`

Occurrences: 19

Context: ...nal[Union[str, ChannelDimension]] = None,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_gemma3.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...age_size,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_gemma3.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...port TensorType, filter_out_non_signature_kwargs, is_vision_available, logging   logger = logging.get_logger(__name__) ...

[View in documentation](image_processing_gemma3.py_docs.md)

### `itertools`

Occurrences: 3

Context: .... """Image processor class for Gemma3."""  import itertools import math from typing import Optional, Union  i...

[View in documentation](image_processing_gemma3.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_gemma3.py_docs.md)

### `math`

Occurrences: 7

Context: ...sor class for Gemma3."""  import itertools import math from typing import Optional, Union  import numpy ...

[View in documentation](image_processing_gemma3.py_docs.md)

### `min_crop_size`

Occurrences: 2

Context: ... the image aspect ratio and such that crop_size > min_crop_size.             num_crops_w = int(math.floor(width /...

[View in documentation](image_processing_gemma3.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...pect ratio to activate pan and scan.     """      model_input_names = ["pixel_values", "num_crops"]     valid_kwargs ...

[View in documentation](image_processing_gemma3.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                 - `"chann...

[View in documentation](image_processing_gemma3.py_docs.md)

### `num_crops`

Occurrences: 8

Context: ...   """      model_input_names = ["pixel_values", "num_crops"]     valid_kwargs = Gemma3ImageProcessorKwargs  ...

[View in documentation](image_processing_gemma3.py_docs.md)

### `num_crops_h`

Occurrences: 10

Context: ..._and_scan_max_num_crops, num_crops_w)             num_crops_h = 1          # Portrait image.         else:     ...

[View in documentation](image_processing_gemma3.py_docs.md)

### `num_crops_w`

Occurrences: 10

Context: ... such that crop_size > min_crop_size.             num_crops_w = int(math.floor(width / height + 0.5))  # Half r...

[View in documentation](image_processing_gemma3.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...t math from typing import Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_gemma3.py_docs.md)

### `pan_and_scan`

Occurrences: 5

Context: ...n (`bool`, *optional*):         Whether to apply `pan_and_scan` to images.     pan_and_scan_min_crop_size (`int`...

[View in documentation](image_processing_gemma3.py_docs.md)

### `pan_and_scan_max_num_crops`

Occurrences: 24

Context: ...   Minimum size of each crop in pan and scan.     pan_and_scan_max_num_crops (`int`, *optional*):         Maximum number of cr...

[View in documentation](image_processing_gemma3.py_docs.md)

### `pan_and_scan_min_crop_size`

Occurrences: 23

Context: ...   Whether to apply `pan_and_scan` to images.     pan_and_scan_min_crop_size (`int`, *optional*):         Minimum size of each...

[View in documentation](image_processing_gemma3.py_docs.md)

### `pan_and_scan_min_ratio_to_activate`

Occurrences: 22

Context: ...um number of crops per image in pan and scan.     pan_and_scan_min_ratio_to_activate (`float`, *optional*):         Minimum aspect rat...

[View in documentation](image_processing_gemma3.py_docs.md)

### `param_name`

Occurrences: 1

Context: ...else self.size         size = get_size_dict(size, param_name="size", default_to_square=False)         resample...

[View in documentation](image_processing_gemma3.py_docs.md)

### `pas_images`

Occurrences: 3

Context: ...ops = []         for image in images:             pas_images = self.pan_and_scan(                 image=image,...

[View in documentation](image_processing_gemma3.py_docs.md)

### `pas_images_list`

Occurrences: 3

Context: ...on[str, ChannelDimension]] = None,     ):         pas_images_list = []         num_crops = []         for image in ...

[View in documentation](image_processing_gemma3.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ... pan and scan.     """      model_input_names = ["pixel_values", "num_crops"]     valid_kwargs = Gemma3ImageProc...

[View in documentation](image_processing_gemma3.py_docs.md)

### `pos_h`

Occurrences: 6

Context: ...            image_crops = [                 image[pos_h : pos_h + crop_size_h, pos_w : pos_w + crop_size_...

[View in documentation](image_processing_gemma3.py_docs.md)

### `pos_w`

Occurrences: 6

Context: ...               image[pos_h : pos_h + crop_size_h, pos_w : pos_w + crop_size_w]                 for pos_h,...

[View in documentation](image_processing_gemma3.py_docs.md)

### `preprocess`

Occurrences: 11

Context: ... be overridden by             `do_resize` in the `preprocess` method.         size (`dict[str, int]` *optional...

[View in documentation](image_processing_gemma3.py_docs.md)

### `processed_images`

Occurrences: 3

Context: ...         num_crops = [0 for _ in images]          processed_images = []         for image in images:             if ...

[View in documentation](image_processing_gemma3.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ges,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorTy...

[View in documentation](image_processing_gemma3.py_docs.md)

### `rescale_factor`

Occurrences: 16

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by `do_rescale` in           ...

[View in documentation](image_processing_gemma3.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...tional[Union[float, list[float]]] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_gemma3.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...num_crops}         return BatchFeature(data=data, tensor_type=return_tensors)   __all__ = ["Gemma3ImageProcesso...

[View in documentation](image_processing_gemma3.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 2

Context: ...orms import (     convert_to_rgb,     resize,     to_channel_dimension_format, ) from ...image_utils import (     IMAGENET_STAN...

[View in documentation](image_processing_gemma3.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...s_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_gemma3.py_docs.md)

### `typing`

Occurrences: 1

Context: ...for Gemma3."""  import itertools import math from typing import Optional, Union  import numpy as np  from ...

[View in documentation](image_processing_gemma3.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...pro...

[View in documentation](image_processing_gemma3.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...l_input_names = ["pixel_values", "num_crops"]     valid_kwargs = Gemma3ImageProcessorKwargs      def __init__(  ...

[View in documentation](image_processing_gemma3.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_gemma3.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...nd is_scaled_image(images[0]):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_gemma3.py_docs.md)

