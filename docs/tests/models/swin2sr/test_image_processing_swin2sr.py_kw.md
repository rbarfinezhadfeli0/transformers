# Keywords: test_image_processing_swin2sr.py

**File**: `tests/models/swin2sr/test_image_processing_swin2sr.py`
**Keywords extracted**: 70

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `Image`

Occurrences: 5

Context: ...ch  if is_vision_available():     from PIL import Image      from transformers import Swin2SRImageProcess...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available(): ...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...elf.image_processor_dict)         # create random PyTorch tensors         image_inputs = self.image_process...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `Swin2SRImageProcessingTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class Swin2SRImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `Swin2SRImageProcessingTester`

Occurrences: 2

Context: ...rs.image_transforms import get_image_size   class Swin2SRImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `Swin2SRImageProcessor`

Occurrences: 6

Context: ...om PIL import Image      from transformers import Swin2SRImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `Swin2SRImageProcessorFast`

Occurrences: 2

Context: ...ion_available():         from transformers import Swin2SRImageProcessorFast     from transformers.image_transforms import get...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = Swin2SRImageProces...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ize   class Swin2SRImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `calculate_expected_size`

Occurrences: 1

Context: ...sattr(image_processing, "size_divisor"))      def calculate_expected_size(self, image):         old_height, old_width = get...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `channels_last`

Occurrences: 1

Context: ...nputs[0], return_tensors="pt", input_data_format="channels_last"         ).pixel_values         expected_output_i...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `do_pad`

Occurrences: 6

Context: ...ale=True,         rescale_factor=1 / 255,         do_pad=True,         size_divisor=8,     ):         self...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `do_rescale`

Occurrences: 6

Context: ...esolution=30,         max_resolution=400,         do_rescale=True,         rescale_factor=1 / 255,         do_...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `encoded_fast`

Occurrences: 2

Context: ...r_slow(image_inputs, return_tensors="pt")         encoded_fast = image_processor_fast(image_inputs, return_tenso...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `encoded_images`

Occurrences: 8

Context: ....Image)          # Test not batched input         encoded_images = image_processing(image_inputs[0], return_tensor...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `encoded_slow`

Occurrences: 2

Context: ...ssing_class(**self.image_processor_dict)          encoded_slow = image_processor_slow(image_inputs, return_tenso...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `equal_resolution`

Occurrences: 8

Context: ...h + pad_width      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `expected_output_image_shape`

Occurrences: 13

Context: ...e_divisor": self.size_divisor,         }      def expected_output_image_shape(self, images):         img = images[0]          i...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `fast_image_processing_class`

Occurrences: 2

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = Swin2SRImageProcessorFast if is_torchvision_ava...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `get_image_size`

Occurrences: 2

Context: ...ast     from transformers.image_transforms import get_image_size   class Swin2SRImageProcessingTester:     def __i...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `image_inputs`

Occurrences: 19

Context: ..._dict)         # create random PIL images         image_inputs = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `image_processing`

Occurrences: 17

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `image_processing_class`

Occurrences: 8

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = Swin2SRImageProcessor if is_vision_available() ...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `image_processor_dict`

Occurrences: 8

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `image_processor_fast`

Occurrences: 2

Context: ...essing_class(**self.image_processor_dict)         image_processor_fast = self.fast_image_processing_class(**self.image_p...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `image_processor_list`

Occurrences: 1

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `image_processor_slow`

Occurrences: 2

Context: ...ts(equal_resolution=True, torchify=True)          image_processor_slow = self.image_processing_class(**self.image_proces...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `image_processor_tester`

Occurrences: 14

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = Swin2SRImageProcessingTester(self)      @proper...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...t Swin2SRImageProcessorFast     from transformers.image_transforms import get_image_size   class Swin2SRImageProcess...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `input_data_format`

Occurrences: 1

Context: ...            image_inputs[0], return_tensors="pt", input_data_format="channels_last"         ).pixel_values         ex...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `input_height`

Occurrences: 6

Context: ...tance(img, Image.Image):             input_width, input_height = img.size         elif isinstance(img, np.ndarra...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `input_width`

Occurrences: 6

Context: ...     if isinstance(img, Image.Image):             input_width, input_height = img.size         elif isinstance(...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         do_rescale=True,         rescale_fac...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         do_rescal...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `num_channels`

Occurrences: 8

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...ions under the License.   import unittest  import numpy as np  from transformers.testing_utils import req...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `old_height`

Occurrences: 4

Context: ...def calculate_expected_size(self, image):         old_height, old_width = get_image_size(image)         size =...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `old_width`

Occurrences: 4

Context: ...e_expected_size(self, image):         old_height, old_width = get_image_size(image)         size = self.image...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `pad_height`

Occurrences: 4

Context: ...put_height, input_width = img.shape[-2:]          pad_height = (input_height // self.size_divisor + 1) * self....

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `pad_width`

Occurrences: 4

Context: ...r + 1) * self.size_divisor - input_height         pad_width = (input_width // self.size_divisor + 1) * self.s...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `pixel_values`

Occurrences: 6

Context: ..._processing(image_inputs[0], return_tensors="pt").pixel_values         expected_output_image_shape = self.image_...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `prepare_image_inputs`

Occurrences: 8

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available():     import torch  if i...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ...        self.size_divisor = size_divisor      def prepare_image_processor_dict(self):         return {             "do_rescale":...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...mpy as np  from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `rescale_factor`

Occurrences: 6

Context: ..._resolution=400,         do_rescale=True,         rescale_factor=1 / 255,         do_pad=True,         size_diviso...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `return_tensors`

Occurrences: 6

Context: ...ncoded_images = image_processing(image_inputs[0], return_tensors="pt").pixel_values         expected_output_image_...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... if is_torchvision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `size_divisor`

Occurrences: 11

Context: ...cale_factor=1 / 255,         do_pad=True,         size_divisor=8,     ):         self.parent = parent         se...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `test_call_numpy`

Occurrences: 1

Context: ...eProcessor does not support batched input     def test_call_numpy(self):         # Initialize image_processing     ...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 1

Context: ...eProcessor does not support batched input     def test_call_numpy_4_channels(self):         # Initialize image_processing     ...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `test_call_pil`

Occurrences: 1

Context: ...eProcessor does not support batched input     def test_call_pil(self):         # Initialize image_processing     ...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `test_call_pytorch`

Occurrences: 1

Context: ...eProcessor does not support batched input     def test_call_pytorch(self):         # Initialize image_processing     ...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `test_slow_fast_equivalence_batched`

Occurrences: 1

Context: ...ape), (1, *expected_output_image_shape))      def test_slow_fast_equivalence_batched(self):         image_inputs = self.image_processo...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...t unittest  import numpy as np  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `torch`

Occurrences: 2

Context: ...mage_inputs   if is_torch_available():     import torch  if is_vision_available():     from PIL import Im...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...ense.   import unittest  import numpy as np  from transformers.testing_utils import require_torch, require_visio...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `transformers.image_transforms`

Occurrences: 1

Context: ...formers import Swin2SRImageProcessorFast     from transformers.image_transforms import get_image_size   class Swin2SRImageProcess...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ense.   import unittest  import numpy as np  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ons and # limitations under the License.   import unittest  import numpy as np  from transformers.testing_ut...

[View in documentation](test_image_processing_swin2sr.py_docs.md)

