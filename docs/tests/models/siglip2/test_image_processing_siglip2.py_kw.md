# Keywords: test_image_processing_siglip2.py

**File**: `tests/models/siglip2/test_image_processing_siglip2.py`
**Keywords extracted**: 71

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `Image`

Occurrences: 2

Context: ...h   if is_vision_available():     from PIL import Image      from transformers import Siglip2ImageProcess...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs from ...test_processing_com...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `Siglip2ImageProcessingTest`

Occurrences: 1

Context: ....CLIPImageProcessingTest with CLIP->Siglip2 class Siglip2ImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `Siglip2ImageProcessingTester`

Occurrences: 2

Context: ...sformers import Siglip2ImageProcessorFast   class Siglip2ImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `Siglip2ImageProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import Siglip2ImageProcessor   if is_torchvision_available():     from transfo...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `Siglip2ImageProcessorFast`

Occurrences: 2

Context: ...hvision_available():     from transformers import Siglip2ImageProcessorFast   class Siglip2ImageProcessingTester:     def __i...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = Siglip2ImageProces...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ast   class Siglip2ImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...   reason="Skipping as do_center_crop is True and center_crop functions are not equivalent for fast and slow pr...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `do_center_crop`

Occurrences: 3

Context: ...         if hasattr(self.image_processor_tester, "do_center_crop") and self.image_processor_tester.do_center_crop:...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...ale=True,         rescale_factor=1 / 255,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],        ...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `do_rescale`

Occurrences: 6

Context: ...       do_resize=True,         size=None,         do_rescale=True,         rescale_factor=1 / 255,         do_...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...esolution=30,         max_resolution=400,         do_resize=True,         size=None,         do_rescale=True,...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `dummy_image`

Occurrences: 3

Context: ...of the image processors is not defined")          dummy_image = load_image(url_to_local_path("http://images.coc...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `dummy_images`

Occurrences: 3

Context: ... fast and slow processors"             )          dummy_images = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `encoding_fast`

Occurrences: 4

Context: ...or_slow(dummy_image, return_tensors="pt")         encoding_fast = image_processor_fast(dummy_image, return_tensor...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `encoding_slow`

Occurrences: 4

Context: ...ssing_class(**self.image_processor_dict)          encoding_slow = image_processor_slow(dummy_image, return_tensor...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `equal_resolution`

Occurrences: 4

Context: ....num_channels      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `expected_output_image_shape`

Occurrences: 1

Context: ...atches": self.max_num_patches,         }      def expected_output_image_shape(self, images):         return self.max_num_patche...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `fast_image_processing_class`

Occurrences: 5

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = Siglip2ImageProcessorFast if is_torchvision_ava...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...         image_processor = image_processing_class.from_dict(self.image_processor_dict)             self.asser...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `image_mean`

Occurrences: 6

Context: ...actor=1 / 255,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `image_processing`

Occurrences: 10

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `image_processing_class`

Occurrences: 10

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = Siglip2ImageProcessor if is_vision_available() ...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ...g_class in self.image_processor_list:             image_processor = image_processing_class.from_dict(self.image_pro...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `image_processor_dict`

Occurrences: 8

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `image_processor_fast`

Occurrences: 4

Context: ...essing_class(**self.image_processor_dict)         image_processor_fast = self.fast_image_processing_class(**self.image_p...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `image_processor_list`

Occurrences: 2

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `image_processor_slow`

Occurrences: 4

Context: ...codataset.org/val2017/000000039769.jpg"))         image_processor_slow = self.image_processing_class(**self.image_proces...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `image_processor_tester`

Occurrences: 5

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = Siglip2ImageProcessingTester(self)      @proper...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `image_std`

Occurrences: 6

Context: ...True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5],         resample=None,         p...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...the License.   import unittest  from transformers.image_utils import load_image from transformers.testing_utils...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...ch, require_vision from transformers.utils import is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ansformers.utils import is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...rt unittest  from transformers.image_utils import load_image from transformers.testing_utils import require_to...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `max_num_patches`

Occurrences: 10

Context: ...    resample=None,         patch_size=16,         max_num_patches=256,     ):         size = size if size is not No...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         do_resize=True,         size=None,  ...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         do_resize...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `patch_size`

Occurrences: 11

Context: ...d=[0.5, 0.5, 0.5],         resample=None,         patch_size=16,         max_num_patches=256,     ):         s...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ...ssert_slow_fast_tensors_equivalence(encoding_slow.pixel_values, encoding_fast.pixel_values)      # increase mean...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `prepare_image_inputs`

Occurrences: 4

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs from ...test_processing_common import url_to_loca...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ...  self.max_num_patches = max_num_patches      def prepare_image_processor_dict(self):         return {             "do_resize": ...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...load_image from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torchvision_ava...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `rescale_factor`

Occurrences: 6

Context: ...      size=None,         do_rescale=True,         rescale_factor=1 / 255,         do_normalize=True,         image...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...encoding_slow = image_processor_slow(dummy_image, return_tensors="pt")         encoding_fast = image_processor_fas...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... if is_torchvision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 1

Context: ...reason="not supported")     # Ignore copy     def test_call_numpy_4_channels(self):         pass      # Ignore copy     def te...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `test_fast_image_processor`

Occurrences: 2

Context: ...if not self.test_slow_image_processor or not self.test_fast_image_processor:             self.skipTest(reason="Skipping slow/...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `test_image_processing_clip`

Occurrences: 1

Context: ...h @require_vision # Copied from tests.models.clip.test_image_processing_clip.CLIPImageProcessingTest with CLIP->Siglip2 class ...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...g, "max_num_patches"))      # Ignore copy     def test_image_processor_from_dict_with_kwargs(self):         for image_processing_class in self...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...image_processor_dict()      # Ignore copy     def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...ProcessingTestMixin, prepare_image_inputs from ...test_processing_common import url_to_local_path   if is_vision_available...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `test_slow_fast_equivalence`

Occurrences: 1

Context: ...ls(self):         pass      # Ignore copy     def test_slow_fast_equivalence(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `test_slow_fast_equivalence_batched`

Occurrences: 1

Context: ...lerance to 1e-3 -> 2e-3     # Ignore copy     def test_slow_fast_equivalence_batched(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `test_slow_image_processor`

Occurrences: 2

Context: ..._slow_fast_equivalence(self):         if not self.test_slow_image_processor or not self.test_fast_image_processor:           ...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...s.image_utils import load_image from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `tests.models.clip.test_image_processing_clip.CLIPImageProcessingTest`

Occurrences: 1

Context: ... )   @require_torch @require_vision # Copied from tests.models.clip.test_image_processing_clip.CLIPImageProcessingTest with CLIP->Siglip2 class Siglip2ImageProcessingTe...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...ations under the License.   import unittest  from transformers.image_utils import load_image from transformers.t...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...ations under the License.   import unittest  from transformers.image_utils import load_image from transformers.testing_utils...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...m transformers.image_utils import load_image from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torchvision_available, is_vision_availa...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ons and # limitations under the License.   import unittest  from transformers.image_utils import load_image ...

[View in documentation](test_image_processing_siglip2.py_docs.md)

### `url_to_local_path`

Occurrences: 2

Context: ...mage_inputs from ...test_processing_common import url_to_local_path   if is_vision_available():     from PIL import I...

[View in documentation](test_image_processing_siglip2.py_docs.md)

