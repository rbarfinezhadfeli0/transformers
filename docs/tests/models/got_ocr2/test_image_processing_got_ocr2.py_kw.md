# Keywords: test_image_processing_got_ocr2.py

**File**: `tests/models/got_ocr2/test_image_processing_got_ocr2.py`
**Keywords extracted**: 70

---

## Keyword Index

### `GotOcr2ImageProcessingTester`

Occurrences: 2

Context: ...sformers import GotOcr2ImageProcessorFast   class GotOcr2ImageProcessingTester(unittest.TestCase):     def __init__(         sel...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `GotOcr2ImageProcessor`

Occurrences: 2

Context: ..._vision_available():     from transformers import GotOcr2ImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `GotOcr2ImageProcessorFast`

Occurrences: 2

Context: ...ion_available():         from transformers import GotOcr2ImageProcessorFast   class GotOcr2ImageProcessingTester(unittest.Tes...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `GotOcr2ProcessingTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class GotOcr2ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available(): ...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `SizeDict`

Occurrences: 2

Context: ...rt unittest  from transformers.image_utils import SizeDict from transformers.testing_utils import require_to...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ast   class GotOcr2ImageProcessingTester(unittest.TestCase):     def __init__(         self,         parent,...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ImageProcessingTester(unittest.TestCase):     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...mage, return_tensors="pt")          torch.testing.assert_close(encoding_slow.num_patches, encoding_fast.num_patc...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `crop_image_to_patches`

Occurrences: 2

Context: ...ue)[0]         processed_images = image_processor.crop_image_to_patches(             image,             min_patches=1,   ...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `crop_to_patches`

Occurrences: 9

Context: ...age_processing_class(**self.image_processor_dict, crop_to_patches=True)         image_processor_fast = self.fast_im...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `do_convert_rgb`

Occurrences: 6

Context: ...std=[0.26862954, 0.26130258, 0.27577711],         do_convert_rgb=True,     ):         super().__init__()         s...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...       do_resize=True,         size=None,         do_normalize=True,         image_mean=[0.48145466, 0.4578275, ...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...esolution=30,         max_resolution=400,         do_resize=True,         size=None,         do_normalize=Tru...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `dummy_image`

Occurrences: 3

Context: ...w_fast_equivalence_crop_to_patches(self):         dummy_image = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `dummy_images`

Occurrences: 5

Context: ...       # different resolutions in between         dummy_images = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `encoding_fast`

Occurrences: 6

Context: ...or_slow(dummy_image, return_tensors="pt")         encoding_fast = image_processor_fast(dummy_image, return_tensor...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `encoding_slow`

Occurrences: 6

Context: ...ge_processor_dict, crop_to_patches=True)          encoding_slow = image_processor_slow(dummy_image, return_tensor...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `equal_resolution`

Occurrences: 9

Context: ...size["width"]      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `expected_output_image_shape`

Occurrences: 1

Context: ...ert_rgb": self.do_convert_rgb,         }      def expected_output_image_shape(self, images):         return self.num_channels, ...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `fast_image_processing_class`

Occurrences: 3

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = GotOcr2ImageProcessorFast if is_torchvision_ava...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `get_number_of_image_patches`

Occurrences: 6

Context: ..._dict)             num_patches = image_processing.get_number_of_image_patches(height=100, width=100, images_kwargs={})         ...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `image_mean`

Occurrences: 6

Context: ...    size=None,         do_normalize=True,         image_mean=[0.48145466, 0.4578275, 0.40821073],         imag...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `image_processing`

Occurrences: 7

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `image_processing_class`

Occurrences: 7

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = GotOcr2ImageProcessor if is_vision_available() ...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `image_processor`

Occurrences: 11

Context: ...g_class in self.image_processor_list:             image_processor = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `image_processor_dict`

Occurrences: 9

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `image_processor_fast`

Occurrences: 4

Context: ...age_processor_dict, crop_to_patches=True)         image_processor_fast = self.fast_image_processing_class(**self.image_p...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `image_processor_list`

Occurrences: 4

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processor = image_processing_c...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `image_processor_slow`

Occurrences: 4

Context: ...qual_resolution=False, torchify=True)[0]          image_processor_slow = self.image_processing_class(**self.image_proces...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `image_processor_tester`

Occurrences: 8

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = GotOcr2ImageProcessingTester(self)      @proper...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `image_std`

Occurrences: 6

Context: ...mean=[0.48145466, 0.4578275, 0.40821073],         image_std=[0.26862954, 0.26130258, 0.27577711],         do_...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...the License.   import unittest  from transformers.image_utils import SizeDict from transformers.testing_utils i...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `images_kwargs`

Occurrences: 6

Context: ...et_number_of_image_patches(height=100, width=100, images_kwargs={})             self.assertEqual(num_patches, 1) ...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `max_patches`

Occurrences: 3

Context: ...    image,             min_patches=1,             max_patches=6,             use_thumbnail=True,             pa...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         do_resize=True,         size=None,  ...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `min_patches`

Occurrences: 2

Context: ..._image_to_patches(             image,             min_patches=1,             max_patches=6,             use_thu...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         do_resize...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `num_patches`

Occurrences: 16

Context: ...         torch.testing.assert_close(encoding_slow.num_patches, encoding_fast.num_patches)         self._assert_...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `patch_size`

Occurrences: 2

Context: ...es=6,             use_thumbnail=True,             patch_size={"height": 20, "width": 20},         )         se...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ...ssert_slow_fast_tensors_equivalence(encoding_slow.pixel_values, encoding_fast.pixel_values)      def test_slow_f...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `prepare_image_inputs`

Occurrences: 9

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available():     import torch  if i...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ...    self.do_convert_rgb = do_convert_rgb      def prepare_image_processor_dict(self):         return {             "do_resize": ...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `processed_images`

Occurrences: 6

Context: ...s(equal_resolution=True, numpify=True)[0]         processed_images = image_processor.crop_image_to_patches(         ...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...t SizeDict from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...encoding_slow = image_processor_slow(dummy_image, return_tensors="pt")         encoding_fast = image_processor_fas...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... if is_torchvision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `test_crop_to_patches`

Occurrences: 1

Context: ...ixel_values, encoding_fast.pixel_values)      def test_crop_to_patches(self):         # test slow image processor       ...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `test_get_num_patches_without_images`

Occurrences: 1

Context: ...l(processed_images.shape[-2:], (20, 20))      def test_get_num_patches_without_images(self):         for image_processing_class in self...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `test_slow_fast_equivalence_batched_crop_to_patches`

Occurrences: 1

Context: ...ixel_values, encoding_fast.pixel_values)      def test_slow_fast_equivalence_batched_crop_to_patches(self):         # Prepare image inputs so that we ...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `test_slow_fast_equivalence_crop_to_patches`

Occurrences: 1

Context: ...attr(image_processor, "do_convert_rgb"))      def test_slow_fast_equivalence_crop_to_patches(self):         dummy_image = self.image_processor...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ers.image_utils import SizeDict from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `torch`

Occurrences: 3

Context: ...mage_inputs   if is_torch_available():     import torch  if is_vision_available():     from transformers ...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...ations under the License.   import unittest  from transformers.image_utils import SizeDict from transformers.tes...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...ations under the License.   import unittest  from transformers.image_utils import SizeDict from transformers.testing_utils i...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...rom transformers.image_utils import SizeDict from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ons and # limitations under the License.   import unittest  from transformers.image_utils import SizeDict fr...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

### `use_thumbnail`

Occurrences: 2

Context: ...patches=1,             max_patches=6,             use_thumbnail=True,             patch_size={"height": 20, "widt...

[View in documentation](test_image_processing_got_ocr2.py_docs.md)

