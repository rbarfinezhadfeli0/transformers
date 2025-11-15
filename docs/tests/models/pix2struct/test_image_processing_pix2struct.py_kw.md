# Keywords: test_image_processing_pix2struct.py

**File**: `tests/models/pix2struct/test_image_processing_pix2struct.py`
**Keywords extracted**: 72

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `Image`

Occurrences: 7

Context: ...ch  if is_vision_available():     from PIL import Image      from transformers import Pix2StructImageProc...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 3

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs from ...test_processing_com...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `Pix2StructImageProcessingTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class Pix2StructImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `Pix2StructImageProcessingTestFourChannels`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class Pix2StructImageProcessingTestFourChannels(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `Pix2StructImageProcessingTester`

Occurrences: 3

Context: ...nsformers import Pix2StructImageProcessor   class Pix2StructImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `Pix2StructImageProcessor`

Occurrences: 6

Context: ...om PIL import Image      from transformers import Pix2StructImageProcessor   class Pix2StructImageProcessingTester:     def ...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...elf.image_processor_dict)         # create random PyTorch tensors         image_inputs = self.image_process...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = Pix2StructImagePro...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... batched input             with self.assertRaises(ValueError):                 encoded_images = image_processo...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...   class Pix2StructImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...pt", max_patches=max_patch)         torch.testing.assert_close(inputs.flattened_patches.mean(), torch.tensor(0.0...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `batch_size`

Occurrences: 11

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `channels_last`

Occurrences: 2

Context: ...s="pt", max_patches=max_patch, input_data_format="channels_last"             ).flattened_patches             self...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `do_convert_rgb`

Occurrences: 7

Context: ...    size=None,         do_normalize=True,         do_convert_rgb=True,         patch_size=None,     ):         siz...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `do_normalize`

Occurrences: 7

Context: ...   max_resolution=400,         size=None,         do_normalize=True,         do_convert_rgb=True,         patch_...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `dummy_image`

Occurrences: 2

Context: ..."))      def test_expected_patches(self):         dummy_image = self.image_processor_tester.prepare_dummy_image...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `dummy_text`

Occurrences: 3

Context: ...                 ).flattened_patches              dummy_text = "Hello"              encoded_images = image_pro...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `encoded_images`

Occurrences: 25

Context: ...             # Test not batched input             encoded_images = image_processor(                 image_inputs[0...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `equal_resolution`

Occurrences: 9

Context: ...urn raw_image      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `expected_encoded_image_num_channels`

Occurrences: 1

Context: ...ocessingTester(self, num_channels=4)         self.expected_encoded_image_num_channels = 3      @property     def image_processor_dict(s...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `expected_hidden_dim`

Occurrences: 18

Context: ....Image)          # Test not batched input         expected_hidden_dim = (             (self.image_processor_tester.patc...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `flattened_patches`

Occurrences: 14

Context: ..._patch)         torch.testing.assert_close(inputs.flattened_patches.mean(), torch.tensor(0.0606), rtol=1e-3, atol=1e-...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `header_text`

Occurrences: 2

Context: ...s[0], return_tensors="pt", max_patches=max_patch, header_text=dummy_text             ).flattened_patches       ...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `image_inputs`

Occurrences: 25

Context: ..._dict)         # create random PIL images         image_inputs = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `image_processing_class`

Occurrences: 11

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = Pix2StructImageProcessor if is_vision_available...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `image_processor`

Occurrences: 34

Context: ...ef test_image_processor_properties(self):         image_processor = self.image_processing_class(**self.image_proces...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `image_processor_dict`

Occurrences: 11

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `image_processor_tester`

Occurrences: 43

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = Pix2StructImageProcessingTester(self)      @pro...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...t unittest  import numpy as np  from transformers.image_utils import load_image from transformers.testing_utils...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `img_url`

Occurrences: 2

Context: ..._rgb}      def prepare_dummy_image(self):         img_url = url_to_local_path(             "https://hugging...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `input_data_format`

Occurrences: 2

Context: ...s[0], return_tensors="pt", max_patches=max_patch, input_data_format="channels_last"             ).flattened_patches  ...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `is_vision_available`

Occurrences: 4

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `is_vqa`

Occurrences: 1

Context: ...m_channels         ) + 2          image_processor.is_vqa = True          for max_patch in self.image_proce...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...numpy as np  from transformers.image_utils import load_image from transformers.testing_utils import require_to...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `max_patch`

Occurrences: 33

Context: ...essing_class(**self.image_processor_dict)         max_patch = 2048          inputs = image_processor(dummy_im...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `max_patches`

Occurrences: 21

Context: ...self.do_convert_rgb = do_convert_rgb         self.max_patches = [512, 1024, 2048, 4096]         self.patch_size...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         size=None,         do_normalize=True...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         size=None...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `num_channels`

Occurrences: 14

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `numpy`

Occurrences: 4

Context: ...ions under the License.   import unittest  import numpy as np  from transformers.image_utils import load_...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `patch_size`

Occurrences: 16

Context: ...malize=True,         do_convert_rgb=True,         patch_size=None,     ):         size = size if size is not N...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `prepare_dummy_image`

Occurrences: 2

Context: ..., "do_convert_rgb": self.do_convert_rgb}      def prepare_dummy_image(self):         img_url = url_to_local_path(      ...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `prepare_image_inputs`

Occurrences: 9

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs from ...test_processing_common import url_to_loca...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 3

Context: ...ot None else {"height": 16, "width": 16}      def prepare_image_processor_dict(self):         return {"do_normalize": self.do_no...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `raw_image`

Occurrences: 2

Context: ...ansformers/tasks/australia.jpg"         )         raw_image = load_image(img_url).convert("RGB")         retu...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...load_image from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `require_vision`

Occurrences: 3

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `return_tensors`

Occurrences: 14

Context: ...48          inputs = image_processor(dummy_image, return_tensors="pt", max_patches=max_patch)         torch.testin...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `setUp`

Occurrences: 4

Context: ...essor if is_vision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `test_call_numpy`

Occurrences: 3

Context: ...tch, expected_hidden_dim),             )      def test_call_numpy(self):         # Initialize image_processor      ...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 2

Context: ...tch, expected_hidden_dim),             )      def test_call_numpy_4_channels(self):         # Initialize image_processor      ...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `test_call_pil`

Occurrences: 2

Context: ...ch.tensor(0.0606), rtol=1e-3, atol=1e-3)      def test_call_pil(self):         # Initialize image_processor      ...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `test_call_pytorch`

Occurrences: 2

Context: ....image_processor_tester.num_channels = 3      def test_call_pytorch(self):         # Initialize image_processor      ...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `test_call_torch`

Occurrences: 2

Context: ...f test_call_pytorch(self):         return super().test_call_torch()      @unittest.skip(         reason="Pix2Struct...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `test_call_vqa`

Occurrences: 1

Context: ...tch, expected_hidden_dim),             )      def test_call_vqa(self):         # Initialize image_processor      ...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `test_expected_patches`

Occurrences: 1

Context: ...attr(image_processor, "do_convert_rgb"))      def test_expected_patches(self):         dummy_image = self.image_processor...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `test_image_processor_properties`

Occurrences: 2

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         image_processor = self.image_proce...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...ProcessingTestMixin, prepare_image_inputs from ...test_processing_common import url_to_local_path   if is_torch_available(...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...s.image_utils import load_image from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `torch`

Occurrences: 4

Context: ..._local_path   if is_torch_available():     import torch  if is_vision_available():     from PIL import Im...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...ense.   import unittest  import numpy as np  from transformers.image_utils import load_image from transformers.t...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...ense.   import unittest  import numpy as np  from transformers.image_utils import load_image from transformers.testing_utils...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...m transformers.image_utils import load_image from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `unittest`

Occurrences: 6

Context: ...ons and # limitations under the License.   import unittest  import numpy as np  from transformers.image_util...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

### `url_to_local_path`

Occurrences: 2

Context: ...mage_inputs from ...test_processing_common import url_to_local_path   if is_torch_available():     import torch  if i...

[View in documentation](test_image_processing_pix2struct.py_docs.md)

