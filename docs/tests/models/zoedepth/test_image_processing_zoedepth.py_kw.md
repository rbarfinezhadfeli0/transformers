# Keywords: test_image_processing_zoedepth.py

**File**: `tests/models/zoedepth/test_image_processing_zoedepth.py`
**Keywords extracted**: 80

---

## Keyword Index

### `FloatTensor`

Occurrences: 1

Context: ...DepthDepthOutputProxy:     predicted_depth: torch.FloatTensor = None   class ZoeDepthImageProcessingTester:    ...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available(): ...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = ZoeDepthImageProce...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `ZoeDepthDepthOutputProxy`

Occurrences: 2

Context: ...ort ZoeDepthImageProcessorFast   @dataclass class ZoeDepthDepthOutputProxy:     predicted_depth: torch.FloatTensor = None   ...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `ZoeDepthImageProcessingTest`

Occurrences: 1

Context: ...h_tensors)   @require_torch @require_vision class ZoeDepthImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `ZoeDepthImageProcessingTester`

Occurrences: 2

Context: ...predicted_depth: torch.FloatTensor = None   class ZoeDepthImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `ZoeDepthImageProcessor`

Occurrences: 2

Context: ..._vision_available():     from transformers import ZoeDepthImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `ZoeDepthImageProcessorFast`

Occurrences: 2

Context: ...ion_available():         from transformers import ZoeDepthImageProcessorFast   @dataclass class ZoeDepthDepthOutputProxy:     ...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ne   class ZoeDepthImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...low["predicted_depth"]              torch.testing.assert_close(depth_fast, depth_slow, atol=1e-1, rtol=1e-3)    ...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `class`

Occurrences: 3

Context: ...rs import ZoeDepthImageProcessorFast   @dataclass class ZoeDepthDepthOutputProxy:     predicted_depth: to...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...icense.   import unittest from dataclasses import dataclass  import numpy as np  from transformers.testing_ut...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...tations under the License.   import unittest from dataclasses import dataclass  import numpy as np  from transf...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `depth_fast`

Occurrences: 3

Context: ... zip(processed_fast, processed_slow):             depth_fast = pred_fast["predicted_depth"]             depth_...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `depth_slow`

Occurrences: 3

Context: ...h_fast = pred_fast["predicted_depth"]             depth_slow = pred_slow["predicted_depth"]              torch...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `depth_tensor`

Occurrences: 2

Context: ...torchify=True,         )         depth_tensors = [depth_tensor.squeeze(0) for depth_tensor in depth_tensors]    ...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `depth_tensors`

Occurrences: 4

Context: ...  )      def prepare_depth_outputs(self):         depth_tensors = prepare_image_inputs(             batch_size=se...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...e_of=32,         keep_aspect_ratio=False,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],        ...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `do_pad`

Occurrences: 10

Context: ... 0.5],         image_std=[0.5, 0.5, 0.5],         do_pad=True,     ):         size = size if size is not N...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `do_rescale`

Occurrences: 1

Context: ...       self.assertTrue(hasattr(image_processing, "do_rescale"))         self.assertTrue(hasattr(image_processi...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...esolution=30,         max_resolution=400,         do_resize=True,         size=None,         ensure_multiple_...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `ensure_multiple_of`

Occurrences: 14

Context: ...       do_resize=True,         size=None,         ensure_multiple_of=32,         keep_aspect_ratio=False,         do_n...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `equal_resolution`

Occurrences: 4

Context: ...e_multiple_of      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `expected_output_image_shape`

Occurrences: 1

Context: ...        "do_pad": self.do_pad,         }      def expected_output_image_shape(self, images):         return self.num_channels, ...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `fast_image_processing_class`

Occurrences: 2

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = ZoeDepthImageProcessorFast if is_torchvision_av...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `image_mean`

Occurrences: 6

Context: ...t_ratio=False,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `image_processing`

Occurrences: 10

Context: ...ef test_image_processor_properties(self):         image_processing = self.image_processing_class(**self.image_proces...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `image_processing_class`

Occurrences: 7

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = ZoeDepthImageProcessor if is_vision_available()...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `image_processor`

Occurrences: 14

Context: ...g_class in self.image_processor_list:             image_processor = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `image_processor_class`

Occurrences: 10

Context: ..., "width": 513}         multiple = 32         for image_processor_class in self.image_processor_list:             image_p...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `image_processor_dict`

Occurrences: 6

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `image_processor_fast`

Occurrences: 2

Context: ..._processor_tester.prepare_depth_outputs()         image_processor_fast = self.fast_image_processing_class(**self.image_p...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `image_processor_list`

Occurrences: 7

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processor = image_processing_c...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `image_processor_slow`

Occurrences: 2

Context: ...essing_class(**self.image_processor_dict)         image_processor_slow = self.image_processing_class(**self.image_proces...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `image_processor_tester`

Occurrences: 5

Context: ...etUp(self):         super().setUp()          self.image_processor_tester = ZoeDepthImageProcessingTester(self)      @prope...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `image_std`

Occurrences: 6

Context: ...True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5],         do_pad=True,     ):     ...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `import`

Occurrences: 9

Context: ...ermissions and # limitations under the License.   import unittest from dataclasses import dataclass  impor...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `keep_aspect_ratio`

Occurrences: 13

Context: ...size=None,         ensure_multiple_of=32,         keep_aspect_ratio=False,         do_normalize=True,         image_m...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `max_resolution`

Occurrences: 7

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         do_resize=True,         size=None,  ...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `min_resolution`

Occurrences: 7

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         do_resize...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `modified_dict`

Occurrences: 3

Context: ...g_class in self.image_processor_list:             modified_dict = self.image_processor_dict             modified_...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `num_channels`

Occurrences: 7

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...nittest from dataclasses import dataclass  import numpy as np  from transformers.testing_utils import req...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `pixel_values`

Occurrences: 21

Context: ...keep_aspect_ratio=False             )             pixel_values = image_processor(image, return_tensors="pt").pix...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `post_process_depth_estimation`

