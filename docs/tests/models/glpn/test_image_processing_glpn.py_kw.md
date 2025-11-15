# Keywords: test_image_processing_glpn.py

**File**: `tests/models/glpn/test_image_processing_glpn.py`
**Keywords extracted**: 76

---

## Keyword Index

### `DepthOutput`

Occurrences: 1

Context: ....stack(depth_tensors, dim=0)         return type("DepthOutput", (), {"predicted_depth": stacked_depth_tensors})...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `GLPNImageProcessingTest`

Occurrences: 1

Context: ..._tensors})   @require_torch @require_vision class GLPNImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `GLPNImageProcessingTester`

Occurrences: 2

Context: ...ransformers import GLPNImageProcessorFast   class GLPNImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `GLPNImageProcessor`

Occurrences: 6

Context: ...om PIL import Image      from transformers import GLPNImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `GLPNImageProcessorFast`

Occurrences: 2

Context: ...ion_available():         from transformers import GLPNImageProcessorFast   class GLPNImageProcessingTester:     def __init...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `Image`

Occurrences: 5

Context: ...ch  if is_vision_available():     from PIL import Image      from transformers import GLPNImageProcessor ...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available(): ...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...elf.image_processor_dict)         # create random PyTorch tensors         image_inputs = self.image_process...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = GLPNImageProcessor...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `TorchVision`

Occurrences: 1

Context: ...cessing_class is None:             self.skipTest("TorchVision not available")          outputs = self.image_pro...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...orFast   class GLPNImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...fast["predicted_depth"]             torch.testing.assert_close(depth_fast, depth_slow, atol=1e-1, rtol=1e-3)    ...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `depth_fast`

Occurrences: 3

Context: ...h_slow = pred_slow["predicted_depth"]             depth_fast = pred_fast["predicted_depth"]             torch....

[View in documentation](test_image_processing_glpn.py_docs.md)

### `depth_slow`

Occurrences: 3

Context: ... zip(processed_slow, processed_fast):             depth_slow = pred_slow["predicted_depth"]             depth_...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `depth_tensor`

Occurrences: 2

Context: ...torchify=True,         )         depth_tensors = [depth_tensor.squeeze(0) for depth_tensor in depth_tensors]    ...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `depth_tensors`

Occurrences: 4

Context: ...orch_available():             return None         depth_tensors = prepare_image_inputs(             batch_size=se...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `do_rescale`

Occurrences: 6

Context: ... do_resize=True,         size_divisor=32,         do_rescale=True,     ):         self.parent = parent        ...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...esolution=30,         max_resolution=400,         do_resize=True,         size_divisor=32,         do_rescale...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `dummy_images`

Occurrences: 3

Context: ...of the image processors is not defined")          dummy_images = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `encoded_images`

Occurrences: 8

Context: ...NImageProcessor doesn't support batching)         encoded_images = image_processing(image_inputs[0], return_tensor...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `encoding_fast`

Occurrences: 2

