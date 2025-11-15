# Keywords: test_image_processing_blip.py

**File**: `tests/models/blip/test_image_processing_blip.py`
**Keywords extracted**: 43

---

## Keyword Index

### `BlipImageProcessingTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class BlipImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_blip.py_docs.md)

### `BlipImageProcessingTestFourChannels`

Occurrences: 1

Context: ...ert_rgb"))   @require_torch @require_vision class BlipImageProcessingTestFourChannels(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_blip.py_docs.md)

### `BlipImageProcessingTester`

Occurrences: 3

Context: ...ransformers import BlipImageProcessorFast   class BlipImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_blip.py_docs.md)

### `BlipImageProcessor`

Occurrences: 3

Context: ..._vision_available():     from transformers import BlipImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_blip.py_docs.md)

### `BlipImageProcessorFast`

Occurrences: 3

Context: ...ion_available():         from transformers import BlipImageProcessorFast   class BlipImageProcessingTester:     def __init...

[View in documentation](test_image_processing_blip.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_blip.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 3

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_vision_available():...

[View in documentation](test_image_processing_blip.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = BlipImageProcessor...

[View in documentation](test_image_processing_blip.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...orFast   class BlipImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_blip.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_blip.py_docs.md)

### `do_convert_rgb`

Occurrences: 7

Context: ...std=[0.26862954, 0.26130258, 0.27577711],         do_convert_rgb=True,     ):         size = size if size is not N...

[View in documentation](test_image_processing_blip.py_docs.md)

### `do_normalize`

Occurrences: 7

Context: ...       do_resize=True,         size=None,         do_normalize=True,         do_pad=False,         image_mean=[0...

[View in documentation](test_image_processing_blip.py_docs.md)

### `do_pad`

Occurrences: 5

Context: ...    size=None,         do_normalize=True,         do_pad=False,         image_mean=[0.48145466, 0.4578275,...

[View in documentation](test_image_processing_blip.py_docs.md)

### `do_resize`

Occurrences: 7

Context: ...esolution=30,         max_resolution=400,         do_resize=True,         size=None,         do_normalize=Tru...

[View in documentation](test_image_processing_blip.py_docs.md)

### `equal_resolution`

Occurrences: 3

Context: ...size["width"]      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_blip.py_docs.md)

### `expected_output_image_shape`

Occurrences: 1

Context: ...        "do_pad": self.do_pad,         }      def expected_output_image_shape(self, images):         return self.num_channels, ...

[View in documentation](test_image_processing_blip.py_docs.md)

### `fast_image_processing_class`

Occurrences: 2

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = BlipImageProcessorFast if is_torchvision_availa...

[View in documentation](test_image_processing_blip.py_docs.md)

### `image_mean`

Occurrences: 7

Context: ... do_normalize=True,         do_pad=False,         image_mean=[0.48145466, 0.4578275, 0.40821073],         imag...

[View in documentation](test_image_processing_blip.py_docs.md)

### `image_processing_class`

Occurrences: 6

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = BlipImageProcessor if is_vision_available() els...

[View in documentation](test_image_processing_blip.py_docs.md)

### `image_processor`

Occurrences: 14

Context: ...g_class in self.image_processor_list:             image_processor = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_blip.py_docs.md)

### `image_processor_dict`

Occurrences: 4

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_blip.py_docs.md)

### `image_processor_list`

Occurrences: 2

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processor = image_processing_c...

[View in documentation](test_image_processing_blip.py_docs.md)

### `image_processor_tester`

Occurrences: 4

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = BlipImageProcessingTester(self)      @property ...

[View in documentation](test_image_processing_blip.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_blip.py_docs.md)

### `image_std`

Occurrences: 7

Context: ...mean=[0.48145466, 0.4578275, 0.40821073],         image_std=[0.26862954, 0.26130258, 0.27577711],         do_...

[View in documentation](test_image_processing_blip.py_docs.md)

### `is_torchvision_available`

Occurrences: 4

Context: ...ch, require_vision from transformers.utils import is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_blip.py_docs.md)

### `is_vision_available`

Occurrences: 4

Context: ...ansformers.utils import is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_blip.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         do_resize=True,         size=None,  ...

[View in documentation](test_image_processing_blip.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         do_resize...

[View in documentation](test_image_processing_blip.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_blip.py_docs.md)

### `prepare_image_inputs`

Occurrences: 3

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_vision_available():     from transformers...

[View in documentation](test_image_processing_blip.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 3

Context: ...    self.do_convert_rgb = do_convert_rgb      def prepare_image_processor_dict(self):         return {             "do_resize": ...

[View in documentation](test_image_processing_blip.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ... unittest  from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_blip.py_docs.md)

### `require_vision`

Occurrences: 3

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torchvision_ava...

[View in documentation](test_image_processing_blip.py_docs.md)

### `setUp`

Occurrences: 4

Context: ... if is_torchvision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_blip.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_blip.py_docs.md)

### `test_image_processor_properties`

Occurrences: 2

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_blip.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...the License.   import unittest  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_blip.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ations under the License.   import unittest  from transformers.testing_utils import require_torch, require_visio...

[View in documentation](test_image_processing_blip.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ations under the License.   import unittest  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_blip.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torchvision_available, is_vision_availa...

[View in documentation](test_image_processing_blip.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ons and # limitations under the License.   import unittest  from transformers.testing_utils import require_t...

[View in documentation](test_image_processing_blip.py_docs.md)

