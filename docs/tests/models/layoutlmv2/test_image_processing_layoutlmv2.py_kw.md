# Keywords: test_image_processing_layoutlmv2.py

**File**: `tests/models/layoutlmv2/test_image_processing_layoutlmv2.py`
**Keywords extracted**: 77

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `Image`

Occurrences: 2

Context: ...f is_pytesseract_available():     from PIL import Image      from transformers import LayoutLMv2ImageProc...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...e, )  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available(): ...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `LayoutLMv2ImageProcessingTest`

Occurrences: 1

Context: ...    )   @require_torch @require_pytesseract class LayoutLMv2ImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `LayoutLMv2ImageProcessingTester`

Occurrences: 2

Context: ...rmers import LayoutLMv2ImageProcessorFast   class LayoutLMv2ImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `LayoutLMv2ImageProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import LayoutLMv2ImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `LayoutLMv2ImageProcessorFast`

Occurrences: 2

Context: ...ion_available():         from transformers import LayoutLMv2ImageProcessorFast   class LayoutLMv2ImageProcessingTester:     def ...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = LayoutLMv2ImagePro...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...   class LayoutLMv2ImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `apply_ocr`

Occurrences: 7

Context: ...       do_resize=True,         size=None,         apply_ocr=True,     ):         size = size if size is not N...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...)      # Overriding as we can't use torch.testing.assert_close on int8 tensors     @slow     @require_torch_acce...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...   reason="Skipping as do_center_crop is True and center_crop functions are not equivalent for fast and slow pr...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...t_layoutlmv2_integration_test(self):         from datasets import load_dataset          ds = load_dataset("h...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `do_center_crop`

Occurrences: 3

Context: ...         if hasattr(self.image_processor_tester, "do_center_crop") and self.image_processor_tester.do_center_crop:...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...esolution=30,         max_resolution=400,         do_resize=True,         size=None,         apply_ocr=True, ...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `dummy_image`

Occurrences: 3

Context: ...of the image processors is not defined")          dummy_image = Image.open(             requests.get("http://im...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `dummy_images`

Occurrences: 3

Context: ... fast and slow processors"             )          dummy_images = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `encoding_fast`

Occurrences: 4

Context: ...or_slow(dummy_image, return_tensors="pt")         encoding_fast = image_processor_fast(dummy_image, return_tensor...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `encoding_slow`

Occurrences: 4

Context: ...ssing_class(**self.image_processor_dict)          encoding_slow = image_processor_slow(dummy_image, return_tensor...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `equal_resolution`

Occurrences: 4

Context: ...size["width"]      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `expected_boxes`

Occurrences: 2

Context: ..., 'Ballroom', 'Foyer']]  # noqa: E231             expected_boxes = [[[141, 57, 210, 69], [228, 58, 252, 69], [141,...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `expected_output_image_shape`

Occurrences: 1

Context: ... self.size, "apply_ocr": self.apply_ocr}      def expected_output_image_shape(self, images):         return self.num_channels, ...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `expected_words`

Occurrences: 2

Context: ...es were obtained with Tesseract 5.3.0             expected_words = [['11:14', 'to', '11:39', 'a.m', '11:39', 'to',...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `fast_image_processing_class`

Occurrences: 7

Context: ...essor if is_pytesseract_available() else None     fast_image_processing_class = (         LayoutLMv2ImageProcessorFast if (is_t...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `fixtures_docvqa`

Occurrences: 1

Context: ...t          ds = load_dataset("hf-internal-testing/fixtures_docvqa", split="test")          for image_processing_cla...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...         image_processor = image_processing_class.from_dict(self.image_processor_dict)             self.asser...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `image_processing`

Occurrences: 8

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `image_processing_class`

Occurrences: 13

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = LayoutLMv2ImageProcessor if is_pytesseract_avai...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `image_processor`

Occurrences: 9

Context: ...g_class in self.image_processor_list:             image_processor = image_processing_class.from_dict(self.image_pro...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `image_processor_dict`

Occurrences: 9

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `image_processor_fast`

Occurrences: 4

Context: ...essing_class(**self.image_processor_dict)         image_processor_fast = self.fast_image_processing_class(**self.image_p...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `image_processor_list`

Occurrences: 3

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `image_processor_slow`

Occurrences: 4

Context: ...00039769.jpg", stream=True).raw         )         image_processor_slow = self.image_processing_class(**self.image_proces...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `image_processor_tester`

Occurrences: 5

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = LayoutLMv2ImageProcessingTester(self)      @pro...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `input_image`

Occurrences: 3

Context: ...to run.")          torch.compiler.reset()         input_image = torch.randint(0, 255, (3, 224, 224), dtype=torc...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `is_pytesseract_available`

Occurrences: 4

Context: ...ch_device, ) from transformers.utils import (     is_pytesseract_available,     is_torch_available,     is_torchvision_avail...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ....utils import (     is_pytesseract_available,     is_torch_available,     is_torchvision_available, )  from ...test_im...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...ytesseract_available,     is_torch_available,     is_torchvision_available, )  from ...test_image_processing_common import I...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...egration_test(self):         from datasets import load_dataset          ds = load_dataset("hf-internal-testing/f...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         do_resize=True,         size=None,  ...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         do_resize...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `output_compiled`

Occurrences: 2

Context: ...(image_processor, mode="reduce-overhead")         output_compiled = image_processor(input_image, device=torch_devic...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `output_eager`

Occurrences: 2

Context: ...essing_class(**self.image_processor_dict)         output_eager = image_processor(input_image, device=torch_devic...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...port unittest  import pytest import requests from packaging import version  from transformers.testing_utils i...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `pixel_values`

Occurrences: 8

Context: ...sors="pt")              self.assertEqual(encoding.pixel_values.shape, (1, 3, 224, 224))             self.assertE...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `prepare_image_inputs`

Occurrences: 4

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available():     import torch  if i...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ... size         self.apply_ocr = apply_ocr      def prepare_image_processor_dict(self):         return {"do_resize": self.do_resiz...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...tions under the License.  import unittest  import pytest import requests from packaging import version  fr...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `requests`

Occurrences: 2

Context: ...e License.  import unittest  import pytest import requests from packaging import version  from transformers....

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `require_pytesseract`

Occurrences: 2

Context: ...ion  from transformers.testing_utils import (     require_pytesseract,     require_torch,     require_torch_accelerator...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...sting_utils import (     require_pytesseract,     require_torch,     require_torch_accelerator,     require_visio...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...(     require_pytesseract,     require_torch,     require_torch_accelerator,     require_vision,     slow,     torch_device, ...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `require_vision`

Occurrences: 4

Context: ...require_torch,     require_torch_accelerator,     require_vision,     slow,     torch_device, ) from transformers....

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `return_tensors`

Occurrences: 8

Context: ...]              encoding = image_processing(image, return_tensors="pt")              self.assertEqual(encoding.pixe...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...pytesseract_available()) else None     )      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `test_can_compile_fast_image_processor`

Occurrences: 1

Context: ...ision     @pytest.mark.torch_compile_test     def test_can_compile_fast_image_processor(self):         if self.fast_image_processing_clas...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `test_fast_image_processor`

Occurrences: 2

Context: ...if not self.test_slow_image_processor or not self.test_fast_image_processor:             self.skipTest(reason="Skipping slow/...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...ailable,     is_torchvision_available, )  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...(hasattr(image_processing, "apply_ocr"))      def test_image_processor_from_dict_with_kwargs(self):         for image_processing_class in self...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `test_layoutlmv2_integration_test`

Occurrences: 1

Context: ...ion is not correct in ci. @Arthur FIXME")     def test_layoutlmv2_integration_test(self):         from datasets import load_dataset ...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `test_slow_fast_equivalence`

Occurrences: 1

Context: ...)      @require_vision     @require_torch     def test_slow_fast_equivalence(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `test_slow_fast_equivalence_batched`

Occurrences: 1

Context: ...)      @require_vision     @require_torch     def test_slow_fast_equivalence_batched(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `test_slow_image_processor`

Occurrences: 2

Context: ..._slow_fast_equivalence(self):         if not self.test_slow_image_processor or not self.test_fast_image_processor:           ...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ... from packaging import version  from transformers.testing_utils import (     require_pytesseract,     require_tor...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `torch`

Occurrences: 8

Context: ...mage_inputs   if is_torch_available():     import torch  if is_pytesseract_available():     from PIL impo...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ..._accelerator     @require_vision     @pytest.mark.torch_compile_test     def test_can_compile_fast_image_processor(sel...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `torch_device`

Occurrences: 3

Context: ...ch_accelerator,     require_vision,     slow,     torch_device, ) from transformers.utils import (     is_pytess...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...port requests from packaging import version  from transformers.testing_utils import (     require_pytesseract,  ...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...port requests from packaging import version  from transformers.testing_utils import (     require_pytesseract,     require_tor...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...equire_vision,     slow,     torch_device, ) from transformers.utils import (     is_pytesseract_available,     is_tor...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ions and # limitations under the License.  import unittest  import pytest import requests from packaging imp...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

### `version`

Occurrences: 4

Context: ...port pytest import requests from packaging import version  from transformers.testing_utils import (     req...

[View in documentation](test_image_processing_layoutlmv2.py_docs.md)

