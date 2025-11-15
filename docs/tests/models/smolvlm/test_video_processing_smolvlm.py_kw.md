# Keywords: test_video_processing_smolvlm.py

**File**: `tests/models/smolvlm/test_video_processing_smolvlm.py`
**Keywords extracted**: 59

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `IMAGENET_STANDARD_MEAN`

Occurrences: 2

Context: ...rt unittest  from transformers.image_utils import IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_STD from transformers.testing_...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `SmolVLMVideoProcessingTest`

Occurrences: 1

Context: ...urn videos   @require_torch @require_vision class SmolVLMVideoProcessingTest(VideoProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `SmolVLMVideoProcessingTester`

Occurrences: 2

Context: ...transformers import SmolVLMVideoProcessor   class SmolVLMVideoProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `SmolVLMVideoProcessor`

Occurrences: 2

Context: ...ion_available():         from transformers import SmolVLMVideoProcessor   class SmolVLMVideoProcessingTester:     def __i...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(VideoProcessingTestMixin, unittest.TestCase):     fast_video_processing_class = SmolVLMVideoP...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `VideoProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_video_processing_common import VideoProcessingTestMixin, prepare_video_inputs   if is_vision_available():...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...sor   class SmolVLMVideoProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=5,         num_frames=8,         num_channels=3, ...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `batched_metadata`

Occurrences: 2

Context: ...0, "total_num_frames": 8, "fps": 4}]]             batched_metadata = metadata * len(video_inputs)              encod...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `do_convert_rgb`

Occurrences: 5

Context: ...         image_std=IMAGENET_STANDARD_STD,         do_convert_rgb=True,     ):         size = size if size is not N...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `do_normalize`

Occurrences: 5

Context: ...       do_resize=True,         size=None,         do_normalize=True,         image_mean=IMAGENET_STANDARD_MEAN, ...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `do_resize`

Occurrences: 5

Context: ...resolution=30,         max_resolution=80,         do_resize=True,         size=None,         do_normalize=Tru...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `do_sample_frames`

Occurrences: 2

Context: ... `num_frames` exists             video_processing.do_sample_frames = False              encoded_videos = video_proce...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `encoded_videos`

Occurrences: 4

Context: ..._processing.do_sample_frames = False              encoded_videos = video_processing(video_inputs[0], return_tensor...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `encoded_videos_batched`

Occurrences: 4

Context: ...="pt", num_frames=3)[self.input_name]             encoded_videos_batched = video_processing(video_inputs, return_tensors="...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `equal_resolution`

Occurrences: 4

Context: ..."],         ]      def prepare_video_inputs(self, equal_resolution=False, return_tensors="pil"):         videos = pr...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `expected_output_video_shape`

Occurrences: 1

Context: ...ge_size": self.max_image_size,         }      def expected_output_video_shape(self, videos):         return [             self....

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `fast_video_processing_class`

Occurrences: 3

Context: ...VideoProcessingTestMixin, unittest.TestCase):     fast_video_processing_class = SmolVLMVideoProcessor if is_torchvision_availab...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...ideo_processor = self.fast_video_processing_class.from_dict(self.video_processor_dict)         self.assertEqu...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `image_mean`

Occurrences: 5

Context: ...    size=None,         do_normalize=True,         image_mean=IMAGENET_STANDARD_MEAN,         image_std=IMAGENE...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `image_std`

Occurrences: 5

Context: ...       image_mean=IMAGENET_STANDARD_MEAN,         image_std=IMAGENET_STANDARD_STD,         do_convert_rgb=Tru...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ... the License.  import unittest  from transformers.image_utils import IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `input_name`

Occurrences: 5

Context: ...essor if is_torchvision_available() else None     input_name = "pixel_values"      def setUp(self):         su...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...ch, require_vision from transformers.utils import is_torchvision_available, is_vision_available  from ...test_video_processi...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ansformers.utils import is_torchvision_available, is_vision_available  from ...test_video_processing_common import Vide...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `longest_edge`

Occurrences: 4

Context: ...):         size = size if size is not None else {"longest_edge": 20}         self.parent = parent         self.b...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `max_image_size`

Occurrences: 5

Context: ...= do_resize         self.size = size         self.max_image_size = size         self.do_normalize = do_normalize  ...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...um_channels=3,         min_resolution=30,         max_resolution=80,         do_resize=True,         size=None,   ...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...    num_frames=8,         num_channels=3,         min_resolution=30,         max_resolution=80,         do_resize=...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...      batch_size=5,         num_frames=8,         num_channels=3,         min_resolution=30,         max_resolut...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `num_frames`

Occurrences: 15

Context: ...lf,         parent,         batch_size=5,         num_frames=8,         num_channels=3,         min_resolution...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...rchvision_available() else None     input_name = "pixel_values"      def setUp(self):         super().setUp()   ...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `prepare_video_inputs`

Occurrences: 4

Context: ...rocessing_common import VideoProcessingTestMixin, prepare_video_inputs   if is_vision_available():     if is_torchvision...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `prepare_video_processor_dict`

Occurrences: 2

Context: ...    self.do_convert_rgb = do_convert_rgb      def prepare_video_processor_dict(self):         return {             "do_resize": ...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `prev_num_frames`

Occurrences: 2

Context: ...g_class(**self.video_processor_dict)              prev_num_frames = self.video_processor_tester.num_frames         ...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...ANDARD_STD from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torchvision_ava...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `return_tensors`

Occurrences: 8

Context: ...repare_video_inputs(self, equal_resolution=False, return_tensors="pil"):         videos = prepare_video_inputs(   ...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...lse None     input_name = "pixel_values"      def setUp(self):         super().setUp()         self.video...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `test_call_sample_frames`

Occurrences: 1

Context: ... to have metadata no matter how we sample     def test_call_sample_frames(self):         for video_processing_class in self...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `test_video_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_video_processing_common import VideoProcessingTestMixin, prepare_video_in...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `test_video_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...or_tester.prepare_video_processor_dict()      def test_video_processor_from_dict_with_kwargs(self):         video_processor = self.fast_video_...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ARD_MEAN, IMAGENET_STANDARD_STD from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `total_num_frames`

Occurrences: 1

Context: ... True             metadata = [[{"duration": 2.0, "total_num_frames": 8, "fps": 4}]]             batched_metadata = m...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...tations under the License.  import unittest  from transformers.image_utils import IMAGENET_STANDARD_MEAN, IMAGEN...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...tations under the License.  import unittest  from transformers.image_utils import IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...MAGENET_STANDARD_MEAN, IMAGENET_STANDARD_STD from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torchvision_available, is_vision_availa...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  from transformers.image_utils import IMAGENET_ST...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `video_inputs`

Occurrences: 6

Context: ...video_processor_tester.num_frames = 8             video_inputs = self.video_processor_tester.prepare_video_input...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `video_metadata`

Occurrences: 2

Context: ...uts[0], return_tensors="pt", num_frames=6, fps=3, video_metadata=metadata             )[self.input_name]          ...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `video_processing`

Occurrences: 7

Context: ...g_class in self.video_processor_list:             video_processing = video_processing_class(**self.video_processor_d...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `video_processing_class`

Occurrences: 2

Context: ...   def test_call_sample_frames(self):         for video_processing_class in self.video_processor_list:             video_p...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `video_processor`

Occurrences: 4

Context: ...eo_processor_from_dict_with_kwargs(self):         video_processor = self.fast_video_processing_class.from_dict(self...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `video_processor_dict`

Occurrences: 4

Context: ...ideoProcessingTester(self)      @property     def video_processor_dict(self):         return self.video_processor_tester...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `video_processor_list`

Occurrences: 1

Context: ...self):         for video_processing_class in self.video_processor_list:             video_processing = video_processing_...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

### `video_processor_tester`

Occurrences: 6

Context: ...setUp(self):         super().setUp()         self.video_processor_tester = SmolVLMVideoProcessingTester(self)      @proper...

[View in documentation](test_video_processing_smolvlm.py_docs.md)

