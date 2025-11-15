# Keywords: image_processing_zoedepth_fast.py

**File**: `src/transformers/models/zoedepth/image_processing_zoedepth_fast.py`
**Keywords extracted**: 89

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... from ...image_processing_utils_fast import (     BaseImageProcessorFast,     group_images_by_shape,     reorder_images, )...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `BatchFeature`

Occurrences: 4

Context: ...as F  from ...image_processing_utils import (     BatchFeature, ) from ...image_processing_utils_fast import (  ...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `ChannelDimension`

Occurrences: 3

Context: ...NET_STANDARD_MEAN,     IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     Size...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ... IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     SizeDict,     get_im...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 6

Context: ...e_of: int = 1,         interpolation: Optional["F.InterpolationMode"] = None,     ) -> "torch.Tensor":         """   ...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions and depth PIL images.         Only supports PyTorch.          Args:             outputs ([`ZoeDepthDe...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `SizeDict`

Occurrences: 3

Context: ...sion,     ImageInput,     PILImageResampling,     SizeDict,     get_image_size, ) from ...processing_utils i...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `TensorType`

Occurrences: 8

Context: ...ng_utils import Unpack from ...utils import (     TensorType,     auto_docstring,     logging,     requires_ba...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...get_image_size, ) from ...processing_utils import Unpack from ...utils import (     TensorType,     auto_d...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ... size.height or not size.width:             raise ValueError(f"The size dictionary must contain the keys 'heig...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `ZoeDepth`

Occurrences: 3

Context: ...er the License. """Fast Image processor class for ZoeDepth."""  from typing import (     Optional,     Union...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `ZoeDepthDepthEstimatorOutput`

Occurrences: 6

Context: ..._output_image_size from .modeling_zoedepth import ZoeDepthDepthEstimatorOutput   logger = logging.get_logger(__name__)   @auto_d...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `ZoeDepthImageProcessorFast`

Occurrences: 2

Context: ...ging.get_logger(__name__)   @auto_docstring class ZoeDepthImageProcessorFast(BaseImageProcessorFast):     do_pad = True     do...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `ZoeDepthImageProcessorKwargs`

Occurrences: 4

Context: ...ackends, ) from .image_processing_zoedepth import ZoeDepthImageProcessorKwargs, get_resize_output_image_size from .modeling_zoed...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...id_kwargs = ZoeDepthImageProcessorKwargs      def __init__(self, **kwargs: Unpack[ZoeDepthImageProcessorKwar...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `_pad_images`

Occurrences: 2

Context: ...        )          return resized_images      def _pad_images(         self,         images: "torch.Tensor",   ...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...th, pad_height), padding_mode="reflect")      def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...t(height), int(width)), mode=interpolation.value, align_corners=True         )          return resized_images    ...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...Unpack from ...utils import (     TensorType,     auto_docstring,     logging,     requires_backends, ) from .imag...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...`, *optional*):                 Tensor of shape `(batch_size, 2)` or list of tuples (`tuple[int, int]`) contai...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `channel_dim`

Occurrences: 1

Context: ...""         height, width = get_image_size(images, channel_dim=ChannelDimension.FIRST)          pad_height = int...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `depth_model`

Occurrences: 1

Context: ...45458569e24f50250ef1ed08c015f17a7/zoedepth/models/depth_model.py#L57)         # for the original implementation...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `disable_grouping`

Occurrences: 3

Context: ...std: Optional[Union[float, list[float]]],         disable_grouping: Optional[bool],         return_tensors: Optional...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...ast):     do_pad = True     do_rescale = True     do_normalize = True     image_mean = IMAGENET_STANDARD_MEAN   ...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `do_pad`

Occurrences: 4

Context: ...thImageProcessorFast(BaseImageProcessorFast):     do_pad = True     do_rescale = True     do_normalize = T...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `do_remove_padding`

Occurrences: 8

Context: ...epthDepthEstimatorOutput", None]] = None,         do_remove_padding: Optional[Union[bool, None]] = None,     ) -> lis...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...st(BaseImageProcessorFast):     do_pad = True     do_rescale = True     do_normalize = True     image_mean = I...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `do_resize`

Occurrences: 3

Context: ...RD_MEAN     image_std = IMAGENET_STANDARD_STD     do_resize = True     size = {"height": 384, "width": 512}  ...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `ensure_multiple_of`

Occurrences: 7

Context: ...ampling.BILINEAR     keep_aspect_ratio = True     ensure_multiple_of = 1 / 32     valid_kwargs = ZoeDepthImageProcesso...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `flipped`

Occurrences: 1

Context: ...*):                 Raw outputs of the model from flipped input (averaged out in the end).             do_r...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `functional`

Occurrences: 2

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils import (    ...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `get_image_size`

Occurrences: 2

Context: ...eInput,     PILImageResampling,     SizeDict,     get_image_size, ) from ...processing_utils import Unpack from .....

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...t ZoeDepthDepthEstimatorOutput   logger = logging.get_logger(__name__)   @auto_docstring class ZoeDepthImagePr...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 2

Context: ...ing_zoedepth import ZoeDepthImageProcessorKwargs, get_resize_output_image_size from .modeling_zoedepth import ZoeDepthDepthEstim...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 2

Context: ...ils_fast import (     BaseImageProcessorFast,     group_images_by_shape,     reorder_images, ) from ...image_utils import...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `grouped_images`

Occurrences: 2

Context: ...Group images by size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 2

Context: ...size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...    do_rescale = True     do_normalize = True     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils import (     BatchFeature, ) from ...image_proces...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...essing_utils import (     BatchFeature, ) from ...image_processing_utils_fast import (     BaseImageProcessorFast,     group_im...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `image_processing_zoedepth`

Occurrences: 1

Context: ...ring,     logging,     requires_backends, ) from .image_processing_zoedepth import ZoeDepthImageProcessorKwargs, get_resize_o...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `image_std`

Occurrences: 3

Context: ... True     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET_STANDARD_STD     do_resize = True     ...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...up_images_by_shape,     reorder_images, ) from ...image_utils import (     IMAGENET_STANDARD_MEAN,     IMAGENET...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `img_h`

Occurrences: 1

Context: ... map         # The padding length is `int(np.sqrt(img_h/2) * fh)` for the height and similar for the widt...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `input_data_format`

Occurrences: 1

Context: ...         multiple=ensure_multiple_of,             input_data_format=ChannelDimension.FIRST,         )         height,...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `keep_aspect_ratio`

Occurrences: 8

Context: ...2}     resample = PILImageResampling.BILINEAR     keep_aspect_ratio = True     ensure_multiple_of = 1 / 32     valid_...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `modeling_zoedepth`

Occurrences: 1

Context: ...ocessorKwargs, get_resize_output_image_size from .modeling_zoedepth import ZoeDepthDepthEstimatorOutput   logger = lo...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...yping import (     Optional,     Union, )  import numpy as np import torch from torchvision.transforms.v2...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `output_size`

Occurrences: 3

Context: ...e keys 'height' and 'width'. Got {size}")         output_size = get_resize_output_image_size(             image...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `outputs_flipped`

Occurrences: 7

Context: ...pe, list[tuple[int, int]], None]] = None,         outputs_flipped: Optional[Union["ZoeDepthDepthEstimatorOutput", N...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `pad_h`

Occurrences: 6

Context: ...      if source_size is not None:                 pad_h = pad_w = 0                  if do_remove_padding...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `pad_height`

Occurrences: 2

Context: ...ges, channel_dim=ChannelDimension.FIRST)          pad_height = int(np.sqrt(height / 2) * 3)         pad_width ...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `pad_w`

Occurrences: 6

Context: ... source_size is not None:                 pad_h = pad_w = 0                  if do_remove_padding:       ...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `pad_width`

Occurrences: 2

Context: ...pad_height = int(np.sqrt(height / 2) * 3)         pad_width = int(np.sqrt(width / 2) * 3)          return F.p...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `padding_factor_h`

Occurrences: 2

Context: ...he final depth image and depth prediction         padding_factor_h = padding_factor_w = 3          results = []     ...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `padding_factor_w`

Occurrences: 2

Context: ...e and depth prediction         padding_factor_h = padding_factor_w = 3          results = []         target_sizes = ...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `padding_mode`

Occurrences: 1

Context: ...rn F.pad(images, padding=(pad_width, pad_height), padding_mode="reflect")      def _preprocess(         self,   ...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...esized_images          return BatchFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors) ...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `post_process_depth_estimation`

Occurrences: 1

Context: ...sed_images}, tensor_type=return_tensors)      def post_process_depth_estimation(         self,         outputs: "ZoeDepthDepthEst...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `post_processing`

Occurrences: 1

Context: ... depth map, so we need remove this padding during post_processing. The                 parameter exists here in cas...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `predicted_depth`

Occurrences: 15

Context: ...        requires_backends(self, "torch")          predicted_depth = outputs.predicted_depth          if (outputs_fl...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `preprocess`

Occurrences: 2

Context: ...).__init__(**kwargs)      @auto_docstring     def preprocess(         self,         images: ImageInput,       ...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `processed_images`

Occurrences: 2

Context: ...ed_images_grouped, grouped_images_index)          processed_images = torch.stack(resized_images, dim=0) if return_te...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ling,     SizeDict,     get_image_size, ) from ...processing_utils import Unpack from ...utils import (     TensorTy...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `reorder_images`

Occurrences: 2

Context: ...mageProcessorFast,     group_images_by_shape,     reorder_images, ) from ...image_utils import (     IMAGENET_STAN...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ... TensorType,     auto_docstring,     logging,     requires_backends, ) from .image_processing_zoedepth import ZoeDept...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...  do_pad: bool,         do_rescale: bool,         rescale_factor: Optional[float],         do_normalize: bool,    ...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `resize`

Occurrences: 5

Context: ...urn super().preprocess(images, **kwargs)      def resize(         self,         images: "torch.Tensor",   ...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `resized_images`

Occurrences: 5

Context: ...   )         height, width = output_size          resized_images = torch.nn.functional.interpolate(             im...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `resized_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         resized_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...        disable_grouping: Optional[bool],         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `source_size`

Occurrences: 6

Context: ...else source_sizes         for depth, target_size, source_size in zip(predicted_depth, target_sizes, source_size...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `source_sizes`

Occurrences: 10

Context: ... outputs: "ZoeDepthDepthEstimatorOutput",         source_sizes: Optional[Union[TensorType, list[tuple[int, int]]...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `stacked_images`

Occurrences: 10

Context: ...   resized_images_grouped = {}         for shape, stacked_images in grouped_images.items():             if do_resc...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `target_size`

Occurrences: 6

Context: ...izes is None else source_sizes         for depth, target_size, source_size in zip(predicted_depth, target_sizes...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `target_sizes`

Occurrences: 8

Context: ...pe, list[tuple[int, int]], None]] = None,         target_sizes: Optional[Union[TensorType, list[tuple[int, int]]...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...hFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors)      def post_process_depth_estim...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `torch`

Occurrences: 11

Context: ...Optional,     Union, )  import numpy as np import torch from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ...   Union, )  import numpy as np import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...Fast Image processor class for ZoeDepth."""  from typing import (     Optional,     Union, )  import numpy...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ..._ratio = True     ensure_multiple_of = 1 / 32     valid_kwargs = ZoeDepthImageProcessorKwargs      def __init__(...

[View in documentation](image_processing_zoedepth_fast.py_docs.md)

