# Keywords: test_image_processing_vitpose.py

**File**: `tests/models/vitpose/test_image_processing_vitpose.py`
**Keywords extracted**: 56

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `Image`

Occurrences: 3

Context: ...h   if is_vision_available():     from PIL import Image      from transformers import VitPoseImageProcess...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available(): ...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...elf.image_processor_dict)         # create random PyTorch tensors         image_inputs = self.image_process...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = VitPoseImageProces...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `VitPoseImageProcessingTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class VitPoseImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `VitPoseImageProcessingTester`

Occurrences: 2

Context: ...transformers import VitPoseImageProcessor   class VitPoseImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `VitPoseImageProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import VitPoseImageProcessor   class VitPoseImageProcessingTester:     def __i...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...sor   class VitPoseImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `batch_size`

Occurrences: 13

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `channels_last`

Occurrences: 2

Context: ...turn_tensors="pt",             input_data_format="channels_last",             image_mean=(0.0, 0.0, 0.0, 0.0),   ...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `do_affine_transform`

Occurrences: 6

Context: ...esolution=30,         max_resolution=400,         do_affine_transform=True,         size=None,         do_rescale=True,...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...ale=True,         rescale_factor=1 / 255,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],        ...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `do_rescale`

Occurrences: 6

Context: ...affine_transform=True,         size=None,         do_rescale=True,         rescale_factor=1 / 255,         do_...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `encoded_images`

Occurrences: 16

Context: ... = [[[0, 0, 1, 1], [0.5, 0.5, 0.5, 0.5]]]         encoded_images = image_processing(image_inputs[0], boxes=boxes, ...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `equal_resolution`

Occurrences: 7

Context: ...size["width"]      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `expected_output_image_shape`

Occurrences: 25

Context: ...  "image_std": self.image_std,         }      def expected_output_image_shape(self, images):         return self.num_channels, ...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...    image_processor = self.image_processing_class.from_dict(self.image_processor_dict)         self.assertEqu...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `image_inputs`

Occurrences: 23

Context: ..._dict)         # create random PIL images         image_inputs = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `image_mean`

Occurrences: 8

Context: ...actor=1 / 255,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `image_processing`

Occurrences: 21

Context: ...ef test_image_processor_properties(self):         image_processing = self.image_processing_class(**self.image_proces...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `image_processing_class`

Occurrences: 8

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = VitPoseImageProcessor if is_vision_available() ...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `image_processor`

Occurrences: 7

Context: ...ge_processor_from_dict_with_kwargs(self):         image_processor = self.image_processing_class.from_dict(self.imag...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `image_processor_dict`

Occurrences: 8

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `image_processor_tester`

Occurrences: 23

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = VitPoseImageProcessingTester(self)      @proper...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `image_std`

Occurrences: 8

Context: ...True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5],     ):         size = size if si...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `input_data_format`

Occurrences: 2

Context: ...xes,             return_tensors="pt",             input_data_format="channels_last",             image_mean=(0.0, 0.0...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         do_affine_transform=True,         si...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         do_affine...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `num_channels`

Occurrences: 7

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...ions under the License.   import unittest  import numpy as np  from transformers.testing_utils import req...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `pixel_values`

Occurrences: 8

Context: ...mage_inputs[0], boxes=boxes, return_tensors="pt").pixel_values         expected_output_image_shape = self.image_...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `prepare_image_inputs`

Occurrences: 7

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available():     import torch   if ...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ..._mean         self.image_std = image_std      def prepare_image_processor_dict(self):         return {             "do_affine_tr...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...mpy as np  from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `rescale_factor`

Occurrences: 6

Context: ...      size=None,         do_rescale=True,         rescale_factor=1 / 255,         do_normalize=True,         image...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `return_tensors`

Occurrences: 8

Context: ... = image_processing(image_inputs[0], boxes=boxes, return_tensors="pt").pixel_values         expected_output_image_...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...essor if is_vision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `test_call_numpy`

Occurrences: 1

Context: ... *expected_output_image_shape)         )      def test_call_numpy(self):         # Initialize image_processing     ...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 1

Context: ... *expected_output_image_shape)         )      def test_call_numpy_4_channels(self):         # Test that can process images whi...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `test_call_pil`

Occurrences: 1

Context: ...essor.size, {"height": 42, "width": 42})      def test_call_pil(self):         # Initialize image_processing     ...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `test_call_pytorch`

Occurrences: 1

Context: ... *expected_output_image_shape)         )      def test_call_pytorch(self):         # Initialize image_processing     ...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...(hasattr(image_processing, "image_std"))      def test_image_processor_from_dict_with_kwargs(self):         image_processor = self.image_proce...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         image_processing = self.image_proc...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...t unittest  import numpy as np  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `torch`

Occurrences: 2

Context: ...mage_inputs   if is_torch_available():     import torch   if is_vision_available():     from PIL import I...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...ense.   import unittest  import numpy as np  from transformers.testing_utils import require_torch, require_visio...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ense.   import unittest  import numpy as np  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_image_processing_vitpose.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ons and # limitations under the License.   import unittest  import numpy as np  from transformers.testing_ut...

[View in documentation](test_image_processing_vitpose.py_docs.md)

