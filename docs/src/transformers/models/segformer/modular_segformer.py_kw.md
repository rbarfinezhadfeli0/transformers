# Keywords: modular_segformer.py

**File**: `src/transformers/models/segformer/modular_segformer.py`
**Keywords extracted**: 64

---

## Keyword Index

### `BatchFeature`

Occurrences: 4

Context: ...cessorFast  from ...image_processing_utils import BatchFeature from ...image_processing_utils_fast import (     ...

[View in documentation](modular_segformer.py_docs.md)

### `BeitImageProcessorFast`

Occurrences: 2

Context: ...ers.models.beit.image_processing_beit_fast import BeitImageProcessorFast  from ...image_processing_utils import BatchFeatu...

[View in documentation](modular_segformer.py_docs.md)

### `ChannelDimension`

Occurrences: 3

Context: ...GENET_DEFAULT_MEAN,     IMAGENET_DEFAULT_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     Size...

[View in documentation](modular_segformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_segformer.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ...  IMAGENET_DEFAULT_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     SizeDict, ) from ......

[View in documentation](modular_segformer.py_docs.md)

### `InterpolationMode`

Occurrences: 2

Context: ... BILINEAR.                     "interpolation": F.InterpolationMode.NEAREST_EXACT,                 }             )   ...

[View in documentation](modular_segformer.py_docs.md)

### `Optional`

Occurrences: 5

