# Keywords: image_processing_segformer.py

**File**: `src/transformers/models/segformer/image_processing_segformer.py`
**Keywords extracted**: 87

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...mage_processing_utils import INIT_SERVICE_KWARGS, BaseImageProcessor, BatchFeature, get_size_dict from ...image_transf...

[View in documentation](image_processing_segformer.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...s import INIT_SERVICE_KWARGS, BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import re...

[View in documentation](image_processing_segformer.py_docs.md)

### `BeitImageProcessor`

Occurrences: 2

Context: ...om transformers.models.beit.image_processing_beit.BeitImageProcessor.reduce_label     def reduce_label(self, label: Im...

[View in documentation](image_processing_segformer.py_docs.md)

### `ChannelDimension`

Occurrences: 27

Context: ...GENET_DEFAULT_MEAN,     IMAGENET_DEFAULT_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     infe...

[View in documentation](image_processing_segformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_segformer.py_docs.md)

### `INIT_SERVICE_KWARGS`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import INIT_SERVICE_KWARGS, BaseImageProcessor, BatchFeature, get_size_dict ...

[View in documentation](image_processing_segformer.py_docs.md)

### `ImageInput`

Occurrences: 9

Context: ...  IMAGENET_DEFAULT_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     infer_channel_dimens...

[View in documentation](image_processing_segformer.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...cess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import (     TensorType,     filter...

[View in documentation](image_processing_segformer.py_docs.md)

### `Optional`

Occurrences: 39

Context: ...essor class for Segformer."""  from typing import Optional, Union  import numpy as np  from ...image_process...

[View in documentation](image_processing_segformer.py_docs.md)

### `PIL.Image`

Occurrences: 3

Context: ...t requires   if is_vision_available():     import PIL.Image  if is_torch_available():     import torch   logg...

[View in documentation](image_processing_segformer.py_docs.md)

### `SegformerForSemanticSegmentation`

Occurrences: 2

Context: ...ne):         """         Converts the output of [`SegformerForSemanticSegmentation`] into semantic segmentation maps.          Args:...

[View in documentation](image_processing_segformer.py_docs.md)

### `SegformerImageProcessor`

Occurrences: 2

Context: ...els: bool   @requires(backends=("vision",)) class SegformerImageProcessor(BaseImageProcessor):     r"""     Constructs a Se...

[View in documentation](image_processing_segformer.py_docs.md)

### `SegformerImageProcessorKwargs`

Occurrences: 2

Context: ...h   logger = logging.get_logger(__name__)   class SegformerImageProcessorKwargs(ImagesKwargs, total=False):     r"""     do_reduc...

[View in documentation](image_processing_segformer.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ...ls import ImagesKwargs from ...utils import (     TensorType,     filter_out_non_signature_kwargs,     is_torc...

[View in documentation](image_processing_segformer.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...in size or "width" not in size:             raise ValueError(f"The `size` dictionary must contain the keys `he...

[View in documentation](image_processing_segformer.py_docs.md)

### `__call__`

Occurrences: 3

Context: ...p.int64)         return segmentation_map      def __call__(self, images, segmentation_maps=None, **kwargs): ...

[View in documentation](image_processing_segformer.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...gnature_kwargs(extra=INIT_SERVICE_KWARGS)     def __init__(         self,         do_resize: bool = True,   ...

[View in documentation](image_processing_segformer.py_docs.md)

### `_preprocess`

Occurrences: 3

Context: ...label == 254] = 255         return label      def _preprocess(         self,         image: ImageInput,        ...

[View in documentation](image_processing_segformer.py_docs.md)

### `_preprocess_image`

Occurrences: 2

Context: ...input_data_format)          return image      def _preprocess_image(         self,         image: ImageInput,        ...

[View in documentation](image_processing_segformer.py_docs.md)

### `_preprocess_mask`

Occurrences: 2

Context: ...=input_data_format)         return image      def _preprocess_mask(         self,         segmentation_map: ImageInp...

[View in documentation](image_processing_segformer.py_docs.md)

### `added_channel_dim`

Occurrences: 3

Context: ...       if segmentation_map.ndim == 2:             added_channel_dim = True             segmentation_map = segmentatio...

[View in documentation](image_processing_segformer.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...(dim=0), size=target_sizes[idx], mode="bilinear", align_corners=False                 )                 semantic_...

[View in documentation](image_processing_segformer.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...           target_sizes (`list[Tuple]` of length `batch_size`, *optional*):                 List of tuples cor...

[View in documentation](image_processing_segformer.py_docs.md)

### `channels_first`

Occurrences: 3

Context: ...image is used. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_segformer.py_docs.md)

### `channels_last`

Occurrences: 3

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_segformer.py_docs.md)

### `data_format`

Occurrences: 11

Context: ...Resampling = PILImageResampling.BILINEAR,         data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_segformer.py_docs.md)

### `do_normalize`

Occurrences: 23

Context: ...to normalize the image. Can be overridden by the `do_normalize` parameter in the `preprocess`             method...

[View in documentation](image_processing_segformer.py_docs.md)

### `do_reduce_labels`

Occurrences: 23

Context: ...orKwargs(ImagesKwargs, total=False):     r"""     do_reduce_labels (`bool`, *optional*, defaults to `self.do_reduce_...

[View in documentation](image_processing_segformer.py_docs.md)

### `do_rescale`

Occurrences: 26

Context: ...r in the             `preprocess` method.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_segformer.py_docs.md)

### `do_resize`

Occurrences: 27

Context: ...s a Segformer image processor.      Args:         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_segformer.py_docs.md)

### `expected_ndims`

Occurrences: 1

Context: ...aps = make_flat_list_of_images(segmentation_maps, expected_ndims=2)          if not valid_images(images):         ...

[View in documentation](image_processing_segformer.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 3

Context: ...Kwargs from ...utils import (     TensorType,     filter_out_non_signature_kwargs,     is_torch_available,     is_torch_tensor,    ...

[View in documentation](image_processing_segformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._available():     import torch   logger = logging.get_logger(__name__)   class SegformerImageProcessorKwargs(I...

[View in documentation](image_processing_segformer.py_docs.md)

### `get_size_dict`

Occurrences: 3

Context: ...SERVICE_KWARGS, BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import resize, to_channe...

[View in documentation](image_processing_segformer.py_docs.md)

### `image_mean`

Occurrences: 22

Context: ...r in the `preprocess`             method.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_segformer.py_docs.md)

### `image_processing_beit`

Occurrences: 2

Context: ...    )      # Copied from transformers.models.beit.image_processing_beit.BeitImageProcessor.reduce_label     def reduce_la...

[View in documentation](image_processing_segformer.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_processing_utils import INIT_SERVICE_KWARGS, BaseImageProcessor, B...

[View in documentation](image_processing_segformer.py_docs.md)

### `image_processing_vit`

Occurrences: 1

Context: ...labels      # Copied from transformers.models.vit.image_processing_vit.ViTImageProcessor.resize     def resize(         ...

[View in documentation](image_processing_segformer.py_docs.md)

### `image_std`

Occurrences: 22

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_segformer.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ageProcessor, BatchFeature, get_size_dict from ...image_transforms import resize, to_channel_dimension_format from ....

[View in documentation](image_processing_segformer.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...mport resize, to_channel_dimension_format from ...image_utils import (     IMAGENET_DEFAULT_MEAN,     IMAGENET_...

[View in documentation](image_processing_segformer.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...is_vision_available,     logging, ) from ...utils.import_utils import requires   if is_vision_available():     i...

[View in documentation](image_processing_segformer.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 3

Context: ...sion,     ImageInput,     PILImageResampling,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](image_processing_segformer.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...= to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format)         return image      def ...

[View in documentation](image_processing_segformer.py_docs.md)

### `input_data_format`

Occurrences: 29

Context: ...nal[Union[str, ChannelDimension]] = None,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_segformer.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...sampling,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_segformer.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...sorType,     filter_out_non_signature_kwargs,     is_torch_available,     is_torch_tensor,     is_vision_available,   ...

[View in documentation](image_processing_segformer.py_docs.md)

### `is_torch_tensor`

Occurrences: 2

Context: ...non_signature_kwargs,     is_torch_available,     is_torch_tensor,     is_vision_available,     logging, ) from ......

[View in documentation](image_processing_segformer.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...     is_torch_available,     is_torch_tensor,     is_vision_available,     logging, ) from ...utils.import_utils import...

[View in documentation](image_processing_segformer.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 3

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_segformer.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...the             `preprocess` method.     """      model_input_names = ["pixel_values"]     valid_kwargs = SegformerIm...

[View in documentation](image_processing_segformer.py_docs.md)

### `num_channels`

Occurrences: 9

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                 - `"chann...

[View in documentation](image_processing_segformer.py_docs.md)

### `numpy`

Occurrences: 4

Context: ...r."""  from typing import Optional, Union  import numpy as np  from ...image_processing_utils import INIT...

[View in documentation](image_processing_segformer.py_docs.md)

### `output_size`

Occurrences: 2

Context: ...`height` and `width`. Got {size.keys()}")         output_size = (size["height"], size["width"])         return ...

[View in documentation](image_processing_segformer.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...ocess` method.     """      model_input_names = ["pixel_values"]     valid_kwargs = SegformerImageProcessorKwarg...

[View in documentation](image_processing_segformer.py_docs.md)

### `post_process_semantic_segmentation`

Occurrences: 2

Context: ...els.beit.image_processing_beit.BeitImageProcessor.post_process_semantic_segmentation with Beit->Segformer     def post_process_semanti...

[View in documentation](image_processing_segformer.py_docs.md)

### `preprocess`

Occurrences: 12

Context: ...e overridden by the `do_resize` parameter in the `preprocess` method.         size (`dict[str, int]` *optional...

[View in documentation](image_processing_segformer.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ges,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import (     Te...

[View in documentation](image_processing_segformer.py_docs.md)

### `reduce_label`

Occurrences: 3

Context: ...els.beit.image_processing_beit.BeitImageProcessor.reduce_label     def reduce_label(self, label: ImageInput) -> ...

[View in documentation](image_processing_segformer.py_docs.md)

### `requires`

Occurrences: 2

Context: ...     logging, ) from ...utils.import_utils import requires   if is_vision_available():     import PIL.Image ...

[View in documentation](image_processing_segformer.py_docs.md)

### `rescale_factor`

Occurrences: 21

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by the `do_rescale`          ...

[View in documentation](image_processing_segformer.py_docs.md)

### `resize`

Occurrences: 9

Context: ...re, get_size_dict from ...image_transforms import resize, to_channel_dimension_format from ...image_utils ...

[View in documentation](image_processing_segformer.py_docs.md)

### `resized_logits`

Occurrences: 2

Context: ...   for idx in range(len(logits)):                 resized_logits = torch.nn.functional.interpolate(               ...

[View in documentation](image_processing_segformer.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ... do_reduce_labels: Optional[bool] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_segformer.py_docs.md)

### `segmentation_map`

Occurrences: 17

Context: ...      def _preprocess_mask(         self,         segmentation_map: ImageInput,         do_reduce_labels: Optional[b...

[View in documentation](image_processing_segformer.py_docs.md)

### `segmentation_maps`

Occurrences: 12

Context: ... segmentation_map      def __call__(self, images, segmentation_maps=None, **kwargs):         """         Preprocesses...

[View in documentation](image_processing_segformer.py_docs.md)

### `semantic_map`

Occurrences: 2

Context: ...n_corners=False                 )                 semantic_map = resized_logits[0].argmax(dim=0)                ...

[View in documentation](image_processing_segformer.py_docs.md)

### `semantic_segmentation`

Occurrences: 8

Context: ...ill not be resized.          Returns:             semantic_segmentation: `list[torch.Tensor]` of length `batch_size`, whe...

[View in documentation](image_processing_segformer.py_docs.md)

### `target_sizes`

Occurrences: 10

Context: ...post_process_semantic_segmentation(self, outputs, target_sizes: Optional[list[tuple]] = None):         """      ...

[View in documentation](image_processing_segformer.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...tion_maps          return BatchFeature(data=data, tensor_type=return_tensors)      # Copied from transformers.m...

[View in documentation](image_processing_segformer.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 2

Context: ...size_dict from ...image_transforms import resize, to_channel_dimension_format from ...image_utils import (     IMAGENET_DEFAULT...

[View in documentation](image_processing_segformer.py_docs.md)

### `to_numpy_array`

Occurrences: 4

Context: ...s_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_segformer.py_docs.md)

### `torch`

Occurrences: 6

Context: ...rt PIL.Image  if is_torch_available():     import torch   logger = logging.get_logger(__name__)   class S...

[View in documentation](image_processing_segformer.py_docs.md)

### `transformers.models.beit.image_processing_beit.BeitImageProcessor.post_process_semantic_segmentation`

Occurrences: 1

Context: ...a, tensor_type=return_tensors)      # Copied from transformers.models.beit.image_processing_beit.BeitImageProcessor.post_process_semantic_segmentation with Beit->Segformer     def post_process_semanti...

[View in documentation](image_processing_segformer.py_docs.md)

### `transformers.models.beit.image_processing_beit.BeitImageProcessor.reduce_label`

Occurrences: 1

Context: ...           **kwargs,         )      # Copied from transformers.models.beit.image_processing_beit.BeitImageProcessor.reduce_label     def reduce_label(self, label: ImageInput) -> ...

[View in documentation](image_processing_segformer.py_docs.md)

### `transformers.models.vit.image_processing_vit.ViTImageProcessor.resize`

Occurrences: 1

Context: ...duce_labels = do_reduce_labels      # Copied from transformers.models.vit.image_processing_vit.ViTImageProcessor.resize     def resize(         self,         image: np.n...

[View in documentation](image_processing_segformer.py_docs.md)

### `typing`

Occurrences: 1

Context: ... """Image processor class for Segformer."""  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](image_processing_segformer.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...pro...

[View in documentation](image_processing_segformer.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ..."""      model_input_names = ["pixel_values"]     valid_kwargs = SegformerImageProcessorKwargs      @filter_out_...

[View in documentation](image_processing_segformer.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_segformer.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...le and is_scaled_image(image):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_segformer.py_docs.md)

