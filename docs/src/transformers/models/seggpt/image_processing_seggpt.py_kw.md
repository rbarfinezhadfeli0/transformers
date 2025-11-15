# Keywords: image_processing_seggpt.py

**File**: `src/transformers/models/seggpt/image_processing_seggpt.py`
**Keywords extracted**: 91

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transf...

[View in documentation](image_processing_seggpt.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import re...

[View in documentation](image_processing_seggpt.py_docs.md)

### `ChannelDimension`

Occurrences: 41

Context: ...GENET_DEFAULT_MEAN,     IMAGENET_DEFAULT_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     infe...

[View in documentation](image_processing_seggpt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_seggpt.py_docs.md)

### `ImageInput`

Occurrences: 9

Context: ...  IMAGENET_DEFAULT_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     infer_channel_dimens...

[View in documentation](image_processing_seggpt.py_docs.md)

### `Optional`

Occurrences: 38

Context: ...rocessor class for SegGPT."""  from typing import Optional, Union  import numpy as np  from ...image_process...

[View in documentation](image_processing_seggpt.py_docs.md)

### `PAINTER`

Occurrences: 1

Context: ...t Spaces as "Images" - Semantic Segmentation from PAINTER paper # Taken from https://github.com/Abdullah-Me...

[View in documentation](image_processing_seggpt.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...t`] into segmentation maps. Only supports         PyTorch.          Args:             outputs ([`SegGptImag...

[View in documentation](image_processing_seggpt.py_docs.md)

### `SegGpt`

Occurrences: 2

Context: ...or(BaseImageProcessor):     r"""     Constructs a SegGpt image processor.      Args:         do_resize (`b...

[View in documentation](image_processing_seggpt.py_docs.md)

### `SegGptImageProcessor`

Occurrences: 2

Context: ...l_dimension_format(rgb_mask, data_format)   class SegGptImageProcessor(BaseImageProcessor):     r"""     Constructs a Se...

[View in documentation](image_processing_seggpt.py_docs.md)

### `SegGptImageSegmentationOutput`

Occurrences: 2

Context: ...  ):         """         Converts the output of [`SegGptImageSegmentationOutput`] into segmentation maps. Only supports         P...

[View in documentation](image_processing_seggpt.py_docs.md)

### `TensorType`

Occurrences: 8

Context: ...y_array,     valid_images, ) from ...utils import TensorType, is_torch_available, logging, requires_backends  ...

[View in documentation](image_processing_seggpt.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...in size or "width" not in size:             raise ValueError(f"The `size` dictionary must contain the keys `he...

[View in documentation](image_processing_seggpt.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...    model_input_names = ["pixel_values"]      def __init__(         self,         do_resize: bool = True,   ...

[View in documentation](image_processing_seggpt.py_docs.md)

### `_preprocess_step`

Occurrences: 4

Context: ..._format,             **kwargs,         )      def _preprocess_step(         self,         images: ImageInput,       ...

[View in documentation](image_processing_seggpt.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...]]`, *optional*):                 List of length (batch_size), where each list item (`tuple[int, int]`) corres...

[View in documentation](image_processing_seggpt.py_docs.md)

### `build_palette`

Occurrences: 2

Context: ...co_semseg/gen_color_coco_panoptic_segm.py#L31 def build_palette(num_labels: int) -> list[tuple[int, int]]:     ba...

[View in documentation](image_processing_seggpt.py_docs.md)

### `channels_first`

Occurrences: 7

Context: ...image is used. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_seggpt.py_docs.md)

### `channels_last`

Occurrences: 7

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_seggpt.py_docs.md)

### `class_idx`

Occurrences: 8

Context: ... 1     margin = 256 // base      # we assume that class_idx 0 is the background which is mapped to black     ...

[View in documentation](image_processing_seggpt.py_docs.md)

### `class_mask`

Occurrences: 4

Context: ...       rgb_value = palette[class_idx]             class_mask = (mask == class_idx).astype(np.uint8)           ...

[View in documentation](image_processing_seggpt.py_docs.md)

### `class_rgb_mask`

Occurrences: 4

Context: ...= np.expand_dims(class_mask, axis=-1)             class_rgb_mask = class_mask * np.array(rgb_value)             cl...

[View in documentation](image_processing_seggpt.py_docs.md)

### `classes_in_mask`

Occurrences: 2

Context: ...eros((3, height, width), dtype=np.uint8)          classes_in_mask = np.unique(mask)          for class_idx in class...

[View in documentation](image_processing_seggpt.py_docs.md)

### `coco_semseg`

Occurrences: 1

Context: ....com/Abdullah-Meda/Painter/blob/main/Painter/data/coco_semseg/gen_color_coco_panoptic_segm.py#L31 def build_pal...

[View in documentation](image_processing_seggpt.py_docs.md)

### `color_list`

Occurrences: 3

Context: ... 0 is the background which is mapped to black     color_list = [(0, 0, 0)]     for location in range(num_label...

[View in documentation](image_processing_seggpt.py_docs.md)

### `data_format`

Occurrences: 25

Context: ... palette: Optional[list[tuple[int, int]]] = None, data_format: Optional[ChannelDimension] = None ) -> np.ndarra...

[View in documentation](image_processing_seggpt.py_docs.md)

### `do_convert_rgb`

Occurrences: 24

Context: ...td` parameter in the `preprocess` method.         do_convert_rgb (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_seggpt.py_docs.md)

### `do_normalize`

Occurrences: 28

Context: ...r in the             `preprocess` method.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_seggpt.py_docs.md)

### `do_rescale`

Occurrences: 31

Context: ...r in the             `preprocess` method.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_seggpt.py_docs.md)

### `do_resize`

Occurrences: 26

Context: ...ucts a SegGpt image processor.      Args:         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_seggpt.py_docs.md)

