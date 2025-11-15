# Keywords: test_video_processing_instructblipvideo.py

**File**: `tests/models/instructblipvideo/test_video_processing_instructblipvideo.py`
**Keywords extracted**: 47

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `InstructBlipVideoProcessingTest`

Occurrences: 1

Context: ...urn videos   @require_torch @require_vision class InstructBlipVideoProcessingTest(VideoProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `InstructBlipVideoVideoProcessingTester`

Occurrences: 2

Context: ...rs import InstructBlipVideoVideoProcessor   class InstructBlipVideoVideoProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `InstructBlipVideoVideoProcessor`

Occurrences: 2

Context: ...ion_available():         from transformers import InstructBlipVideoVideoProcessor   class InstructBlipVideoVideoProcessingTester:  ...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `OPENAI_CLIP_MEAN`

Occurrences: 2

Context: ...rt unittest  from transformers.image_utils import OPENAI_CLIP_MEAN, OPENAI_CLIP_STD from transformers.testing_utils ...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(VideoProcessingTestMixin, unittest.TestCase):     fast_video_processing_class = InstructBlipV...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `VideoProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_video_processing_common import VideoProcessingTestMixin, prepare_video_inputs   if is_vision_available():...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...s InstructBlipVideoVideoProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=5,         num_channels=3,         num_frames=4, ...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `do_convert_rgb`

Occurrences: 6

Context: ..._MEAN,         image_std=OPENAI_CLIP_STD,         do_convert_rgb=True,     ):         super().__init__()         s...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...       do_resize=True,         size=None,         do_normalize=True,         image_mean=OPENAI_CLIP_MEAN,       ...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...resolution=30,         max_resolution=80,         do_resize=True,         size=None,         do_normalize=Tru...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `equal_resolution`

Occurrences: 3

Context: ...size["width"]      def prepare_video_inputs(self, equal_resolution=False, return_tensors="pil"):         videos = pr...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `expected_output_video_shape`

Occurrences: 1

Context: ...ert_rgb": self.do_convert_rgb,         }      def expected_output_video_shape(self, images):         return self.num_frames, se...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `fast_video_processing_class`

Occurrences: 4

Context: ...VideoProcessingTestMixin, unittest.TestCase):     fast_video_processing_class = InstructBlipVideoVideoProcessor if is_torchvisi...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...ideo_processor = self.fast_video_processing_class.from_dict(self.video_processor_dict)         self.assertEqu...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `image_mean`

Occurrences: 6

Context: ...    size=None,         do_normalize=True,         image_mean=OPENAI_CLIP_MEAN,         image_std=OPENAI_CLIP_S...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `image_std`

Occurrences: 6

Context: ...rue,         image_mean=OPENAI_CLIP_MEAN,         image_std=OPENAI_CLIP_STD,         do_convert_rgb=True,    ...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ... the License.  import unittest  from transformers.image_utils import OPENAI_CLIP_MEAN, OPENAI_CLIP_STD from tra...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `input_name`

Occurrences: 1

Context: ...essor if is_torchvision_available() else None     input_name = "pixel_values"      def setUp(self):         su...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...ch, require_vision from transformers.utils import is_torchvision_available, is_vision_available  from ...test_video_processi...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ansformers.utils import is_torchvision_available, is_vision_available  from ...test_video_processing_common import Vide...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ... num_frames=4,         min_resolution=30,         max_resolution=80,         do_resize=True,         size=None,   ...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...    num_channels=3,         num_frames=4,         min_resolution=30,         max_resolution=80,         do_resize=...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...lf,         parent,         batch_size=5,         num_channels=3,         num_frames=4,         min_resolution=3...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `num_frames`

Occurrences: 6

Context: ...    batch_size=5,         num_channels=3,         num_frames=4,         min_resolution=30,         max_resolut...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...rchvision_available() else None     input_name = "pixel_values"      def setUp(self):         super().setUp()   ...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `prepare_video_inputs`

Occurrences: 3

Context: ...rocessing_common import VideoProcessingTestMixin, prepare_video_inputs   if is_vision_available():     if is_torchvision...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `prepare_video_processor_dict`

Occurrences: 2

Context: ...    self.do_convert_rgb = do_convert_rgb      def prepare_video_processor_dict(self):         return {             "do_resize": ...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...I_CLIP_STD from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torchvision_ava...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...repare_video_inputs(self, equal_resolution=False, return_tensors="pil"):         videos = prepare_video_inputs(   ...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...lse None     input_name = "pixel_values"      def setUp(self):         super().setUp()         self.video...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_video_processor_dict()      def test_image_processor_properties(self):         video_processing = self.fast_video...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `test_video_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_video_processing_common import VideoProcessingTestMixin, prepare_video_in...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `test_video_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...ttr(video_processing, "do_convert_rgb"))      def test_video_processor_from_dict_with_kwargs(self):         video_processor = self.fast_video_...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ENAI_CLIP_MEAN, OPENAI_CLIP_STD from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...tations under the License.  import unittest  from transformers.image_utils import OPENAI_CLIP_MEAN, OPENAI_CLIP_...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...tations under the License.  import unittest  from transformers.image_utils import OPENAI_CLIP_MEAN, OPENAI_CLIP_STD from tra...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ils import OPENAI_CLIP_MEAN, OPENAI_CLIP_STD from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torchvision_available, is_vision_availa...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  from transformers.image_utils import OPENAI_CLIP...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `video_processing`

Occurrences: 7

Context: ...ef test_image_processor_properties(self):         video_processing = self.fast_video_processing_class(**self.video_p...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `video_processor`

Occurrences: 4

Context: ...eo_processor_from_dict_with_kwargs(self):         video_processor = self.fast_video_processing_class.from_dict(self...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `video_processor_dict`

Occurrences: 4

Context: ...ideoProcessingTester(self)      @property     def video_processor_dict(self):         return self.video_processor_tester...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

### `video_processor_tester`

Occurrences: 2

Context: ...setUp(self):         super().setUp()         self.video_processor_tester = InstructBlipVideoVideoProcessingTester(self)   ...

[View in documentation](test_video_processing_instructblipvideo.py_docs.md)

