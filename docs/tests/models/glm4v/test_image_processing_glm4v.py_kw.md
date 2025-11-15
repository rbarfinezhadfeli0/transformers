# Keywords: test_image_processing_glm4v.py

**File**: `tests/models/glm4v/test_image_processing_glm4v.py`
**Keywords extracted**: 73

---

## Keyword Index

### `Glm4vImageProcessingTester`

Occurrences: 2

Context: ...ansformers import Glm4vImageProcessorFast   class Glm4vImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `Glm4vImageProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import Glm4vImageProcessor     from transformers.models.glm4v.image_processi...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `Glm4vImageProcessorFast`

Occurrences: 2

Context: ...ion_available():         from transformers import Glm4vImageProcessorFast   class Glm4vImageProcessingTester:     def __ini...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `Image`

Occurrences: 5

Context: ...h   if is_vision_available():     from PIL import Image      from transformers import Glm4vImageProcessor...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available(): ...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...image_processor_dict)             # create random PyTorch tensors             image_inputs = self.image_pro...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = Glm4vImageProcesso...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `ViTImageProcessingTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class ViTImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...rFast   class Glm4vImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         min_resolution...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `channels_last`

Occurrences: 2

Context: ..._tensors="pt",                 input_data_format="channels_last",                 image_mean=(0.0, 0.0, 0.0, 0.0)...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...       do_resize=True,         size=None,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],        ...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...resolution=30,         max_resolution=80,         do_resize=True,         size=None,         do_normalize=Tru...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `encoded_images`

Occurrences: 16

Context: ...             # Test not batched input             encoded_images = image_processing(image_inputs[0], return_tensor...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `equal_resolution`

Occurrences: 7

Context: ..., hidden_dim)      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `expected_output_image_shape`

Occurrences: 25

Context: ..."merge_size": self.merge_size,         }      def expected_output_image_shape(self, images):         grid_t = 1         hidden_...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `fast_image_processing_class`

Occurrences: 1

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = Glm4vImageProcessorFast if is_torchvision_avail...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...         image_processor = image_processing_class.from_dict(self.image_processor_dict)             self.asser...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `grid_h`

Occurrences: 2

Context: ...f.size["longest_edge"],             )             grid_h, grid_w = resized_height // self.patch_size, resi...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `grid_t`

Occurrences: 2

Context: ...xpected_output_image_shape(self, images):         grid_t = 1         hidden_dim = self.num_channels * self...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `grid_w`

Occurrences: 2

Context: ...longest_edge"],             )             grid_h, grid_w = resized_height // self.patch_size, resized_widt...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `hidden_dim`

Occurrences: 2

Context: ...e_shape(self, images):         grid_t = 1         hidden_dim = self.num_channels * self.temporal_patch_size * ...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `image_inputs`

Occurrences: 23

Context: ...           # create random PIL images             image_inputs = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `image_mean`

Occurrences: 8

Context: ...    size=None,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `image_processing`

Occurrences: 19

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `image_processing_class`

Occurrences: 14

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = Glm4vImageProcessor if is_vision_available() el...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `image_processor`

Occurrences: 7

Context: ...g_class in self.image_processor_list:             image_processor = image_processing_class.from_dict(self.image_pro...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `image_processor_dict`

Occurrences: 8

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `image_processor_list`

Occurrences: 6

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `image_processor_tester`

Occurrences: 15

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = Glm4vImageProcessingTester(self)      @property...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `image_std`

Occurrences: 8

Context: ...True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5],         temporal_patch_size=2,  ...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `input_data_format`

Occurrences: 2

Context: ...             return_tensors="pt",                 input_data_format="channels_last",                 image_mean=(0.0,...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `longest_edge`

Occurrences: 5

Context: ...):         size = size if size is not None else {"longest_edge": 20, "shortest_edge": 10}         self.parent = ...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `max_pixels`

Occurrences: 1