### `expand_dims`

Occurrences: 1

Context: ...idx).astype(np.uint8)             class_mask = np.expand_dims(class_mask, axis=-1)             class_rgb_mask =...

[View in documentation](image_processing_seggpt.py_docs.md)

### `expected_ndims`

Occurrences: 1

Context: ...        images = make_flat_list_of_images(images, expected_ndims=2 if do_convert_rgb else 3)          if not valid...

[View in documentation](image_processing_seggpt.py_docs.md)

### `gen_color_coco_panoptic_segm`

Occurrences: 1

Context: ...h-Meda/Painter/blob/main/Painter/data/coco_semseg/gen_color_coco_panoptic_segm.py#L31 def build_palette(num_labels: int) -> list...

[View in documentation](image_processing_seggpt.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._available():     import torch   logger = logging.get_logger(__name__)   # See https://huggingface.co/papers/2...

[View in documentation](image_processing_seggpt.py_docs.md)

### `get_palette`

Occurrences: 3

Context: ...    self.do_convert_rgb = do_convert_rgb      def get_palette(self, num_labels: int) -> list[tuple[int, int]]: ...

[View in documentation](image_processing_seggpt.py_docs.md)

### `get_size_dict`

Occurrences: 4

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import resize, to_channe...

[View in documentation](image_processing_seggpt.py_docs.md)

### `https`

Occurrences: 2

Context: ...h   logger = logging.get_logger(__name__)   # See https://huggingface.co/papers/2212.02499  at 3.1 Redefi...

[View in documentation](image_processing_seggpt.py_docs.md)

### `image_mean`

Occurrences: 25

Context: ...r in the `preprocess`             method.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_seggpt.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size...

[View in documentation](image_processing_seggpt.py_docs.md)

### `image_processing_vit`

Occurrences: 1

Context: ...ormat)      # Copied from transformers.models.vit.image_processing_vit.ViTImageProcessor.resize with PILImageResampling....

[View in documentation](image_processing_seggpt.py_docs.md)

### `image_std`

Occurrences: 25

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_seggpt.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ageProcessor, BatchFeature, get_size_dict from ...image_transforms import resize, to_channel_dimension_format from ....

