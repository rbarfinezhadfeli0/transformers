# Keywords: test_image_processing_perceiver.py

**File**: `tests/models/perceiver/test_image_processing_perceiver.py`
**Keywords extracted**: 62

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `Image`

Occurrences: 3

Context: ...s   if is_vision_available():     from PIL import Image      from transformers import PerceiverImageProce...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_vision_available():...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `PILImageResampling`

Occurrences: 2

Context: ...numpy as np  from transformers.image_utils import PILImageResampling from transformers.testing_utils import require_to...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `PerceiverImageProcessingTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class PerceiverImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `PerceiverImageProcessingTester`

Occurrences: 2

Context: ...if is_torch_available():     import torch   class PerceiverImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `PerceiverImageProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import PerceiverImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `PerceiverImageProcessorFast`

Occurrences: 2

Context: ...ion_available():         from transformers import PerceiverImageProcessorFast   if is_torch_available():     import torch   cla...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...image_processor_dict)             # create random PyTorch tensors             image_inputs = self.image_pro...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = PerceiverImageProc...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...h   class PerceiverImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         num_images=1, ...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `crop_size`

Occurrences: 7

Context: ...solution=40,         do_center_crop=True,         crop_size=None,         do_resize=True,         size=None, ...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `do_center_crop`

Occurrences: 6

Context: ...resolution=30,         max_resolution=40,         do_center_crop=True,         crop_size=None,         do_resize=T...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...ale=True,         rescale_factor=1 / 255,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],        ...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `do_rescale`

Occurrences: 6

Context: ...       do_resize=True,         size=None,         do_rescale=True,         rescale_factor=1 / 255,         do_...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...center_crop=True,         crop_size=None,         do_resize=True,         size=None,         do_rescale=True,...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `encoded_images`

Occurrences: 16

Context: ...             # Test not batched input             encoded_images = image_processing(image_inputs[0], return_tensor...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `equal_resolution`

Occurrences: 7

Context: ...size["width"]      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `expected_output_image_shape`

Occurrences: 25

Context: ...    "resample": self.resample,         }      def expected_output_image_shape(self, images):         return self.num_channels, ...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `fast_image_processing_class`

Occurrences: 1

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = PerceiverImageProcessorFast if is_torchvision_a...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `image_inputs`

Occurrences: 24

Context: ...        # create random numpy tensors             image_inputs = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `image_mean`

Occurrences: 6

Context: ...actor=1 / 255,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `image_processing`

Occurrences: 27

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `image_processing_class`

Occurrences: 11

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = PerceiverImageProcessor if is_vision_available(...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `image_processor_dict`

Occurrences: 8

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `image_processor_list`

Occurrences: 5

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `image_processor_tester`

Occurrences: 18

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = PerceiverImageProcessingTester(self)      @prop...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    num_channels=3,         num_images=1,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `image_std`

Occurrences: 6

Context: ...True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5],         resample=PILImageResampl...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...t unittest  import numpy as np  from transformers.image_utils import PILImageResampling from transformers.testi...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...image_size=18,         min_resolution=30,         max_resolution=40,         do_center_crop=True,         crop_siz...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...     num_images=1,         image_size=18,         min_resolution=30,         max_resolution=40,         do_center_...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         num_images=1,         image_size=18,  ...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `num_images`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         num_images=1,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...ions under the License.   import unittest  import numpy as np  from transformers.image_utils import PILIm...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `pixel_values`

Occurrences: 8

Context: ..._processing(image_inputs[0], return_tensors="pt").pixel_values             expected_output_image_shape = self.im...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `prepare_image_inputs`

Occurrences: 7

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_vision_available():     from PIL import I...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ..._mean         self.image_std = image_std      def prepare_image_processor_dict(self):         return {             "do_center_cr...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...Resampling from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `rescale_factor`

Occurrences: 6

Context: ...      size=None,         do_rescale=True,         rescale_factor=1 / 255,         do_normalize=True,         image...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `return_tensors`

Occurrences: 8

Context: ...ncoded_images = image_processing(image_inputs[0], return_tensors="pt").pixel_values             expected_output_im...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `sample_images`

Occurrences: 4

Context: ...l_resolution=False, numpify=True)             for sample_images in image_inputs:                 for image in sam...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... if is_torchvision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `test_call_numpy`

Occurrences: 1

Context: ...(hasattr(image_processing, "image_std"))      def test_call_numpy(self):         for image_processing_class in self...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 1

Context: ...pected_output_image_shape)             )      def test_call_numpy_4_channels(self):         # Idefics3 always processes images...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `test_call_pil`

Occurrences: 1

Context: ...pected_output_image_shape)             )      def test_call_pil(self):         for image_processing_class in self...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `test_call_pytorch`

Occurrences: 1

Context: ...pected_output_image_shape)             )      def test_call_pytorch(self):         for image_processing_class in self...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...utils import PILImageResampling from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `torch`

Occurrences: 2

Context: ...ocessorFast   if is_torch_available():     import torch   class PerceiverImageProcessingTester:     def _...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...ense.   import unittest  import numpy as np  from transformers.image_utils import PILImageResampling from transf...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...ense.   import unittest  import numpy as np  from transformers.image_utils import PILImageResampling from transformers.testi...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ormers.image_utils import PILImageResampling from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_perceiver.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ons and # limitations under the License.   import unittest  import numpy as np  from transformers.image_util...

[View in documentation](test_image_processing_perceiver.py_docs.md)

