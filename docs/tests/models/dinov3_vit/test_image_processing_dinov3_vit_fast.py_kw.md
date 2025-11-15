# Keywords: test_image_processing_dinov3_vit_fast.py

**File**: `tests/models/dinov3_vit/test_image_processing_dinov3_vit_fast.py`
**Keywords extracted**: 47

---

## Keyword Index

### `DINOv3ViTImageProcessingTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class DINOv3ViTImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `DINOv3ViTImageProcessingTester`

Occurrences: 2

Context: ...ormers import DINOv3ViTImageProcessorFast   class DINOv3ViTImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `DINOv3ViTImageProcessorFast`

Occurrences: 2

Context: ...hvision_available():     from transformers import DINOv3ViTImageProcessorFast   class DINOv3ViTImageProcessingTester:     def _...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torchvision_availab...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = None     fast_imag...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...t   class DINOv3ViTImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...       self.assertTrue(hasattr(image_processing, "center_crop"))             self.assertTrue(hasattr(image_proc...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `crop_size`

Occurrences: 11

Context: ...  size=None,         do_center_crop=True,         crop_size=None,         do_normalize=True,         image_me...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `do_center_crop`

Occurrences: 6

Context: ...       do_resize=True,         size=None,         do_center_crop=True,         crop_size=None,         do_normaliz...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `do_convert_rgb`

Occurrences: 6

Context: ...std=[0.26862954, 0.26130258, 0.27577711],         do_convert_rgb=True,     ):         super().__init__()         s...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...center_crop=True,         crop_size=None,         do_normalize=True,         image_mean=[0.48145466, 0.4578275, ...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...esolution=30,         max_resolution=400,         do_resize=True,         size=None,         do_center_crop=T...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `equal_resolution`

Occurrences: 3

Context: ...size["width"]      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `expected_output_image_shape`

Occurrences: 1

Context: ...ert_rgb": self.do_convert_rgb,         }      def expected_output_image_shape(self, images):         return self.num_channels, ...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `fast_image_processing_class`

Occurrences: 1

Context: ....TestCase):     image_processing_class = None     fast_image_processing_class = DINOv3ViTImageProcessorFast if is_torchvision_a...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...         image_processor = image_processing_class.from_dict(self.image_processor_dict)             self.asser...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `image_mean`

Occurrences: 6

Context: ...rop_size=None,         do_normalize=True,         image_mean=[0.48145466, 0.4578275, 0.40821073],         imag...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `image_processing`

Occurrences: 9

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `image_processing_class`

Occurrences: 6

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = None     fast_image_processing_class = DINOv3Vi...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `image_processor`

Occurrences: 5

Context: ...g_class in self.image_processor_list:             image_processor = image_processing_class.from_dict(self.image_pro...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `image_processor_dict`

Occurrences: 4

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `image_processor_list`

Occurrences: 2

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `image_processor_tester`

Occurrences: 2

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = DINOv3ViTImageProcessingTester(self)      @prop...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `image_std`

Occurrences: 6

Context: ...mean=[0.48145466, 0.4578275, 0.40821073],         image_std=[0.26862954, 0.26130258, 0.27577711],         do_...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...ch, require_vision from transformers.utils import is_torchvision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         do_resize=True,         size=None,  ...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         do_resize...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `prepare_image_inputs`

Occurrences: 3

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torchvision_available():     from transfo...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ...    self.do_convert_rgb = do_convert_rgb      def prepare_image_processor_dict(self):         return {             "do_resize": ...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ... unittest  from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torchvision_ava...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...ne     test_slow_image_processor = False      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `shortest_edge`

Occurrences: 2

Context: ...()         size = size if size is not None else {"shortest_edge": 20}         crop_size = crop_size if crop_size ...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rs.utils import is_torchvision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...ttr(image_processing, "do_convert_rgb"))      def test_image_processor_from_dict_with_kwargs(self):         for image_processing_class in self...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `test_slow_image_processor`

Occurrences: 1

Context: ...rFast if is_torchvision_available() else None     test_slow_image_processor = False      def setUp(self):         super().set...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ... the License.  import unittest  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...tations under the License.  import unittest  from transformers.testing_utils import require_torch, require_visio...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...tations under the License.  import unittest  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torchvision_available  from ...test_ima...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  from transformers.testing_utils import require_t...

[View in documentation](test_image_processing_dinov3_vit_fast.py_docs.md)

