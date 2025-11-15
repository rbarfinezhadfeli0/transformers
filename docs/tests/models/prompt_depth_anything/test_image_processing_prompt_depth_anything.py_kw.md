# Keywords: test_image_processing_prompt_depth_anything.py

**File**: `tests/models/prompt_depth_anything/test_image_processing_prompt_depth_anything.py`
**Keywords extracted**: 68

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_vision_available():...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `PromptDepthAnythingImageProcessingTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class PromptDepthAnythingImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `PromptDepthAnythingImageProcessingTester`

Occurrences: 2

Context: ...ort PromptDepthAnythingImageProcessorFast   class PromptDepthAnythingImageProcessingTester(unittest.TestCase):     def __init__(         sel...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `PromptDepthAnythingImageProcessor`

Occurrences: 2

Context: ..._vision_available():     from transformers import PromptDepthAnythingImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `PromptDepthAnythingImageProcessorFast`

Occurrences: 2

Context: ...ion_available():         from transformers import PromptDepthAnythingImageProcessorFast   class PromptDepthAnythingImageProcessingTester(...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...PromptDepthAnythingImageProcessingTester(unittest.TestCase):     def __init__(         self,         parent,...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ImageProcessingTester(unittest.TestCase):     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...   reason="Skipping as do_center_crop is True and center_crop functions are not equivalent for fast and slow pr...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `do_center_crop`

Occurrences: 3

Context: ...         if hasattr(self.image_processor_tester, "do_center_crop") and self.image_processor_tester.do_center_crop:...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...       do_resize=True,         size=None,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],        ...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `do_pad`

Occurrences: 3

Context: ...       self.assertTrue(hasattr(image_processing, "do_pad"))             self.assertTrue(hasattr(image_proc...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `do_rescale`

Occurrences: 1

Context: ...       self.assertTrue(hasattr(image_processing, "do_rescale"))             self.assertTrue(hasattr(image_proc...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...esolution=30,         max_resolution=400,         do_resize=True,         size=None,         do_normalize=Tru...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `encoding_fast`

Occurrences: 8

Context: ..._depth=prompt_depth, return_tensors="pt")         encoding_fast = image_processor_fast(image, prompt_depth=prompt...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `encoding_slow`

Occurrences: 8

Context: ..., do_pad=True, size_divisor=51         )          encoding_slow = image_processor_slow(image, prompt_depth=prompt...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `ensure_multiple_of`

Occurrences: 6

Context: ...ocessing_class(size=size, keep_aspect_ratio=True, ensure_multiple_of=32)              image = np.zeros((489, 640, 3)) ...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `equal_resolution`

Occurrences: 4

Context: ...size["width"]      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `expected_output_image_shape`

Occurrences: 1

Context: ...            "size": self.size,         }      def expected_output_image_shape(self, images):         return self.num_channels, ...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `fast_image_processing_class`

Occurrences: 5

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = PromptDepthAnythingImageProcessorFast if is_tor...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...         image_processor = image_processing_class.from_dict(self.image_processor_dict)             self.asser...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `image_mean`

Occurrences: 6

Context: ...    size=None,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `image_processing`

Occurrences: 11

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `image_processing_class`

Occurrences: 14

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = PromptDepthAnythingImageProcessor if is_vision_...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `image_processor`

Occurrences: 8

Context: ...g_class in self.image_processor_list:             image_processor = image_processing_class.from_dict(self.image_pro...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `image_processor_dict`

Occurrences: 4

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `image_processor_fast`

Occurrences: 4

Context: ...2, do_pad=True, size_divisor=51         )         image_processor_fast = self.fast_image_processing_class(             s...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `image_processor_list`

Occurrences: 4

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `image_processor_slow`

Occurrences: 4

Context: ...     size = {"height": 756, "width": 756}         image_processor_slow = self.image_processing_class(             size=s...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `image_processor_tester`

Occurrences: 6

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = PromptDepthAnythingImageProcessingTester(self) ...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `image_std`

Occurrences: 6

Context: ...True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5],     ):         super().__init__(...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...ch, require_vision from transformers.utils import is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ansformers.utils import is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `keep_aspect_ratio`

Occurrences: 6

Context: ...age_processor = image_processing_class(size=size, keep_aspect_ratio=True, ensure_multiple_of=32)              image =...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         do_resize=True,         size=None,  ...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         do_resize...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...ions under the License.   import unittest  import numpy as np  from transformers.testing_utils import req...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `pixel_values`

Occurrences: 10

Context: ...     image = np.zeros((489, 640, 3))              pixel_values = image_processor(image, return_tensors="pt").pix...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `prepare_image_inputs`

Occurrences: 4

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_vision_available():     from transformers...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ..._mean         self.image_std = image_std      def prepare_image_processor_dict(self):         return {             "image_mean":...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `prompt_depth`

Occurrences: 19

Context: ...     image = np.zeros((756, 1008, 3))             prompt_depth = np.random.random((192, 256))              outpu...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `prompt_depth_values`

Occurrences: 2

Context: ...  pixel_values = outputs.pixel_values             prompt_depth_values = outputs.prompt_depth              self.assertEq...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `prompt_depths`

Occurrences: 3

Context: ...uts(equal_resolution=True, torchify=True)         prompt_depths = [np.random.random((192, 256)) for _ in range(ba...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `prompt_scale_to_meter`

Occurrences: 1

Context: ...       self.assertTrue(hasattr(image_processing, "prompt_scale_to_meter"))      def test_image_processor_from_dict_with_k...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...mpy as np  from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `require_vision`

Occurrences: 4

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torchvision_ava...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `rescale_factor`

Occurrences: 1

Context: ...       self.assertTrue(hasattr(image_processing, "rescale_factor"))             self.assertTrue(hasattr(image_proc...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `return_tensors`

Occurrences: 6

Context: ...            pixel_values = image_processor(image, return_tensors="pt").pixel_values              self.assertEqual(...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... if is_torchvision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `size_divisor`

Occurrences: 3

Context: ...       self.assertTrue(hasattr(image_processing, "size_divisor"))             self.assertTrue(hasattr(image_proc...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `test_fast_image_processor`

Occurrences: 2

Context: ...if not self.test_slow_image_processor or not self.test_fast_image_processor:             self.skipTest(reason="Skipping slow/...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...ge_processing, "prompt_scale_to_meter"))      def test_image_processor_from_dict_with_kwargs(self):         for image_processing_class in self...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `test_keep_aspect_ratio`

Occurrences: 1

Context: ...essor.size, {"height": 42, "width": 42})      def test_keep_aspect_ratio(self):         size = {"height": 512, "width": 51...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `test_prompt_depth_processing`

Occurrences: 1

Context: ...t(pixel_values.shape), [1, 3, 512, 672])      def test_prompt_depth_processing(self):         size = {"height": 756, "width": 75...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `test_slow_fast_equivalence`

Occurrences: 1

Context: ...)      @require_torch     @require_vision     def test_slow_fast_equivalence(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `test_slow_fast_equivalence_batched`

Occurrences: 1

Context: ...)      @require_torch     @require_vision     def test_slow_fast_equivalence_batched(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `test_slow_image_processor`

Occurrences: 2

Context: ..._slow_fast_equivalence(self):         if not self.test_slow_image_processor or not self.test_fast_image_processor:           ...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...t unittest  import numpy as np  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ense.   import unittest  import numpy as np  from transformers.testing_utils import require_torch, require_visio...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ense.   import unittest  import numpy as np  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torchvision_available, is_vision_availa...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ons and # limitations under the License.   import unittest  import numpy as np  from transformers.testing_ut...

[View in documentation](test_image_processing_prompt_depth_anything.py_docs.md)

