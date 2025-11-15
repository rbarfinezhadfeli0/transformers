# Keywords: image_processing_siglip_fast.py

**File**: `src/transformers/models/siglip/image_processing_siglip_fast.py`
**Keywords extracted**: 15

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ...P."""  from ...image_processing_utils_fast import BaseImageProcessorFast from ...image_utils import (     IMAGENET_STANDAR...

[View in documentation](image_processing_siglip_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_siglip_fast.py_docs.md)

### `SiglipImageProcessorFast`

Occurrences: 2

Context: ...ils import auto_docstring   @auto_docstring class SiglipImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_siglip_fast.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...D,     PILImageResampling, ) from ...utils import auto_docstring   @auto_docstring class SiglipImageProcessorFast(...

[View in documentation](image_processing_siglip_fast.py_docs.md)

### `default_to_square`

Occurrences: 1

Context: ..._STD     size = {"height": 224, "width": 224}     default_to_square = False     do_resize = True     do_rescale = Tru...

[View in documentation](image_processing_siglip_fast.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ...se     do_resize = True     do_rescale = True     do_normalize = True   __all__ = ["SiglipImageProcessorFast"] ...

[View in documentation](image_processing_siglip_fast.py_docs.md)

### `do_rescale`

Occurrences: 1

Context: ...efault_to_square = False     do_resize = True     do_rescale = True     do_normalize = True   __all__ = ["Sigl...

[View in documentation](image_processing_siglip_fast.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ..., "width": 224}     default_to_square = False     do_resize = True     do_rescale = True     do_normalize = T...

[View in documentation](image_processing_siglip_fast.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...t):     resample = PILImageResampling.BICUBIC     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET...

[View in documentation](image_processing_siglip_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...ast Image processor class for SigLIP."""  from ...image_processing_utils_fast import BaseImageProcessorFast from ...image_utils...

[View in documentation](image_processing_siglip_fast.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...CUBIC     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET_STANDARD_STD     size = {"height": 224...

[View in documentation](image_processing_siglip_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ..._utils_fast import BaseImageProcessorFast from ...image_utils import (     IMAGENET_STANDARD_MEAN,     IMAGENET...

[View in documentation](image_processing_siglip_fast.py_docs.md)

