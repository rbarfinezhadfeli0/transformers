# Keywords: image_processing_beit.py

**File**: `src/transformers/models/beit/image_processing_beit.py`
**Keywords extracted**: 85

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...mage_processing_utils import INIT_SERVICE_KWARGS, BaseImageProcessor, BatchFeature, get_size_dict from ...image_transf...

[View in documentation](image_processing_beit.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...s import INIT_SERVICE_KWARGS, BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import re...

[View in documentation](image_processing_beit.py_docs.md)

### `BeitForSemanticSegmentation`

Occurrences: 2

Context: ...ne):         """         Converts the output of [`BeitForSemanticSegmentation`] into semantic segmentation maps.          Args:...

[View in documentation](image_processing_beit.py_docs.md)

### `BeitImageProcessor`

Occurrences: 2

Context: ...els: bool   @requires(backends=("vision",)) class BeitImageProcessor(BaseImageProcessor):     r"""     Constructs a BE...

[View in documentation](image_processing_beit.py_docs.md)

### `BeitImageProcessorKwargs`

Occurrences: 2

Context: ...h   logger = logging.get_logger(__name__)   class BeitImageProcessorKwargs(ImagesKwargs, total=False):     r"""     do_reduc...

[View in documentation](image_processing_beit.py_docs.md)

### `ChannelDimension`

Occurrences: 22

Context: ...NET_STANDARD_MEAN,     IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     infe...

[View in documentation](image_processing_beit.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_beit.py_docs.md)

### `INIT_SERVICE_KWARGS`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import INIT_SERVICE_KWARGS, BaseImageProcessor, BatchFeature, get_size_dict ...

[View in documentation](image_processing_beit.py_docs.md)

### `ImageInput`

Occurrences: 9

Context: ... IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     infer_channel_dimens...

[View in documentation](image_processing_beit.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...cess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import (     TensorType,     filter...

[View in documentation](image_processing_beit.py_docs.md)

### `Optional`

Occurrences: 53

Context: ... processor class for Beit."""  from typing import Optional, Union  import numpy as np  from ...image_process...

