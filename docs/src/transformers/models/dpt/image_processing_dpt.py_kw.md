# Keywords: image_processing_dpt.py

**File**: `src/transformers/models/dpt/image_processing_dpt.py`
**Keywords extracted**: 121

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transf...

[View in documentation](image_processing_dpt.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import pa...

[View in documentation](image_processing_dpt.py_docs.md)

### `BeitImageProcessor`

Occurrences: 3

Context: ...om transformers.models.beit.image_processing_beit.BeitImageProcessor.reduce_label     def reduce_label(self, label: Im...

[View in documentation](image_processing_dpt.py_docs.md)

### `ChannelDimension`

Occurrences: 32

Context: ...NET_STANDARD_MEAN,     IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     get_...

[View in documentation](image_processing_dpt.py_docs.md)

### `DPTImageProcessor`

Occurrences: 2

Context: ...ew_width)   @requires(backends=("vision",)) class DPTImageProcessor(BaseImageProcessor):     r"""     Constructs a DP...

[View in documentation](image_processing_dpt.py_docs.md)

### `DPTImageProcessorKwargs`

Occurrences: 2

Context: ...L   logger = logging.get_logger(__name__)   class DPTImageProcessorKwargs(ImagesKwargs, total=False):     """     ensure_mu...

[View in documentation](image_processing_dpt.py_docs.md)

### `DepthEstimatorOutput`

Occurrences: 4

Context: ...YPE_CHECKING:     from ...modeling_outputs import DepthEstimatorOutput  import numpy as np  from ...image_processing_uti...

[View in documentation](image_processing_dpt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_dpt.py_docs.md)

### `ImageInput`

Occurrences: 9

Context: ... IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     get_image_size,     ...

[View in documentation](image_processing_dpt.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...cess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import (     TensorType,     filter...

[View in documentation](image_processing_dpt.py_docs.md)

### `Iterable`

Occurrences: 2

Context: ... DPT."""  import math from collections.abc import Iterable from typing import TYPE_CHECKING, Optional, Union...

[View in documentation](image_processing_dpt.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions and depth PIL images.         Only supports PyTorch.          Args:             outputs ([`DepthEstim...

[View in documentation](image_processing_dpt.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...ollections.abc import Iterable from typing import TYPE_CHECKING, Optional, Union  from ...utils.import_utils impo...

[View in documentation](image_processing_dpt.py_docs.md)

### `TensorType`

Occurrences: 9

Context: ...ls import ImagesKwargs from ...utils import (     TensorType,     filter_out_non_signature_kwargs,     is_visi...

[View in documentation](image_processing_dpt.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...in size or "width" not in size:             raise ValueError(f"The size dictionary must contain the keys 'heig...

[View in documentation](image_processing_dpt.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...els.beit.image_processing_beit.BeitImageProcessor.__call__     def __call__(self, images, segmentation_maps=...

[View in documentation](image_processing_dpt.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...  valid_kwargs = DPTImageProcessorKwargs      def __init__(         self,         do_resize: bool = True,   ...

[View in documentation](image_processing_dpt.py_docs.md)

### `_get_pad`

Occurrences: 3

Context: ... (height, width) format.         """          def _get_pad(size, size_divisor):             new_size = math....

[View in documentation](image_processing_dpt.py_docs.md)

### `_preprocess`

Occurrences: 3

Context: ...label == 254] = 255         return label      def _preprocess(         self,         image: ImageInput,        ...

[View in documentation](image_processing_dpt.py_docs.md)

### `_preprocess_image`

Occurrences: 2

Context: ...input_data_format)          return image      def _preprocess_image(         self,         image: ImageInput,        ...

[View in documentation](image_processing_dpt.py_docs.md)

### `_preprocess_segmentation_map`

Occurrences: 2

Context: ...=input_data_format)         return image      def _preprocess_segmentation_map(         self,         segmentation_map: ImageInp...

[View in documentation](image_processing_dpt.py_docs.md)

### `added_dimension`

Occurrences: 3

Context: ...ion_map = segmentation_map[None, ...]             added_dimension = True             input_data_format = ChannelDim...

[View in documentation](image_processing_dpt.py_docs.md)

### `align_corners`

Occurrences: 2

Context: ...(dim=0), size=target_sizes[idx], mode="bilinear", align_corners=False                 )                 semantic_...

[View in documentation](image_processing_dpt.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...           target_sizes (`list[Tuple]` of length `batch_size`, *optional*):                 List of tuples cor...

[View in documentation](image_processing_dpt.py_docs.md)

### `channels_first`

Occurrences: 3

Context: ... output image. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_dpt.py_docs.md)

### `channels_last`

Occurrences: 3

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_dpt.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...age processor class for DPT."""  import math from collections.abc import Iterable from typing import TYPE_CHECKING,...

[View in documentation](image_processing_dpt.py_docs.md)

### `constrain_to_multiple_of`

Occurrences: 3

Context: ...Dimension]] = None, ) -> tuple[int, int]:     def constrain_to_multiple_of(val, multiple, min_val=0, max_val=None):         ...

[View in documentation](image_processing_dpt.py_docs.md)

### `data_format`

Occurrences: 15

Context: ...eResampling = PILImageResampling.BICUBIC,         data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_dpt.py_docs.md)

### `do_normalize`

Occurrences: 22

Context: ...dden by `rescale_factor` in `preprocess`.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_dpt.py_docs.md)

### `do_pad`

Occurrences: 17

Context: ...td` parameter in the `preprocess` method.         do_pad (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](image_processing_dpt.py_docs.md)

### `do_reduce_labels`

Occurrences: 23

Context: ...idden by `keep_aspect_ratio` in `preprocess`.     do_reduce_labels (`bool`, *optional*, defaults to `self.do_reduce_...

[View in documentation](image_processing_dpt.py_docs.md)

### `do_rescale`

Occurrences: 26

Context: ... by `ensure_multiple_of` in `preprocess`.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_dpt.py_docs.md)

### `do_resize`

Occurrences: 29

Context: ...f (`int`, *optional*, defaults to 1):         If `do_resize` is `True`, the image is resized to a size that i...

[View in documentation](image_processing_dpt.py_docs.md)

### `ensure_multiple_of`

Occurrences: 33

Context: ...sorKwargs(ImagesKwargs, total=False):     """     ensure_multiple_of (`int`, *optional*, defaults to 1):         If `d...

[View in documentation](image_processing_dpt.py_docs.md)

### `expected_ndims`

Occurrences: 1

Context: ...aps = make_flat_list_of_images(segmentation_maps, expected_ndims=2)          if not valid_images(images):         ...

[View in documentation](image_processing_dpt.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 2

Context: ...Kwargs from ...utils import (     TensorType,     filter_out_non_signature_kwargs,     is_vision_available,     logging,     requir...

[View in documentation](image_processing_dpt.py_docs.md)

### `get_image_size`

Occurrences: 3

Context: ...sion,     ImageInput,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scale...

[View in documentation](image_processing_dpt.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...on_available():     import PIL   logger = logging.get_logger(__name__)   class DPTImageProcessorKwargs(ImagesK...

[View in documentation](image_processing_dpt.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 2

Context: ...pect_ratio: bool     do_reduce_labels: bool   def get_resize_output_image_size(     input_image: np.ndarray,     output_size: Un...

[View in documentation](image_processing_dpt.py_docs.md)

### `get_size_dict`

Occurrences: 4

Context: ...ng_utils import BaseImageProcessor, BatchFeature, get_size_dict from ...image_transforms import pad, resize, to_c...

[View in documentation](image_processing_dpt.py_docs.md)

### `image_mean`

Occurrences: 22

Context: ...r in the `preprocess`             method.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_dpt.py_docs.md)

### `image_processing_beit`

Occurrences: 3

Context: ...rmat)      # Copied from transformers.models.beit.image_processing_beit.BeitImageProcessor.reduce_label     def reduce_la...

[View in documentation](image_processing_dpt.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...DepthEstimatorOutput  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature, get_size...

[View in documentation](image_processing_dpt.py_docs.md)

### `image_std`

Occurrences: 22

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](image_processing_dpt.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ageProcessor, BatchFeature, get_size_dict from ...image_transforms import pad, resize, to_channel_dimension_format f...

[View in documentation](image_processing_dpt.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ... pad, resize, to_channel_dimension_format from ...image_utils import (     IMAGENET_STANDARD_MEAN,     IMAGENET...

[View in documentation](image_processing_dpt.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...ort TYPE_CHECKING, Optional, Union  from ...utils.import_utils import requires   if TYPE_CHECKING:     from ...m...

[View in documentation](image_processing_dpt.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 4

Context: ...,     PILImageResampling,     get_image_size,     infer_channel_dimension_format,     is_scaled_image,     is_torch_available,    ...

[View in documentation](image_processing_dpt.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...= to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format)         return image      def ...

[View in documentation](image_processing_dpt.py_docs.md)

### `input_data_format`

Occurrences: 40

Context: ...  keep_aspect_ratio: bool,     multiple: int,     input_data_format: Optional[Union[str, ChannelDimension]] = None, )...

[View in documentation](image_processing_dpt.py_docs.md)

### `input_height`

Occurrences: 3

Context: ...sinstance(output_size, int) else output_size      input_height, input_width = get_image_size(input_image, input_...

[View in documentation](image_processing_dpt.py_docs.md)

### `input_image`

Occurrences: 2

Context: ...els: bool   def get_resize_output_image_size(     input_image: np.ndarray,     output_size: Union[int, Iterable...

[View in documentation](image_processing_dpt.py_docs.md)

### `input_width`

Occurrences: 3

Context: ...ut_size, int) else output_size      input_height, input_width = get_image_size(input_image, input_data_format) ...

[View in documentation](image_processing_dpt.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...age_size,     infer_channel_dimension_format,     is_scaled_image,     is_torch_available,     is_torch_tensor,    ...

[View in documentation](image_processing_dpt.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...hannel_dimension_format,     is_scaled_image,     is_torch_available,     is_torch_tensor,     make_flat_list_of_image...

[View in documentation](image_processing_dpt.py_docs.md)

### `is_torch_tensor`

Occurrences: 2

Context: ...     is_scaled_image,     is_torch_available,     is_torch_tensor,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_dpt.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...sorType,     filter_out_non_signature_kwargs,     is_vision_available,     logging,     requires_backends, )   if is_to...

[View in documentation](image_processing_dpt.py_docs.md)

### `keep_aspect_ratio`

Occurrences: 36

Context: ...     by `ensure_multiple_of` in `preprocess`.     keep_aspect_ratio (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](image_processing_dpt.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 3

Context: ...     is_torch_available,     is_torch_tensor,     make_flat_list_of_images,     to_numpy_array,     valid_images,     valida...

[View in documentation](image_processing_dpt.py_docs.md)

### `math`

Occurrences: 4

Context: ...nse. """Image processor class for DPT."""  import math from collections.abc import Iterable from typing ...

[View in documentation](image_processing_dpt.py_docs.md)

### `max_val`

Occurrences: 3

Context: ...onstrain_to_multiple_of(val, multiple, min_val=0, max_val=None):         x = round(val / multiple) * multip...

[View in documentation](image_processing_dpt.py_docs.md)

### `min_val`

Occurrences: 2

Context: ...:     def constrain_to_multiple_of(val, multiple, min_val=0, max_val=None):         x = round(val / multipl...

[View in documentation](image_processing_dpt.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...the             `preprocess` method.     """      model_input_names = ["pixel_values"]     valid_kwargs = DPTImagePro...

[View in documentation](image_processing_dpt.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...s import requires   if TYPE_CHECKING:     from ...modeling_outputs import DepthEstimatorOutput  import numpy as np  ...

[View in documentation](image_processing_dpt.py_docs.md)

### `new_height`

Occurrences: 2

Context: ...eight             scale_width = scale_height      new_height = constrain_to_multiple_of(scale_height * input_h...

[View in documentation](image_processing_dpt.py_docs.md)

### `new_size`

Occurrences: 2

Context: ...    def _get_pad(size, size_divisor):             new_size = math.ceil(size / size_divisor) * size_divisor  ...

[View in documentation](image_processing_dpt.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...ale_height * input_height, multiple=multiple)     new_width = constrain_to_multiple_of(scale_width * input_wi...

[View in documentation](image_processing_dpt.py_docs.md)

### `num_channels`

Occurrences: 9

Context: ...ls_first"` or `ChannelDimension.FIRST`: image in (num_channels, height, width) format.                 - `"chann...

[View in documentation](image_processing_dpt.py_docs.md)

### `numpy`

Occurrences: 5

Context: ...eling_outputs import DepthEstimatorOutput  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_dpt.py_docs.md)

### `output_height`

Occurrences: 2

Context: ...et_image_size(input_image, input_data_format)     output_height, output_width = output_size      # determine new ...

[View in documentation](image_processing_dpt.py_docs.md)

### `output_size`

Occurrences: 10

Context: ...tput_image_size(     input_image: np.ndarray,     output_size: Union[int, Iterable[int]],     keep_aspect_ratio...

[View in documentation](image_processing_dpt.py_docs.md)

### `output_width`

Occurrences: 2

Context: ...nput_image, input_data_format)     output_height, output_width = output_size      # determine new height and wid...

[View in documentation](image_processing_dpt.py_docs.md)

### `pad_image`

Occurrences: 2

Context: ..._format,             **kwargs,         )      def pad_image(         self,         image: np.ndarray,        ...

[View in documentation](image_processing_dpt.py_docs.md)

### `pad_size`

Occurrences: 3

Context: ...l(size / size_divisor) * size_divisor             pad_size = new_size - size             pad_size_left = pad...

[View in documentation](image_processing_dpt.py_docs.md)

### `pad_size_bottom`

Occurrences: 2

Context: ...t_pad(height, size_divisor)         pad_size_top, pad_size_bottom = _get_pad(width, size_divisor)          return p...

[View in documentation](image_processing_dpt.py_docs.md)

### `pad_size_left`

Occurrences: 5

Context: ...           pad_size = new_size - size             pad_size_left = pad_size // 2             pad_size_right = pad_...

[View in documentation](image_processing_dpt.py_docs.md)

### `pad_size_right`

Occurrences: 4

Context: ...        pad_size_left = pad_size // 2             pad_size_right = pad_size - pad_size_left             return pad...

[View in documentation](image_processing_dpt.py_docs.md)

### `pad_size_top`

Occurrences: 2

Context: ...ze_right = _get_pad(height, size_divisor)         pad_size_top, pad_size_bottom = _get_pad(width, size_divisor) ...

[View in documentation](image_processing_dpt.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...ocess` method.     """      model_input_names = ["pixel_values"]     valid_kwargs = DPTImageProcessorKwargs     ...

[View in documentation](image_processing_dpt.py_docs.md)

### `post_process_depth_estimation`

Occurrences: 1

Context: ...)]          return semantic_segmentation      def post_process_depth_estimation(         self,         outputs: "DepthEstimatorOu...

[View in documentation](image_processing_dpt.py_docs.md)

### `post_process_semantic_segmentation`

Occurrences: 2

Context: ...els.beit.image_processing_beit.BeitImageProcessor.post_process_semantic_segmentation with Beit->DPT     def post_process_semantic_segm...

[View in documentation](image_processing_dpt.py_docs.md)

### `predicted_depth`

Occurrences: 6

Context: ...        requires_backends(self, "torch")          predicted_depth = outputs.predicted_depth          if (target_siz...

[View in documentation](image_processing_dpt.py_docs.md)

### `preprocess`

Occurrences: 16

Context: ...be overridden         by `ensure_multiple_of` in `preprocess`.     keep_aspect_ratio (`bool`, *optional*, defa...

[View in documentation](image_processing_dpt.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ges,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs from ...utils import (     Te...

[View in documentation](image_processing_dpt.py_docs.md)

### `reduce_label`

Occurrences: 3

Context: ...els.beit.image_processing_beit.BeitImageProcessor.reduce_label     def reduce_label(self, label: ImageInput) -> ...

[View in documentation](image_processing_dpt.py_docs.md)

### `requires`

Occurrences: 2

Context: ...ptional, Union  from ...utils.import_utils import requires   if TYPE_CHECKING:     from ...modeling_outputs ...

[View in documentation](image_processing_dpt.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...kwargs,     is_vision_available,     logging,     requires_backends, )   if is_torch_available():     import torch  i...

[View in documentation](image_processing_dpt.py_docs.md)

### `rescale_factor`

Occurrences: 22

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by `do_rescale` in           ...

[View in documentation](image_processing_dpt.py_docs.md)

### `resize`

Occurrences: 7

Context: ...et_size_dict from ...image_transforms import pad, resize, to_channel_dimension_format from ...image_utils ...

[View in documentation](image_processing_dpt.py_docs.md)

### `resized_logits`

Occurrences: 2

Context: ...   for idx in range(len(logits)):                 resized_logits = torch.nn.functional.interpolate(               ...

[View in documentation](image_processing_dpt.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ... do_reduce_labels: Optional[bool] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_dpt.py_docs.md)

### `scale_height`

Occurrences: 5

Context: ...ut_size      # determine new height and width     scale_height = output_height / input_height     scale_width = ...

[View in documentation](image_processing_dpt.py_docs.md)

### `scale_width`

Occurrences: 5

Context: ...  scale_height = output_height / input_height     scale_width = output_width / input_width      if keep_aspect_...

[View in documentation](image_processing_dpt.py_docs.md)

### `segmentation_map`

Occurrences: 17

Context: ...reprocess_segmentation_map(         self,         segmentation_map: ImageInput,         do_resize: Optional[bool] = ...

[View in documentation](image_processing_dpt.py_docs.md)

### `segmentation_maps`

Occurrences: 12

Context: ...Processor.__call__     def __call__(self, images, segmentation_maps=None, **kwargs):         # Overrides the `__call_...

[View in documentation](image_processing_dpt.py_docs.md)

### `semantic_map`

Occurrences: 2

Context: ...n_corners=False                 )                 semantic_map = resized_logits[0].argmax(dim=0)                ...

[View in documentation](image_processing_dpt.py_docs.md)

### `semantic_segmentation`

Occurrences: 8

Context: ...ill not be resized.          Returns:             semantic_segmentation: `list[torch.Tensor]` of length `batch_size`, whe...

[View in documentation](image_processing_dpt.py_docs.md)

### `size_divisor`

Occurrences: 25

Context: ... by 255.     """      ensure_multiple_of: int     size_divisor: int     keep_aspect_ratio: bool     do_reduce_la...

[View in documentation](image_processing_dpt.py_docs.md)

### `such`

Occurrences: 6

Context: ...the image is resized to the largest possible size such that the aspect ratio is preserved. Can         b...

[View in documentation](image_processing_dpt.py_docs.md)

### `target_size`

Occurrences: 3

Context: ...izes is None else target_sizes         for depth, target_size in zip(predicted_depth, target_sizes):           ...

[View in documentation](image_processing_dpt.py_docs.md)

### `target_sizes`

Occurrences: 18

Context: ...post_process_semantic_segmentation(self, outputs, target_sizes: Optional[list[tuple]] = None):         """      ...

[View in documentation](image_processing_dpt.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...tion_maps          return BatchFeature(data=data, tensor_type=return_tensors)      # Copied from transformers.m...

[View in documentation](image_processing_dpt.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 2

Context: ...dict from ...image_transforms import pad, resize, to_channel_dimension_format from ...image_utils import (     IMAGENET_STANDAR...

[View in documentation](image_processing_dpt.py_docs.md)

### `to_numpy_array`

Occurrences: 4

Context: ...s_torch_tensor,     make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](image_processing_dpt.py_docs.md)

### `torch`

Occurrences: 8

Context: ...backends, )   if is_torch_available():     import torch  if is_vision_available():     import PIL   logge...

[View in documentation](image_processing_dpt.py_docs.md)

### `transformers.models.beit.image_processing_beit.BeitImageProcessor.__call__`

Occurrences: 1

Context: ...       return segmentation_map      # Copied from transformers.models.beit.image_processing_beit.BeitImageProcessor.__call__     def __call__(self, images, segmentation_maps=...

[View in documentation](image_processing_dpt.py_docs.md)

### `transformers.models.beit.image_processing_beit.BeitImageProcessor.post_process_semantic_segmentation`

Occurrences: 1

Context: ...a, tensor_type=return_tensors)      # Copied from transformers.models.beit.image_processing_beit.BeitImageProcessor.post_process_semantic_segmentation with Beit->DPT     def post_process_semantic_segm...

[View in documentation](image_processing_dpt.py_docs.md)

### `transformers.models.beit.image_processing_beit.BeitImageProcessor.reduce_label`

Occurrences: 1

Context: ...om)), data_format=data_format)      # Copied from transformers.models.beit.image_processing_beit.BeitImageProcessor.reduce_label     def reduce_label(self, label: ImageInput) -> ...

[View in documentation](image_processing_dpt.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt math from collections.abc import Iterable from typing import TYPE_CHECKING, Optional, Union  from ...ut...

[View in documentation](image_processing_dpt.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...pro...

[View in documentation](image_processing_dpt.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ..."""      model_input_names = ["pixel_values"]     valid_kwargs = DPTImageProcessorKwargs      def __init__(     ...

[View in documentation](image_processing_dpt.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...images,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_dpt.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...le and is_scaled_image(image):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](image_processing_dpt.py_docs.md)

