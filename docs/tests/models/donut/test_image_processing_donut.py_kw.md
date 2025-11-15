# Keywords: test_image_processing_donut.py

**File**: `tests/models/donut/test_image_processing_donut.py`
**Keywords extracted**: 62

---

## Keyword Index

### `DonutImageProcessingAlignAxisTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class DonutImageProcessingAlignAxisTest(DonutImageProcessingTest):     def setUp(self):  ...

[View in documentation](test_image_processing_donut.py_docs.md)

### `DonutImageProcessingTest`

Occurrences: 2

Context: ...         )   @require_torch @require_vision class DonutImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_donut.py_docs.md)

### `DonutImageProcessingTester`

Occurrences: 3

Context: ...ansformers import DonutImageProcessorFast   class DonutImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_donut.py_docs.md)

### `DonutImageProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import DonutImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_donut.py_docs.md)

### `DonutImageProcessorFast`

Occurrences: 2

Context: ...ion_available():         from transformers import DonutImageProcessorFast   class DonutImageProcessingTester:     def __ini...

[View in documentation](test_image_processing_donut.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_donut.py_docs.md)

### `Image`

Occurrences: 3

Context: ...ch  if is_vision_available():     from PIL import Image      from transformers import DonutImageProcessor...

[View in documentation](test_image_processing_donut.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available(): ...

[View in documentation](test_image_processing_donut.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...image_processor_dict)             # create random PyTorch tensors             image_inputs = self.image_pro...

[View in documentation](test_image_processing_donut.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = DonutImageProcesso...

[View in documentation](test_image_processing_donut.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...rFast   class DonutImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_donut.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_donut.py_docs.md)

### `do_align_axis`

Occurrences: 5

Context: ...    size=None,         do_thumbnail=True,         do_align_axis=False,         do_pad=True,         do_normalize=...

[View in documentation](test_image_processing_donut.py_docs.md)

### `do_align_long_axis`

Occurrences: 2

Context: ...  "do_thumbnail": self.do_thumbnail,             "do_align_long_axis": self.do_align_axis,             "do_pad": self....

[View in documentation](test_image_processing_donut.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...do_align_axis=False,         do_pad=True,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],        ...

[View in documentation](test_image_processing_donut.py_docs.md)

### `do_pad`

Occurrences: 6

Context: ...mbnail=True,         do_align_axis=False,         do_pad=True,         do_normalize=True,         image_me...

[View in documentation](test_image_processing_donut.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...esolution=30,         max_resolution=400,         do_resize=True,         size=None,         do_thumbnail=Tru...

[View in documentation](test_image_processing_donut.py_docs.md)

### `do_thumbnail`

Occurrences: 6

Context: ...       do_resize=True,         size=None,         do_thumbnail=True,         do_align_axis=False,         do_pad...

[View in documentation](test_image_processing_donut.py_docs.md)

### `encoded_images`

Occurrences: 14

Context: ...d dimensions in (width, height) order             encoded_images = image_processing(image_inputs[0], size=(width, ...

[View in documentation](test_image_processing_donut.py_docs.md)

### `equal_resolution`

Occurrences: 7

Context: ...size["width"]      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_donut.py_docs.md)

### `expected_output_image_shape`

Occurrences: 1

Context: ...  "image_std": self.image_std,         }      def expected_output_image_shape(self, images):         return self.num_channels, ...

[View in documentation](test_image_processing_donut.py_docs.md)

### `fast_image_processing_class`

Occurrences: 1

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = DonutImageProcessorFast if is_torchvision_avail...

[View in documentation](test_image_processing_donut.py_docs.md)

### `from_dict`

Occurrences: 3

Context: ...         image_processor = image_processing_class.from_dict(self.image_processor_dict)             self.asser...

[View in documentation](test_image_processing_donut.py_docs.md)

### `image_inputs`

Occurrences: 14

Context: ...      # create random PyTorch tensors             image_inputs = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_donut.py_docs.md)

### `image_mean`

Occurrences: 6

Context: ...  do_pad=True,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5...

[View in documentation](test_image_processing_donut.py_docs.md)

### `image_processing`

Occurrences: 24

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_donut.py_docs.md)

### `image_processing_class`

Occurrences: 15

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = DonutImageProcessor if is_vision_available() el...

[View in documentation](test_image_processing_donut.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ...g_class in self.image_processor_list:             image_processor = image_processing_class.from_dict(self.image_pro...

[View in documentation](test_image_processing_donut.py_docs.md)

### `image_processor_dict`

Occurrences: 9

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_donut.py_docs.md)

### `image_processor_list`

Occurrences: 6

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_donut.py_docs.md)

### `image_processor_tester`

Occurrences: 29

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = DonutImageProcessingTester(self)      @property...

[View in documentation](test_image_processing_donut.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_donut.py_docs.md)

### `image_std`

Occurrences: 6

Context: ...True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5],     ):         self.parent = par...