Context: ...ixels=self.size["shortest_edge"],                 max_pixels=self.size["longest_edge"],             )         ...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...um_channels=3,         min_resolution=30,         max_resolution=80,         do_resize=True,         size=None,   ...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `merge_size`

Occurrences: 6

Context: ...oral_patch_size=2,         patch_size=14,         merge_size=2,     ):         size = size if size is not None...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `min_pixels`

Occurrences: 1

Context: ...elf.patch_size * self.merge_size,                 min_pixels=self.size["shortest_edge"],                 max_p...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `min_resolution`

Occurrences: 9

Context: ...    batch_size=7,         num_channels=3,         min_resolution=30,         max_resolution=80,         do_resize=...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `num_channels`

Occurrences: 7

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         min_resolution=30,         max_resolut...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...ions under the License.   import unittest  import numpy as np  from transformers.testing_utils import req...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `patch_size`

Occurrences: 10

Context: ...0.5, 0.5],         temporal_patch_size=2,         patch_size=14,         merge_size=2,     ):         size = s...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `pixel_values`

Occurrences: 8

Context: ..._processing(image_inputs[0], return_tensors="pt").pixel_values             expected_output_image_shape = self.im...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `prepare_image_inputs`

Occurrences: 7

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available():     import torch   if ...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ...ize         self.merge_size = merge_size      def prepare_image_processor_dict(self):         return {             "image_mean":...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...mpy as np  from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `resized_height`

Occurrences: 2

Context: ....min_resolution, self.min_resolution              resized_height, resized_width = smart_resize(                 se...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `resized_width`

Occurrences: 2

Context: ... self.min_resolution              resized_height, resized_width = smart_resize(                 self.temporal_pat...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `return_tensors`

Occurrences: 8

Context: ...ncoded_images = image_processing(image_inputs[0], return_tensors="pt").pixel_values             expected_output_im...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `seq_len`

Occurrences: 3

Context: ..._size * self.patch_size * self.patch_size         seq_len = 0         for image in images:             if i...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... if is_torchvision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `shortest_edge`

Occurrences: 5

Context: ...ze if size is not None else {"longest_edge": 20, "shortest_edge": 10}         self.parent = parent         self.b...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `smart_resize`

Occurrences: 2

Context: ...ormers.models.glm4v.image_processing_glm4v import smart_resize      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `temporal_patch_size`

Occurrences: 7

Context: ... 0.5],         image_std=[0.5, 0.5, 0.5],         temporal_patch_size=2,         patch_size=14,         merge_size=2,  ...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `test_call_numpy`

Occurrences: 1

Context: ...ges.shape), expected_output_image_shape)      def test_call_numpy(self):         for image_processing_class in self...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 1

Context: ...ges.shape), expected_output_image_shape)      def test_call_numpy_4_channels(self):         for image_processing_class in self...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `test_call_pil`

Occurrences: 1

Context: ...dge": 42})      # batch size is flattened     def test_call_pil(self):         for image_processing_class in self...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `test_call_pytorch`

Occurrences: 1

Context: ...ges.shape), expected_output_image_shape)      def test_call_pytorch(self):         for image_processing_class in self...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...tTrue(hasattr(image_processing, "size"))      def test_image_processor_from_dict_with_kwargs(self):         for image_processing_class in self...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...t unittest  import numpy as np  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `torch`

Occurrences: 2

Context: ...mage_inputs   if is_torch_available():     import torch   if is_vision_available():     from PIL import I...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...ense.   import unittest  import numpy as np  from transformers.testing_utils import require_torch, require_visio...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `transformers.models.glm4v.image_processing_glm4v`

Occurrences: 1

Context: ... transformers import Glm4vImageProcessor     from transformers.models.glm4v.image_processing_glm4v import smart_resize      if is_torchvision_availa...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ense.   import unittest  import numpy as np  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_glm4v.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ons and # limitations under the License.   import unittest  import numpy as np  from transformers.testing_ut...

[View in documentation](test_image_processing_glm4v.py_docs.md)

