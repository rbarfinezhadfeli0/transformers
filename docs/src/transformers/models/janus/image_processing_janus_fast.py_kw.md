# Keywords: image_processing_janus_fast.py

**File**: `src/transformers/models/janus/image_processing_janus_fast.py`
**Keywords extracted**: 64

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... from ...image_processing_utils_fast import (     BaseImageProcessorFast,     group_images_by_shape,     reorder_images, )...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `BatchFeature`

Occurrences: 4

Context: ...ional as F  from ...image_processing_utils import BatchFeature from ...image_processing_utils_fast import (     ...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...coding=utf-8 # Copyright 2025 Deepseek AI and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ... (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_STD,     ImageInput,     PILImageResampling,     SizeDict, ) from ......

[View in documentation](image_processing_janus_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 2

Context: ...min_size: int,         interpolation: Optional["F.InterpolationMode"] = None,         antialias: bool = True,        ...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `JanusImageProcessorFast`

Occurrences: 2

Context: ...JanusImageProcessorKwargs   @auto_docstring class JanusImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `JanusImageProcessorKwargs`

Occurrences: 3

Context: ..._docstring, ) from .image_processing_janus import JanusImageProcessorKwargs   @auto_docstring class JanusImageProcessorFast(B...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `Optional`

Occurrences: 13

Context: ...mitations under the License.   from typing import Optional, Union  import torch from torchvision.transforms....

[View in documentation](image_processing_janus_fast.py_docs.md)

### `SizeDict`

Occurrences: 4

Context: ..._STD,     ImageInput,     PILImageResampling,     SizeDict, ) from ...processing_utils import Unpack from .....

[View in documentation](image_processing_janus_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...ng_utils import Unpack from ...utils import (     TensorType,     auto_docstring, ) from .image_processing_jan...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...,     SizeDict, ) from ...processing_utils import Unpack from ...utils import (     TensorType,     auto_d...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...e or size.height != size.width:             raise ValueError(                 f"Output height and width must b...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...valid_kwargs = JanusImageProcessorKwargs      def __init__(self, **kwargs: Unpack[JanusImageProcessorKwargs]...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...] = images          return padded_images      def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...Unpack from ...utils import (     TensorType,     auto_docstring, ) from .image_processing_janus import JanusImage...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `background_color`

Occurrences: 15

Context: ... if kwargs.get("image_mean") is None:             background_color = (127, 127, 127)         else:             backg...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...:]         num_channels = images.shape[1]         batch_size = images.shape[0]          if height == width:   ...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `disable_grouping`

Occurrences: 5

Context: ...std: Optional[Union[float, list[float]]],         disable_grouping: Optional[bool],         return_tensors: Optional...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `do_normalize`

Occurrences: 11

Context: ...14     do_resize = True     do_rescale = True     do_normalize = True     do_pad = True     valid_kwargs = Janus...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `do_pad`

Occurrences: 4

Context: ...    do_rescale = True     do_normalize = True     do_pad = True     valid_kwargs = JanusImageProcessorKwar...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `do_rescale`

Occurrences: 12

Context: ...: 384}     min_size = 14     do_resize = True     do_rescale = True     do_normalize = True     do_pad = True ...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `do_resize`

Occurrences: 5

Context: ...height": 384, "width": 384}     min_size = 14     do_resize = True     do_rescale = True     do_normalize = T...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `functional`

Occurrences: 1

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils import Batch...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 3

Context: ...ils_fast import (     BaseImageProcessorFast,     group_images_by_shape,     reorder_images, ) from ...image_utils import...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `grouped_images`

Occurrences: 4

Context: ...Group images by size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 4

Context: ...size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `image_mean`

Occurrences: 14

Context: ...t):     resample = PILImageResampling.BICUBIC     image_mean = OPENAI_CLIP_MEAN     image_std = OPENAI_CLIP_ST...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `image_processing_janus`

Occurrences: 1

