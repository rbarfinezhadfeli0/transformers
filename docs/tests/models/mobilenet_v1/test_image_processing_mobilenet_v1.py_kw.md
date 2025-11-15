# Keywords: test_image_processing_mobilenet_v1.py

**File**: `tests/models/mobilenet_v1/test_image_processing_mobilenet_v1.py`
**Keywords extracted**: 44

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_vision_available():...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `MobileNetV1ImageProcessingTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class MobileNetV1ImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `MobileNetV1ImageProcessingTester`

Occurrences: 2

Context: ...mers import MobileNetV1ImageProcessorFast   class MobileNetV1ImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `MobileNetV1ImageProcessor`

Occurrences: 2

Context: ..._vision_available():     from transformers import MobileNetV1ImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `MobileNetV1ImageProcessorFast`

Occurrences: 2

Context: ...ion_available():         from transformers import MobileNetV1ImageProcessorFast   class MobileNetV1ImageProcessingTester:     def...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = MobileNetV1ImagePr...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...  class MobileNetV1ImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...       self.assertTrue(hasattr(image_processing, "center_crop"))      def test_image_processor_from_dict_with_k...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `crop_size`

Occurrences: 13

Context: ...  size=None,         do_center_crop=True,         crop_size=None,     ):         size = size if size is not N...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `do_center_crop`

Occurrences: 6

Context: ...       do_resize=True,         size=None,         do_center_crop=True,         crop_size=None,     ):         size...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...esolution=30,         max_resolution=400,         do_resize=True,         size=None,         do_center_crop=T...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `equal_resolution`

Occurrences: 3

Context: ...size["width"]      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `expected_output_image_shape`

Occurrences: 1

Context: ...  "crop_size": self.crop_size,         }      def expected_output_image_shape(self, images):         return self.num_channels, ...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `fast_image_processing_class`

Occurrences: 1

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = MobileNetV1ImageProcessorFast if is_torchvision...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...         image_processor = image_processing_class.from_dict(self.image_processor_dict)             self.asser...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `image_processing`

Occurrences: 5

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `image_processing_class`

Occurrences: 6

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = MobileNetV1ImageProcessor if is_vision_availabl...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ...g_class in self.image_processor_list:             image_processor = image_processing_class.from_dict(self.image_pro...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `image_processor_dict`

Occurrences: 4

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `image_processor_list`

Occurrences: 2

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `image_processor_tester`

Occurrences: 2

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = MobileNetV1ImageProcessingTester(self)      @pr...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...ch, require_vision from transformers.utils import is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ansformers.utils import is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         do_resize=True,         size=None,  ...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         do_resize...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `prepare_image_inputs`

Occurrences: 3

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_vision_available():     from transformers...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ..._crop         self.crop_size = crop_size      def prepare_image_processor_dict(self):         return {             "do_resize": ...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ... unittest  from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torchvision_ava...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... if is_torchvision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `shortest_edge`

Occurrences: 3

Context: ...):         size = size if size is not None else {"shortest_edge": 20}         crop_size = crop_size if crop_size ...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...asattr(image_processing, "center_crop"))      def test_image_processor_from_dict_with_kwargs(self):         for image_processing_class in self...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...the License.   import unittest  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ations under the License.   import unittest  from transformers.testing_utils import require_torch, require_visio...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ations under the License.   import unittest  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torchvision_available, is_vision_availa...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ons and # limitations under the License.   import unittest  from transformers.testing_utils import require_t...

[View in documentation](test_image_processing_mobilenet_v1.py_docs.md)

