# Keywords: image_processing_convnext.py

**File**: `src/transformers/models/convnext/image_processing_convnext.py`
**Keywords extracted**: 64

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transf...

[View in documentation](image_processing_convnext.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import ( ...

[View in documentation](image_processing_convnext.py_docs.md)

### `ChannelDimension`

Occurrences: 16

Context: ...NET_STANDARD_MEAN,     IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     infe...

[View in documentation](image_processing_convnext.py_docs.md)

### `ConvNextImageProcessor`

Occurrences: 2

Context: ...ct: float   @requires(backends=("vision",)) class ConvNextImageProcessor(BaseImageProcessor):     r"""     Constructs a Co...

[View in documentation](image_processing_convnext.py_docs.md)

### `ConvNextImageProcessorKwargs`

Occurrences: 2

Context: ...L   logger = logging.get_logger(__name__)   class ConvNextImageProcessorKwargs(ImagesKwargs, total=False):     """     crop_pct ...

[View in documentation](image_processing_convnext.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_convnext.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ... IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     infer_channel_dimens...

[View in documentation](image_processing_convnext.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...cess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorType, filter_out_non_s...

[View in documentation](image_processing_convnext.py_docs.md)

### `Optional`

Occurrences: 18

Context: ...cessor class for ConvNeXT."""  from typing import Optional, Union  import numpy as np  from ...image_process...

[View in documentation](image_processing_convnext.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ...ng_utils import ImagesKwargs from ...utils import TensorType, filter_out_non_signature_kwargs, is_vision_avail...

[View in documentation](image_processing_convnext.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...if "shortest_edge" not in size:             raise ValueError(f"Size dictionary must contain 'shortest_edge' ke...

[View in documentation](image_processing_convnext.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...id_kwargs = ConvNextImageProcessorKwargs      def __init__(         self,         do_resize: bool = True,   ...

[View in documentation](image_processing_convnext.py_docs.md)

### `center_crop`

Occurrences: 2

Context: ...t_size_dict from ...image_transforms import (     center_crop,     get_resize_output_image_size,     resize,   ...

[View in documentation](image_processing_convnext.py_docs.md)

### `channels_first`

Occurrences: 2

Context: ... output image. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_convnext.py_docs.md)

### `channels_last`

Occurrences: 2

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_convnext.py_docs.md)

### `crop_pct`

Occurrences: 25

Context: ...sorKwargs(ImagesKwargs, total=False):     """     crop_pct (`float`, *optional*):         Percentage of the ...

[View in documentation](image_processing_convnext.py_docs.md)

### `data_format`

Occurrences: 11

Context: ...eResampling = PILImageResampling.BICUBIC,         data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_convnext.py_docs.md)

### `default_to_square`

Occurrences: 4

Context: ...st_edge": 384}         size = get_size_dict(size, default_to_square=False)          self.do_resize = do_resize       ...

[View in documentation](image_processing_convnext.py_docs.md)

### `do_normalize`

Occurrences: 15

Context: ...` in the `preprocess`             method.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_convnext.py_docs.md)

### `do_rescale`

Occurrences: 19

Context: ...by `resample` in the `preprocess` method.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_convnext.py_docs.md)

### `do_resize`

Occurrences: 19

Context: ...ts a ConvNeXT image processor.      Args:         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_convnext.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 2

Context: ...ort ImagesKwargs from ...utils import TensorType, filter_out_non_signature_kwargs, is_vision_available, logging from ...utils.impor...

[View in documentation](image_processing_convnext.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...on_available():     import PIL   logger = logging.get_logger(__name__)   class ConvNextImageProcessorKwargs(Im...

[View in documentation](image_processing_convnext.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 2

Context: ......image_transforms import (     center_crop,     get_resize_output_image_size,     resize,     to_channel_dimension_format, ) f...

[View in documentation](image_processing_convnext.py_docs.md)

### `get_size_dict`

Occurrences: 4

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     center_crop...

[View in documentation](image_processing_convnext.py_docs.md)

### `image_mean`

Occurrences: 16

Context: ...r in the `preprocess`             method.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_convnext.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size...

[View in documentation](image_processing_convnext.py_docs.md)

### `image_std`

Occurrences: 16

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_convnext.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ageProcessor, BatchFeature, get_size_dict from ...image_transforms import (     center_crop,     get_resize_output_i...

[View in documentation](image_processing_convnext.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...esize,     to_channel_dimension_format, ) from ...image_utils import (     IMAGENET_STANDARD_MEAN,     IMAGENET...

[View in documentation](image_processing_convnext.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...wargs, is_vision_available, logging from ...utils.import_utils import requires   if is_vision_available():     i...

[View in documentation](image_processing_convnext.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 2

Context: ...sion,     ImageInput,     PILImageResampling,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](image_processing_convnext.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...  to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format) for image in images         ] ...

[View in documentation](image_processing_convnext.py_docs.md)

### `input_data_format`

Occurrences: 21

Context: ...nal[Union[str, ChannelDimension]] = None,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_convnext.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...sampling,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_convnext.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...port TensorType, filter_out_non_signature_kwargs, is_vision_available, logging from ...utils.import_utils import requir...

[View in documentation](image_processing_convnext.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_convnext.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...arameter in the `preprocess` method.     """      model_input_names = ["pixel_values"]     valid_kwargs = ConvNextIma...

[View in documentation](image_processing_convnext.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                 - `"chann...

[View in documentation](image_processing_convnext.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...T."""  from typing import Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_convnext.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...ocess` method.     """      model_input_names = ["pixel_values"]     valid_kwargs = ConvNextImageProcessorKwargs...

[View in documentation](image_processing_convnext.py_docs.md)

### `preprocess`

Occurrences: 12

Context: ...4. Can be         overridden by `crop_pct` in the`preprocess` method.     """      crop_pct: float   @requires...

[View in documentation](image_processing_convnext.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ges,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import TensorTy...

[View in documentation](image_processing_convnext.py_docs.md)

### `requires`

Occurrences: 2

Context: ...ilable, logging from ...utils.import_utils import requires   if is_vision_available():     import PIL   logg...

[View in documentation](image_processing_convnext.py_docs.md)

### `rescale_factor`

Occurrences: 16

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by `do_rescale` in           ...

[View in documentation](image_processing_convnext.py_docs.md)

### `resize`

Occurrences: 10

Context: ...enter_crop,     get_resize_output_image_size,     resize,     to_channel_dimension_format, ) from ...image...

[View in documentation](image_processing_convnext.py_docs.md)

### `resize_shortest_edge`

Occurrences: 2

Context: ...ortest edge to shortest_edge/crop_pct             resize_shortest_edge = int(shortest_edge / crop_pct)             resiz...

[View in documentation](image_processing_convnext.py_docs.md)

### `resize_size`

Occurrences: 2

Context: ..._edge = int(shortest_edge / crop_pct)             resize_size = get_resize_output_image_size(                 i...

[View in documentation](image_processing_convnext.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...tional[Union[float, list[float]]] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_convnext.py_docs.md)

### `shortest_edge`

Occurrences: 34

Context: ...size (`dict[str, int]` *optional*, defaults to `{"shortest_edge": 384}`):             Resolution of the output im...

[View in documentation](image_processing_convnext.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...": images}         return BatchFeature(data=data, tensor_type=return_tensors)   __all__ = ["ConvNextImageProces...

[View in documentation](image_processing_convnext.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 2

Context: ...    get_resize_output_image_size,     resize,     to_channel_dimension_format, ) from ...image_utils import (     IMAGENET_STAN...

[View in documentation](image_processing_convnext.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...s_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_convnext.py_docs.md)

### `typing`

Occurrences: 1

Context: .... """Image processor class for ConvNeXT."""  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](image_processing_convnext.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...pro...

[View in documentation](image_processing_convnext.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ..."""      model_input_names = ["pixel_values"]     valid_kwargs = ConvNextImageProcessorKwargs      def __init__(...

[View in documentation](image_processing_convnext.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_convnext.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...nd is_scaled_image(images[0]):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_convnext.py_docs.md)