[View in documentation](image_processing_seggpt.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...mport resize, to_channel_dimension_format from ...image_utils import (     IMAGENET_DEFAULT_MEAN,     IMAGENET_...

[View in documentation](image_processing_seggpt.py_docs.md)

### `index`

Occurrences: 1

Context: ...ht, width) where pixel values represent the class index.             palette (`list[tuple[int, int]]`, *o...

[View in documentation](image_processing_seggpt.py_docs.md)

### `indices`

Occurrences: 1

Context: ...on masks from RGB values to class                 indices. This value should be the same used when preproce...

[View in documentation](image_processing_seggpt.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 2

Context: ...sion,     ImageInput,     PILImageResampling,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](image_processing_seggpt.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...  to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format) for image in images         ] ...

[View in documentation](image_processing_seggpt.py_docs.md)

### `input_data_format`

Occurrences: 25

Context: ...nal[Union[str, ChannelDimension]] = None,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_seggpt.py_docs.md)

### `is_mask`

Occurrences: 2

Context: ...ess_step(                 images,                 is_mask=False,                 do_resize=do_resize,      ...

[View in documentation](image_processing_seggpt.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...sampling,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_seggpt.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ... valid_images, ) from ...utils import TensorType, is_torch_available, logging, requires_backends   if is_torch_availab...

[View in documentation](image_processing_seggpt.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images, ) from ......

[View in documentation](image_processing_seggpt.py_docs.md)

### `mask_to_rgb`

Occurrences: 4

Context: ...st.append((R, G, B))      return color_list   def mask_to_rgb(     mask: np.ndarray, palette: Optional[list[tup...

[View in documentation](image_processing_seggpt.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...the             `preprocess` method.     """      model_input_names = ["pixel_values"]      def __init__(         sel...

[View in documentation](image_processing_seggpt.py_docs.md)

### `num_channels`

Occurrences: 20

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                 - `"chann...

[View in documentation](image_processing_seggpt.py_docs.md)

### `num_labels`

Occurrences: 25

Context: ...color_coco_panoptic_segm.py#L31 def build_palette(num_labels: int) -> list[tuple[int, int]]:     base = int(nu...

[View in documentation](image_processing_seggpt.py_docs.md)

### `num_seq_b`

Occurrences: 2

Context: ... num_seq_g = (location % base**2) // base         num_seq_b = location % base          R = 255 - num_seq_r * ...

[View in documentation](image_processing_seggpt.py_docs.md)

### `num_seq_g`

Occurrences: 2

Context: ...:         num_seq_r = location // base**2         num_seq_g = (location % base**2) // base         num_seq_b ...

[View in documentation](image_processing_seggpt.py_docs.md)

### `num_seq_r`

Occurrences: 2

Context: ...)]     for location in range(num_labels):         num_seq_r = location // base**2         num_seq_g = (locati...

[View in documentation](image_processing_seggpt.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...T."""  from typing import Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_seggpt.py_docs.md)

### `output_size`

Occurrences: 2

Context: ...`height` and `width`. Got {size.keys()}")         output_size = (size["height"], size["width"])         return ...

[View in documentation](image_processing_seggpt.py_docs.md)

### `palette_tensor`

Occurrences: 5

Context: ... 255)          semantic_segmentation = []         palette_tensor = None         palette = self.get_palette(num_lab...

[View in documentation](image_processing_seggpt.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...ocess` method.     """      model_input_names = ["pixel_values"]      def __init__(         self,         do_res...

[View in documentation](image_processing_seggpt.py_docs.md)

### `post_process_semantic_segmentation`

Occurrences: 1

Context: ...e(data=data, tensor_type=return_tensors)      def post_process_semantic_segmentation(         self, outputs, target_sizes: Optional[li...

[View in documentation](image_processing_seggpt.py_docs.md)

### `pred_masks`

Occurrences: 1

Context: ...annels x 2*height x width         masks = outputs.pred_masks          # Predicted mask and prompt are concaten...

[View in documentation](image_processing_seggpt.py_docs.md)

### `preprocess`

Occurrences: 10

Context: ...e overridden by the `do_resize` parameter in the `preprocess` method.         size (`dict`, *optional*, defaul...

[View in documentation](image_processing_seggpt.py_docs.md)

### `prompt`

Occurrences: 20

Context: ...ts to `True`):             Whether to convert the prompt mask to RGB format. Can be overridden by the `do_...

[View in documentation](image_processing_seggpt.py_docs.md)

### `prompt_images`

Occurrences: 8

Context: ...     images: Optional[ImageInput] = None,         prompt_images: Optional[ImageInput] = None,         prompt_mask...

[View in documentation](image_processing_seggpt.py_docs.md)

### `prompt_masks`

Occurrences: 10

Context: ...ompt_images: Optional[ImageInput] = None,         prompt_masks: Optional[ImageInput] = None,         do_resize: ...

[View in documentation](image_processing_seggpt.py_docs.md)

### `prompt_pixel_values`

Occurrences: 1

Context: ...       **kwargs,             )              data["prompt_pixel_values"] = prompt_images          if prompt_masks is not...

[View in documentation](image_processing_seggpt.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...s import TensorType, is_torch_available, logging, requires_backends   if is_torch_available():     import torch   log...

[View in documentation](image_processing_seggpt.py_docs.md)

### `rescale_factor`

Occurrences: 24

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by the `do_rescale`          ...

[View in documentation](image_processing_seggpt.py_docs.md)

### `resize`

Occurrences: 9

Context: ...re, get_size_dict from ...image_transforms import resize, to_channel_dimension_format from ...image_utils ...

[View in documentation](image_processing_seggpt.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...e if `do_normalize` is set to `True`.             return_tensors (`str` or `TensorType`, *optional*):             ...

[View in documentation](image_processing_seggpt.py_docs.md)

### `rgb_mask`

Occurrences: 6

Context: ...None:         height, width = mask.shape          rgb_mask = np.zeros((3, height, width), dtype=np.uint8)   ...

[View in documentation](image_processing_seggpt.py_docs.md)

### `rgb_value`

Occurrences: 2

Context: ...    for class_idx in classes_in_mask:             rgb_value = palette[class_idx]             class_mask = (ma...

[View in documentation](image_processing_seggpt.py_docs.md)

### `semantic_segmentation`

Occurrences: 4

Context: ...reprocessing inputs.         Returns:             semantic_segmentation: `list[torch.Tensor]` of length `batch_size`, whe...

[View in documentation](image_processing_seggpt.py_docs.md)

### `size_dict`

Occurrences: 2

Context: ...= size if size is not None else self.size         size_dict = get_size_dict(size)          # If segmentation ...

[View in documentation](image_processing_seggpt.py_docs.md)

### `target_sizes`

Occurrences: 6

Context: ...ess_semantic_segmentation(         self, outputs, target_sizes: Optional[list[tuple[int, int]]] = None, num_labe...

[View in documentation](image_processing_seggpt.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...mpt_masks          return BatchFeature(data=data, tensor_type=return_tensors)      def post_process_semantic_se...

[View in documentation](image_processing_seggpt.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 3

Context: ...size_dict from ...image_transforms import resize, to_channel_dimension_format from ...image_utils import (     IMAGENET_DEFAULT...

[View in documentation](image_processing_seggpt.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...s_scaled_image,     make_flat_list_of_images,     to_numpy_array,     valid_images, ) from ...utils import TensorT...

[View in documentation](image_processing_seggpt.py_docs.md)

### `torch`

Occurrences: 15

Context: ...es_backends   if is_torch_available():     import torch   logger = logging.get_logger(__name__)   # See h...

[View in documentation](image_processing_seggpt.py_docs.md)

### `transformers.models.vit.image_processing_vit.ViTImageProcessor.resize`

Occurrences: 1

Context: ...ette, data_format=data_format)      # Copied from transformers.models.vit.image_processing_vit.ViTImageProcessor.resize with PILImageResampling.BILINEAR->PILImageResampl...

[View in documentation](image_processing_seggpt.py_docs.md)

### `typing`

Occurrences: 1

Context: ...se. """Image processor class for SegGPT."""  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](image_processing_seggpt.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images, ) from ...utils import TensorType, is_torch_avai...

[View in documentation](image_processing_seggpt.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...nd is_scaled_image(images[0]):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_seggpt.py_docs.md)

