# Keywords: test_image_processing_janus.py

**File**: `tests/models/janus/test_image_processing_janus.py`
**Keywords extracted**: 75

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_janus.py_docs.md)

### `Image`

Occurrences: 4

Context: ...ch  if is_vision_available():     from PIL import Image      from transformers import JanusImageProcessor...

[View in documentation](test_image_processing_janus.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available(): ...

[View in documentation](test_image_processing_janus.py_docs.md)

### `JanusImageProcessingTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class JanusImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_janus.py_docs.md)

### `JanusImageProcessingTester`

Occurrences: 2

Context: ...ansformers import JanusImageProcessorFast   class JanusImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_janus.py_docs.md)

### `JanusImageProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import JanusImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_janus.py_docs.md)

### `JanusImageProcessorFast`

Occurrences: 2

Context: ...ion_available():         from transformers import JanusImageProcessorFast   class JanusImageProcessingTester:     def __ini...

[View in documentation](test_image_processing_janus.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = JanusImageProcesso...

[View in documentation](test_image_processing_janus.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...rFast   class JanusImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_janus.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=384...

[View in documentation](test_image_processing_janus.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...   reason="Skipping as do_center_crop is True and center_crop functions are not equivalent for fast and slow pr...

[View in documentation](test_image_processing_janus.py_docs.md)

### `do_center_crop`

Occurrences: 3

Context: ...         if hasattr(self.image_processor_tester, "do_center_crop") and self.image_processor_tester.do_center_crop:...

[View in documentation](test_image_processing_janus.py_docs.md)

### `do_convert_rgb`

Occurrences: 6

Context: ...std=[0.26862954, 0.26130258, 0.27577711],         do_convert_rgb=True,     ):         size = size if size is not N...

[View in documentation](test_image_processing_janus.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...       do_resize=True,         size=None,         do_normalize=True,         image_mean=[0.48145466, 0.4578275, ...

[View in documentation](test_image_processing_janus.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...esolution=30,         max_resolution=200,         do_resize=True,         size=None,         do_normalize=Tru...

[View in documentation](test_image_processing_janus.py_docs.md)

### `dummy_images`

Occurrences: 8

Context: ... fast and slow processors"             )          dummy_images = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_janus.py_docs.md)

### `encoded_images`

Occurrences: 15

Context: ...             # Test Non batched input             encoded_images = image_processing(image_inputs[0], return_tensor...

[View in documentation](test_image_processing_janus.py_docs.md)

### `encoded_images_nested`

Occurrences: 3

Context: ... [image_inputs[:3], image_inputs[3:]]             encoded_images_nested = image_processing(image_inputs_nested, return_te...

[View in documentation](test_image_processing_janus.py_docs.md)

### `encoding_fast`

Occurrences: 4

Context: ...r_slow(dummy_images, return_tensors=None)         encoding_fast = image_processor_fast(dummy_images, return_tenso...

[View in documentation](test_image_processing_janus.py_docs.md)

### `encoding_slow`

Occurrences: 6

Context: ...ssing_class(**self.image_processor_dict)          encoding_slow = image_processor_slow(dummy_images, return_tenso...

[View in documentation](test_image_processing_janus.py_docs.md)

### `equal_resolution`

Occurrences: 9

Context: ...e_image_inputs     def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_janus.py_docs.md)

### `expected_output_image_shape`

Occurrences: 16

Context: ...0], return_tensors="pt").pixel_values             expected_output_image_shape = (1, 3, 384, 384)             self.assertEqual(t...

[View in documentation](test_image_processing_janus.py_docs.md)

### `fast_image_processing_class`

Occurrences: 4

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = JanusImageProcessorFast if is_torchvision_avail...

[View in documentation](test_image_processing_janus.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...         image_processor = image_processing_class.from_dict(self.image_processor_dict)             self.asser...

[View in documentation](test_image_processing_janus.py_docs.md)

### `from_numpy`

Occurrences: 2

Context: ...w_fast_tensors_equivalence(                 torch.from_numpy(encoding_slow.pixel_values[i]), encoding_fast.pix...

[View in documentation](test_image_processing_janus.py_docs.md)

### `image_inputs`

Occurrences: 16

Context: ...ng_class(**self.image_processor_dict)             image_inputs = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_janus.py_docs.md)

### `image_inputs_nested`

Occurrences: 2

Context: ...ges, where each sublist is one batch.             image_inputs_nested = [image_inputs[:3], image_inputs[3:]]           ...

[View in documentation](test_image_processing_janus.py_docs.md)

### `image_mean`

Occurrences: 9

Context: ...    size=None,         do_normalize=True,         image_mean=[0.48145466, 0.4578275, 0.40821073],         imag...

[View in documentation](test_image_processing_janus.py_docs.md)

### `image_processing`

Occurrences: 19

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_janus.py_docs.md)

### `image_processing_class`

Occurrences: 17

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = JanusImageProcessor if is_vision_available() el...

[View in documentation](test_image_processing_janus.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ...g_class in self.image_processor_list:             image_processor = image_processing_class.from_dict(self.image_pro...

[View in documentation](test_image_processing_janus.py_docs.md)

### `image_processor_dict`

Occurrences: 13

Context: ...est_image_processing_clip.CLIPImageProcessingTest.image_processor_dict     def image_processor_dict(self):         retur...

[View in documentation](test_image_processing_janus.py_docs.md)

### `image_processor_fast`

Occurrences: 4

Context: ...essing_class(**self.image_processor_dict)         image_processor_fast = self.fast_image_processing_class(**self.image_p...

[View in documentation](test_image_processing_janus.py_docs.md)

### `image_processor_list`

Occurrences: 6

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_janus.py_docs.md)

### `image_processor_slow`

Occurrences: 4

Context: ...ts(equal_resolution=False, torchify=True)         image_processor_slow = self.image_processing_class(**self.image_proces...

[View in documentation](test_image_processing_janus.py_docs.md)

### `image_processor_tester`

Occurrences: 10

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = JanusImageProcessingTester(self)      @property...

[View in documentation](test_image_processing_janus.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         image_size=384,         min_resolution=30,         max_resol...

[View in documentation](test_image_processing_janus.py_docs.md)

### `image_std`

Occurrences: 6

Context: ...mean=[0.48145466, 0.4578275, 0.40821073],         image_std=[0.26862954, 0.26130258, 0.27577711],         do_...

[View in documentation](test_image_processing_janus.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_image_processing_janus.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_janus.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_janus.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...mage_size=384,         min_resolution=30,         max_resolution=200,         do_resize=True,         size=None,  ...

[View in documentation](test_image_processing_janus.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...  num_channels=3,         image_size=384,         min_resolution=30,         max_resolution=200,         do_resize...

[View in documentation](test_image_processing_janus.py_docs.md)

### `num_channels`

Occurrences: 5

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=384,         min_resolution...

[View in documentation](test_image_processing_janus.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...tions under the License.  import unittest  import numpy as np  from transformers.testing_utils import req...

[View in documentation](test_image_processing_janus.py_docs.md)

### `pixel_values`

Occurrences: 14

Context: ..._processing(image_inputs[0], return_tensors="pt").pixel_values             expected_output_image_shape = (1, 3, ...

[View in documentation](test_image_processing_janus.py_docs.md)

### `prepare_image_inputs`

Occurrences: 10

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available():     import torch  if i...

[View in documentation](test_image_processing_janus.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ...    self.do_convert_rgb = do_convert_rgb      def prepare_image_processor_dict(self):         return {             "do_resize": ...

[View in documentation](test_image_processing_janus.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...mpy as np  from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_janus.py_docs.md)

### `require_vision`

Occurrences: 4

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_image_processing_janus.py_docs.md)

### `return_tensors`

Occurrences: 12

Context: ...ncoded_images = image_processing(image_inputs[0], return_tensors="pt").pixel_values             expected_output_im...

[View in documentation](test_image_processing_janus.py_docs.md)

### `setUp`

Occurrences: 3

Context: ...est_image_processing_clip.CLIPImageProcessingTest.setUp with CLIP->Janus     def setUp(self):         sup...

[View in documentation](test_image_processing_janus.py_docs.md)

### `test_call_numpy`

Occurrences: 1

Context: ...ges.shape), expected_output_image_shape)      def test_call_numpy(self):         for image_processing_class in self...

[View in documentation](test_image_processing_janus.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 1

Context: ...   @unittest.skip(reason="Not supported")     def test_call_numpy_4_channels(self):         pass ...

[View in documentation](test_image_processing_janus.py_docs.md)

### `test_call_pil`

Occurrences: 1

Context: ...e_processor.image_mean, [1.0, 2.0, 1.0])      def test_call_pil(self):         for image_processing_class in self...

[View in documentation](test_image_processing_janus.py_docs.md)

### `test_call_pytorch`

Occurrences: 1

Context: ...ges.shape), expected_output_image_shape)      def test_call_pytorch(self):         for image_processing_class in self...

[View in documentation](test_image_processing_janus.py_docs.md)

### `test_fast_image_processor`

Occurrences: 1

Context: ...if not self.test_slow_image_processor or not self.test_fast_image_processor:             self.skipTest(reason="Skipping slow/...

[View in documentation](test_image_processing_janus.py_docs.md)

### `test_image_processing_clip`

Occurrences: 3

Context: ...b,         }      # Copied from tests.models.clip.test_image_processing_clip.CLIPImageProcessingTester.prepare_image_inputs   ...

[View in documentation](test_image_processing_janus.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_janus.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...ttr(image_processing, "do_convert_rgb"))      def test_image_processor_from_dict_with_kwargs(self):         for image_processing_class in self...

[View in documentation](test_image_processing_janus.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_janus.py_docs.md)

### `test_nested_input`

Occurrences: 1

Context: ...ges.shape), expected_output_image_shape)      def test_nested_input(self):         for image_processing_class in self...

[View in documentation](test_image_processing_janus.py_docs.md)

### `test_slow_fast_equivalence_batched`

Occurrences: 1

Context: ...)      @require_vision     @require_torch     def test_slow_fast_equivalence_batched(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_janus.py_docs.md)

### `test_slow_fast_equivalence_postprocess`

Occurrences: 1

Context: ...)      @require_vision     @require_torch     def test_slow_fast_equivalence_postprocess(self):         dummy_images = self.image_processo...

[View in documentation](test_image_processing_janus.py_docs.md)

### `test_slow_image_processor`

Occurrences: 1

Context: ...st_equivalence_batched(self):         if not self.test_slow_image_processor or not self.test_fast_image_processor:           ...

[View in documentation](test_image_processing_janus.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...t unittest  import numpy as np  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_janus.py_docs.md)

### `tests.models.clip.test_image_processing_clip.CLIPImageProcessingTest.image_processor_dict`

Occurrences: 1

Context: ...singTester(self)      @property     # Copied from tests.models.clip.test_image_processing_clip.CLIPImageProcessingTest.image_processor_dict     def image_processor_dict(self):         retur...

[View in documentation](test_image_processing_janus.py_docs.md)

### `tests.models.clip.test_image_processing_clip.CLIPImageProcessingTest.setUp`

Occurrences: 1

Context: ...chvision_available() else None      # Copied from tests.models.clip.test_image_processing_clip.CLIPImageProcessingTest.setUp with CLIP->Janus     def setUp(self):         sup...

[View in documentation](test_image_processing_janus.py_docs.md)

### `tests.models.clip.test_image_processing_clip.CLIPImageProcessingTester.prepare_image_inputs`

Occurrences: 1

Context: ...self.do_convert_rgb,         }      # Copied from tests.models.clip.test_image_processing_clip.CLIPImageProcessingTester.prepare_image_inputs     def prepare_image_inputs(self, equal_resoluti...

[View in documentation](test_image_processing_janus.py_docs.md)

### `torch`

Occurrences: 4

Context: ...mage_inputs   if is_torch_available():     import torch  if is_vision_available():     from PIL import Im...

[View in documentation](test_image_processing_janus.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...cense.  import unittest  import numpy as np  from transformers.testing_utils import require_torch, require_visio...

[View in documentation](test_image_processing_janus.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...cense.  import unittest  import numpy as np  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_janus.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_janus.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ions and # limitations under the License.  import unittest  import numpy as np  from transformers.testing_ut...

[View in documentation](test_image_processing_janus.py_docs.md)