Context: ...ort (     TensorType,     auto_docstring, ) from .image_processing_janus import JanusImageProcessorKwargs   @auto_docstrin...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils import BatchFeature from ...image_processing_util...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_processing_utils_fast import (     BaseImageProcessorFast,     group_im...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `image_std`

Occurrences: 13

Context: ...ing.BICUBIC     image_mean = OPENAI_CLIP_MEAN     image_std = OPENAI_CLIP_STD     size = {"height": 384, "wid...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...up_images_by_shape,     reorder_images, ) from ...image_utils import (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_ST...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `max_dim`

Occurrences: 5

Context: ...ight == width:             return images          max_dim = max(height, width)          # Ensure background...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `max_size`

Occurrences: 2

Context: ...         height, width = image.shape[-2:]         max_size = max(height, width)          delta = size / max_...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `min_size`

Occurrences: 7

Context: ..._STD     size = {"height": 384, "width": 384}     min_size = 14     do_resize = True     do_rescale = True  ...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...        height, width = images.shape[-2:]         num_channels = images.shape[1]         batch_size = images.sha...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `output_size_nonpadded`

Occurrences: 2

Context: ... is scaled according to the aspect ratio.         output_size_nonpadded = SizeDict(             height=max(int(height * d...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `pad_to_square`

Occurrences: 2

Context: ...tion=interpolation, antialias=antialias)      def pad_to_square(         self,         images: "torch.Tensor",   ...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `padded_images`

Occurrences: 5

Context: ...ch the number of channels"             )          padded_images = torch.zeros(             (batch_size, num_chann...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ...cessed_images          return BatchFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors) ...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `postprocess`

Occurrences: 1

Context: ...sed_images}, tensor_type=return_tensors)      def postprocess(         self,         images: ImageInput,       ...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `processed_images`

Occurrences: 5

Context: ...d_images_grouped[shape] = stacked_images          processed_images = reorder_images(processed_images_grouped, groupe...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         processed_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...,     PILImageResampling,     SizeDict, ) from ...processing_utils import Unpack from ...utils import (     TensorTy...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `reorder_images`

Occurrences: 3

Context: ...mageProcessorFast,     group_images_by_shape,     reorder_images, ) from ...image_utils import (     OPENAI_CLIP_M...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...e and normalize             stacked_images = self.rescale_and_normalize(                 stacked_images, do_rescale, resc...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `rescale_factor`

Occurrences: 10

Context: ...polationMode"],         do_rescale: bool,         rescale_factor: float,         do_normalize: bool,         image...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `resize`

Occurrences: 4

Context: ...ckground_color = tuple(background_color)      def resize(         self,         image: "torch.Tensor",    ...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `resized_images`

Occurrences: 2

Context: ...ed_images_grouped[shape] = stacked_images         resized_images = reorder_images(resized_images_grouped, grouped_...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `resized_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         resized_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `return_tensors`

Occurrences: 11

Context: ...        disable_grouping: Optional[bool],         return_tensors: Optional[Union[str, TensorType]],         do_pad...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `stacked_images`

Occurrences: 10

Context: ...   resized_images_grouped = {}         for shape, stacked_images in grouped_images.items():             if do_resi...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `tensor_type`

Occurrences: 2

Context: ...hFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors)      def postprocess(         sel...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `to_pil_image`

Occurrences: 1

Context: ...ors == "PIL.Image.Image":             images = [F.to_pil_image(image) for image in images]          data = {"pix...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `torch`

Occurrences: 12

Context: ...nse.   from typing import Optional, Union  import torch from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ... typing import Optional, Union  import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...sions and # limitations under the License.   from typing import Optional, Union  import torch from torchvi...

[View in documentation](image_processing_janus_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...rue     do_normalize = True     do_pad = True     valid_kwargs = JanusImageProcessorKwargs      def __init__(sel...

[View in documentation](image_processing_janus_fast.py_docs.md)

