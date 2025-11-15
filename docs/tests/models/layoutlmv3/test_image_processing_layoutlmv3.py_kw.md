# Keywords: test_image_processing_layoutlmv3.py

**File**: `tests/models/layoutlmv3/test_image_processing_layoutlmv3.py`
**Keywords extracted**: 48

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_pytesseract_availab...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `LayoutLMv3ImageProcessingTest`

Occurrences: 1

Context: ...    )   @require_torch @require_pytesseract class LayoutLMv3ImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `LayoutLMv3ImageProcessingTester`

Occurrences: 2

Context: ...rmers import LayoutLMv3ImageProcessorFast   class LayoutLMv3ImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `LayoutLMv3ImageProcessor`

Occurrences: 2

Context: ...sseract_available():     from transformers import LayoutLMv3ImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `LayoutLMv3ImageProcessorFast`

Occurrences: 2

Context: ...ion_available():         from transformers import LayoutLMv3ImageProcessorFast   class LayoutLMv3ImageProcessingTester:     def ...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = LayoutLMv3ImagePro...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...   class LayoutLMv3ImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `apply_ocr`

Occurrences: 7

Context: ...       do_resize=True,         size=None,         apply_ocr=True,     ):         size = size if size is not N...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...t_LayoutLMv3_integration_test(self):         from datasets import load_dataset          ds = load_dataset("h...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...esolution=30,         max_resolution=400,         do_resize=True,         size=None,         apply_ocr=True, ...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `equal_resolution`

Occurrences: 3

Context: ...size["width"]      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `expected_output_image_shape`

Occurrences: 1

Context: ... self.size, "apply_ocr": self.apply_ocr}      def expected_output_image_shape(self, images):         return self.num_channels, ...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `expected_words`

Occurrences: 2

Context: ...es were obtained with Tesseract 5.3.0             expected_words = [['11:14', 'to', '11:39', 'a.m', '11:39', 'to',...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `fast_image_processing_class`

Occurrences: 1

Context: ...essor if is_pytesseract_available() else None     fast_image_processing_class = (         LayoutLMv3ImageProcessorFast if (is_t...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `fixtures_docvqa`

Occurrences: 1

Context: ...t          ds = load_dataset("hf-internal-testing/fixtures_docvqa", split="test")          # with apply_OCR = True ...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...         image_processor = image_processing_class.from_dict(self.image_processor_dict)             self.asser...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `image_processing`

Occurrences: 4

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `image_processing_class`

Occurrences: 9

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = LayoutLMv3ImageProcessor if is_pytesseract_avai...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `image_processor`

Occurrences: 8

Context: ...g_class in self.image_processor_list:             image_processor = image_processing_class.from_dict(self.image_pro...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `image_processor_dict`

Occurrences: 4

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `image_processor_list`

Occurrences: 3

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `image_processor_tester`

Occurrences: 2

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = LayoutLMv3ImageProcessingTester(self)      @pro...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `is_pytesseract_available`

Occurrences: 4

Context: ...act, require_torch from transformers.utils import is_pytesseract_available, is_torchvision_available  from ...test_image_pro...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...ansformers.utils import is_pytesseract_available, is_torchvision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...egration_test(self):         from datasets import load_dataset          ds = load_dataset("hf-internal-testing/f...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         do_resize=True,         size=None,  ...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         do_resize...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...sors="pt")              self.assertEqual(encoding.pixel_values.shape, (1, 3, 224, 224))             self.assertE...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `prepare_image_inputs`

Occurrences: 3

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_pytesseract_available():     from transfo...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ... size         self.apply_ocr = apply_ocr      def prepare_image_processor_dict(self):         return {"do_resize": self.do_resiz...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `require_pytesseract`

Occurrences: 2

Context: ... unittest  from transformers.testing_utils import require_pytesseract, require_torch from transformers.utils import is_...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...formers.testing_utils import require_pytesseract, require_torch from transformers.utils import is_pytesseract_ava...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...")              encoding = image_processor(image, return_tensors="pt")              self.assertEqual(encoding.pixe...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...pytesseract_available()) else None     )      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `test_LayoutLMv3_integration_test`

Occurrences: 1

Context: ...essor.size, {"height": 42, "width": 42})      def test_LayoutLMv3_integration_test(self):         from datasets import load_dataset ...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...ract_available, is_torchvision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...(hasattr(image_processing, "apply_ocr"))      def test_image_processor_from_dict_with_kwargs(self):         for image_processing_class in self...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...the License.   import unittest  from transformers.testing_utils import require_pytesseract, require_torch from tr...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ations under the License.   import unittest  from transformers.testing_utils import require_pytesseract, require...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ations under the License.   import unittest  from transformers.testing_utils import require_pytesseract, require_torch from tr...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...ls import require_pytesseract, require_torch from transformers.utils import is_pytesseract_available, is_torchvision_a...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ons and # limitations under the License.   import unittest  from transformers.testing_utils import require_p...

[View in documentation](test_image_processing_layoutlmv3.py_docs.md)

