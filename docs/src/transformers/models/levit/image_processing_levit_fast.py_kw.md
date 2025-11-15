# Keywords: image_processing_levit_fast.py

**File**: `src/transformers/models/levit/image_processing_levit_fast.py`
**Keywords extracted**: 35

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... as F  from ...image_processing_utils_fast import BaseImageProcessorFast, SizeDict from ...image_transforms import (     C...

[View in documentation](image_processing_levit_fast.py_docs.md)

### `ChannelDimension`

Occurrences: 2

Context: ...t, SizeDict from ...image_transforms import (     ChannelDimension,     get_resize_output_image_size, ) from ...imag...

[View in documentation](image_processing_levit_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_levit_fast.py_docs.md)

### `IMAGENET_DEFAULT_MEAN`

Occurrences: 2

Context: ...e_output_image_size, ) from ...image_utils import IMAGENET_DEFAULT_MEAN, IMAGENET_DEFAULT_STD, PILImageResampling from .....

[View in documentation](image_processing_levit_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 4

Context: ...ize: SizeDict,         interpolation: Optional["F.InterpolationMode"] = None,         **kwargs,     ) -> torch.Tensor...

[View in documentation](image_processing_levit_fast.py_docs.md)

### `LevitImageProcessorFast`

Occurrences: 2

Context: ...ils import auto_docstring   @auto_docstring class LevitImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_levit_fast.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...processor class for LeViT."""  from typing import Optional  import torch from torchvision.transforms.v2 impo...

[View in documentation](image_processing_levit_fast.py_docs.md)

### `SizeDict`

Occurrences: 3

Context: ...cessing_utils_fast import BaseImageProcessorFast, SizeDict from ...image_transforms import (     ChannelDime...

[View in documentation](image_processing_levit_fast.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ight, size.width)         else:             raise ValueError(                 f"Size dict must have keys 'heig...

[View in documentation](image_processing_levit_fast.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...AULT_STD, PILImageResampling from ...utils import auto_docstring   @auto_docstring class LevitImageProcessorFast(B...

[View in documentation](image_processing_levit_fast.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...est_edge": 224}     default_to_square = False     crop_size = {"height": 224, "width": 224}     do_resize = T...

[View in documentation](image_processing_levit_fast.py_docs.md)

### `default_to_square`

Occurrences: 2

Context: ...DEFAULT_STD     size = {"shortest_edge": 224}     default_to_square = False     crop_size = {"height": 224, "width": ...

[View in documentation](image_processing_levit_fast.py_docs.md)

### `do_center_crop`

Occurrences: 1

Context: ...ght": 224, "width": 224}     do_resize = True     do_center_crop = True     do_rescale = True     do_normalize = T...

[View in documentation](image_processing_levit_fast.py_docs.md)

### `do_convert_rgb`

Occurrences: 1

Context: ...    do_rescale = True     do_normalize = True     do_convert_rgb = None      def resize(         self,         ima...

[View in documentation](image_processing_levit_fast.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ...  do_center_crop = True     do_rescale = True     do_normalize = True     do_convert_rgb = None      def resize(...

[View in documentation](image_processing_levit_fast.py_docs.md)

### `do_rescale`

Occurrences: 1

Context: ...   do_resize = True     do_center_crop = True     do_rescale = True     do_normalize = True     do_convert_rgb...

[View in documentation](image_processing_levit_fast.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...    crop_size = {"height": 224, "width": 224}     do_resize = True     do_center_crop = True     do_rescale =...

[View in documentation](image_processing_levit_fast.py_docs.md)

### `functional`

Occurrences: 1

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils_fast import ...

[View in documentation](image_processing_levit_fast.py_docs.md)

### `get_resize_output_image_size`

Occurrences: 2

Context: ...age_transforms import (     ChannelDimension,     get_resize_output_image_size, ) from ...image_utils import IMAGENET_DEFAULT_ME...

[View in documentation](image_processing_levit_fast.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...t):     resample = PILImageResampling.BICUBIC     image_mean = IMAGENET_DEFAULT_MEAN     image_std = IMAGENET_...

[View in documentation](image_processing_levit_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils_fast import BaseImageProcessorFast, SizeDict from ...i...

[View in documentation](image_processing_levit_fast.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...ICUBIC     image_mean = IMAGENET_DEFAULT_MEAN     image_std = IMAGENET_DEFAULT_STD     size = {"shortest_edge...

[View in documentation](image_processing_levit_fast.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...t import BaseImageProcessorFast, SizeDict from ...image_transforms import (     ChannelDimension,     get_resize_out...

[View in documentation](image_processing_levit_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...sion,     get_resize_output_image_size, ) from ...image_utils import IMAGENET_DEFAULT_MEAN, IMAGENET_DEFAULT_ST...

[View in documentation](image_processing_levit_fast.py_docs.md)

### `input_data_format`

Occurrences: 1

Context: ...age, size=shortest_edge, default_to_square=False, input_data_format=ChannelDimension.FIRST             )         elif...

[View in documentation](image_processing_levit_fast.py_docs.md)

### `new_size`

Occurrences: 3

Context: ...((256 / 224) * size["shortest_edge"])             new_size = get_resize_output_image_size(                 i...

[View in documentation](image_processing_levit_fast.py_docs.md)

### `resize`

Occurrences: 3

Context: ...rmalize = True     do_convert_rgb = None      def resize(         self,         image: torch.Tensor,      ...

[View in documentation](image_processing_levit_fast.py_docs.md)

### `shortest_edge`

Occurrences: 10

Context: ...    image_std = IMAGENET_DEFAULT_STD     size = {"shortest_edge": 224}     default_to_square = False     crop_siz...

[View in documentation](image_processing_levit_fast.py_docs.md)

### `torch`

Occurrences: 4

Context: ...or LeViT."""  from typing import Optional  import torch from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_levit_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ..."  from typing import Optional  import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_levit_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ..."""Fast Image processor class for LeViT."""  from typing import Optional  import torch from torchvision.tr...

[View in documentation](image_processing_levit_fast.py_docs.md)

