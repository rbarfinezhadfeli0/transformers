# Keywords: test_image_processing_deepseek_vl.py

**File**: `tests/models/deepseek_vl/test_image_processing_deepseek_vl.py`
**Keywords extracted**: 62

---

## Keyword Index

### `DeepseekVLImageProcessingTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class DeepseekVLImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `DeepseekVLImageProcessingTester`

Occurrences: 2

Context: ...TImageProcessingTester with ViT->DeepseekVL class DeepseekVLImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `DeepseekVLImageProcessor`

Occurrences: 2

Context: ..._vision_available():     from transformers import DeepseekVLImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `DeepseekVLImageProcessorFast`

Occurrences: 2

Context: ...ion_available():         from transformers import DeepseekVLImageProcessorFast   # Copied from tests.models.vit.test_image_proce...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available(): ...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = DeepseekVLImagePro...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...VL class DeepseekVLImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...   reason="Skipping as do_center_crop is True and center_crop functions are not equivalent for fast and slow pr...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `do_center_crop`

Occurrences: 3

Context: ...         if hasattr(self.image_processor_tester, "do_center_crop") and self.image_processor_tester.do_center_crop:...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...       do_resize=True,         size=None,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],        ...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...esolution=30,         max_resolution=400,         do_resize=True,         size=None,         do_normalize=Tru...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `dummy_images`

Occurrences: 3

Context: ... fast and slow processors"             )          dummy_images = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `encoding_fast`

Occurrences: 2

Context: ...r_slow(dummy_images, return_tensors=None)         encoding_fast = image_processor_fast(dummy_images, return_tenso...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `encoding_slow`

Occurrences: 3

Context: ...ssing_class(**self.image_processor_dict)          encoding_slow = image_processor_slow(dummy_images, return_tenso...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `equal_resolution`

Occurrences: 4

Context: ...ize, max_size      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `expected_output_image_shape`

Occurrences: 1

Context: ...: self.size,         }      # Ignore copy     def expected_output_image_shape(self, images):         max_size = max(self.size["...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `fast_image_processing_class`

Occurrences: 3

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = DeepseekVLImageProcessorFast if is_torchvision_...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...         image_processor = image_processing_class.from_dict(self.image_processor_dict)             self.asser...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...w_fast_tensors_equivalence(                 torch.from_numpy(encoding_slow.pixel_values[i]), encoding_fast.pix...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `image_mean`

Occurrences: 6

Context: ...    size=None,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `image_processing`

Occurrences: 6

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `image_processing_class`

Occurrences: 8

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = DeepseekVLImageProcessor if is_vision_available...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...g_class in self.image_processor_list:             image_processor = image_processing_class.from_dict(self.image_pro...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `image_processor_dict`

Occurrences: 6

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `image_processor_fast`

Occurrences: 2

Context: ...essing_class(**self.image_processor_dict)         image_processor_fast = self.fast_image_processing_class(**self.image_p...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `image_processor_list`

Occurrences: 2

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `image_processor_slow`

Occurrences: 2

Context: ...ts(equal_resolution=False, torchify=True)         image_processor_slow = self.image_processing_class(**self.image_proces...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `image_processor_tester`

Occurrences: 5

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = DeepseekVLImageProcessingTester(self)      @pro...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `image_std`

Occurrences: 6

Context: ...True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5],     ):         size = size if si...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         do_resize=True,         size=None,  ...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `max_size`

Occurrences: 3

Context: ...xpected_output_image_shape(self, images):         max_size = max(self.size["height"], self.size["width"])   ...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         do_resize...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ... for BC)         for i in range(len(encoding_slow.pixel_values)):             self._assert_slow_fast_tensors_equ...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `prepare_image_inputs`

Occurrences: 4

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available():     import torch   if ...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ..._mean         self.image_std = image_std      def prepare_image_processor_dict(self):         return {             "image_mean":...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ... unittest  from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `require_vision`

Occurrences: 3

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...ncoding_slow = image_processor_slow(dummy_images, return_tensors=None)         encoding_fast = image_processor_fas...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... if is_torchvision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 1

Context: ...   @unittest.skip(reason="Not supported")     def test_call_numpy_4_channels(self):         pass ...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `test_fast_image_processor`

Occurrences: 1

Context: ...if not self.test_slow_image_processor or not self.test_fast_image_processor:             self.skipTest(reason="Skipping slow/...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `test_image_processing_vit`

Occurrences: 1

Context: ...ageProcessorFast   # Copied from tests.models.vit.test_image_processing_vit.ViTImageProcessingTester with ViT->DeepseekVL cla...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...tTrue(hasattr(image_processing, "size"))      def test_image_processor_from_dict_with_kwargs(self):         for image_processing_class in self...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `test_slow_fast_equivalence_batched`

Occurrences: 1

Context: ...)      @require_vision     @require_torch     def test_slow_fast_equivalence_batched(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `test_slow_image_processor`

Occurrences: 1

Context: ...st_equivalence_batched(self):         if not self.test_slow_image_processor or not self.test_fast_image_processor:           ...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...the License.   import unittest  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `tests.models.vit.test_image_processing_vit.ViTImageProcessingTester`

Occurrences: 1

Context: ...port DeepseekVLImageProcessorFast   # Copied from tests.models.vit.test_image_processing_vit.ViTImageProcessingTester with ViT->DeepseekVL class DeepseekVLImageProcess...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `torch`

Occurrences: 2

Context: ...mage_inputs   if is_torch_available():     import torch   if is_vision_available():     from transformers...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ations under the License.   import unittest  from transformers.testing_utils import require_torch, require_visio...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ations under the License.   import unittest  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ons and # limitations under the License.   import unittest  from transformers.testing_utils import require_t...

[View in documentation](test_image_processing_deepseek_vl.py_docs.md)

