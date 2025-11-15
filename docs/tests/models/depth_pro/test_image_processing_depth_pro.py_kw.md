# Keywords: test_image_processing_depth_pro.py

**File**: `tests/models/depth_pro/test_image_processing_depth_pro.py`
**Keywords extracted**: 44

---

## Keyword Index

### `DepthProImageProcessingTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class DepthProImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `DepthProImageProcessingTester`

Occurrences: 2

Context: ...formers import DepthProImageProcessorFast   class DepthProImageProcessingTester(unittest.TestCase):     def __init__(         sel...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `DepthProImageProcessor`

Occurrences: 2

Context: ..._vision_available():     from transformers import DepthProImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `DepthProImageProcessorFast`

Occurrences: 2

Context: ...ion_available():         from transformers import DepthProImageProcessorFast   class DepthProImageProcessingTester(unittest.Te...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_vision_available():...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...st   class DepthProImageProcessingTester(unittest.TestCase):     def __init__(         self,         parent,...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ImageProcessingTester(unittest.TestCase):     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...      size=None,         do_rescale=True,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],        ...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `do_rescale`

Occurrences: 6

Context: ...       do_resize=True,         size=None,         do_rescale=True,         do_normalize=True,         image_me...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...esolution=30,         max_resolution=400,         do_resize=True,         size=None,         do_rescale=True,...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `equal_resolution`

Occurrences: 3

Context: ...size["width"]      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `expected_output_image_shape`

Occurrences: 1

Context: ...            "size": self.size,         }      def expected_output_image_shape(self, images):         return self.num_channels, ...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `fast_image_processing_class`

Occurrences: 1

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = DepthProImageProcessorFast if is_torchvision_av...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...    image_processor = self.image_processing_class.from_dict(self.image_processor_dict)         self.assertEqu...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `image_mean`

Occurrences: 6

Context: ..._rescale=True,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `image_processing`

Occurrences: 9

Context: ...ef test_image_processor_properties(self):         image_processing = self.image_processing_class(**self.image_proces...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `image_processing_class`

Occurrences: 4

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = DepthProImageProcessor if is_vision_available()...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...ge_processor_from_dict_with_kwargs(self):         image_processor = self.image_processing_class.from_dict(self.imag...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `image_processor_dict`

Occurrences: 4

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `image_processor_tester`

Occurrences: 2

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = DepthProImageProcessingTester(self)      @prope...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `image_std`

Occurrences: 6

Context: ...True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5],     ):         super().__init__(...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...ch, require_vision from transformers.utils import is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ansformers.utils import is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         do_resize=True,         size=None,  ...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         do_resize...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `prepare_image_inputs`

Occurrences: 3

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_vision_available():     from transformers...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ..._mean         self.image_std = image_std      def prepare_image_processor_dict(self):         return {             "image_mean":...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ... unittest  from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torchvision_ava...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `rescale_factor`

Occurrences: 1

Context: ...       self.assertTrue(hasattr(image_processing, "rescale_factor"))         self.assertTrue(hasattr(image_processi...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... if is_torchvision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...e(hasattr(image_processing, "resample"))      def test_image_processor_from_dict_with_kwargs(self):         image_processor = self.image_proce...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         image_processing = self.image_proc...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...the License.   import unittest  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ations under the License.   import unittest  from transformers.testing_utils import require_torch, require_visio...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ations under the License.   import unittest  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torchvision_available, is_vision_availa...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ons and # limitations under the License.   import unittest  from transformers.testing_utils import require_t...

[View in documentation](test_image_processing_depth_pro.py_docs.md)

