# Keywords: image_processing_mobilevit.py

**File**: `src/transformers/models/mobilevit/image_processing_mobilevit.py`
**Keywords extracted**: 89

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transf...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import fl...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `BeitImageProcessor`

Occurrences: 2

Context: ...om transformers.models.beit.image_processing_beit.BeitImageProcessor.reduce_label     def reduce_label(self, label: Im...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `ChannelDimension`

Occurrences: 25

Context: ...dimension_format from ...image_utils import (     ChannelDimension,     ImageInput,     PILImageResampling,     infe...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `ImageInput`

Occurrences: 9

Context: ......image_utils import (     ChannelDimension,     ImageInput,     PILImageResampling,     infer_channel_dimens...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...cess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import (     TensorType,     filter...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `MobileViTImageProcessor`

Occurrences: 2

Context: ...els: bool   @requires(backends=("vision",)) class MobileViTImageProcessor(BaseImageProcessor):     r"""     Constructs a Mo...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `MobileVitImageProcessorKwargs`

Occurrences: 2

Context: ...h   logger = logging.get_logger(__name__)   class MobileVitImageProcessorKwargs(ImagesKwargs, total=False):     """     do_flip_c...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `Optional`

Occurrences: 41

Context: ...essor class for MobileViT."""  from typing import Optional, Union  import numpy as np  from ...image_process...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ...ls import ImagesKwargs from ...utils import (     TensorType,     filter_out_non_signature_kwargs,     is_torc...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...], size["width"])         else:             raise ValueError("Size must contain either 'shortest_edge' or 'hei...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `__call__`

Occurrences: 3

Context: ...label == 254] = 255         return label      def __call__(self, images, segmentation_maps=None, **kwargs): ...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...d_kwargs = MobileVitImageProcessorKwargs      def __init__(         self,         do_resize: bool = True,   ...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `_preprocess`

Occurrences: 3

Context: ...tation_maps=segmentation_maps, **kwargs)      def _preprocess(         self,         image: ImageInput,        ...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `_preprocess_image`

Occurrences: 2

Context: ...input_data_format)          return image      def _preprocess_image(         self,         image: ImageInput,        ...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `_preprocess_mask`

Occurrences: 2

Context: ...input_data_format)          return image      def _preprocess_mask(         self,         segmentation_map: ImageInp...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `added_channel_dim`

Occurrences: 3

Context: ...       if segmentation_map.ndim == 2:             added_channel_dim = True             segmentation_map = segmentatio...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...(dim=0), size=target_sizes[idx], mode="bilinear", align_corners=False                 )                 semantic_...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...           target_sizes (`list[Tuple]` of length `batch_size`, *optional*):                 List of tuples cor...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...      if do_center_crop:             image = self.center_crop(image=image, size=crop_size, input_data_format=in...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `channels_first`

Occurrences: 1

Context: ...e input image. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `channels_last`

Occurrences: 1

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `crop_size`

Occurrences: 36

Context: ...at the center. If the input size is smaller than `crop_size` along any edge, the             image is padded ...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `data_format`

Occurrences: 14

Context: ...Resampling = PILImageResampling.BILINEAR,         data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `default_to_square`

Occurrences: 6

Context: ...st_edge": 224}         size = get_size_dict(size, default_to_square=False)         crop_size = crop_size if crop_size...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `do_center_crop`

Occurrences: 27

Context: ...r in the             `preprocess` method.         do_center_crop (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `do_flip_channel_order`

Occurrences: 23

Context: ...sorKwargs(ImagesKwargs, total=False):     """     do_flip_channel_order (`bool`, *optional*, defaults to `self.do_flip_ch...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `do_reduce_labels`

Occurrences: 23

Context: ...color channels from RGB to BGR or vice versa.     do_reduce_labels (`bool`, *optional*, defaults to `self.do_reduce_...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `do_rescale`

Occurrences: 26

Context: ...r             in the `preprocess` method.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `do_resize`

Occurrences: 27

Context: ...s a MobileViT image processor.      Args:         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `expected_ndims`

Occurrences: 1

Context: ...aps = make_flat_list_of_images(segmentation_maps, expected_ndims=2)          images = make_flat_list_of_images(ima...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 2

Context: ...Kwargs from ...utils import (     TensorType,     filter_out_non_signature_kwargs,     is_torch_available,     is_torch_tensor,    ...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `flip_channel_order`

Occurrences: 4

Context: ...re, get_size_dict from ...image_transforms import flip_channel_order, get_resize_output_image_size, resize, to_channel...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._available():     import torch   logger = logging.get_logger(__name__)   class MobileVitImageProcessorKwargs(I...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 2

Context: ...om ...image_transforms import flip_channel_order, get_resize_output_image_size, resize, to_channel_dimension_format from ...imag...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `get_size_dict`

Occurrences: 5

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import flip_channel_orde...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `image_processing_beit`

Occurrences: 2

Context: ...rmat)      # Copied from transformers.models.beit.image_processing_beit.BeitImageProcessor.reduce_label     def reduce_la...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ageProcessor, BatchFeature, get_size_dict from ...image_transforms import flip_channel_order, get_resize_output_imag...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...size, resize, to_channel_dimension_format from ...image_utils import (     ChannelDimension,     ImageInput,   ...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...is_vision_available,     logging, ) from ...utils.import_utils import requires   if is_vision_available():     i...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 3

Context: ...sion,     ImageInput,     PILImageResampling,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...= to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format)          return image      def...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `input_data_format`

Occurrences: 37

Context: ...nal[Union[str, ChannelDimension]] = None,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...sampling,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...sorType,     filter_out_non_signature_kwargs,     is_torch_available,     is_torch_tensor,     is_vision_available,   ...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `is_torch_tensor`

Occurrences: 2

Context: ...non_signature_kwargs,     is_torch_available,     is_torch_tensor,     is_vision_available,     logging, ) from ......

[View in documentation](image_processing_mobilevit.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...     is_torch_available,     is_torch_tensor,     is_vision_available,     logging, ) from ...utils.import_utils import...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 4

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...the             `preprocess` method.     """      model_input_names = ["pixel_values"]     valid_kwargs = MobileVitIm...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `num_channels`

Occurrences: 5

Context: ... infer_channel_dimension_format(segmentation_map, num_channels=1)          segmentation_map = self._preprocess( ...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `numpy`

Occurrences: 6

Context: ...T."""  from typing import Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `output_size`

Occurrences: 2

Context: ...hortest_edge' or 'height' and 'width'.")          output_size = get_resize_output_image_size(             image...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `param_name`

Occurrences: 2

Context: ...256}         crop_size = get_size_dict(crop_size, param_name="crop_size")          self.do_resize = do_resize ...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...ocess` method.     """      model_input_names = ["pixel_values"]     valid_kwargs = MobileVitImageProcessorKwarg...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `post_process_semantic_segmentation`

Occurrences: 2

Context: ...els.beit.image_processing_beit.BeitImageProcessor.post_process_semantic_segmentation with Beit->MobileViT     def post_process_semanti...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `preprocess`

Occurrences: 12

Context: ... by the             `do_resize` parameter in the `preprocess` method.         size (`dict[str, int]` *optional...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ges,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import (     Te...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `reduce_label`

Occurrences: 3

Context: ...els.beit.image_processing_beit.BeitImageProcessor.reduce_label     def reduce_label(self, label: ImageInput) -> ...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `requires`

Occurrences: 2

Context: ...     logging, ) from ...utils.import_utils import requires   if is_vision_available():     import PIL  if is...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `rescale_factor`

Occurrences: 22

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by the `do_rescale`          ...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `resize`

Occurrences: 8

Context: ...flip_channel_order, get_resize_output_image_size, resize, to_channel_dimension_format from ...image_utils ...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `resized_logits`

Occurrences: 2

Context: ...   for idx in range(len(logits)):                 resized_logits = torch.nn.functional.interpolate(               ...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ... do_reduce_labels: Optional[bool] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `segmentation_map`

Occurrences: 17

Context: ...      def _preprocess_mask(         self,         segmentation_map: ImageInput,         do_reduce_labels: Optional[b...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `segmentation_maps`

Occurrences: 14

Context: ...     return label      def __call__(self, images, segmentation_maps=None, **kwargs):         """         Preprocesses...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `semantic_map`

Occurrences: 2

Context: ...n_corners=False                 )                 semantic_map = resized_logits[0].argmax(dim=0)                ...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `semantic_segmentation`

Occurrences: 8

Context: ...ill not be resized.          Returns:             semantic_segmentation: `list[torch.Tensor]` of length `batch_size`, whe...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `shortest_edge`

Occurrences: 6

Context: ...size (`dict[str, int]` *optional*, defaults to `{"shortest_edge": 224}`):             Controls the size of the ou...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `target_sizes`

Occurrences: 10

Context: ...post_process_semantic_segmentation(self, outputs, target_sizes: Optional[list[tuple]] = None):         """      ...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...tion_maps          return BatchFeature(data=data, tensor_type=return_tensors)      # Copied from transformers.m...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 2

Context: ...nnel_order, get_resize_output_image_size, resize, to_channel_dimension_format from ...image_utils import (     ChannelDimension...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `to_numpy_array`

Occurrences: 4

Context: ...s_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `torch`

Occurrences: 7

Context: ...  import PIL  if is_torch_available():     import torch   logger = logging.get_logger(__name__)   class M...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `transformers.models.beit.image_processing_beit.BeitImageProcessor.post_process_semantic_segmentation`

Occurrences: 1

Context: ...a, tensor_type=return_tensors)      # Copied from transformers.models.beit.image_processing_beit.BeitImageProcessor.post_process_semantic_segmentation with Beit->MobileViT     def post_process_semanti...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `transformers.models.beit.image_processing_beit.BeitImageProcessor.reduce_label`

Occurrences: 1

Context: ...data_format=input_data_format)      # Copied from transformers.models.beit.image_processing_beit.BeitImageProcessor.reduce_label     def reduce_label(self, label: ImageInput) -> ...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `transformers.models.mobilenet_v1.image_processing_mobilenet_v1.MobileNetV1ImageProcessor.resize`

Occurrences: 1

Context: ...duce_labels = do_reduce_labels      # Copied from transformers.models.mobilenet_v1.image_processing_mobilenet_v1.MobileNetV1ImageProcessor.resize with PILImageResampling.BICUBIC->PILImageResampli...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `typing`

Occurrences: 1

Context: ... """Image processor class for MobileViT."""  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `valid_images`

Occurrences: 3

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...pro...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ..."""      model_input_names = ["pixel_values"]     valid_kwargs = MobileVitImageProcessorKwargs      def __init__...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_mobilevit.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...le and is_scaled_image(image):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_mobilevit.py_docs.md)

