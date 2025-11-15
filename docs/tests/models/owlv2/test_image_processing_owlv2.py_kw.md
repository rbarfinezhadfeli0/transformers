# Keywords: test_image_processing_owlv2.py

**File**: `tests/models/owlv2/test_image_processing_owlv2.py`
**Keywords extracted**: 62

---

## Keyword Index

### `AutoProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import AutoProcessor, Owlv2ForObjectDetection, Owlv2ImageProcessor  if...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `Image`

Occurrences: 3

Context: ...s   if is_vision_available():     from PIL import Image      from transformers import AutoProcessor, Owlv...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_vision_available():...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `Owlv2ImageProcessingTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class Owlv2ImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `Owlv2ImageProcessingTester`

Occurrences: 2

Context: ...ansformers import Owlv2ImageProcessorFast   class Owlv2ImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `Owlv2ImageProcessorFast`

Occurrences: 2

Context: ...):     import torch      from transformers import Owlv2ImageProcessorFast   class Owlv2ImageProcessingTester:     def __ini...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = Owlv2ImageProcesso...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...rFast   class Owlv2ImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...oxes = results["boxes"]             torch.testing.assert_close(boxes, expected_boxes, atol=1e-1, rtol=1e-1)     ...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `do_convert_rgb`

Occurrences: 3

Context: ...std=[0.26862954, 0.26130258, 0.27577711],         do_convert_rgb=True,     ):         self.parent = parent        ...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...       do_resize=True,         size=None,         do_normalize=True,         image_mean=[0.48145466, 0.4578275, ...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...esolution=30,         max_resolution=400,         do_resize=True,         size=None,         do_normalize=Tru...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `equal_resolution`

Occurrences: 3

Context: ...size["width"]      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `expected_boxes`

Occurrences: 3

Context: ...       target_size = image.size[::-1]             expected_boxes = torch.tensor(                 [                ...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `expected_output_image_shape`

Occurrences: 1

Context: ...  "image_std": self.image_std,         }      def expected_output_image_shape(self, images):         return self.num_channels, ...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `fast_image_processing_class`

Occurrences: 1

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = Owlv2ImageProcessorFast if is_torchvision_avail...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...         image_processor = image_processing_class.from_dict(self.image_processor_dict)             self.asser...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...6-ensemble"             processor = AutoProcessor.from_pretrained(checkpoint, use_fast=use_fast)             model ...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `image_mean`

Occurrences: 6

Context: ...    size=None,         do_normalize=True,         image_mean=[0.48145466, 0.4578275, 0.40821073],         imag...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `image_processing`

Occurrences: 6

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `image_processing_class`

Occurrences: 8

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = Owlv2ImageProcessor if is_vision_available() el...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...g_class in self.image_processor_list:             image_processor = image_processing_class.from_dict(self.image_pro...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `image_processor_dict`

Occurrences: 4

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `image_processor_list`

Occurrences: 3

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `image_processor_tester`

Occurrences: 2

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = Owlv2ImageProcessingTester(self)      @property...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `image_std`

Occurrences: 6

Context: ...mean=[0.48145466, 0.4578275, 0.40821073],         image_std=[0.26862954, 0.26130258, 0.27577711],         do_...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...quire_vision, slow from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `is_torchvision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         do_resize=True,         size=None,  ...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `mean_value`

Occurrences: 2

Context: ...e, return_tensors="pt").pixel_values              mean_value = round(pixel_values.mean().item(), 4)           ...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         do_resize...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...age], return_tensors="pt")             with torch.no_grad():                 outputs = model(**inputs)     ...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ...tests_samples/COCO/000000039769.png")             pixel_values = processor(image, return_tensors="pt").pixel_val...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `post_process_object_detection`

Occurrences: 2

Context: ... model(**inputs)              results = processor.post_process_object_detection(outputs, threshold=0.2, target_sizes=[target_size...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `prepare_image_inputs`

Occurrences: 3

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_vision_available():     from PIL import I...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ...    self.do_convert_rgb = do_convert_rgb      def prepare_image_processor_dict(self):         return {             "do_resize": ...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ... unittest  from transformers.testing_utils import require_torch, require_vision, slow from transformers.utils imp...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision, slow from transformers.utils import is_torch_ava...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...png")             pixel_values = processor(image, return_tensors="pt").pixel_values              mean_value = roun...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... if is_torchvision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `target_size`

Occurrences: 4

Context: ...9769.png")             text = ["cat"]             target_size = image.size[::-1]             expected_boxes = t...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `target_sizes`

Occurrences: 2

Context: ..._process_object_detection(outputs, threshold=0.2, target_sizes=[target_size])[0]              boxes = results["b...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 1

Context: ...and numpy consistently yet")  # FIXME Amy     def test_call_numpy_4_channels(self):         pass ...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...(hasattr(image_processing, "image_std"))      def test_image_processor_from_dict_with_kwargs(self):         for image_processing_class in self...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `test_image_processor_integration_test`

Occurrences: 1

Context: ..., {"height": 42, "width": 42})      @slow     def test_image_processor_integration_test(self):         for image_processing_class in self...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `test_image_processor_integration_test_resize`

Occurrences: 1

Context: ...ssertEqual(mean_value, 0.2353)      @slow     def test_image_processor_integration_test_resize(self):         for use_fast in [False, True]:    ...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...the License.   import unittest  from transformers.testing_utils import require_torch, require_vision, slow from t...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `tests_samples`

Occurrences: 2

Context: ...             image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")             pixel_values ...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `torch`

Occurrences: 6

Context: ...ageProcessor  if is_torch_available():     import torch      from transformers import Owlv2ImageProcessor...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ations under the License.   import unittest  from transformers.testing_utils import require_torch, require_visio...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ations under the License.   import unittest  from transformers.testing_utils import require_torch, require_vision, slow from t...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...s import require_torch, require_vision, slow from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ons and # limitations under the License.   import unittest  from transformers.testing_utils import require_t...

[View in documentation](test_image_processing_owlv2.py_docs.md)

### `use_fast`

Occurrences: 3

Context: ...cessor_integration_test_resize(self):         for use_fast in [False, True]:             checkpoint = "googl...

[View in documentation](test_image_processing_owlv2.py_docs.md)