Context: ...essor class for Segformer."""  from typing import Optional, Union  import torch from torchvision.transforms....

[View in documentation](modular_segformer.py_docs.md)

### `SegformerImageProcessorFast`

Occurrences: 2

Context: ...rmer import SegformerImageProcessorKwargs   class SegformerImageProcessorFast(BeitImageProcessorFast):     resample = PILImageR...

[View in documentation](modular_segformer.py_docs.md)

### `SegformerImageProcessorKwargs`

Occurrences: 2

Context: ...orType, ) from .image_processing_segformer import SegformerImageProcessorKwargs   class SegformerImageProcessorFast(BeitImageProc...

[View in documentation](modular_segformer.py_docs.md)

### `SizeDict`

Occurrences: 2

Context: ...sion,     ImageInput,     PILImageResampling,     SizeDict, ) from ...processing_utils import Unpack from .....

[View in documentation](modular_segformer.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...ng_utils import Unpack from ...utils import (     TensorType, ) from .image_processing_segformer import Segfor...

[View in documentation](modular_segformer.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...,     SizeDict, ) from ...processing_utils import Unpack from ...utils import (     TensorType, ) from .im...

[View in documentation](modular_segformer.py_docs.md)

### `_preprocess`

Occurrences: 3

Context: ...uce_labels"] = False         batch_feature = self._preprocess(images, **images_kwargs)          if segmentation...

[View in documentation](modular_segformer.py_docs.md)

### `_preprocess_image_like_inputs`

Occurrences: 1

Context: ..._center_crop = None     crop_size = None      def _preprocess_image_like_inputs(         self,         images: ImageInput,       ...

[View in documentation](modular_segformer.py_docs.md)

### `batch_feature`

Occurrences: 3

Context: ...images_kwargs["do_reduce_labels"] = False         batch_feature = self._preprocess(images, **images_kwargs)      ...

[View in documentation](modular_segformer.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...duce_labels = False     do_center_crop = None     crop_size = None      def _preprocess_image_like_inputs(   ...

[View in documentation](modular_segformer.py_docs.md)

### `disable_grouping`

Occurrences: 5

Context: ...    image_std: Union[float, list[float]],         disable_grouping: bool,         return_tensors: Optional[Union[str...

[View in documentation](modular_segformer.py_docs.md)

### `do_center_crop`

Occurrences: 1

Context: ...normalize = True     do_reduce_labels = False     do_center_crop = None     crop_size = None      def _preprocess_...

[View in documentation](modular_segformer.py_docs.md)

### `do_convert_rgb`

Occurrences: 4

Context: ... segmentation_maps: Optional[ImageInput],         do_convert_rgb: bool,         input_data_format: ChannelDimensio...

[View in documentation](modular_segformer.py_docs.md)

### `do_normalize`

Occurrences: 4

Context: ...o_rescale = True     rescale_factor = 1 / 255     do_normalize = True     do_reduce_labels = False     do_center...

[View in documentation](modular_segformer.py_docs.md)

### `do_reduce_labels`

Occurrences: 4

Context: ...cale_factor = 1 / 255     do_normalize = True     do_reduce_labels = False     do_center_crop = None     crop_size =...

[View in documentation](modular_segformer.py_docs.md)

### `do_rescale`

Occurrences: 4

Context: ...ght": 512, "width": 512}     do_resize = True     do_rescale = True     rescale_factor = 1 / 255     do_normal...

[View in documentation](modular_segformer.py_docs.md)

### `do_resize`

Occurrences: 4

Context: ..._STD     size = {"height": 512, "width": 512}     do_resize = True     do_rescale = True     rescale_factor =...

[View in documentation](modular_segformer.py_docs.md)

### `expected_ndims`

Occurrences: 1

Context: ...        images=segmentation_maps,                 expected_ndims=2,                 do_convert_rgb=False,         ...

[View in documentation](modular_segformer.py_docs.md)

### `functional`

Occurrences: 1

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from transformers.models.beit.image_process...

[View in documentation](modular_segformer.py_docs.md)

### `group_images_by_shape`

Occurrences: 3

Context: ... from ...image_processing_utils_fast import (     group_images_by_shape,     reorder_images, ) from ...image_utils import...

[View in documentation](modular_segformer.py_docs.md)

### `grouped_images`

Occurrences: 4

Context: ...images = images         if do_resize:             grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](modular_segformer.py_docs.md)

### `grouped_images_index`

Occurrences: 4

Context: ...        if do_resize:             grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](modular_segformer.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...):     resample = PILImageResampling.BILINEAR     image_mean = IMAGENET_DEFAULT_MEAN     image_std = IMAGENET_...

[View in documentation](modular_segformer.py_docs.md)

### `image_processing_beit_fast`

Occurrences: 1

Context: ...rt functional as F  from transformers.models.beit.image_processing_beit_fast import BeitImageProcessorFast  from ...image_proc...

[View in documentation](modular_segformer.py_docs.md)

### `image_processing_segformer`

Occurrences: 1

Context: ...ck from ...utils import (     TensorType, ) from .image_processing_segformer import SegformerImageProcessorKwargs   class Segf...

[View in documentation](modular_segformer.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ..._beit_fast import BeitImageProcessorFast  from ...image_processing_utils import BatchFeature from ...image_processing_util...

[View in documentation](modular_segformer.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_processing_utils_fast import (     group_images_by_shape,     reorder_i...

[View in documentation](modular_segformer.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...LINEAR     image_mean = IMAGENET_DEFAULT_MEAN     image_std = IMAGENET_DEFAULT_STD     size = {"height": 512,...

[View in documentation](modular_segformer.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...up_images_by_shape,     reorder_images, ) from ...image_utils import (     IMAGENET_DEFAULT_MEAN,     IMAGENET_...

[View in documentation](modular_segformer.py_docs.md)

### `images_kwargs`

Occurrences: 3

Context: ...nput_data_format, device=device         )         images_kwargs = kwargs.copy()         images_kwargs["do_reduce_...

[View in documentation](modular_segformer.py_docs.md)

### `input_data_format`

Occurrences: 4

Context: ...mageInput],         do_convert_rgb: bool,         input_data_format: ChannelDimension,         device: Optional[Union...

[View in documentation](modular_segformer.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...on_maps, **segmentation_maps_kwargs             ).pixel_values             batch_feature["labels"] = processed_s...

[View in documentation](modular_segformer.py_docs.md)

### `processed_images`

Occurrences: 5

Context: ...d_images_grouped[shape] = stacked_images          processed_images = reorder_images(processed_images_grouped, groupe...

[View in documentation](modular_segformer.py_docs.md)

### `processed_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         processed_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](modular_segformer.py_docs.md)

### `processed_segmentation_maps`

Occurrences: 4

Context: ...    if segmentation_maps is not None:             processed_segmentation_maps = self._prepare_image_like_inputs(               ...

[View in documentation](modular_segformer.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...,     PILImageResampling,     SizeDict, ) from ...processing_utils import Unpack from ...utils import (     TensorTy...

[View in documentation](modular_segformer.py_docs.md)

### `reduce_label`

Occurrences: 1

Context: ...   if do_reduce_labels:             images = self.reduce_label(images)  # Apply reduction if needed          # G...

[View in documentation](modular_segformer.py_docs.md)

### `reorder_images`

Occurrences: 3

Context: ...tils_fast import (     group_images_by_shape,     reorder_images, ) from ...image_utils import (     IMAGENET_DEFA...

[View in documentation](modular_segformer.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...e and normalize             stacked_images = self.rescale_and_normalize(                 stacked_images, do_rescale, resc...

[View in documentation](modular_segformer.py_docs.md)

### `rescale_factor`

Occurrences: 3

Context: ...2}     do_resize = True     do_rescale = True     rescale_factor = 1 / 255     do_normalize = True     do_reduce_l...

[View in documentation](modular_segformer.py_docs.md)

### `resized_images`

Occurrences: 3

Context: ...Group images by size for batched resizing         resized_images = images         if do_resize:             groupe...

[View in documentation](modular_segformer.py_docs.md)

### `resized_images_grouped`

Occurrences: 3

Context: ...s, disable_grouping=disable_grouping)             resized_images_grouped = {}             for shape, stacked_images in gro...

[View in documentation](modular_segformer.py_docs.md)

### `resized_stacked_images`

Occurrences: 2

Context: ...images in grouped_images.items():                 resized_stacked_images = self.resize(image=stacked_images, size=size, in...

[View in documentation](modular_segformer.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...[float]],         disable_grouping: bool,         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](modular_segformer.py_docs.md)

### `segmentation_maps`

Occurrences: 3

Context: ...        self,         images: ImageInput,         segmentation_maps: Optional[ImageInput],         do_convert_rgb: bo...

[View in documentation](modular_segformer.py_docs.md)

### `segmentation_maps_kwargs`

Occurrences: 3

Context: ...hannelDimension.FIRST,             )              segmentation_maps_kwargs = kwargs.copy()             segmentation_maps_kwa...

[View in documentation](modular_segformer.py_docs.md)

### `stacked_images`

Occurrences: 6

Context: ...esized_images_grouped = {}             for shape, stacked_images in grouped_images.items():                 resize...

[View in documentation](modular_segformer.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...hFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors)   __all__ = ["SegformerImageProce...

[View in documentation](modular_segformer.py_docs.md)

### `torch`

Occurrences: 5

Context: ...r."""  from typing import Optional, Union  import torch from torchvision.transforms.v2 import functional ...

[View in documentation](modular_segformer.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ... typing import Optional, Union  import torch from torchvision.transforms.v2 import functional as F  from transformers.models....

[View in documentation](modular_segformer.py_docs.md)

### `transformers.models.beit.image_processing_beit_fast`

Occurrences: 1

Context: ...vision.transforms.v2 import functional as F  from transformers.models.beit.image_processing_beit_fast import BeitImageProcessorFast  from ...image_proc...

[View in documentation](modular_segformer.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ast Image processor class for Segformer."""  from typing import Optional, Union  import torch from torchvi...

[View in documentation](modular_segformer.py_docs.md)

