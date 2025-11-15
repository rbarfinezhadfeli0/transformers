# Keywords: test_image_processing_vilt.py

**File**: `tests/models/vilt/test_image_processing_vilt.py`
**Keywords extracted**: 69

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `Image`

Occurrences: 3

Context: ...s   if is_vision_available():     from PIL import Image      from transformers import ViltImageProcessor ...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_vision_available():...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = ViltImageProcessor...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `ViltImageProcessingTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class ViltImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `ViltImageProcessingTester`

Occurrences: 2

Context: ...ransformers import ViltImageProcessorFast   class ViltImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `ViltImageProcessor`

Occurrences: 3

Context: ...om PIL import Image      from transformers import ViltImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `ViltImageProcessorFast`

Occurrences: 2

Context: ...ion_available():         from transformers import ViltImageProcessorFast   class ViltImageProcessingTester:     def __init...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...orFast   class ViltImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...       size=None,         size_divisor=2,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],        ...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `do_pad`

Occurrences: 3

Context: ...       self.assertTrue(hasattr(image_processing, "do_pad"))             self.assertTrue(hasattr(image_proc...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `do_rescale`

Occurrences: 1

Context: ...       self.assertTrue(hasattr(image_processing, "do_rescale"))             self.assertTrue(hasattr(image_proc...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `do_resize`

Occurrences: 7

Context: ...esolution=30,         max_resolution=400,         do_resize=True,         size=None,         size_divisor=2, ...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `equal_resolution`

Occurrences: 4

Context: ...eight, width)      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `expected_height`

Occurrences: 5

Context: ...ww = int(newh + 0.5), int(neww + 0.5)             expected_height, expected_width = (                 newh // self....

[View in documentation](test_image_processing_vilt.py_docs.md)

### `expected_output_image_shape`

Occurrences: 1

Context: ...  return expected_height, expected_width      def expected_output_image_shape(self, images):         height, width = self.get_e...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `expected_values`

Occurrences: 4

Context: ...divisor,             )          else:             expected_values = []             for image in image_inputs:      ...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `expected_width`

Occurrences: 5

Context: ....5), int(neww + 0.5)             expected_height, expected_width = (                 newh // self.size_divisor * s...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `fast_image_processing_class`

Occurrences: 2

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = ViltImageProcessorFast if is_torchvision_availa...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `fast_outputs`

Occurrences: 3

Context: ...low_pixel_mask = slow_outputs.pixel_mask          fast_outputs = image_processor_fast(image_inputs, return_tenso...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `fast_pixel_mask`

Occurrences: 3

Context: ..._pixel_values = fast_outputs.pixel_values         fast_pixel_mask = fast_outputs.pixel_mask          self.assertEqu...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `fast_pixel_values`

Occurrences: 3

Context: ...r_fast(image_inputs, return_tensors="pt")         fast_pixel_values = fast_outputs.pixel_values         fast_pixel_ma...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...         image_processor = image_processing_class.from_dict(self.image_processor_dict)             self.asser...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `get_expected_values`

Occurrences: 3

Context: ...e_divisor": self.size_divisor,         }      def get_expected_values(self, image_inputs, batched=False):         """  ...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `image_inputs`

Occurrences: 6

Context: ...sor,         }      def get_expected_values(self, image_inputs, batched=False):         """         This functio...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `image_mean`

Occurrences: 6

Context: ...ize_divisor=2,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `image_processing`

Occurrences: 11

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `image_processing_class`

Occurrences: 7

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = ViltImageProcessor if is_vision_available() els...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...g_class in self.image_processor_list:             image_processor = image_processing_class.from_dict(self.image_pro...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `image_processor_dict`

Occurrences: 6

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `image_processor_fast`

Occurrences: 2

Context: ...**self.image_processor_dict, do_pad=True)         image_processor_fast = self.fast_image_processing_class(**self.image_p...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `image_processor_list`

Occurrences: 2

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `image_processor_slow`

Occurrences: 2

Context: ...are_image_inputs(equal_resolution=False)          image_processor_slow = self.image_processing_class(**self.image_proces...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `image_processor_tester`

Occurrences: 3

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = ViltImageProcessingTester(self)      @property ...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `image_std`

Occurrences: 6

Context: ...True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5],     ):         size = size if si...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...ch, require_vision from transformers.utils import is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ansformers.utils import is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         do_resize=True,         size=None,  ...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `max_size`

Occurrences: 3

Context: ...        newh, neww = scale * h, size              max_size = int((1333 / 800) * size)             if max(new...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         do_resize...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...       self.assertTrue(hasattr(image_processing, "model_input_names"))      def test_image_processor_from_dict_with_k...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...ions under the License.   import unittest  import numpy as np import torch  from transformers.testing_uti...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `pixel_mask`

Occurrences: 2

Context: ...xel_values         slow_pixel_mask = slow_outputs.pixel_mask          fast_outputs = image_processor_fast(imag...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...rs="pt")         slow_pixel_values = slow_outputs.pixel_values         slow_pixel_mask = slow_outputs.pixel_mask...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `prepare_image_inputs`

Occurrences: 4

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_vision_available():     from PIL import I...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ..._mean         self.image_std = image_std      def prepare_image_processor_dict(self):         return {             "image_mean":...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...ort torch  from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torchvision_ava...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...slow_outputs = image_processor_slow(image_inputs, return_tensors="pt")         slow_pixel_values = slow_outputs.pi...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... if is_torchvision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `shortest_edge`

Occurrences: 4

Context: ...):         size = size if size is not None else {"shortest_edge": 30}         self.parent = parent         self.b...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `size_divisor`

Occurrences: 11

Context: ...       do_resize=True,         size=None,         size_divisor=2,         do_normalize=True,         image_mean=...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `slow_outputs`

Occurrences: 3

Context: ...*self.image_processor_dict, do_pad=True)          slow_outputs = image_processor_slow(image_inputs, return_tenso...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `slow_pixel_mask`

Occurrences: 3

Context: ..._pixel_values = slow_outputs.pixel_values         slow_pixel_mask = slow_outputs.pixel_mask          fast_outputs =...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `slow_pixel_values`

Occurrences: 3

Context: ...r_slow(image_inputs, return_tensors="pt")         slow_pixel_values = slow_outputs.pixel_values         slow_pixel_ma...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...(image_processing, "model_input_names"))      def test_image_processor_from_dict_with_kwargs(self):         for image_processing_class in self...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `test_slow_fast_equivalence`

Occurrences: 1

Context: ...e_processor.size, {"shortest_edge": 42})      def test_slow_fast_equivalence(self):         image_inputs = self.image_processo...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...mport numpy as np import torch  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `torch`

Occurrences: 3

Context: ...nse.   import unittest  import numpy as np import torch  from transformers.testing_utils import require_t...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...t unittest  import numpy as np import torch  from transformers.testing_utils import require_torch, require_visio...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...t unittest  import numpy as np import torch  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torchvision_available, is_vision_availa...

[View in documentation](test_image_processing_vilt.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ons and # limitations under the License.   import unittest  import numpy as np import torch  from transforme...

[View in documentation](test_image_processing_vilt.py_docs.md)

