# Keywords: test_image_processing_chinese_clip.py

**File**: `tests/models/chinese_clip/test_image_processing_chinese_clip.py`
**Keywords extracted**: 51

---

## Keyword Index

### `ChineseCLIPImageProcessingTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class ChineseCLIPImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `ChineseCLIPImageProcessingTestFourChannels`

Occurrences: 1

Context: ...      pass   @require_torch @require_vision class ChineseCLIPImageProcessingTestFourChannels(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `ChineseCLIPImageProcessingTester`

Occurrences: 3

Context: ...mers import ChineseCLIPImageProcessorFast   class ChineseCLIPImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `ChineseCLIPImageProcessor`

Occurrences: 5

Context: ..._vision_available():     from transformers import ChineseCLIPImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `ChineseCLIPImageProcessorFast`

Occurrences: 3

Context: ...ion_available():         from transformers import ChineseCLIPImageProcessorFast   class ChineseCLIPImageProcessingTester:     def...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 3

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_vision_available():...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = ChineseCLIPImagePr...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...  class ChineseCLIPImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `center_crop`

Occurrences: 2

Context: ...       self.assertTrue(hasattr(image_processing, "center_crop"))             self.assertTrue(hasattr(image_proc...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `crop_size`

Occurrences: 13

Context: ...  size=None,         do_center_crop=True,         crop_size=None,         do_normalize=True,         image_me...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `do_center_crop`

Occurrences: 9

Context: ...       do_resize=True,         size=None,         do_center_crop=True,         crop_size=None,         do_normaliz...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `do_convert_rgb`

Occurrences: 7

Context: ...std=[0.26862954, 0.26130258, 0.27577711],         do_convert_rgb=True,     ):         size = size if size is not N...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `do_normalize`

Occurrences: 7

Context: ...center_crop=True,         crop_size=None,         do_normalize=True,         image_mean=[0.48145466, 0.4578275, ...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `do_resize`

Occurrences: 7

Context: ...esolution=30,         max_resolution=400,         do_resize=True,         size=None,         do_center_crop=T...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `equal_resolution`

Occurrences: 3

Context: ...size["width"]      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `expected_encoded_image_num_channels`

Occurrences: 1

Context: ...num_channels=3, do_center_crop=True)         self.expected_encoded_image_num_channels = 3      @property     def image_processor_dict(s...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `expected_output_image_shape`

Occurrences: 1

Context: ...ert_rgb": self.do_convert_rgb,         }      def expected_output_image_shape(self, images):         return 3, self.crop_size["...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `fast_image_processing_class`

Occurrences: 2

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = ChineseCLIPImageProcessorFast if is_torchvision...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...         image_processor = image_processing_class.from_dict(self.image_processor_dict)             self.asser...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `image_mean`

Occurrences: 7

Context: ...rop_size=None,         do_normalize=True,         image_mean=[0.48145466, 0.4578275, 0.40821073],         imag...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `image_processing`

Occurrences: 18

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `image_processing_class`

Occurrences: 9

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = ChineseCLIPImageProcessor if is_vision_availabl...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ...g_class in self.image_processor_list:             image_processor = image_processing_class.from_dict(self.image_pro...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `image_processor_dict`

Occurrences: 6

Context: ...self, do_center_crop=True)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `image_processor_list`

Occurrences: 3

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `image_processor_tester`

Occurrences: 4

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = ChineseCLIPImageProcessingTester(self, do_cente...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `image_std`

Occurrences: 7

Context: ...mean=[0.48145466, 0.4578275, 0.40821073],         image_std=[0.26862954, 0.26130258, 0.27577711],         do_...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `is_torchvision_available`

Occurrences: 4

Context: ...ch, require_vision from transformers.utils import is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `is_vision_available`

Occurrences: 4

Context: ...ansformers.utils import is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         do_resize=True,         size=None,  ...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         do_resize...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `prepare_image_inputs`

Occurrences: 3

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_vision_available():     from transformers...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 3

Context: ...    self.do_convert_rgb = do_convert_rgb      def prepare_image_processor_dict(self):         return {             "do_resize": ...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ... unittest  from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `require_vision`

Occurrences: 3

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torchvision_ava...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `setUp`

Occurrences: 4

Context: ... if is_torchvision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `shortest_edge`

Occurrences: 1

Context: ...         self.assertEqual(image_processor.size, {"shortest_edge": 42})             self.assertEqual(image_process...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 2

Context: ...umpy consistently yet"     )  # FIXME Amy     def test_call_numpy_4_channels(self):         pass   @require_torch @require_vis...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...ttr(image_processing, "do_convert_rgb"))      def test_image_processor_from_dict_with_kwargs(self):         for image_processing_class in self...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `test_image_processor_properties`

Occurrences: 2

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...the License.   import unittest  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ations under the License.   import unittest  from transformers.testing_utils import require_torch, require_visio...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ations under the License.   import unittest  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torchvision_available, is_vision_availa...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

### `unittest`

Occurrences: 5

Context: ...ons and # limitations under the License.   import unittest  from transformers.testing_utils import require_t...

[View in documentation](test_image_processing_chinese_clip.py_docs.md)

