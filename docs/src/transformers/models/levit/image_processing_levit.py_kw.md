# Keywords: image_processing_levit.py

**File**: `src/transformers/models/levit/image_processing_levit.py`
**Keywords extracted**: 63

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transf...

[View in documentation](image_processing_levit.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import ( ...

[View in documentation](image_processing_levit.py_docs.md)

### `ChannelDimension`

Occurrences: 16

Context: ...GENET_DEFAULT_MEAN,     IMAGENET_DEFAULT_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     infe...

[View in documentation](image_processing_levit.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_levit.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ...  IMAGENET_DEFAULT_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     infer_channel_dimens...

[View in documentation](image_processing_levit.py_docs.md)

### `Iterable`

Occurrences: 5

Context: ... class for LeViT."""  from collections.abc import Iterable from typing import Optional, Union  import numpy ...

[View in documentation](image_processing_levit.py_docs.md)

### `LevitImageProcessor`

Occurrences: 2

Context: ...__name__)   @requires(backends=("vision",)) class LevitImageProcessor(BaseImageProcessor):     r"""     Constructs a Le...

[View in documentation](image_processing_levit.py_docs.md)

### `Optional`

Occurrences: 19

Context: ...ollections.abc import Iterable from typing import Optional, Union  import numpy as np  from ...image_process...

[View in documentation](image_processing_levit.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ...date_preprocess_arguments, ) from ...utils import TensorType, filter_out_non_signature_kwargs, logging from .....

[View in documentation](image_processing_levit.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...ct or "width" not in size_dict:             raise ValueError(                 f"Size dict must have keys 'heig...

[View in documentation](image_processing_levit.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...    model_input_names = ["pixel_values"]      def __init__(         self,         do_resize: bool = True,   ...

[View in documentation](image_processing_levit.py_docs.md)

### `center_crop`

Occurrences: 2

Context: ...h": 224}`):             Desired image size after `center_crop`. Can be overridden by the `crop_size` parameter ...

[View in documentation](image_processing_levit.py_docs.md)

### `channels_first`

Occurrences: 2

Context: ...image is used. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_levit.py_docs.md)

### `channels_last`

Occurrences: 2

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_levit.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...nse. """Image processor class for LeViT."""  from collections.abc import Iterable from typing import Optional, Unio...

[View in documentation](image_processing_levit.py_docs.md)

### `crop_size`

Occurrences: 28

Context: ...     Whether or not to center crop the input to `(crop_size["height"], crop_size["width"])`. Can be overridde...

[View in documentation](image_processing_levit.py_docs.md)

### `data_format`

Occurrences: 7

Context: ...eResampling = PILImageResampling.BICUBIC,         data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_levit.py_docs.md)

### `default_to_square`

Occurrences: 4

Context: ...st_edge": 224}         size = get_size_dict(size, default_to_square=False)         crop_size = crop_size if crop_size...

[View in documentation](image_processing_levit.py_docs.md)

### `do_center_crop`

Occurrences: 15

Context: ...r in the             `preprocess` method.         do_center_crop (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_levit.py_docs.md)

### `do_normalize`

Occurrences: 15

Context: ...r in the             `preprocess` method.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_levit.py_docs.md)

### `do_rescale`

Occurrences: 18

Context: ...r in the `preprocess`             method.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_levit.py_docs.md)

### `do_resize`

Occurrences: 15

Context: ...ructs a LeViT image processor.      Args:         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_levit.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 2

Context: ...ess_arguments, ) from ...utils import TensorType, filter_out_non_signature_kwargs, logging from ...utils.import_utils import requir...

[View in documentation](image_processing_levit.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s.import_utils import requires   logger = logging.get_logger(__name__)   @requires(backends=("vision",)) class...

[View in documentation](image_processing_levit.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 2

Context: ...t_size_dict from ...image_transforms import (     get_resize_output_image_size,     resize,     to_channel_dimension_format, ) f...

[View in documentation](image_processing_levit.py_docs.md)

### `get_size_dict`

Occurrences: 6

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     get_resize_...

[View in documentation](image_processing_levit.py_docs.md)

### `image_mean`

Occurrences: 17

Context: ...r in the             `preprocess` method.         image_mean (`list[int]`, *optional*, defaults to `[0.485, 0....

[View in documentation](image_processing_levit.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size...

[View in documentation](image_processing_levit.py_docs.md)

### `image_std`

Occurrences: 17

Context: ...an` parameter in the `preprocess` method.         image_std (`list[int]`, *optional*, defaults to `[0.229, 0....

[View in documentation](image_processing_levit.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     get_resize_output_image_size,     re...

[View in documentation](image_processing_levit.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...esize,     to_channel_dimension_format, ) from ...image_utils import (     IMAGENET_DEFAULT_MEAN,     IMAGENET_...

[View in documentation](image_processing_levit.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...r_out_non_signature_kwargs, logging from ...utils.import_utils import requires   logger = logging.get_logger(__n...

[View in documentation](image_processing_levit.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 2

Context: ...sion,     ImageInput,     PILImageResampling,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](image_processing_levit.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...  to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format) for image in images         ] ...

[View in documentation](image_processing_levit.py_docs.md)

### `input_data_format`

Occurrences: 19

Context: ...nal[Union[str, ChannelDimension]] = None,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_levit.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...sampling,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_levit.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_levit.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...arameter in the `preprocess` method.     """      model_input_names = ["pixel_values"]      def __init__(         sel...

[View in documentation](image_processing_levit.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                 - `"chann...

[View in documentation](image_processing_levit.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...erable from typing import Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_levit.py_docs.md)

### `output_size`

Occurrences: 3

Context: ...((256 / 224) * size["shortest_edge"])             output_size = get_resize_output_image_size(                 i...

[View in documentation](image_processing_levit.py_docs.md)

### `param_name`

Occurrences: 2

Context: ...224}         crop_size = get_size_dict(crop_size, param_name="crop_size")          self.do_resize = do_resize ...

[View in documentation](image_processing_levit.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...ocess` method.     """      model_input_names = ["pixel_values"]      def __init__(         self,         do_res...

[View in documentation](image_processing_levit.py_docs.md)

### `preprocess`

Occurrences: 12

Context: ... by the             `do_resize` parameter in the `preprocess` method.         size (`dict[str, int]`, *optiona...

[View in documentation](image_processing_levit.py_docs.md)

### `requires`

Occurrences: 2

Context: ...kwargs, logging from ...utils.import_utils import requires   logger = logging.get_logger(__name__)   @requir...

[View in documentation](image_processing_levit.py_docs.md)

### `rescale_factor`

Occurrences: 16

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by the             `do_rescal...

[View in documentation](image_processing_levit.py_docs.md)

### `rescaling_factor`

Occurrences: 1

Context: ...    Whether to rescale the image pixel values by `rescaling_factor` - typical to values between 0 and 1.            ...

[View in documentation](image_processing_levit.py_docs.md)

### `resize`

Occurrences: 7

Context: ...ms import (     get_resize_output_image_size,     resize,     to_channel_dimension_format, ) from ...image...

[View in documentation](image_processing_levit.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...al[Union[float, Iterable[float]]] = None,         return_tensors: Optional[TensorType] = None,         data_format...

[View in documentation](image_processing_levit.py_docs.md)

### `shortest_edge`

Occurrences: 16

Context: ...ize (`dict[str, int]`, *optional*, defaults to `{"shortest_edge": 224}`):             Size of the output image af...

[View in documentation](image_processing_levit.py_docs.md)

### `size_dict`

Occurrences: 8

Context: ...rovided, it will be inferred.         """         size_dict = get_size_dict(size, default_to_square=False)   ...

[View in documentation](image_processing_levit.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...": images}         return BatchFeature(data=data, tensor_type=return_tensors)   __all__ = ["LevitImageProcessor...

[View in documentation](image_processing_levit.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 2

Context: ...    get_resize_output_image_size,     resize,     to_channel_dimension_format, ) from ...image_utils import (     IMAGENET_DEFA...

[View in documentation](image_processing_levit.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...s_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_levit.py_docs.md)

### `typing`

Occurrences: 1

Context: ...iT."""  from collections.abc import Iterable from typing import Optional, Union  import numpy as np  from ...

[View in documentation](image_processing_levit.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...uti...

[View in documentation](image_processing_levit.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...utils import TensorType, filter_out_no...

[View in documentation](image_processing_levit.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...nd is_scaled_image(images[0]):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_levit.py_docs.md)

