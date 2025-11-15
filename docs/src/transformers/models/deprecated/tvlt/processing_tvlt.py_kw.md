# Keywords: processing_tvlt.py

**File**: `src/transformers/models/deprecated/tvlt/processing_tvlt.py`
**Keywords extracted**: 23

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_tvlt.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...s for TVLT. """  from ....processing_utils import ProcessorMixin   class TvltProcessor(ProcessorMixin):     r"""  ...

[View in documentation](processing_tvlt.py_docs.md)

### `TvltFeatureExtractor`

Occurrences: 6

Context: ...e functionalities of [`TvltImageProcessor`] and [`TvltFeatureExtractor`]. See the     docstring of [`~TvltProcessor.__ca...

[View in documentation](processing_tvlt.py_docs.md)

### `TvltImageProcessor`

Occurrences: 6

Context: ...ltProcessor`] offers all the functionalities of [`TvltImageProcessor`] and [`TvltFeatureExtractor`]. See the     docst...

[View in documentation](processing_tvlt.py_docs.md)

### `TvltProcessor`

Occurrences: 4

Context: ......processing_utils import ProcessorMixin   class TvltProcessor(ProcessorMixin):     r"""     Constructs a TVLT p...

[View in documentation](processing_tvlt.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ages is None and audio is None:             raise ValueError("You need to specify either an `images` or `audio...

[View in documentation](processing_tvlt.py_docs.md)

### `__call__`

Occurrences: 3

Context: ...ctor`]. See the     docstring of [`~TvltProcessor.__call__`] for more information.      Args:         image_...

[View in documentation](processing_tvlt.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...extractor_class = "TvltFeatureExtractor"      def __init__(self, image_processor, feature_extractor):       ...

[View in documentation](processing_tvlt.py_docs.md)

### `audio_dict`

Occurrences: 2

Context: ...kwargs)         if audio is not None:             audio_dict = self.feature_extractor(                 audio, ...

[View in documentation](processing_tvlt.py_docs.md)

### `feature_extractor`

Occurrences: 8

Context: ... The image processor is a required input.         feature_extractor (`TvltFeatureExtractor`):             An instance...

[View in documentation](processing_tvlt.py_docs.md)

### `feature_extractor_class`

Occurrences: 1

Context: ... image_processor_class = "TvltImageProcessor"     feature_extractor_class = "TvltFeatureExtractor"      def __init__(self, ...

[View in documentation](processing_tvlt.py_docs.md)

### `image_processor`

Occurrences: 9

Context: ...call__`] for more information.      Args:         image_processor (`TvltImageProcessor`):             An instance o...

[View in documentation](processing_tvlt.py_docs.md)

### `image_processor_class`

Occurrences: 1

Context: ...es = ["image_processor", "feature_extractor"]     image_processor_class = "TvltImageProcessor"     feature_extractor_clas...

[View in documentation](processing_tvlt.py_docs.md)

### `images_dict`

Occurrences: 2

Context: ...= None         if images is not None:             images_dict = self.image_processor(images, mask_pixel=mask_pi...

[View in documentation](processing_tvlt.py_docs.md)

### `images_mixed`

Occurrences: 3

Context: ...         images=None,         audio=None,         images_mixed=None,         sampling_rate=None,         mask_au...

[View in documentation](processing_tvlt.py_docs.md)

### `images_mixed_dict`

Occurrences: 4

Context: ... `images` or `audio` input to process.")          images_mixed_dict = None         if images is not None:            ...

[View in documentation](processing_tvlt.py_docs.md)

### `is_mixed`

Occurrences: 1

Context: ...s_mixed_dict = self.image_processor(images_mixed, is_mixed=True, *args, **kwargs)         if audio is not No...

[View in documentation](processing_tvlt.py_docs.md)

### `mask_audio`

Occurrences: 3

Context: ...s_mixed=None,         sampling_rate=None,         mask_audio=False,         mask_pixel=False,         *args,  ...

[View in documentation](processing_tvlt.py_docs.md)

### `mask_pixel`

Occurrences: 3

Context: ...ling_rate=None,         mask_audio=False,         mask_pixel=False,         *args,         **kwargs,     ):   ...

[View in documentation](processing_tvlt.py_docs.md)

### `output_dict`

Occurrences: 5

Context: ...audio=mask_audio, **kwargs             )          output_dict = {}         if audio is not None:             ou...

[View in documentation](processing_tvlt.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ense. """ Processor class for TVLT. """  from ....processing_utils import ProcessorMixin   class TvltProcessor(Proce...

[View in documentation](processing_tvlt.py_docs.md)

### `sampling_rate`

Occurrences: 3

Context: ...   audio=None,         images_mixed=None,         sampling_rate=None,         mask_audio=False,         mask_pixe...

[View in documentation](processing_tvlt.py_docs.md)

