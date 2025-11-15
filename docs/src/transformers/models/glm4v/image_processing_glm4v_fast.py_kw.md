# Keywords: image_processing_glm4v_fast.py

**File**: `src/transformers/models/glm4v/image_processing_glm4v_fast.py`
**Keywords extracted**: 75

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... from ...image_processing_utils_fast import (     BaseImageProcessorFast,     group_images_by_shape,     reorder_images, )...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `BatchFeature`

Occurrences: 4

Context: ...as F  from ...image_processing_utils import (     BatchFeature, ) from ...image_processing_utils_fast import (  ...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `Glm4vImageProcessorFast`

Occurrences: 2

Context: ...ging.get_logger(__name__)   @auto_docstring class Glm4vImageProcessorFast(BaseImageProcessorFast):     do_resize = True    ...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `Glm4vImageProcessorKwargs`

Occurrences: 4

Context: ...   logging, ) from .image_processing_glm4v import Glm4vImageProcessorKwargs, smart_resize   logger = logging.get_logger(__nam...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...=utf-8 # Copyright 2025 The ZhipuAI Inc. team and HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ... (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_STD,     ImageInput,     PILImageResampling,     SizeDict, ) from ......

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 1

Context: ...ize: SizeDict,         interpolation: Optional["F.InterpolationMode"],         do_rescale: bool,         rescale_fact...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `Optional`

Occurrences: 7

Context: ...cessor class for GLM-4.1V."""  from typing import Optional, Union  import torch from torchvision.transforms....

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `SizeDict`

Occurrences: 4

Context: ..._STD,     ImageInput,     PILImageResampling,     SizeDict, ) from ...processing_utils import Unpack from .....

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...ng_utils import Unpack from ...utils import (     TensorType,     auto_docstring,     logging, ) from .image_p...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...,     SizeDict, ) from ...processing_utils import Unpack from ...utils import (     TensorType,     auto_d...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...edge", None) is None         ):             raise ValueError("size must contain 'shortest_edge' and 'longest_e...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...mes = ["pixel_values", "image_grid_thw"]      def __init__(self, **kwargs: Unpack[Glm4vImageProcessorKwargs]...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `_further_process_kwargs`

Occurrences: 2

Context: ...hortest_edge' and 'longest_edge' keys.")      def _further_process_kwargs(         self,         size: Optional[SizeDict] =...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...ther_process_kwargs(size=size, **kwargs)      def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...Unpack from ...utils import (     TensorType,     auto_docstring,     logging, ) from .image_processing_glm4v impo...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ...torch.cat([patches, repeats], dim=1)              batch_size, t_len, channel = patches.shape[:3]             g...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `disable_grouping`

Occurrences: 5

Context: ...patch_size: int,         merge_size: int,         disable_grouping: Optional[bool],         return_tensors: Optional...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `do_convert_rgb`

Occurrences: 1

Context: ...NAI_CLIP_MEAN     image_std = OPENAI_CLIP_STD     do_convert_rgb = True     patch_size = 14     temporal_patch_siz...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...edge": 28 * 28 * 15000}     do_rescale = True     do_normalize = True     image_mean = OPENAI_CLIP_MEAN     imag...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...: 112 * 112, "longest_edge": 28 * 28 * 15000}     do_rescale = True     do_normalize = True     image_mean = O...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `do_resize`

Occurrences: 3

Context: ...4vImageProcessorFast(BaseImageProcessorFast):     do_resize = True     resample = PILImageResampling.BICUBIC ...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `flatten_patches`

Occurrences: 2

Context: ...ermute(0, 1, 4, 7, 5, 8, 3, 2, 6, 9)              flatten_patches = patches.reshape(                 batch_size,   ...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `functional`

Occurrences: 1

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils import (    ...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...eProcessorKwargs, smart_resize   logger = logging.get_logger(__name__)   @auto_docstring class Glm4vImageProce...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `grid_h`

Occurrences: 4

Context: ...grid_t = t_len // temporal_patch_size             grid_h, grid_w = resized_height // patch_size, resized_w...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `grid_t`

Occurrences: 5

Context: ...e, t_len, channel = patches.shape[:3]             grid_t = t_len // temporal_patch_size             grid_h...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `grid_w`

Occurrences: 4

Context: ... t_len // temporal_patch_size             grid_h, grid_w = resized_height // patch_size, resized_width // ...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 3

Context: ...ils_fast import (     BaseImageProcessorFast,     group_images_by_shape,     reorder_images, ) from ...image_utils import...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `grouped_images`

Occurrences: 4

Context: ...d from `CLIPImageProcessor`.         """          grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 5

Context: ...eProcessor`.         """          grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `image_grid_thw`

Occurrences: 4

Context: ...rKwargs     model_input_names = ["pixel_values", "image_grid_thw"]      def __init__(self, **kwargs: Unpack[Glm4vI...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...    do_rescale = True     do_normalize = True     image_mean = OPENAI_CLIP_MEAN     image_std = OPENAI_CLIP_ST...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils import (     BatchFeature, ) from ...image_proces...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...essing_utils import (     BatchFeature, ) from ...image_processing_utils_fast import (     BaseImageProcessorFast,     group_im...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...lize = True     image_mean = OPENAI_CLIP_MEAN     image_std = OPENAI_CLIP_STD     do_convert_rgb = True     p...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...up_images_by_shape,     reorder_images, ) from ...image_utils import (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_ST...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `longest_edge`

Occurrences: 6

Context: ....BICUBIC     size = {"shortest_edge": 112 * 112, "longest_edge": 28 * 28 * 15000}     do_rescale = True     do_n...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `max_pixels`

Occurrences: 1

Context: ...in_pixels=size.shortest_edge,                     max_pixels=size.longest_edge,                 )             ...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `merge_size`

Occurrences: 7

Context: ...  patch_size = 14     temporal_patch_size = 2     merge_size = 2     valid_kwargs = Glm4vImageProcessorKwargs ...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `min_pixels`

Occurrences: 1

Context: ...ctor=patch_size * merge_size,                     min_pixels=size.shortest_edge,                     max_pixel...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...     valid_kwargs = Glm4vImageProcessorKwargs     model_input_names = ["pixel_values", "image_grid_thw"]      def __i...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `num_frames`

Occurrences: 1

Context: ...resized_width = smart_resize(                     num_frames=temporal_patch_size,                     height=h...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `patch_size`

Occurrences: 9

Context: ...d = OPENAI_CLIP_STD     do_convert_rgb = True     patch_size = 14     temporal_patch_size = 2     merge_size =...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ...m4vImageProcessorKwargs     model_input_names = ["pixel_values", "image_grid_thw"]      def __init__(self, **kwa...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `preprocess`

Occurrences: 3

Context: ...process an image or batch of images. Copy of the `preprocess` method from `CLIPImageProcessor`.         """   ...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `processed_grids`

Occurrences: 5

Context: ...ng)         processed_images_grouped = {}         processed_grids = {}          for shape, stacked_images in groupe...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `processed_images`

Occurrences: 2

Context: ... [[grid_t, grid_h, grid_w]] * batch_size          processed_images = reorder_images(processed_images_grouped, groupe...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         processed_images_grouped = {}         processed_grids = {}          for sh...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...,     PILImageResampling,     SizeDict, ) from ...processing_utils import Unpack from ...utils import (     TensorTy...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `reorder_images`

Occurrences: 4

Context: ...mageProcessorFast,     group_images_by_shape,     reorder_images, ) from ...image_utils import (     OPENAI_CLIP_M...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...ked_images.shape[-2:]              patches = self.rescale_and_normalize(                 stacked_images, do_rescale, resc...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...polationMode"],         do_rescale: bool,         rescale_factor: float,         do_normalize: bool,         image...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `resized_height`

Occurrences: 4

Context: ...pe[-2:]             if do_resize:                 resized_height, resized_width = smart_resize(                   ...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `resized_images`

Occurrences: 2

Context: ...d_images_grouped[shape] = stacked_images          resized_images = reorder_images(resized_images_grouped, grouped_...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `resized_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         resized_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `resized_width`

Occurrences: 4

Context: ...    if do_resize:                 resized_height, resized_width = smart_resize(                     num_frames=te...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...        disable_grouping: Optional[bool],         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `shortest_edge`

Occurrences: 6

Context: ...esample = PILImageResampling.BICUBIC     size = {"shortest_edge": 112 * 112, "longest_edge": 28 * 28 * 15000}    ...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `smart_resize`

Occurrences: 2

Context: ...rocessing_glm4v import Glm4vImageProcessorKwargs, smart_resize   logger = logging.get_logger(__name__)   @auto_d...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `stacked_images`

Occurrences: 8

Context: ...   resized_images_grouped = {}         for shape, stacked_images in grouped_images.items():             height, wi...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `t_len`

Occurrences: 2

Context: ...atches, repeats], dim=1)              batch_size, t_len, channel = patches.shape[:3]             grid_t =...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `temporal_factor`

Occurrences: 1

Context: ...                 width=width,                     temporal_factor=temporal_patch_size,                     factor=p...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `temporal_patch_size`

Occurrences: 10

Context: ...    do_convert_rgb = True     patch_size = 14     temporal_patch_size = 2     merge_size = 2     valid_kwargs = Glm4vIm...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ... pixel_values, "image_grid_thw": image_grid_thw}, tensor_type=return_tensors         )      @auto_docstring    ...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `torch`

Occurrences: 5

Context: ...V."""  from typing import Optional, Union  import torch from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ... typing import Optional, Union  import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...Fast Image processor class for GLM-4.1V."""  from typing import Optional, Union  import torch from torchvi...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...   temporal_patch_size = 2     merge_size = 2     valid_kwargs = Glm4vImageProcessorKwargs     model_input_names...

[View in documentation](image_processing_glm4v_fast.py_docs.md)