Occurrences: 2

Context: ...ze          processed_fast = image_processor_fast.post_process_depth_estimation(             outputs,             source_sizes=so...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `pred_fast`

Occurrences: 2

Context: ... target_sizes=target_sizes,         )         for pred_fast, pred_slow in zip(processed_fast, processed_slow)...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `pred_slow`

Occurrences: 2

Context: ...es=target_sizes,         )         for pred_fast, pred_slow in zip(processed_fast, processed_slow):          ...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `predicted_depth`

Occurrences: 7

Context: ...   @dataclass class ZoeDepthDepthOutputProxy:     predicted_depth: torch.FloatTensor = None   class ZoeDepthImagePr...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `prepare_depth_outputs`

Occurrences: 2

Context: ...            torchify=torchify,         )      def prepare_depth_outputs(self):         depth_tensors = prepare_image_inpu...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `prepare_image_inputs`

Occurrences: 4

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available():     import torch  if i...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ...= image_std         self.do_pad = do_pad      def prepare_image_processor_dict(self):         return {             "do_resize": ...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `processed_fast`

Occurrences: 2

Context: ...* self.image_processor_tester.batch_size          processed_fast = image_processor_fast.post_process_depth_estimat...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `processed_slow`

Occurrences: 2

Context: ...     target_sizes=target_sizes,         )         processed_slow = image_processor_slow.post_process_depth_estimat...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...mpy as np  from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `rescale_factor`

Occurrences: 1

Context: ...       self.assertTrue(hasattr(image_processing, "rescale_factor"))         self.assertTrue(hasattr(image_processi...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...            pixel_values = image_processor(image, return_tensors="pt").pixel_values              self.assertEqual(...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... if is_torchvision_available() else None      def setUp(self):         super().setUp()          self.imag...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `source_sizes`

Occurrences: 5

Context: ...ssing_class(**self.image_processor_dict)          source_sizes = [outputs.predicted_depth.shape[1:]] * self.imag...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `stacked_depth_tensors`

Occurrences: 2

Context: ...eze(0) for depth_tensor in depth_tensors]         stacked_depth_tensors = torch.stack(depth_tensors, dim=0)         retur...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `target_sizes`

Occurrences: 5

Context: ... * self.image_processor_tester.batch_size         target_sizes = [             torch.Size([outputs.predicted_dep...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `test_ensure_multiple_of`

Occurrences: 1

Context: ...essor.size, {"height": 42, "width": 42})      def test_ensure_multiple_of(self):         # Test variable by turning off all...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...rue(hasattr(image_processing, "do_pad"))      def test_image_processor_from_dict_with_kwargs(self):         for image_processing_class in self...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         image_processing = self.image_proc...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `test_keep_aspect_ratio`

Occurrences: 1

Context: ...e(pixel_values.shape[3] % multiple == 0)      def test_keep_aspect_ratio(self):         # Test `keep_aspect_ratio=True` by...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `test_post_processing_equivalence`

Occurrences: 1

Context: ...o check if removal of padding works fine!     def test_post_processing_equivalence(self):         outputs = self.image_processor_tes...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ... dataclass  import numpy as np  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `torch`

Occurrences: 7

Context: ...mage_inputs   if is_torch_available():     import torch  if is_vision_available():     from transformers ...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...lasses import dataclass  import numpy as np  from transformers.testing_utils import require_torch, require_visio...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...lasses import dataclass  import numpy as np  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ons and # limitations under the License.   import unittest from dataclasses import dataclass  import numpy a...

[View in documentation](test_image_processing_zoedepth.py_docs.md)

