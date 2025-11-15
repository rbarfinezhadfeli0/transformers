# Keywords: test_image_processing_llama4.py

**File**: `tests/models/llama4/test_image_processing_llama4.py`
**Keywords extracted**: 47

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_vision_available() ...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `Llama4ImageProcessingTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class Llama4ImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `Llama4ImageProcessingTester`

Occurrences: 2

Context: ...nsformers import Llama4ImageProcessorFast   class Llama4ImageProcessingTester(unittest.TestCase):     def __init__(         sel...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `Llama4ImageProcessorFast`

Occurrences: 2

Context: ...hvision_available():     from transformers import Llama4ImageProcessorFast   class Llama4ImageProcessingTester(unittest.Test...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...Fast   class Llama4ImageProcessingTester(unittest.TestCase):     def __init__(         self,         parent,...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ImageProcessingTester(unittest.TestCase):     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `do_convert_rgb`

Occurrences: 6

Context: ... 0.5],         image_std=[0.5, 0.5, 0.5],         do_convert_rgb=True,     ):         super().__init__()         s...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...       do_resize=True,         size=None,         do_normalize=True,         do_pad=False,         image_mean=[0...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `do_pad`

Occurrences: 5

Context: ...    size=None,         do_normalize=True,         do_pad=False,         image_mean=[0.5, 0.5, 0.5],       ...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...ax_resolution=400,         max_patches=1,         do_resize=True,         size=None,         do_normalize=Tru...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `equal_resolution`

Occurrences: 4

Context: ...size["width"]      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `expected_output_image_shape`

Occurrences: 1

Context: ...        "do_pad": self.do_pad,         }      def expected_output_image_shape(self, images):         return self.num_channels, ...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `fast_image_processing_class`

Occurrences: 1

Context: ...tCase):     test_slow_image_processor = False     fast_image_processing_class = Llama4ImageProcessorFast if is_torchvision_avai...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `image_mean`

Occurrences: 6

Context: ... do_normalize=True,         do_pad=False,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `image_processing_class`

Occurrences: 4

Context: ...est_image_processor_properties(self):         for image_processing_class in self.image_processor_list:             image_p...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `image_processor`

Occurrences: 9

Context: ...g_class in self.image_processor_list:             image_processor = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `image_processor_dict`

Occurrences: 3

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `image_processor_list`

Occurrences: 2

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processor = image_processing_c...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `image_processor_tester`

Occurrences: 3

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = Llama4ImageProcessingTester(self)      @propert...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `image_std`

Occurrences: 6

Context: ...alse,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5],         do_convert_rgb=True,    ...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...ch, require_vision from transformers.utils import is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ansformers.utils import is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `max_patches`

Occurrences: 6

Context: ...esolution=30,         max_resolution=400,         max_patches=1,         do_resize=True,         size=None,    ...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         max_patches=1,         do_resize=Tru...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         max_patch...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ...            self.assertEqual(len(processed_images.pixel_values), 1)             self.assertEqual(processed_image...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `prepare_image_inputs`

Occurrences: 4

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_vision_available() and is_torchvision_ava...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ...    self.do_convert_rgb = do_convert_rgb      def prepare_image_processor_dict(self):         return {             "max_patches"...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `processed_images`

Occurrences: 4

Context: ...mage_inputs(equal_resolution=True)[0]             processed_images = image_processor(                 image,        ...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ... unittest  from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torchvision_ava...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... if is_torchvision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `test_image_processor_save_load_with_autoimageprocessor`

Occurrences: 1

Context: ...n on main right now. Should be fixable!")     def test_image_processor_save_load_with_autoimageprocessor(self):         pass ...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `test_slow_image_processor`

Occurrences: 1

Context: ...ImageProcessingTestMixin, unittest.TestCase):     test_slow_image_processor = False     fast_image_processing_class = Llama4I...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `test_split_tiles`

Occurrences: 1

Context: ...attr(image_processor, "do_convert_rgb"))      def test_split_tiles(self):         for image_processing_class in self...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...the License.   import unittest  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...ations under the License.   import unittest  from transformers.testing_utils import require_torch, require_visio...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ations under the License.   import unittest  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torchvision_available, is_vision_availa...

[View in documentation](test_image_processing_llama4.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...ons and # limitations under the License.   import unittest  from transformers.testing_utils import require_t...

[View in documentation](test_image_processing_llama4.py_docs.md)

