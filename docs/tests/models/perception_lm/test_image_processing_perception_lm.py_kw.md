# Keywords: test_image_processing_perception_lm.py

**File**: `tests/models/perception_lm/test_image_processing_perception_lm.py`
**Keywords extracted**: 71

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `IMAGENET_STANDARD_MEAN`

Occurrences: 2

Context: ...numpy as np  from transformers.image_utils import IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_STD from transformers.testing_...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `Image`

Occurrences: 5

Context: ...ch  if is_vision_available():     from PIL import Image      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available(): ...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `PerceptionLMImageProcessingTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class PerceptionLMImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `PerceptionLMImageProcessingTester`

Occurrences: 2

Context: ...ers import PerceptionLMImageProcessorFast   class PerceptionLMImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `PerceptionLMImageProcessorFast`

Occurrences: 2

Context: ...ion_available():         from transformers import PerceptionLMImageProcessorFast   class PerceptionLMImageProcessingTester:     de...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...image_processor_dict)             # create random PyTorch tensors             image_inputs = self.image_pro...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     fast_image_processing_class = PerceptionLMI...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... class PerceptionLMImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `crop_size`

Occurrences: 2

Context: ..., images):         return self.num_channels, self.crop_size["height"], self.crop_size["width"]      # Copied ...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `do_convert_rgb`

Occurrences: 6

Context: ...         image_std=IMAGENET_STANDARD_STD,         do_convert_rgb=True,         max_num_tiles=4,         vision_inp...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...    do_resize=True,         tile_size=16,         do_normalize=True,         image_mean=IMAGENET_STANDARD_MEAN, ...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...esolution=30,         max_resolution=400,         do_resize=True,         tile_size=16,         do_normalize=...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `encoded_images`

Occurrences: 15

Context: ...             # Test not batched input             encoded_images = image_processing(image_inputs[0], return_tensor...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `encoded_images_nested`

Occurrences: 3

Context: ... [image_inputs[:3], image_inputs[3:]]             encoded_images_nested = image_processing(image_inputs_nested, return_te...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `equal_resolution`

Occurrences: 7

Context: ...e_image_inputs     def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `expected_output_image_shape`

Occurrences: 17

Context: ...            "size": self.size,         }      def expected_output_image_shape(self, images):         return self.num_channels, ...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `fast_image_processing_class`

Occurrences: 1

Context: ...ImageProcessingTestMixin, unittest.TestCase):     fast_image_processing_class = PerceptionLMImageProcessorFast if is_torchvisio...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...         image_processor = image_processing_class.from_dict(self.image_processor_dict)             self.asser...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `image_inputs`

Occurrences: 16

Context: ...           # create random PIL images             image_inputs = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `image_inputs_nested`

Occurrences: 2

Context: ...ages, where each sublist is one batch             image_inputs_nested = [image_inputs[:3], image_inputs[3:]]           ...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `image_mean`

Occurrences: 6

Context: ... tile_size=16,         do_normalize=True,         image_mean=IMAGENET_STANDARD_MEAN,         image_std=IMAGENE...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `image_processing`

Occurrences: 24

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `image_processing_class`

Occurrences: 13

Context: ...est_image_processor_properties(self):         for image_processing_class in self.image_processor_list:             image_p...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `image_processor`

Occurrences: 8

Context: ...g_class in self.image_processor_list:             image_processor = image_processing_class.from_dict(self.image_pro...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `image_processor_dict`

Occurrences: 9

Context: ...est_image_processing_clip.CLIPImageProcessingTest.image_processor_dict     def image_processor_dict(self):         retur...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `image_processor_list`

Occurrences: 6

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `image_processor_tester`

Occurrences: 6

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = PerceptionLMImageProcessingTester(self)      @p...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `image_std`

Occurrences: 6

Context: ...       image_mean=IMAGENET_STANDARD_MEAN,         image_std=IMAGENET_STANDARD_STD,         do_convert_rgb=Tru...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...t unittest  import numpy as np  from transformers.image_utils import IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `max_num_tiles`

Occurrences: 9

Context: ...TANDARD_STD,         do_convert_rgb=True,         max_num_tiles=4,         vision_input_type="thumb+tile",       ...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         do_resize=True,         tile_size=16...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         do_resize...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...tions under the License.  import unittest  import numpy as np  from transformers.image_utils import IMAGE...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `pixel_values`

Occurrences: 8

Context: ..._processing(image_inputs[0], return_tensors="pt").pixel_values             expected_output_image_shape = (1, 5, ...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `prepare_image_inputs`

Occurrences: 8

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available():     import torch  if i...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ...mple = resample         self.size = size      def prepare_image_processor_dict(self):         return {             "do_resize": ...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...ANDARD_STD from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `return_tensors`

Occurrences: 8

Context: ...ncoded_images = image_processing(image_inputs[0], return_tensors="pt").pixel_values             expected_output_im...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...ne     test_slow_image_processor = False      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `shortest_edge`

Occurrences: 1

Context: ...Resampling.BICUBIC,  # dummy value         size={"shortest_edge": 20},  # dummy value     ):         super().__in...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `test_call_numpy`

Occurrences: 1

Context: ...ges.shape), expected_output_image_shape)      def test_call_numpy(self):         for image_processing_class in self...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 1

Context: ... channel PIL and numpy consistently yet")     def test_call_numpy_4_channels(self):         pass      def test_nested_input(se...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `test_call_pil`

Occurrences: 1

Context: ...ocessor.vision_input_type, "thumb+tile")      def test_call_pil(self):         for image_processing_class in self...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `test_call_pytorch`

Occurrences: 1

Context: ...ges.shape), expected_output_image_shape)      def test_call_pytorch(self):         for image_processing_class in self...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `test_image_processing_clip`

Occurrences: 2

Context: ...ize["width"]      # Copied from tests.models.clip.test_image_processing_clip.CLIPImageProcessingTester.prepare_image_inputs   ...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...(image_processing, "vision_input_type"))      def test_image_processor_from_dict_with_kwargs(self):         for image_processing_class in self...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `test_nested_input`

Occurrences: 1

Context: ...all_numpy_4_channels(self):         pass      def test_nested_input(self):         for image_processing_class in self...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `test_slow_image_processor`

Occurrences: 1

Context: ...rFast if is_torchvision_available() else None     test_slow_image_processor = False      def setUp(self):         super().set...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ARD_MEAN, IMAGENET_STANDARD_STD from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `tests.models.clip.test_image_processing_clip.CLIPImageProcessingTest.image_processor_dict`

Occurrences: 1

Context: ...singTester(self)      @property     # Copied from tests.models.clip.test_image_processing_clip.CLIPImageProcessingTest.image_processor_dict     def image_processor_dict(self):         retur...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `tests.models.clip.test_image_processing_clip.CLIPImageProcessingTester.prepare_image_inputs`

Occurrences: 1

Context: ...ght"], self.crop_size["width"]      # Copied from tests.models.clip.test_image_processing_clip.CLIPImageProcessingTester.prepare_image_inputs     def prepare_image_inputs(self, equal_resoluti...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `tile_size`

Occurrences: 9

Context: ...x_resolution=400,         do_resize=True,         tile_size=16,         do_normalize=True,         image_mean...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `torch`

Occurrences: 2

Context: ...mage_inputs   if is_torch_available():     import torch  if is_vision_available():     from PIL import Im...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...cense.  import unittest  import numpy as np  from transformers.image_utils import IMAGENET_STANDARD_MEAN, IMAGEN...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...cense.  import unittest  import numpy as np  from transformers.image_utils import IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...MAGENET_STANDARD_MEAN, IMAGENET_STANDARD_STD from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ions and # limitations under the License.  import unittest  import numpy as np  from transformers.image_util...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

### `vision_input_type`

Occurrences: 8

Context: ...onvert_rgb=True,         max_num_tiles=4,         vision_input_type="thumb+tile",         resample=Image.Resampling.B...

[View in documentation](test_image_processing_perception_lm.py_docs.md)