Context: ...r_slow(dummy_images, return_tensors="pt")         encoding_fast = image_processor_fast(dummy_images, return_tenso...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `encoding_slow`

Occurrences: 2

Context: ...ssing_class(**self.image_processor_dict)          encoding_slow = image_processor_slow(dummy_images, return_tenso...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `equal_resolution`

Occurrences: 9

Context: ...height, width      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `expected_output_image_shape`

Occurrences: 13

Context: ..."do_rescale": self.do_rescale,         }      def expected_output_image_shape(self, images):         if isinstance(images[0], I...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `fast_image_processing_class`

Occurrences: 5

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = GLPNImageProcessorFast if is_torchvision_availa...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `image_inputs`

Occurrences: 16

Context: ..._dict)         # create random PIL images         image_inputs = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `image_processing`

Occurrences: 17

Context: ...ef test_image_processor_properties(self):         image_processing = self.image_processing_class(**self.image_proces...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `image_processing_class`

Occurrences: 11

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = GLPNImageProcessor if is_vision_available() els...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `image_processor_dict`

Occurrences: 10

Context: ...er = GLPNImageProcessingTester(self)         self.image_processor_dict = self.image_processor_tester.prepare_image_proce...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `image_processor_fast`

Occurrences: 2

Context: ...essing_class(**self.image_processor_dict)         image_processor_fast = self.fast_image_processing_class(**self.image_p...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `image_processor_slow`

Occurrences: 2

Context: ...uts(equal_resolution=True, torchify=True)         image_processor_slow = self.image_processing_class(**self.image_proces...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `image_processor_tester`

Occurrences: 13

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = GLPNImageProcessingTester(self)         self.im...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `max_resolution`

Occurrences: 7

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         do_resize=True,         size_divisor...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `min_resolution`

Occurrences: 7

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         do_resize...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `num_channels`

Occurrences: 9

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...ions under the License.   import unittest  import numpy as np  from transformers.testing_utils import req...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `pixel_values`

Occurrences: 6

Context: ..._processing(image_inputs[0], return_tensors="pt").pixel_values         expected_output_image_shape = self.image_...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `post_process_depth_estimation`

Occurrences: 2

Context: ...r_tester.batch_size         processed_slow = slow.post_process_depth_estimation(outputs, target_sizes=target_sizes)         proce...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `pred_fast`

Occurrences: 2

Context: ...le predicted depth tensors         for pred_slow, pred_fast in zip(processed_slow, processed_fast):          ...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `pred_slow`

Occurrences: 2

Context: ...re per-sample predicted depth tensors         for pred_slow, pred_fast in zip(processed_slow, processed_fast)...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `predicted_depth`

Occurrences: 3

Context: ..., dim=0)         return type("DepthOutput", (), {"predicted_depth": stacked_depth_tensors})   @require_torch @requi...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `prepare_depth_outputs`

Occurrences: 2

Context: ...            torchify=torchify,         )      def prepare_depth_outputs(self):         if not is_torch_available():      ...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `prepare_image_inputs`

Occurrences: 9

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available():     import torch  if i...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ...sor         self.do_rescale = do_rescale      def prepare_image_processor_dict(self):         return {             "do_resize": ...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `processed_fast`

Occurrences: 2

Context: ...ation(outputs, target_sizes=target_sizes)         processed_fast = fast.post_process_depth_estimation(outputs, tar...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `processed_slow`

Occurrences: 2

Context: ... * self.image_processor_tester.batch_size         processed_slow = slow.post_process_depth_estimation(outputs, tar...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...mpy as np  from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `require_vision`

Occurrences: 3

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `return_tensors`

Occurrences: 6

Context: ...ncoded_images = image_processing(image_inputs[0], return_tensors="pt").pixel_values         expected_output_image_...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... if is_torchvision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `size_divisor`

Occurrences: 12

Context: ...x_resolution=400,         do_resize=True,         size_divisor=32,         do_rescale=True,     ):         self....

[View in documentation](test_image_processing_glpn.py_docs.md)

### `stacked_depth_tensors`

Occurrences: 2

Context: ...eze(0) for depth_tensor in depth_tensors]         stacked_depth_tensors = torch.stack(depth_tensors, dim=0)         retur...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `target_sizes`

Occurrences: 6

Context: ...ing_class(**self.image_processor_dict)          # target_sizes simulate resized inference outputs         target...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `test_call_numpy`

Occurrences: 1

Context: ...e) == (1, *expected_output_image_shape))      def test_call_numpy(self):         # Initialize image_processing     ...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 1

Context: ...e) == (1, *expected_output_image_shape))      def test_call_numpy_4_channels(self):         # Initialize image_processing     ...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `test_call_pil`

Occurrences: 1

Context: ...hasattr(image_processing, "do_rescale"))      def test_call_pil(self):         # Initialize image_processing     ...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `test_call_pytorch`

Occurrences: 1

Context: ...e) == (1, *expected_output_image_shape))      def test_call_pytorch(self):         # Initialize image_processing     ...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `test_fast_image_processor`

Occurrences: 1

Context: ...if not self.test_slow_image_processor or not self.test_fast_image_processor:             self.skipTest(reason="Skipping slow/...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         image_processing = self.image_proc...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `test_post_process_depth_equivalence`

Occurrences: 1

Context: ...ixel_values, encoding_fast.pixel_values)      def test_post_process_depth_equivalence(self):         # Check that both processors produ...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `test_slow_fast_equivalence_batched`

Occurrences: 1

Context: ...ng     @require_vision     @require_torch     def test_slow_fast_equivalence_batched(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `test_slow_image_processor`

Occurrences: 1

Context: ...st_equivalence_batched(self):         if not self.test_slow_image_processor or not self.test_fast_image_processor:           ...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...t unittest  import numpy as np  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `torch`

Occurrences: 6

Context: ...mage_inputs   if is_torch_available():     import torch  if is_vision_available():     from PIL import Im...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ense.   import unittest  import numpy as np  from transformers.testing_utils import require_torch, require_visio...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ense.   import unittest  import numpy as np  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_glpn.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ons and # limitations under the License.   import unittest  import numpy as np  from transformers.testing_ut...

[View in documentation](test_image_processing_glpn.py_docs.md)

