# Keywords: test_image_processing_chameleon.py

**File**: `tests/models/chameleon/test_image_processing_chameleon.py`
**Keywords extracted**: 71

---

## Keyword Index

### `ChameleonImageProcessingTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class ChameleonImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `ChameleonImageProcessingTester`

Occurrences: 2

Context: ...ormers import ChameleonImageProcessorFast   class ChameleonImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `ChameleonImageProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import ChameleonImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `ChameleonImageProcessorFast`

Occurrences: 2

Context: ...ion_available():         from transformers import ChameleonImageProcessorFast   class ChameleonImageProcessingTester:     def _...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `Image`

Occurrences: 4

Context: ...ch  if is_vision_available():     from PIL import Image      from transformers import ChameleonImageProce...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available(): ...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `PILImageResampling`

Occurrences: 2

Context: ...numpy as np  from transformers.image_utils import PILImageResampling from transformers.testing_utils import require_to...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...image_processor_dict)             # create random PyTorch tensors             image_inputs = self.image_pro...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = ChameleonImageProc...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...t   class ChameleonImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...       self.assertTrue(hasattr(image_processing, "center_crop"))             self.assertTrue(hasattr(image_proc...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `crop_size`

Occurrences: 13

Context: ...  size=None,         do_center_crop=True,         crop_size=None,         do_normalize=True,         image_me...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `do_center_crop`

Occurrences: 6

Context: ...       do_resize=True,         size=None,         do_center_crop=True,         crop_size=None,         do_normaliz...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `do_convert_rgb`

Occurrences: 6

Context: ... 1.0],         image_std=[1.0, 1.0, 1.0],         do_convert_rgb=True,         resample=PILImageResampling.BILINEA...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...center_crop=True,         crop_size=None,         do_normalize=True,         image_mean=[1.0, 1.0, 1.0],        ...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...esolution=30,         max_resolution=200,         do_resize=True,         size=None,         do_center_crop=T...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `encoded_images`

Occurrences: 15

Context: ...             # Test not batched input             encoded_images = image_processing(image_inputs[0], return_tensor...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `encoded_images_nested`

Occurrences: 3

Context: ... [image_inputs[:3], image_inputs[3:]]             encoded_images_nested = image_processing(image_inputs_nested, return_te...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `equal_resolution`

Occurrences: 7

Context: ...e_image_inputs     def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `expected_output_image_shape`

Occurrences: 18

Context: ...t_image_processing_clip.CLIPImageProcessingTester.expected_output_image_shape     def expected_output_image_shape(self, images)...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `fast_image_processing_class`

Occurrences: 1

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = ChameleonImageProcessorFast if is_torchvision_a...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...         image_processor = image_processing_class.from_dict(self.image_processor_dict)             self.asser...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `image_inputs`

Occurrences: 16

Context: ...           # create random PIL images             image_inputs = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `image_inputs_nested`

Occurrences: 2

Context: ...ages, where each sublist is one batch             image_inputs_nested = [image_inputs[:3], image_inputs[3:]]           ...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `image_mean`

Occurrences: 6

Context: ...rop_size=None,         do_normalize=True,         image_mean=[1.0, 1.0, 1.0],         image_std=[1.0, 1.0, 1.0...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `image_processing`

Occurrences: 24

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `image_processing_class`

Occurrences: 14

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = ChameleonImageProcessor if is_vision_available(...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ...g_class in self.image_processor_list:             image_processor = image_processing_class.from_dict(self.image_pro...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `image_processor_dict`

Occurrences: 9

Context: ...est_image_processing_clip.CLIPImageProcessingTest.image_processor_dict     def image_processor_dict(self):         retur...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `image_processor_list`

Occurrences: 6

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `image_processor_tester`

Occurrences: 6

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = ChameleonImageProcessingTester(self)      @prop...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `image_std`

Occurrences: 6

Context: ...True,         image_mean=[1.0, 1.0, 1.0],         image_std=[1.0, 1.0, 1.0],         do_convert_rgb=True,    ...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...t unittest  import numpy as np  from transformers.image_utils import PILImageResampling from transformers.testi...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...image_size=18,         min_resolution=30,         max_resolution=200,         do_resize=True,         size=None,  ...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=200,         do_resize...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...tions under the License.  import unittest  import numpy as np  from transformers.image_utils import PILIm...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `pixel_values`

Occurrences: 8

Context: ..._processing(image_inputs[0], return_tensors="pt").pixel_values             expected_output_image_shape = (1, 3, ...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `prepare_image_inputs`

Occurrences: 8

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available():     import torch  if i...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ...ert_rgb         self.resample = resample      def prepare_image_processor_dict(self):         return {             "do_resize": ...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...Resampling from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `return_tensors`

Occurrences: 8

Context: ...ncoded_images = image_processing(image_inputs[0], return_tensors="pt").pixel_values             expected_output_im...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `setUp`

Occurrences: 3

Context: ...est_image_processing_clip.CLIPImageProcessingTest.setUp with CLIP->Chameleon     def setUp(self):        ...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `shortest_edge`

Occurrences: 3

Context: ...):         size = size if size is not None else {"shortest_edge": 18}         crop_size = crop_size if crop_size ...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `test_call_numpy`

Occurrences: 1

Context: ...ges.shape), expected_output_image_shape)      def test_call_numpy(self):         for image_processing_class in self...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `test_call_pil`

Occurrences: 1

Context: ....crop_size, {"height": 84, "width": 84})      def test_call_pil(self):         for image_processing_class in self...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `test_call_pytorch`

Occurrences: 1

Context: ...ges.shape), expected_output_image_shape)      def test_call_pytorch(self):         for image_processing_class in self...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `test_image_processing_clip`

Occurrences: 4

Context: ...e,         }      # Copied from tests.models.clip.test_image_processing_clip.CLIPImageProcessingTester.expected_output_image_s...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...ttr(image_processing, "do_convert_rgb"))      def test_image_processor_from_dict_with_kwargs(self):         for image_processing_class in self...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `test_nested_input`

Occurrences: 1

Context: ...ges.shape), expected_output_image_shape)      def test_nested_input(self):         for image_processing_class in self...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...utils import PILImageResampling from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `tests.models.clip.test_image_processing_clip.CLIPImageProcessingTest.image_processor_dict`

Occurrences: 1

Context: ...singTester(self)      @property     # Copied from tests.models.clip.test_image_processing_clip.CLIPImageProcessingTest.image_processor_dict     def image_processor_dict(self):         retur...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `tests.models.clip.test_image_processing_clip.CLIPImageProcessingTest.setUp`

Occurrences: 1

Context: ...chvision_available() else None      # Copied from tests.models.clip.test_image_processing_clip.CLIPImageProcessingTest.setUp with CLIP->Chameleon     def setUp(self):        ...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `tests.models.clip.test_image_processing_clip.CLIPImageProcessingTester.expected_output_image_shape`

Occurrences: 1

Context: ...ple": self.resample,         }      # Copied from tests.models.clip.test_image_processing_clip.CLIPImageProcessingTester.expected_output_image_shape     def expected_output_image_shape(self, images)...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `tests.models.clip.test_image_processing_clip.CLIPImageProcessingTester.prepare_image_inputs`

Occurrences: 1

Context: ...ght"], self.crop_size["width"]      # Copied from tests.models.clip.test_image_processing_clip.CLIPImageProcessingTester.prepare_image_inputs     def prepare_image_inputs(self, equal_resoluti...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `torch`

Occurrences: 2

Context: ...mage_inputs   if is_torch_available():     import torch  if is_vision_available():     from PIL import Im...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...cense.  import unittest  import numpy as np  from transformers.image_utils import PILImageResampling from transf...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...cense.  import unittest  import numpy as np  from transformers.image_utils import PILImageResampling from transformers.testi...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ormers.image_utils import PILImageResampling from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_chameleon.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  import numpy as np  from transformers.image_util...

[View in documentation](test_image_processing_chameleon.py_docs.md)