[View in documentation](image_processing_beit.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ...ls import ImagesKwargs from ...utils import (     TensorType,     filter_out_non_signature_kwargs,     is_torc...

[View in documentation](image_processing_beit.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...in size or "width" not in size:             raise ValueError(f"The `size` argument must contain `height` and `...

[View in documentation](image_processing_beit.py_docs.md)

### `__call__`

Occurrences: 3

Context: ...p.int64)         return segmentation_map      def __call__(self, images, segmentation_maps=None, **kwargs): ...

[View in documentation](image_processing_beit.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...gnature_kwargs(extra=INIT_SERVICE_KWARGS)     def __init__(         self,         do_resize: bool = True,   ...

[View in documentation](image_processing_beit.py_docs.md)

### `_preprocess`

Occurrences: 3

Context: ...label == 254] = 255         return label      def _preprocess(         self,         image: ImageInput,        ...

[View in documentation](image_processing_beit.py_docs.md)

### `_preprocess_image`

Occurrences: 2

Context: ...input_data_format)          return image      def _preprocess_image(         self,         image: ImageInput,        ...

[View in documentation](image_processing_beit.py_docs.md)

### `_preprocess_segmentation_map`

Occurrences: 2

Context: ...=input_data_format)         return image      def _preprocess_segmentation_map(         self,         segmentation_map: ImageInp...

[View in documentation](image_processing_beit.py_docs.md)

### `added_dimension`

Occurrences: 3

Context: ...ion_map = segmentation_map[None, ...]             added_dimension = True             input_data_format = ChannelDim...

[View in documentation](image_processing_beit.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...(dim=0), size=target_sizes[idx], mode="bilinear", align_corners=False                 )                 semantic_...

[View in documentation](image_processing_beit.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...           target_sizes (`list[Tuple]` of length `batch_size`, *optional*):                 List of tuples cor...

[View in documentation](image_processing_beit.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...      if do_center_crop:             image = self.center_crop(image=image, size=crop_size, input_data_format=in...

[View in documentation](image_processing_beit.py_docs.md)

### `channels_first`

Occurrences: 2

Context: ... output image. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_beit.py_docs.md)

### `channels_last`

Occurrences: 2

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_beit.py_docs.md)

### `crop_size`

Occurrences: 37

Context: ...rop the image. If the input size is smaller than `crop_size` along any edge, the image             is padded ...

[View in documentation](image_processing_beit.py_docs.md)

### `data_format`

Occurrences: 11

Context: ...eResampling = PILImageResampling.BICUBIC,         data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_beit.py_docs.md)

### `default_to_square`

Occurrences: 3

Context: ...d.         """         size = get_size_dict(size, default_to_square=True, param_name="size")         if "height" not ...

[View in documentation](image_processing_beit.py_docs.md)

### `do_center_crop`

Occurrences: 27

Context: ...r in the             `preprocess` method.         do_center_crop (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_beit.py_docs.md)

### `do_normalize`

Occurrences: 22

Context: ...    parameter in the `preprocess` method.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_beit.py_docs.md)

### `do_reduce_labels`

Occurrences: 23

Context: ...orKwargs(ImagesKwargs, total=False):     r"""     do_reduce_labels (`bool`, *optional*, defaults to `self.do_reduce_...

[View in documentation](image_processing_beit.py_docs.md)

### `do_rescale`

Occurrences: 27

Context: ...r in the             `preprocess` method.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_beit.py_docs.md)

### `do_resize`

Occurrences: 27

Context: ...tructs a BEiT image processor.      Args:         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_beit.py_docs.md)

### `expected_ndims`

Occurrences: 1

Context: ...aps = make_flat_list_of_images(segmentation_maps, expected_ndims=2)          if segmentation_maps is not None and ...

[View in documentation](image_processing_beit.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 3

Context: ...Kwargs from ...utils import (     TensorType,     filter_out_non_signature_kwargs,     is_torch_available,     is_torch_tensor,    ...

[View in documentation](image_processing_beit.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._available():     import torch   logger = logging.get_logger(__name__)   class BeitImageProcessorKwargs(Images...

[View in documentation](image_processing_beit.py_docs.md)

### `get_size_dict`

Occurrences: 6

Context: ...SERVICE_KWARGS, BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import resize, to_channe...

[View in documentation](image_processing_beit.py_docs.md)

### `image_mean`

Occurrences: 22

Context: ...r in the `preprocess`             method.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_beit.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_processing_utils import INIT_SERVICE_KWARGS, BaseImageProcessor, B...

[View in documentation](image_processing_beit.py_docs.md)

### `image_std`

Occurrences: 22

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_beit.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ageProcessor, BatchFeature, get_size_dict from ...image_transforms import resize, to_channel_dimension_format from ....

[View in documentation](image_processing_beit.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...mport resize, to_channel_dimension_format from ...image_utils import (     IMAGENET_STANDARD_MEAN,     IMAGENET...

[View in documentation](image_processing_beit.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...is_vision_available,     logging, ) from ...utils.import_utils import requires   if is_vision_available():     i...

[View in documentation](image_processing_beit.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 3

Context: ...sion,     ImageInput,     PILImageResampling,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](image_processing_beit.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...= to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format)         return image      def ...

[View in documentation](image_processing_beit.py_docs.md)

### `input_data_format`

Occurrences: 28

Context: ...nal[Union[str, ChannelDimension]] = None,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_beit.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...sampling,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_beit.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...sorType,     filter_out_non_signature_kwargs,     is_torch_available,     is_torch_tensor,     is_vision_available,   ...

[View in documentation](image_processing_beit.py_docs.md)

### `is_torch_tensor`

Occurrences: 2

Context: ...non_signature_kwargs,     is_torch_available,     is_torch_tensor,     is_vision_available,     logging, ) from ......

[View in documentation](image_processing_beit.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...     is_torch_available,     is_torch_tensor,     is_vision_available,     logging, ) from ...utils.import_utils import...

[View in documentation](image_processing_beit.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 3

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_beit.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...the             `preprocess` method.     """      model_input_names = ["pixel_values"]     valid_kwargs = BeitImagePr...

[View in documentation](image_processing_beit.py_docs.md)

### `num_channels`

Occurrences: 5

Context: ... infer_channel_dimension_format(segmentation_map, num_channels=1)         segmentation_map = self._preprocess(  ...

[View in documentation](image_processing_beit.py_docs.md)

### `numpy`

Occurrences: 6

Context: ...t."""  from typing import Optional, Union  import numpy as np  from ...image_processing_utils import INIT...

[View in documentation](image_processing_beit.py_docs.md)

### `param_name`

Occurrences: 4

Context: ...224}         crop_size = get_size_dict(crop_size, param_name="crop_size")         self.do_resize = do_resize  ...

[View in documentation](image_processing_beit.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...ocess` method.     """      model_input_names = ["pixel_values"]     valid_kwargs = BeitImageProcessorKwargs    ...

[View in documentation](image_processing_beit.py_docs.md)

### `post_process_semantic_segmentation`

Occurrences: 1

Context: ...e(data=data, tensor_type=return_tensors)      def post_process_semantic_segmentation(self, outputs, target_sizes: Optional[list[tuple]...

[View in documentation](image_processing_beit.py_docs.md)

### `preprocess`

Occurrences: 14

Context: ... by the             `do_resize` parameter in the `preprocess` method.         size (`dict[str, int]` *optional...

[View in documentation](image_processing_beit.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ges,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import (     Te...

[View in documentation](image_processing_beit.py_docs.md)

### `reduce_label`

Occurrences: 2

Context: ..._format,             **kwargs,         )      def reduce_label(self, label: ImageInput) -> np.ndarray:         l...

[View in documentation](image_processing_beit.py_docs.md)

### `requires`

Occurrences: 2

Context: ...     logging, ) from ...utils.import_utils import requires   if is_vision_available():     import PIL  if is...

[View in documentation](image_processing_beit.py_docs.md)

### `rescale_factor`

Occurrences: 22

Context: ...ze` parameter in the `preprocess` method.         rescale_factor (`int` or `float`, *optional*, defaults to `1/255...

[View in documentation](image_processing_beit.py_docs.md)

### `resize`

Occurrences: 7

Context: ...re, get_size_dict from ...image_transforms import resize, to_channel_dimension_format from ...image_utils ...

[View in documentation](image_processing_beit.py_docs.md)

### `resized_logits`

Occurrences: 2

Context: ...   for idx in range(len(logits)):                 resized_logits = torch.nn.functional.interpolate(               ...

[View in documentation](image_processing_beit.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ... do_reduce_labels: Optional[bool] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_beit.py_docs.md)

### `segmentation_map`

Occurrences: 17

Context: ...reprocess_segmentation_map(         self,         segmentation_map: ImageInput,         do_resize: Optional[bool] = ...

[View in documentation](image_processing_beit.py_docs.md)

### `segmentation_maps`

Occurrences: 15

Context: ... segmentation_map      def __call__(self, images, segmentation_maps=None, **kwargs):         # Overrides the `__call_...

[View in documentation](image_processing_beit.py_docs.md)

### `semantic_map`

Occurrences: 2

Context: ...n_corners=False                 )                 semantic_map = resized_logits[0].argmax(dim=0)                ...

[View in documentation](image_processing_beit.py_docs.md)

### `semantic_segmentation`

Occurrences: 8

Context: ...ill not be resized.          Returns:             semantic_segmentation: `list[torch.Tensor]` of length `batch_size`, whe...

[View in documentation](image_processing_beit.py_docs.md)

### `such`

Occurrences: 1

Context: ...the `__call__` method of the `Preprocessor` class such that the images and segmentation maps can both   ...

[View in documentation](image_processing_beit.py_docs.md)

### `target_sizes`

Occurrences: 10

Context: ...post_process_semantic_segmentation(self, outputs, target_sizes: Optional[list[tuple]] = None):         """      ...

[View in documentation](image_processing_beit.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...tion_maps          return BatchFeature(data=data, tensor_type=return_tensors)      def post_process_semantic_se...

[View in documentation](image_processing_beit.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 2

Context: ...size_dict from ...image_transforms import resize, to_channel_dimension_format from ...image_utils import (     IMAGENET_STANDAR...

[View in documentation](image_processing_beit.py_docs.md)

### `to_numpy_array`

Occurrences: 4

Context: ...s_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_beit.py_docs.md)

### `torch`

Occurrences: 7

Context: ...  import PIL  if is_torch_available():     import torch   logger = logging.get_logger(__name__)   class B...

[View in documentation](image_processing_beit.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ense. """Image processor class for Beit."""  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](image_processing_beit.py_docs.md)

### `valid_images`

Occurrences: 3

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...pro...

[View in documentation](image_processing_beit.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ..."""      model_input_names = ["pixel_values"]     valid_kwargs = BeitImageProcessorKwargs      @filter_out_non_s...

[View in documentation](image_processing_beit.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_beit.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...le and is_scaled_image(image):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_beit.py_docs.md)

