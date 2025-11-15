# Keywords: video_processing_vjepa2.py

**File**: `src/transformers/models/vjepa2/video_processing_vjepa2.py`
**Keywords extracted**: 23

---

## Keyword Index

### `BaseVideoProcessor`

Occurrences: 2

Context: ...ideosKwargs from ...video_processing_utils import BaseVideoProcessor   class VJEPA2VideoProcessor(BaseVideoProcessor):...

[View in documentation](video_processing_vjepa2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](video_processing_vjepa2.py_docs.md)

### `IMAGENET_DEFAULT_MEAN`

Occurrences: 2

Context: ... class for VJEPA2."""  from ...image_utils import IMAGENET_DEFAULT_MEAN, IMAGENET_DEFAULT_STD, PILImageResampling from .....

[View in documentation](video_processing_vjepa2.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...ILImageResampling from ...processing_utils import Unpack, VideosKwargs from ...video_processing_utils impo...

[View in documentation](video_processing_vjepa2.py_docs.md)

### `VJEPA2VideoProcessor`

Occurrences: 2

Context: ...rocessing_utils import BaseVideoProcessor   class VJEPA2VideoProcessor(BaseVideoProcessor):     resample = PILImageResam...

[View in documentation](video_processing_vjepa2.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... "height" not in crop_size:                 raise ValueError("crop_size must be an integer or a dictionary wit...

[View in documentation](video_processing_vjepa2.py_docs.md)

### `VideosKwargs`

Occurrences: 2

Context: ...esampling from ...processing_utils import Unpack, VideosKwargs from ...video_processing_utils import BaseVideoPr...

[View in documentation](video_processing_vjepa2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...nter_crop = True     do_normalize = True      def __init__(self, **kwargs: Unpack[VideosKwargs]):         cr...

[View in documentation](video_processing_vjepa2.py_docs.md)

### `crop_size`

Occurrences: 10

Context: ...ize = {"shortest_edge": int(256 * 256 / 224)}     crop_size = 256     do_resize = True     do_rescale = True ...

[View in documentation](video_processing_vjepa2.py_docs.md)

### `do_center_crop`

Occurrences: 1

Context: ...56     do_resize = True     do_rescale = True     do_center_crop = True     do_normalize = True      def __init__(...

[View in documentation](video_processing_vjepa2.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ...  do_rescale = True     do_center_crop = True     do_normalize = True      def __init__(self, **kwargs: Unpack[V...

[View in documentation](video_processing_vjepa2.py_docs.md)

### `do_rescale`

Occurrences: 1

Context: ...24)}     crop_size = 256     do_resize = True     do_rescale = True     do_center_crop = True     do_normalize...

[View in documentation](video_processing_vjepa2.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...e": int(256 * 256 / 224)}     crop_size = 256     do_resize = True     do_rescale = True     do_center_crop =...

[View in documentation](video_processing_vjepa2.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...):     resample = PILImageResampling.BILINEAR     image_mean = IMAGENET_DEFAULT_MEAN     image_std = IMAGENET_...

[View in documentation](video_processing_vjepa2.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...LINEAR     image_mean = IMAGENET_DEFAULT_MEAN     image_std = IMAGENET_DEFAULT_STD     size = {"shortest_edge...

[View in documentation](video_processing_vjepa2.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ast Video processor class for VJEPA2."""  from ...image_utils import IMAGENET_DEFAULT_MEAN, IMAGENET_DEFAULT_ST...

[View in documentation](video_processing_vjepa2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... IMAGENET_DEFAULT_STD, PILImageResampling from ...processing_utils import Unpack, VideosKwargs from ...video_process...

[View in documentation](video_processing_vjepa2.py_docs.md)

### `resize_size`

Occurrences: 2

Context: ...          crop_size = crop_size["height"]         resize_size = int(crop_size * 256 / 224)         kwargs["size...

[View in documentation](video_processing_vjepa2.py_docs.md)

### `shortest_edge`

Occurrences: 2

Context: ...    image_std = IMAGENET_DEFAULT_STD     size = {"shortest_edge": int(256 * 256 / 224)}     crop_size = 256     d...

[View in documentation](video_processing_vjepa2.py_docs.md)

### `video_processing_utils`

Occurrences: 1

Context: ...cessing_utils import Unpack, VideosKwargs from ...video_processing_utils import BaseVideoProcessor   class VJEPA2VideoProc...

[View in documentation](video_processing_vjepa2.py_docs.md)

