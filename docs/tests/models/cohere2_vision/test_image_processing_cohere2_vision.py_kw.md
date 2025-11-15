# Keywords: test_image_processing_cohere2_vision.py

**File**: `tests/models/cohere2_vision/test_image_processing_cohere2_vision.py`
**Keywords extracted**: 56

---

## Keyword Index

### `Cohere2VisionImageProcessingTester`

Occurrences: 2

Context: ...rs import Cohere2VisionImageProcessorFast   class Cohere2VisionImageProcessingTester(unittest.TestCase):     def __init__(         sel...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `Cohere2VisionImageProcessorFast`

Occurrences: 2

Context: ...ion_available():         from transformers import Cohere2VisionImageProcessorFast   class Cohere2VisionImageProcessingTester(unitte...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `Cohere2VisionProcessingTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class Cohere2VisionProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `Image`

Occurrences: 3

Context: ...ch  if is_vision_available():     from PIL import Image      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available(): ...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...image_processor_dict)             # create random PyTorch tensors             image_inputs = self.image_pro...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...class Cohere2VisionImageProcessingTester(unittest.TestCase):     def __init__(         self,         parent,...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ImageProcessingTester(unittest.TestCase):     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `channels_last`

Occurrences: 2

Context: ..._tensors="pt",                 input_data_format="channels_last",                 image_mean=(0.0, 0.0, 0.0, 0.0)...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `do_convert_rgb`

Occurrences: 6

Context: ...std=[0.26862954, 0.26130258, 0.27577711],         do_convert_rgb=True,     ):         super().__init__()         s...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...       do_resize=True,         size=None,         do_normalize=True,         image_mean=[0.48145466, 0.4578275, ...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...esolution=30,         max_resolution=400,         do_resize=True,         size=None,         do_normalize=Tru...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `encoded_images`

Occurrences: 16

Context: ...             # Test not batched input             encoded_images = image_processing(image_inputs[0], return_tensor...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `equal_resolution`

Occurrences: 7

Context: ...gb,         }      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `fast_image_processing_class`

Occurrences: 1

Context: ...ImageProcessingTestMixin, unittest.TestCase):     fast_image_processing_class = Cohere2VisionImageProcessorFast if is_torchvisi...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `image_inputs`

Occurrences: 15

Context: ...           # create random PIL images             image_inputs = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `image_mean`

Occurrences: 8

Context: ...    size=None,         do_normalize=True,         image_mean=[0.48145466, 0.4578275, 0.40821073],         imag...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `image_processing`

Occurrences: 13

Context: ...lf.image_processor_list:             # Initialize image_processing             image_processing = image_processing_c...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `image_processing_class`

Occurrences: 10

Context: ...est_image_processor_properties(self):         for image_processing_class in self.image_processor_list:             image_p...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `image_processor`

Occurrences: 10

Context: ...g_class in self.image_processor_list:             image_processor = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `image_processor_dict`

Occurrences: 6

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `image_processor_list`

Occurrences: 5

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processor = image_processing_c...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `image_processor_tester`

Occurrences: 7

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = Cohere2VisionImageProcessingTester(self)      @...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `image_std`

Occurrences: 8

Context: ...mean=[0.48145466, 0.4578275, 0.40821073],         image_std=[0.26862954, 0.26130258, 0.27577711],         do_...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `input_data_format`

Occurrences: 2

Context: ...             return_tensors="pt",                 input_data_format="channels_last",                 image_mean=(0.0,...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         do_resize=True,         size=None,  ...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         do_resize...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...tions under the License.  import unittest  import numpy as np  from transformers.testing_utils import req...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `pixel_values`

Occurrences: 8

Context: ..._processing(image_inputs[0], return_tensors="pt").pixel_values             self.assertEqual(tuple(encoded_images...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `prepare_image_inputs`

Occurrences: 7

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available():     import torch  if i...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ...    self.do_convert_rgb = do_convert_rgb      def prepare_image_processor_dict(self):         return {             "do_resize": ...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...mpy as np  from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `return_tensors`

Occurrences: 8

Context: ...ncoded_images = image_processing(image_inputs[0], return_tensors="pt").pixel_values             self.assertEqual(t...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...ne     test_slow_image_processor = False      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `test_call_numpy`

Occurrences: 1

Context: ...(encoded_images.shape), (70, 3, 30, 30))      def test_call_numpy(self):         for image_processing_class in self...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 1

Context: ...(encoded_images.shape), (70, 3, 30, 30))      def test_call_numpy_4_channels(self):         for image_processing_class in self...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `test_call_pil`

Occurrences: 1

Context: ...attr(image_processor, "do_convert_rgb"))      def test_call_pil(self):         for image_processing_class in self...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `test_call_pytorch`

Occurrences: 1

Context: ...(encoded_images.shape), (70, 3, 30, 30))      def test_call_pytorch(self):         for image_processing_class in self...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `test_slow_image_processor`

Occurrences: 1

Context: ...rFast if is_torchvision_available() else None     test_slow_image_processor = False      def setUp(self):         super().set...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...t unittest  import numpy as np  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `torch`

Occurrences: 2

Context: ...mage_inputs   if is_torch_available():     import torch  if is_vision_available():     from PIL import Im...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...cense.  import unittest  import numpy as np  from transformers.testing_utils import require_torch, require_visio...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...cense.  import unittest  import numpy as np  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ions and # limitations under the License.  import unittest  import numpy as np  from transformers.testing_ut...

[View in documentation](test_image_processing_cohere2_vision.py_docs.md)

