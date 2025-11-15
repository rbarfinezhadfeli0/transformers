# Keywords: video_processing_perception_lm.py

**File**: `src/transformers/models/perception_lm/video_processing_perception_lm.py`
**Keywords extracted**: 15

---

## Keyword Index

### `BaseVideoProcessor`

Occurrences: 2

Context: ...eResampling from ...video_processing_utils import BaseVideoProcessor   class PerceptionLMVideoProcessor(BaseVideoProce...

[View in documentation](video_processing_perception_lm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...f-8 # Copyright 2025 Meta Platforms, Inc. and the HuggingFace Inc. team. All rights reserved. # Licensed under ...

[View in documentation](video_processing_perception_lm.py_docs.md)

### `IMAGENET_STANDARD_MEAN`

Occurrences: 2

Context: ... for PerceptionLM."""  from ...image_utils import IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_STD, PILImageResampling from ....

[View in documentation](video_processing_perception_lm.py_docs.md)

### `PerceptionLMVideoProcessor`

Occurrences: 2

Context: ...rocessing_utils import BaseVideoProcessor   class PerceptionLMVideoProcessor(BaseVideoProcessor):     resample = PILImageResam...

[View in documentation](video_processing_perception_lm.py_docs.md)

### `do_center_crop`

Occurrences: 1

Context: ...ght": 448, "width": 448}     do_resize = True     do_center_crop = False     do_rescale = True     do_normalize = ...

[View in documentation](video_processing_perception_lm.py_docs.md)

### `do_convert_rgb`

Occurrences: 1

Context: ...    do_rescale = True     do_normalize = True     do_convert_rgb = True   __all__ = ["PerceptionLMVideoProcessor"]...

[View in documentation](video_processing_perception_lm.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ... do_center_crop = False     do_rescale = True     do_normalize = True     do_convert_rgb = True   __all__ = ["Pe...

[View in documentation](video_processing_perception_lm.py_docs.md)

### `do_rescale`

Occurrences: 1

Context: ...  do_resize = True     do_center_crop = False     do_rescale = True     do_normalize = True     do_convert_rgb...

[View in documentation](video_processing_perception_lm.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ..._STD     size = {"height": 448, "width": 448}     do_resize = True     do_center_crop = False     do_rescale ...

[View in documentation](video_processing_perception_lm.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...r):     resample = PILImageResampling.BICUBIC     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET...

[View in documentation](video_processing_perception_lm.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...CUBIC     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET_STANDARD_STD     size = {"height": 448...

[View in documentation](video_processing_perception_lm.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...deo processor class for PerceptionLM."""  from ...image_utils import IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_...

[View in documentation](video_processing_perception_lm.py_docs.md)

### `video_processing_utils`

Occurrences: 1

Context: ...IMAGENET_STANDARD_STD, PILImageResampling from ...video_processing_utils import BaseVideoProcessor   class PerceptionLMVid...

[View in documentation](video_processing_perception_lm.py_docs.md)

