# Keywords: video_processing_llava_next_video.py

**File**: `src/transformers/models/llava_next_video/video_processing_llava_next_video.py`
**Keywords extracted**: 19

---

## Keyword Index

### `BaseVideoProcessor`

Occurrences: 2

Context: ...eResampling from ...video_processing_utils import BaseVideoProcessor   class LlavaNextVideoVideoProcessor(BaseVideoPro...

[View in documentation](video_processing_llava_next_video.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](video_processing_llava_next_video.py_docs.md)

### `LlavaNextVideoVideoProcessor`

Occurrences: 2

Context: ...rocessing_utils import BaseVideoProcessor   class LlavaNextVideoVideoProcessor(BaseVideoProcessor):     resample = PILImageResam...

[View in documentation](video_processing_llava_next_video.py_docs.md)

### `OPENAI_CLIP_MEAN`

Occurrences: 2

Context: ... LLaVa-NeXT-Video."""  from ...image_utils import OPENAI_CLIP_MEAN, OPENAI_CLIP_STD, PILImageResampling from ...vide...

[View in documentation](video_processing_llava_next_video.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...est_edge": 224}     default_to_square = False     crop_size = {"height": 224, "width": 224}     do_resize = T...

[View in documentation](video_processing_llava_next_video.py_docs.md)

### `default_to_square`

Occurrences: 1

Context: ...AI_CLIP_STD     size = {"shortest_edge": 224}     default_to_square = False     crop_size = {"height": 224, "width": ...

[View in documentation](video_processing_llava_next_video.py_docs.md)

### `do_center_crop`

Occurrences: 1

Context: ...ght": 224, "width": 224}     do_resize = True     do_center_crop = True     do_rescale = True     do_normalize = T...

[View in documentation](video_processing_llava_next_video.py_docs.md)

### `do_convert_rgb`

Occurrences: 1

Context: ...    do_rescale = True     do_normalize = True     do_convert_rgb = True     do_sample_frames = False  # Set to Fal...

[View in documentation](video_processing_llava_next_video.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ...  do_center_crop = True     do_rescale = True     do_normalize = True     do_convert_rgb = True     do_sample_fr...

[View in documentation](video_processing_llava_next_video.py_docs.md)

### `do_rescale`

Occurrences: 1

Context: ...   do_resize = True     do_center_crop = True     do_rescale = True     do_normalize = True     do_convert_rgb...

[View in documentation](video_processing_llava_next_video.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...    crop_size = {"height": 224, "width": 224}     do_resize = True     do_center_crop = True     do_rescale =...

[View in documentation](video_processing_llava_next_video.py_docs.md)

### `do_sample_frames`

Occurrences: 1

Context: ...do_normalize = True     do_convert_rgb = True     do_sample_frames = False  # Set to False for BC, recommended to se...

[View in documentation](video_processing_llava_next_video.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...r):     resample = PILImageResampling.BICUBIC     image_mean = OPENAI_CLIP_MEAN     image_std = OPENAI_CLIP_ST...

[View in documentation](video_processing_llava_next_video.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...ing.BICUBIC     image_mean = OPENAI_CLIP_MEAN     image_std = OPENAI_CLIP_STD     size = {"shortest_edge": 22...

[View in documentation](video_processing_llava_next_video.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...processor class for LLaVa-NeXT-Video."""  from ...image_utils import OPENAI_CLIP_MEAN, OPENAI_CLIP_STD, PILImag...

[View in documentation](video_processing_llava_next_video.py_docs.md)

### `shortest_edge`

Occurrences: 1

Context: ...MEAN     image_std = OPENAI_CLIP_STD     size = {"shortest_edge": 224}     default_to_square = False     crop_siz...

[View in documentation](video_processing_llava_next_video.py_docs.md)

### `video_processing_utils`

Occurrences: 1

Context: ...MEAN, OPENAI_CLIP_STD, PILImageResampling from ...video_processing_utils import BaseVideoProcessor   class LlavaNextVideoV...

[View in documentation](video_processing_llava_next_video.py_docs.md)

