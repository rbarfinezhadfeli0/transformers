# Keywords: video_processing_videomae.py

**File**: `src/transformers/models/videomae/video_processing_videomae.py`
**Keywords extracted**: 24

---

## Keyword Index

### `BaseVideoProcessor`

Occurrences: 2

Context: ...eResampling from ...video_processing_utils import BaseVideoProcessor   class VideoMAEVideoProcessor(BaseVideoProcessor...

[View in documentation](video_processing_videomae.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](video_processing_videomae.py_docs.md)

### `IMAGENET_STANDARD_MEAN`

Occurrences: 2

Context: ...lass for VideoMAE."""  from ...image_utils import IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_STD, PILImageResampling from ....

[View in documentation](video_processing_videomae.py_docs.md)

### `VideoMAEVideoProcessor`

Occurrences: 2

Context: ...rocessing_utils import BaseVideoProcessor   class VideoMAEVideoProcessor(BaseVideoProcessor):     resample = PILImageResam...

[View in documentation](video_processing_videomae.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...est_edge": 224}     default_to_square = False     crop_size = {"height": 224, "width": 224}     do_resize = T...

[View in documentation](video_processing_videomae.py_docs.md)

### `default_to_square`

Occurrences: 1

Context: ...TANDARD_STD     size = {"shortest_edge": 224}     default_to_square = False     crop_size = {"height": 224, "width": ...

[View in documentation](video_processing_videomae.py_docs.md)

### `do_center_crop`

Occurrences: 1

Context: ...ght": 224, "width": 224}     do_resize = True     do_center_crop = True     do_rescale = True     rescale_factor =...

[View in documentation](video_processing_videomae.py_docs.md)

### `do_convert_rgb`

Occurrences: 1

Context: ...cale_factor = 1 / 255     do_normalize = True     do_convert_rgb = True     do_sample_frames = False  # Set to Fal...

[View in documentation](video_processing_videomae.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ...o_rescale = True     rescale_factor = 1 / 255     do_normalize = True     do_convert_rgb = True     do_sample_fr...

[View in documentation](video_processing_videomae.py_docs.md)

### `do_rescale`

Occurrences: 1

Context: ...   do_resize = True     do_center_crop = True     do_rescale = True     rescale_factor = 1 / 255     do_normal...

[View in documentation](video_processing_videomae.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...    crop_size = {"height": 224, "width": 224}     do_resize = True     do_center_crop = True     do_rescale =...

[View in documentation](video_processing_videomae.py_docs.md)

### `do_sample_frames`

Occurrences: 1

Context: ...do_normalize = True     do_convert_rgb = True     do_sample_frames = False  # Set to False for backward compatibilit...

[View in documentation](video_processing_videomae.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...):     resample = PILImageResampling.BILINEAR     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET...

[View in documentation](video_processing_videomae.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...INEAR     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET_STANDARD_STD     size = {"shortest_edg...

[View in documentation](video_processing_videomae.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...""Video processor class for VideoMAE."""  from ...image_utils import IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_...

[View in documentation](video_processing_videomae.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...compatibility with image processor workflows.     model_input_names = ["pixel_values"]      def preprocess(self, vide...

[View in documentation](video_processing_videomae.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...ge processor workflows.     model_input_names = ["pixel_values"]      def preprocess(self, videos, **kwargs):   ...

[View in documentation](video_processing_videomae.py_docs.md)

### `pixel_values_videos`

Occurrences: 1

Context: ...wargs)         batch["pixel_values"] = batch.pop("pixel_values_videos")         return batch   __all__ = ["VideoMAEVide...

[View in documentation](video_processing_videomae.py_docs.md)

### `preprocess`

Occurrences: 2

Context: ...    model_input_names = ["pixel_values"]      def preprocess(self, videos, **kwargs):         batch = super()....

[View in documentation](video_processing_videomae.py_docs.md)

### `rescale_factor`

Occurrences: 1

Context: ...  do_center_crop = True     do_rescale = True     rescale_factor = 1 / 255     do_normalize = True     do_convert_...

[View in documentation](video_processing_videomae.py_docs.md)

### `shortest_edge`

Occurrences: 1

Context: ...   image_std = IMAGENET_STANDARD_STD     size = {"shortest_edge": 224}     default_to_square = False     crop_siz...

[View in documentation](video_processing_videomae.py_docs.md)

### `video_processing_utils`

Occurrences: 1

Context: ...IMAGENET_STANDARD_STD, PILImageResampling from ...video_processing_utils import BaseVideoProcessor   class VideoMAEVideoPr...

[View in documentation](video_processing_videomae.py_docs.md)