[View in documentation](test_image_processing_donut.py_docs.md)

### `is_flaky`

Occurrences: 4

Context: ...mpy as np  from transformers.testing_utils import is_flaky, require_torch, require_vision from transformers....

[View in documentation](test_image_processing_donut.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_image_processing_donut.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_donut.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_donut.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         do_resize=True,         size=None,  ...

[View in documentation](test_image_processing_donut.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         do_resize...

[View in documentation](test_image_processing_donut.py_docs.md)

### `num_channels`

Occurrences: 13

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_donut.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...ions under the License.   import unittest  import numpy as np  from transformers.testing_utils import is_...

[View in documentation](test_image_processing_donut.py_docs.md)

### `pixel_values`

Occurrences: 7

Context: ...ts[0], size=(width, height), return_tensors="pt").pixel_values             self.assertEqual(                 enc...

[View in documentation](test_image_processing_donut.py_docs.md)

### `prepare_image_inputs`

Occurrences: 7

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available():     import torch  if i...

[View in documentation](test_image_processing_donut.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ..._mean         self.image_std = image_std      def prepare_image_processor_dict(self):         return {             "do_resize": ...

[View in documentation](test_image_processing_donut.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ... from transformers.testing_utils import is_flaky, require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_donut.py_docs.md)

### `require_vision`

Occurrences: 3

Context: ...ers.testing_utils import is_flaky, require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_image_processing_donut.py_docs.md)

### `return_tensors`

Occurrences: 7

Context: ...processing(image_inputs[0], size=(width, height), return_tensors="pt").pixel_values             self.assertEqual( ...

[View in documentation](test_image_processing_donut.py_docs.md)

### `setUp`

Occurrences: 4

Context: ... if is_torchvision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_donut.py_docs.md)

### `test_call_numpy`

Occurrences: 1

Context: ...        ),             )      @is_flaky()     def test_call_numpy(self):         for image_processing_class in self...

[View in documentation](test_image_processing_donut.py_docs.md)

### `test_call_pil`

Occurrences: 1

Context: ...        ),             )      @is_flaky()     def test_call_pil(self):         for image_processing_class in self...

[View in documentation](test_image_processing_donut.py_docs.md)

### `test_call_pytorch`

Occurrences: 1

Context: ...        ),             )      @is_flaky()     def test_call_pytorch(self):         for image_processing_class in self...

[View in documentation](test_image_processing_donut.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_donut.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...(hasattr(image_processing, "image_std"))      def test_image_processor_from_dict_with_kwargs(self):         for image_processing_class in self...

[View in documentation](test_image_processing_donut.py_docs.md)

### `test_image_processor_preprocess_with_kwargs`

Occurrences: 1

Context: ...essor.size, {"height": 84, "width": 42})      def test_image_processor_preprocess_with_kwargs(self):         for image_processing_class in self...

[View in documentation](test_image_processing_donut.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_donut.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...t unittest  import numpy as np  from transformers.testing_utils import is_flaky, require_torch, require_vision fr...

[View in documentation](test_image_processing_donut.py_docs.md)

### `torch`

Occurrences: 2

Context: ...mage_inputs   if is_torch_available():     import torch  if is_vision_available():     from PIL import Im...

[View in documentation](test_image_processing_donut.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ense.   import unittest  import numpy as np  from transformers.testing_utils import is_flaky, require_torch, req...

[View in documentation](test_image_processing_donut.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ense.   import unittest  import numpy as np  from transformers.testing_utils import is_flaky, require_torch, require_vision fr...

[View in documentation](test_image_processing_donut.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...port is_flaky, require_torch, require_vision from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_donut.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ons and # limitations under the License.   import unittest  import numpy as np  from transformers.testing_ut...

[View in documentation](test_image_processing_donut.py_docs.md)

