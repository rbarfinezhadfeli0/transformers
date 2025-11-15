# Keywords: test_image_processing_gemma3.py

**File**: `tests/models/gemma3/test_image_processing_gemma3.py`
**Keywords extracted**: 83

---

## Keyword Index

### `Gemma3ImageProcessingTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class Gemma3ImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `Gemma3ImageProcessingTester`

Occurrences: 2

Context: ...nsformers import Gemma3ImageProcessorFast   class Gemma3ImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `Gemma3ImageProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import Gemma3ImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `Gemma3ImageProcessorFast`

Occurrences: 2

Context: ...ion_available():         from transformers import Gemma3ImageProcessorFast   class Gemma3ImageProcessingTester:     def __in...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `IMAGENET_STANDARD_MEAN`

Occurrences: 2

Context: ...numpy as np  from transformers.image_utils import IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_STD from transformers.testing_...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `Image`

Occurrences: 6

Context: ...ch  if is_vision_available():     from PIL import Image      from transformers import Gemma3ImageProcesso...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available(): ...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...image_processor_dict)             # create random PyTorch tensors             image_inputs = self.image_pro...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = Gemma3ImageProcess...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...Fast   class Gemma3ImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...ages, return_tensors="pt")          torch.testing.assert_close(encoding_slow.num_crops, encoding_fast.num_crops)...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...   reason="Skipping as do_center_crop is True and center_crop functions are not equivalent for fast and slow pr...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `crop_config`

Occurrences: 2

Context: ...r fast and slow processors"             )         crop_config = {             "do_pan_and_scan": True,         ...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `do_center_crop`

Occurrences: 3

Context: ...         if hasattr(self.image_processor_tester, "do_center_crop") and self.image_processor_tester.do_center_crop:...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `do_convert_rgb`

Occurrences: 6

Context: ...         image_std=IMAGENET_STANDARD_STD,         do_convert_rgb=True,         do_pan_and_scan=True,         pan_a...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...       do_resize=True,         size=None,         do_normalize=True,         image_mean=IMAGENET_STANDARD_MEAN, ...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `do_pan_and_scan`

Occurrences: 9

Context: ...TANDARD_STD,         do_convert_rgb=True,         do_pan_and_scan=True,         pan_and_scan_min_crop_size=10,     ...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...esolution=30,         max_resolution=400,         do_resize=True,         size=None,         do_normalize=Tru...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `dummy_images`

Occurrences: 3

Context: ... image_processor_dict.update(crop_config)         dummy_images = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `encoded_images`

Occurrences: 22

Context: ...             # Test not batched input             encoded_images = image_processor(image_inputs[0], return_tensors...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `encoding_fast`

Occurrences: 3

Context: ...r_slow(dummy_images, return_tensors="pt")         encoding_fast = image_processor_fast(dummy_images, return_tenso...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `encoding_slow`

Occurrences: 3

Context: ...processing_class(**image_processor_dict)          encoding_slow = image_processor_slow(dummy_images, return_tenso...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `equal_resolution`

Occurrences: 8

Context: ...e_image_inputs     def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `expected_output_image_shape`

Occurrences: 23

Context: ...nd_scan_min_ratio_to_activate,         }      def expected_output_image_shape(self, images):         return self.num_channels, ...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `fast_image_processing_class`

Occurrences: 3

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = Gemma3ImageProcessorFast if is_torchvision_avai...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `from_dict`

Occurrences: 3

Context: ...         image_processor = image_processing_class.from_dict(self.image_processor_dict)             self.asser...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `image_inputs`

Occurrences: 24

Context: ...           # create random PIL images             image_inputs = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `image_mean`

Occurrences: 6

Context: ...    size=None,         do_normalize=True,         image_mean=IMAGENET_STANDARD_MEAN,         image_std=IMAGENE...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `image_processing`

Occurrences: 29

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `image_processing_class`

Occurrences: 18

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = Gemma3ImageProcessor if is_vision_available() e...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `image_processor`

Occurrences: 7

Context: ...g_class in self.image_processor_list:             image_processor = image_processing_class.from_dict(self.image_pro...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `image_processor_dict`

Occurrences: 15

Context: ...est_image_processing_clip.CLIPImageProcessingTest.image_processor_dict     def image_processor_dict(self):         retur...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `image_processor_fast`

Occurrences: 2

Context: ..._processing_class(**image_processor_dict)         image_processor_fast = self.fast_image_processing_class(**image_proces...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `image_processor_list`

Occurrences: 7

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `image_processor_slow`

Occurrences: 2

Context: ...ts(equal_resolution=False, torchify=True)         image_processor_slow = self.image_processing_class(**image_processor_d...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `image_processor_tester`

Occurrences: 9

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = Gemma3ImageProcessingTester(self)      @propert...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `image_std`

Occurrences: 6

Context: ...       image_mean=IMAGENET_STANDARD_MEAN,         image_std=IMAGENET_STANDARD_STD,         do_convert_rgb=Tru...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...t unittest  import numpy as np  from transformers.image_utils import IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         do_resize=True,         size=None,  ...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         do_resize...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `num_crops`

Occurrences: 2

Context: ...         torch.testing.assert_close(encoding_slow.num_crops, encoding_fast.num_crops)         self._assert_sl...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...tions under the License.  import unittest  import numpy as np  from transformers.image_utils import IMAGE...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `pan_and_scan_max_num_crops`

Occurrences: 7

Context: ...e,         pan_and_scan_min_crop_size=10,         pan_and_scan_max_num_crops=2,         pan_and_scan_min_ratio_to_activate=1.2...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `pan_and_scan_min_crop_size`

Occurrences: 7

Context: ...t_rgb=True,         do_pan_and_scan=True,         pan_and_scan_min_crop_size=10,         pan_and_scan_max_num_crops=2,        ...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `pan_and_scan_min_ratio_to_activate`

Occurrences: 7

Context: ...10,         pan_and_scan_max_num_crops=2,         pan_and_scan_min_ratio_to_activate=1.2,     ):         super().__init__()         si...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `pixel_values`

Occurrences: 13

Context: ...e_processor(image_inputs[0], return_tensors="pt").pixel_values             expected_output_image_shape = (1, 3, ...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `prepare_image_inputs`

Occurrences: 9

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available():     import torch  if i...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ...ate = pan_and_scan_min_ratio_to_activate      def prepare_image_processor_dict(self):         return {             "do_resize": ...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...ANDARD_STD from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `require_vision`

Occurrences: 3

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `return_tensors`

Occurrences: 13

Context: ...encoded_images = image_processor(image_inputs[0], return_tensors="pt").pixel_values             expected_output_im...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `setUp`

Occurrences: 3

Context: ...est_image_processing_clip.CLIPImageProcessingTest.setUp with CLIP->Gemma3     def setUp(self):         su...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `test_call_numpy`

Occurrences: 1

Context: ...ges.shape), expected_output_image_shape)      def test_call_numpy(self):         for image_processing_class in self...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 1

Context: ...h 4 channels due to pan and scan method")     def test_call_numpy_4_channels(self):         pass      @require_vision     @req...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `test_call_pil`

Occurrences: 1

Context: ...ges.shape), expected_output_image_shape)      def test_call_pil(self):         for image_processing_class in self...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `test_call_pytorch`

Occurrences: 1

Context: ...ges.shape), expected_output_image_shape)      def test_call_pytorch(self):         for image_processing_class in self...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `test_fast_image_processor`

Occurrences: 1

Context: ...if not self.test_slow_image_processor or not self.test_fast_image_processor:             self.skipTest(reason="Skipping slow/...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `test_image_processing_clip`

Occurrences: 3

Context: ...ize["width"]      # Copied from tests.models.clip.test_image_processing_clip.CLIPImageProcessingTester.prepare_image_inputs   ...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ..., "pan_and_scan_min_ratio_to_activate"))      def test_image_processor_from_dict_with_kwargs(self):         for image_processing_class in self...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `test_pan_and_scan`

Occurrences: 1

Context: ...ges.shape), expected_output_image_shape)      def test_pan_and_scan(self):         """         Enables Pan and Scan p...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `test_slow_fast_equivalence_batched_pas`

Occurrences: 1

Context: ...s      @require_vision     @require_torch     def test_slow_fast_equivalence_batched_pas(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `test_slow_image_processor`

Occurrences: 1

Context: ...quivalence_batched_pas(self):         if not self.test_slow_image_processor or not self.test_fast_image_processor:           ...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `test_without_pan_and_scan`

Occurrences: 1

Context: ...essor.size, {"height": 84, "width": 84})      def test_without_pan_and_scan(self):         """         Disable do_pan_and_sca...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ARD_MEAN, IMAGENET_STANDARD_STD from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `tests.models.clip.test_image_processing_clip.CLIPImageProcessingTest.image_processor_dict`

Occurrences: 1

Context: ...singTester(self)      @property     # Copied from tests.models.clip.test_image_processing_clip.CLIPImageProcessingTest.image_processor_dict     def image_processor_dict(self):         retur...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `tests.models.clip.test_image_processing_clip.CLIPImageProcessingTest.setUp`

Occurrences: 1

Context: ...chvision_available() else None      # Copied from tests.models.clip.test_image_processing_clip.CLIPImageProcessingTest.setUp with CLIP->Gemma3     def setUp(self):         su...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `tests.models.clip.test_image_processing_clip.CLIPImageProcessingTester.prepare_image_inputs`

Occurrences: 1

Context: ...["height"], self.size["width"]      # Copied from tests.models.clip.test_image_processing_clip.CLIPImageProcessingTester.prepare_image_inputs     def prepare_image_inputs(self, equal_resoluti...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `torch`

Occurrences: 3

Context: ...mage_inputs   if is_torch_available():     import torch  if is_vision_available():     from PIL import Im...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...cense.  import unittest  import numpy as np  from transformers.image_utils import IMAGENET_STANDARD_MEAN, IMAGEN...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...cense.  import unittest  import numpy as np  from transformers.image_utils import IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...MAGENET_STANDARD_MEAN, IMAGENET_STANDARD_STD from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_gemma3.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ions and # limitations under the License.  import unittest  import numpy as np  from transformers.image_util...

[View in documentation](test_image_processing_gemma3.py_docs.md)

