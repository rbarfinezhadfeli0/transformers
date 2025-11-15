# Keywords: image_processing_bit_fast.py

**File**: `src/transformers/models/bit/image_processing_bit_fast.py`
**Keywords extracted**: 21

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ...T."""  from ...image_processing_utils_fast import BaseImageProcessorFast from ...image_utils import OPENAI_CLIP_MEAN, OPEN...

[View in documentation](image_processing_bit_fast.py_docs.md)

### `BitImageProcessorFast`

Occurrences: 2

Context: ...ils import auto_docstring   @auto_docstring class BitImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_bit_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_bit_fast.py_docs.md)

### `OPENAI_CLIP_MEAN`

Occurrences: 2

Context: ...BaseImageProcessorFast from ...image_utils import OPENAI_CLIP_MEAN, OPENAI_CLIP_STD, PILImageResampling from ...util...

[View in documentation](image_processing_bit_fast.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...CLIP_STD, PILImageResampling from ...utils import auto_docstring   @auto_docstring class BitImageProcessorFast(Bas...

[View in documentation](image_processing_bit_fast.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...est_edge": 224}     default_to_square = False     crop_size = {"height": 224, "width": 224}     rescale_facto...

[View in documentation](image_processing_bit_fast.py_docs.md)

### `default_to_square`

Occurrences: 1

Context: ...AI_CLIP_STD     size = {"shortest_edge": 224}     default_to_square = False     crop_size = {"height": 224, "width": ...

[View in documentation](image_processing_bit_fast.py_docs.md)

### `do_center_crop`

Occurrences: 1

Context: ...rescale_factor = 1 / 255     do_resize = True     do_center_crop = True     do_rescale = True     do_normalize = T...

[View in documentation](image_processing_bit_fast.py_docs.md)

### `do_convert_rgb`

Occurrences: 1

Context: ...    do_rescale = True     do_normalize = True     do_convert_rgb = True   __all__ = ["BitImageProcessorFast"] ...

[View in documentation](image_processing_bit_fast.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ...  do_center_crop = True     do_rescale = True     do_normalize = True     do_convert_rgb = True   __all__ = ["Bi...

[View in documentation](image_processing_bit_fast.py_docs.md)

### `do_rescale`

Occurrences: 1

Context: ...   do_resize = True     do_center_crop = True     do_rescale = True     do_normalize = True     do_convert_rgb...

[View in documentation](image_processing_bit_fast.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...4, "width": 224}     rescale_factor = 1 / 255     do_resize = True     do_center_crop = True     do_rescale =...

[View in documentation](image_processing_bit_fast.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...t):     resample = PILImageResampling.BICUBIC     image_mean = OPENAI_CLIP_MEAN     image_std = OPENAI_CLIP_ST...

[View in documentation](image_processing_bit_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...""Fast Image processor class for BiT."""  from ...image_processing_utils_fast import BaseImageProcessorFast from ...image_utils...

[View in documentation](image_processing_bit_fast.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...ing.BICUBIC     image_mean = OPENAI_CLIP_MEAN     image_std = OPENAI_CLIP_STD     size = {"shortest_edge": 22...

[View in documentation](image_processing_bit_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ..._utils_fast import BaseImageProcessorFast from ...image_utils import OPENAI_CLIP_MEAN, OPENAI_CLIP_STD, PILImag...

[View in documentation](image_processing_bit_fast.py_docs.md)

### `rescale_factor`

Occurrences: 1

Context: ...    crop_size = {"height": 224, "width": 224}     rescale_factor = 1 / 255     do_resize = True     do_center_crop...

[View in documentation](image_processing_bit_fast.py_docs.md)

### `shortest_edge`

Occurrences: 1

Context: ...MEAN     image_std = OPENAI_CLIP_STD     size = {"shortest_edge": 224}     default_to_square = False     crop_siz...

[View in documentation](image_processing_bit_fast.py_docs.md)

