# Keywords: video_processing_llava_onevision.py

**File**: `src/transformers/models/llava_onevision/video_processing_llava_onevision.py`
**Keywords extracted**: 19

---

## Keyword Index

### `BaseVideoProcessor`

Occurrences: 2

Context: ...eResampling from ...video_processing_utils import BaseVideoProcessor   class LlavaOnevisionVideoProcessor(BaseVideoPro...

[View in documentation](video_processing_llava_onevision.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](video_processing_llava_onevision.py_docs.md)

### `LlavaOnevisionVideoProcessor`

Occurrences: 2

Context: ...rocessing_utils import BaseVideoProcessor   class LlavaOnevisionVideoProcessor(BaseVideoProcessor):     resample = PILImageResam...

[View in documentation](video_processing_llava_onevision.py_docs.md)

### `OPENAI_CLIP_MEAN`

Occurrences: 2

Context: ...r LLaVa-Onevision."""  from ...image_utils import OPENAI_CLIP_MEAN, OPENAI_CLIP_STD, PILImageResampling from ...vide...

[View in documentation](video_processing_llava_onevision.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...actor = 1 / 255     default_to_square = False     crop_size = None     do_resize = True     do_center_crop = ...

[View in documentation](video_processing_llava_onevision.py_docs.md)

### `default_to_square`

Occurrences: 1

Context: ...4, "width": 384}     rescale_factor = 1 / 255     default_to_square = False     crop_size = None     do_resize = True...

[View in documentation](video_processing_llava_onevision.py_docs.md)

### `do_center_crop`

Occurrences: 1

Context: ...lse     crop_size = None     do_resize = True     do_center_crop = None     do_rescale = True     do_normalize = T...

[View in documentation](video_processing_llava_onevision.py_docs.md)

### `do_convert_rgb`

Occurrences: 1

Context: ...    do_rescale = True     do_normalize = True     do_convert_rgb = True     do_sample_frames = False  # Set to Fal...

[View in documentation](video_processing_llava_onevision.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ...  do_center_crop = None     do_rescale = True     do_normalize = True     do_convert_rgb = True     do_sample_fr...

[View in documentation](video_processing_llava_onevision.py_docs.md)

### `do_rescale`

Occurrences: 1

Context: ...   do_resize = True     do_center_crop = None     do_rescale = True     do_normalize = True     do_convert_rgb...

[View in documentation](video_processing_llava_onevision.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...efault_to_square = False     crop_size = None     do_resize = True     do_center_crop = None     do_rescale =...

[View in documentation](video_processing_llava_onevision.py_docs.md)

### `do_sample_frames`

Occurrences: 1

Context: ...do_normalize = True     do_convert_rgb = True     do_sample_frames = False  # Set to False for BC, recommended to se...

[View in documentation](video_processing_llava_onevision.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...r):     resample = PILImageResampling.BICUBIC     image_mean = OPENAI_CLIP_MEAN     image_std = OPENAI_CLIP_ST...

[View in documentation](video_processing_llava_onevision.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...ing.BICUBIC     image_mean = OPENAI_CLIP_MEAN     image_std = OPENAI_CLIP_STD     size = {"height": 384, "wid...

[View in documentation](video_processing_llava_onevision.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ... processor class for LLaVa-Onevision."""  from ...image_utils import OPENAI_CLIP_MEAN, OPENAI_CLIP_STD, PILImag...

[View in documentation](video_processing_llava_onevision.py_docs.md)

### `rescale_factor`

Occurrences: 1

Context: ..._STD     size = {"height": 384, "width": 384}     rescale_factor = 1 / 255     default_to_square = False     crop_...

[View in documentation](video_processing_llava_onevision.py_docs.md)

### `video_processing_utils`

Occurrences: 1

Context: ...MEAN, OPENAI_CLIP_STD, PILImageResampling from ...video_processing_utils import BaseVideoProcessor   class LlavaOnevisionV...

[View in documentation](video_processing_llava_onevision.py_docs.md)

