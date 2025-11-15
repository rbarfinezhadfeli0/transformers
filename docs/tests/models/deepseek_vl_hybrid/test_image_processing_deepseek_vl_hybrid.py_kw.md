# Keywords: test_image_processing_deepseek_vl_hybrid.py

**File**: `tests/models/deepseek_vl_hybrid/test_image_processing_deepseek_vl_hybrid.py`
**Keywords extracted**: 85

---

## Keyword Index

### `DeepseekVLHybridImageProcessingTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class DeepseekVLHybridImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `DeepseekVLHybridImageProcessingTester`

Occurrences: 2

Context: ...import DeepseekVLHybridImageProcessorFast   class DeepseekVLHybridImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `DeepseekVLHybridImageProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import DeepseekVLHybridImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `DeepseekVLHybridImageProcessorFast`

Occurrences: 2

Context: ...ion_available():         from transformers import DeepseekVLHybridImageProcessorFast   class DeepseekVLHybridImageProcessingTester:   ...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `Image`

Occurrences: 3

Context: ...ch  if is_vision_available():     from PIL import Image      from transformers import DeepseekVLHybridIma...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs from ...test_processing_com...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...image_processor_dict)             # create random PyTorch tensors             image_inputs = self.image_pro...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = DeepseekVLHybridIm...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ss DeepseekVLHybridImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...   reason="Skipping as do_center_crop is True and center_crop functions are not equivalent for fast and slow pr...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `do_center_crop`

Occurrences: 3

Context: ...         if hasattr(self.image_processor_tester, "do_center_crop") and self.image_processor_tester.do_center_crop:...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...   size=None,         high_res_size=None,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],        ...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...esolution=30,         max_resolution=400,         do_resize=True,         size=None,         high_res_size=No...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `dummy_image`

Occurrences: 3

Context: ...of the image processors is not defined")          dummy_image = load_image(url_to_local_path("http://images.coc...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `dummy_images`

Occurrences: 3

Context: ... fast and slow processors"             )          dummy_images = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `encoded_images`

Occurrences: 12

Context: ...             # Test not batched input             encoded_images = image_processing(image_inputs[0], return_tensor...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `encoding_fast`

Occurrences: 6

Context: ...or_slow(dummy_image, return_tensors="pt")         encoding_fast = image_processor_fast(dummy_image, return_tensor...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `encoding_slow`

Occurrences: 8

Context: ...ssing_class(**self.image_processor_dict)          encoding_slow = image_processor_slow(dummy_image, return_tensor...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `equal_resolution`

Occurrences: 7

Context: ...ize, max_size      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `expected_output_high_res_image_shape`

Occurrences: 7

Context: ...rn self.num_channels, max_size, max_size      def expected_output_high_res_image_shape(self, images):         max_size = max(self.high_r...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `expected_output_image_shape`

Occurrences: 13

Context: ...res_size": self.high_res_size,         }      def expected_output_image_shape(self, images):         max_size = max(self.size["...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `fast_image_processing_class`

Occurrences: 5

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = DeepseekVLHybridImageProcessorFast if is_torchv...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...         image_processor = image_processing_class.from_dict(self.image_processor_dict)             self.asser...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `from_numpy`

Occurrences: 2

Context: ...w_fast_tensors_equivalence(                 torch.from_numpy(encoding_slow.pixel_values[i]), encoding_fast.pix...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `high_res_image_mean`

Occurrences: 6

Context: ... 0.5],         image_std=[0.5, 0.5, 0.5],         high_res_image_mean=[0.5, 0.5, 0.5],         high_res_image_std=[0.5,...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `high_res_image_std`

Occurrences: 6

Context: ...     high_res_image_mean=[0.5, 0.5, 0.5],         high_res_image_std=[0.5, 0.5, 0.5],     ):         size = size if si...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `high_res_pixel_values`

Occurrences: 11

Context: ..._processing(image_inputs[0], return_tensors="pt").high_res_pixel_values             expected_output_image_shape = self.im...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `high_res_size`

Occurrences: 11

Context: ...       do_resize=True,         size=None,         high_res_size=None,         do_normalize=True,         image_me...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `image_inputs`

Occurrences: 18

Context: ...           # create random PIL images             image_inputs = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `image_mean`

Occurrences: 6

Context: ...res_size=None,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `image_processing`

Occurrences: 21

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `image_processing_class`

Occurrences: 16

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = DeepseekVLHybridImageProcessor if is_vision_ava...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...g_class in self.image_processor_list:             image_processor = image_processing_class.from_dict(self.image_pro...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `image_processor_dict`

Occurrences: 12

Context: ...est_image_processing_vit.ViTImageProcessingTester.image_processor_dict with ViT->DeepseekVLHybrid     def image_processo...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `image_processor_fast`

Occurrences: 4

Context: ...essing_class(**self.image_processor_dict)         image_processor_fast = self.fast_image_processing_class(**self.image_p...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `image_processor_list`

Occurrences: 5

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processor = image_processing_c...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `image_processor_slow`

Occurrences: 4

Context: ...codataset.org/val2017/000000039769.jpg"))         image_processor_slow = self.image_processing_class(**self.image_proces...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `image_processor_tester`

Occurrences: 17

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = DeepseekVLHybridImageProcessingTester(self)    ...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `image_std`

Occurrences: 6

Context: ...True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5],         high_res_image_mean=[0.5...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...t unittest  import numpy as np  from transformers.image_utils import load_image from transformers.testing_utils...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...numpy as np  from transformers.image_utils import load_image from transformers.testing_utils import require_to...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         do_resize=True,         size=None,  ...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `max_size`

Occurrences: 6

Context: ...xpected_output_image_shape(self, images):         max_size = max(self.size["height"], self.size["width"])   ...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         do_resize...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `num_channels`

Occurrences: 7

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...tions under the License.  import unittest  import numpy as np  from transformers.image_utils import load_...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `pixel_values`

Occurrences: 5

Context: ...ssert_slow_fast_tensors_equivalence(encoding_slow.pixel_values, encoding_fast.pixel_values)         self._assert...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `prepare_image_inputs`

Occurrences: 7

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs from ...test_processing_common import url_to_loca...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ....high_res_image_std = high_res_image_std      def prepare_image_processor_dict(self):         return {             "image_mean":...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...load_image from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `require_vision`

Occurrences: 4

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `return_tensors`

Occurrences: 10

Context: ...ncoded_images = image_processing(image_inputs[0], return_tensors="pt").high_res_pixel_values             expected_...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `setUp`

Occurrences: 3

Context: ...est_image_processing_vit.ViTImageProcessingTester.setUp with ViT->DeepseekVLHybrid     def setUp(self):  ...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 1

Context: ...   @unittest.skip(reason="Not supported")     def test_call_numpy_4_channels(self):         pass ...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `test_call_numpy_high_res`

Occurrences: 1

Context: ...pected_output_image_shape)             )      def test_call_numpy_high_res(self):         for image_processing_class in self...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `test_call_pil_high_res`

Occurrences: 1

Context: ...attr(image_processing, "high_res_size"))      def test_call_pil_high_res(self):         for image_processing_class in self...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `test_call_pytorch_high_res`

Occurrences: 1

Context: ...pected_output_image_shape)             )      def test_call_pytorch_high_res(self):         for image_processing_class in self...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `test_fast_image_processor`

Occurrences: 2

Context: ...if not self.test_slow_image_processor or not self.test_fast_image_processor:             self.skipTest(reason="Skipping slow/...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `test_image_processing_vit`

Occurrences: 3

Context: ...e() else None      # Copied from tests.models.vit.test_image_processing_vit.ViTImageProcessingTester.setUp with ViT->Deepseek...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 2

Context: ...est_image_processing_vit.ViTImageProcessingTester.test_image_processor_from_dict_with_kwargs     def test_image_processor_from_dict_with_kwarg...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...essor.size, {"height": 42, "width": 42})      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...ProcessingTestMixin, prepare_image_inputs from ...test_processing_common import url_to_local_path   if is_torch_available(...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `test_slow_fast_equivalence`

Occurrences: 1

Context: ...)      @require_vision     @require_torch     def test_slow_fast_equivalence(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `test_slow_fast_equivalence_batched`

Occurrences: 1

Context: ...)      @require_vision     @require_torch     def test_slow_fast_equivalence_batched(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `test_slow_image_processor`

Occurrences: 2

Context: ..._slow_fast_equivalence(self):         if not self.test_slow_image_processor or not self.test_fast_image_processor:           ...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...s.image_utils import load_image from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `tests.models.vit.test_image_processing_vit.ViTImageProcessingTester.image_processor_dict`

Occurrences: 1

Context: ...singTester(self)      @property     # Copied from tests.models.vit.test_image_processing_vit.ViTImageProcessingTester.image_processor_dict with ViT->DeepseekVLHybrid     def image_processo...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `tests.models.vit.test_image_processing_vit.ViTImageProcessingTester.setUp`

Occurrences: 1

Context: ...chvision_available() else None      # Copied from tests.models.vit.test_image_processing_vit.ViTImageProcessingTester.setUp with ViT->DeepseekVLHybrid     def setUp(self):  ...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `tests.models.vit.test_image_processing_vit.ViTImageProcessingTester.test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...prepare_image_processor_dict()      # Copied from tests.models.vit.test_image_processing_vit.ViTImageProcessingTester.test_image_processor_from_dict_with_kwargs     def test_image_processor_from_dict_with_kwarg...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `torch`

Occurrences: 4

Context: ..._local_path   if is_torch_available():     import torch  if is_vision_available():     from PIL import Im...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...cense.  import unittest  import numpy as np  from transformers.image_utils import load_image from transformers.t...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...cense.  import unittest  import numpy as np  from transformers.image_utils import load_image from transformers.testing_utils...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...m transformers.image_utils import load_image from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ions and # limitations under the License.  import unittest  import numpy as np  from transformers.image_util...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

### `url_to_local_path`

Occurrences: 2

Context: ...mage_inputs from ...test_processing_common import url_to_local_path   if is_torch_available():     import torch  if i...

[View in documentation](test_image_processing_deepseek_vl_hybrid.py_docs.md)

