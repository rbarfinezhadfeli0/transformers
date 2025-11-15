# Keywords: test_image_processing_kosmos2_5.py

**File**: `tests/models/kosmos2_5/test_image_processing_kosmos2_5.py`
**Keywords extracted**: 93

---

## Keyword Index

### `AttributeError`

Occurrences: 1

Context: ...s compile test.     @unittest.skip("Failing with `AttributeError: 'StrictLessThan' object has no attribute 'diff'`...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `Image`

Occurrences: 5

Context: ...ch  if is_vision_available():     from PIL import Image      from transformers import Kosmos2_5ImageProce...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 3

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs from ...test_processing_com...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `Kosmos2_5ImageProcessingTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class Kosmos2_5ImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `Kosmos2_5ImageProcessingTestFourChannels`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class Kosmos2_5ImageProcessingTestFourChannels(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `Kosmos2_5ImageProcessingTester`

Occurrences: 3

Context: ...ormers import Kosmos2_5ImageProcessorFast   class Kosmos2_5ImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `Kosmos2_5ImageProcessor`

Occurrences: 9

Context: ...om PIL import Image      from transformers import Kosmos2_5ImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `Kosmos2_5ImageProcessorFast`

Occurrences: 3

Context: ...ion_available():         from transformers import Kosmos2_5ImageProcessorFast   class Kosmos2_5ImageProcessingTester:     def _...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...elf.image_processor_dict)         # create random PyTorch tensors         image_inputs = self.image_process...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `StrictLessThan`

Occurrences: 1

Context: ...   @unittest.skip("Failing with `AttributeError: 'StrictLessThan' object has no attribute 'diff'`.")     @slow    ...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = Kosmos2_5ImageProc...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...t   class Kosmos2_5ImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `batch_size`

Occurrences: 10

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...   reason="Skipping as do_center_crop is True and center_crop functions are not equivalent for fast and slow pr...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `channels_last`

Occurrences: 2

Context: ...s="pt", max_patches=max_patch, input_data_format="channels_last"             ).flattened_patches             self...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `do_center_crop`

Occurrences: 3

Context: ...         if hasattr(self.image_processor_tester, "do_center_crop") and self.image_processor_tester.do_center_crop:...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `do_convert_rgb`

Occurrences: 7

Context: ...    size=None,         do_normalize=True,         do_convert_rgb=True,         patch_size=None,     ):         siz...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `do_normalize`

Occurrences: 7

Context: ...   max_resolution=400,         size=None,         do_normalize=True,         do_convert_rgb=True,         patch_...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `dummy_image`

Occurrences: 8

Context: ...of the image processors is not defined")          dummy_image = load_image(url_to_local_path("http://images.coc...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `dummy_images`

Occurrences: 3

Context: ... fast and slow processors"             )          dummy_images = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `encoded_images`

Occurrences: 20

Context: ...             # Test not batched input             encoded_images = image_processor(                 image_inputs[0...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `encoding_fast`

Occurrences: 9

Context: ...or_slow(dummy_image, return_tensors="pt")         encoding_fast = image_processor_fast(dummy_image, return_tensor...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `encoding_slow`

Occurrences: 9

Context: ...ssing_class(**self.image_processor_dict)          encoding_slow = image_processor_slow(dummy_image, return_tensor...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `equal_resolution`

Occurrences: 9

Context: ...urn raw_image      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `expected_encoded_image_num_channels`

Occurrences: 1

Context: ...ocessingTester(self, num_channels=4)         self.expected_encoded_image_num_channels = 3      @property     def image_processor_dict(s...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `expected_hidden_dim`

Occurrences: 15

Context: ....Image)          # Test not batched input         expected_hidden_dim = (             (self.image_processor_tester.patc...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `fast_image_processing_class`

Occurrences: 10

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = Kosmos2_5ImageProcessorFast if is_torchvision_a...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `flattened_patches`

Occurrences: 27

Context: ...t()      # Overwrite from the common test to use `flattened_patches` instead of `pixel_values`.     # TODO: enhance t...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `image_inputs`

Occurrences: 20

Context: ..._dict)         # create random PIL images         image_inputs = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `image_processing_class`

Occurrences: 16

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = Kosmos2_5ImageProcessor if is_vision_available(...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `image_processor`

Occurrences: 33

Context: ...0, 255, (3, 224, 224), dtype=torch.uint8)         image_processor = self.fast_image_processing_class(**self.image_p...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `image_processor_dict`

Occurrences: 17

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `image_processor_fast`

Occurrences: 6

Context: ...essing_class(**self.image_processor_dict)         image_processor_fast = self.fast_image_processing_class(**self.image_p...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `image_processor_slow`

Occurrences: 6

Context: ...codataset.org/val2017/000000039769.jpg"))         image_processor_slow = self.image_processing_class(**self.image_proces...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `image_processor_tester`

Occurrences: 40

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = Kosmos2_5ImageProcessingTester(self)      @prop...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ... from packaging import version  from transformers.image_utils import load_image from transformers.testing_utils...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `img_url`

Occurrences: 2

Context: ..._rgb}      def prepare_dummy_image(self):         img_url = url_to_local_path(             "https://hugging...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `input_data_format`

Occurrences: 2

Context: ...s[0], return_tensors="pt", max_patches=max_patch, input_data_format="channels_last"             ).flattened_patches  ...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `input_image`

Occurrences: 3

Context: ...to run.")          torch.compiler.reset()         input_image = torch.randint(0, 255, (3, 224, 224), dtype=torc...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...slow, torch_device from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `is_torchvision_available`

Occurrences: 4

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `is_vision_available`

Occurrences: 4

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `load_image`

Occurrences: 4

Context: ...ort version  from transformers.image_utils import load_image from transformers.testing_utils import require_to...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `max_patch`

Occurrences: 27

Context: ...essing_class(**self.image_processor_dict)         max_patch = 2048          inputs = image_processor(dummy_im...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `max_patches`

Occurrences: 17

Context: ...self.do_convert_rgb = do_convert_rgb         self.max_patches = [512, 1024, 2048, 4096]         self.patch_size...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         size=None,         do_normalize=True...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `mean_atol`

Occurrences: 1

Context: ...tput_compiled.pixel_values, atol=1e-4, rtol=1e-4, mean_atol=1e-5         )      def test_image_processor_prop...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         size=None...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `num_channels`

Occurrences: 13

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `numpy`

Occurrences: 4

Context: ...ions under the License.   import unittest  import numpy as np import pytest from packaging import version...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `output_compiled`

Occurrences: 2

Context: ...(image_processor, mode="reduce-overhead")         output_compiled = image_processor(input_image, device=torch_devic...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `output_eager`

Occurrences: 2

Context: ...essing_class(**self.image_processor_dict)         output_eager = image_processor(input_image, device=torch_devic...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...t unittest  import numpy as np import pytest from packaging import version  from transformers.image_utils imp...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `patch_size`

Occurrences: 14

Context: ...malize=True,         do_convert_rgb=True,         patch_size=None,     ):         size = size if size is not N...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `pixel_values`

Occurrences: 6

Context: ...ommon test to use `flattened_patches` instead of `pixel_values`.     # TODO: enhance the common test to avoid ov...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `prepare_dummy_image`

Occurrences: 2

Context: ..., "do_convert_rgb": self.do_convert_rgb}      def prepare_dummy_image(self):         img_url = url_to_local_path(      ...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `prepare_image_inputs`

Occurrences: 9

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs from ...test_processing_common import url_to_loca...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 3

Context: ...ot None else {"height": 16, "width": 16}      def prepare_image_processor_dict(self):         return {"do_normalize": self.do_no...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...nse.   import unittest  import numpy as np import pytest from packaging import version  from transformers....

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `raw_image`

Occurrences: 2

Context: ...ansformers/tasks/australia.jpg"         )         raw_image = load_image(img_url).convert("RGB")         retu...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `require_torch`

Occurrences: 6

Context: ...load_image from transformers.testing_utils import require_torch, require_torch_accelerator, require_vision, slow,...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_torch_accelerator, require_vision, slow, torch_device from transfor...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `require_vision`

Occurrences: 7

Context: ... import require_torch, require_torch_accelerator, require_vision, slow, torch_device from transformers.utils impor...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `return_tensors`

Occurrences: 19

Context: ...encoding_slow = image_processor_slow(dummy_image, return_tensors="pt")         encoding_fast = image_processor_fas...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `setUp`

Occurrences: 4

Context: ... if is_torchvision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `test_call_numpy`

Occurrences: 3

Context: ...tch, expected_hidden_dim),             )      def test_call_numpy(self):         # Initialize image_processor      ...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 2

Context: ...tch, expected_hidden_dim),             )      def test_call_numpy_4_channels(self):         # Initialize image_processor      ...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `test_call_pil`

Occurrences: 2

Context: ...h.tensor(0.0606), atol=1e-3, rtol=1e-3))      def test_call_pil(self):         # Initialize image_processor      ...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `test_call_pytorch`

Occurrences: 4

Context: ....image_processor_tester.num_channels = 3      def test_call_pytorch(self):         # Initialize image_processor      ...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `test_can_compile_fast_image_processor`

Occurrences: 3

Context: ...ision     @pytest.mark.torch_compile_test     def test_can_compile_fast_image_processor(self):         if self.fast_image_processing_clas...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `test_expected_patches`

Occurrences: 1

Context: ...attr(image_processor, "do_convert_rgb"))      def test_expected_patches(self):         dummy_image = self.image_processor...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `test_fast_image_processor`

Occurrences: 3

Context: ...if not self.test_slow_image_processor or not self.test_fast_image_processor:             self.skipTest(reason="Skipping slow/...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `test_image_processor_properties`

Occurrences: 2

Context: ...e-4, rtol=1e-4, mean_atol=1e-5         )      def test_image_processor_properties(self):         image_processor = self.image_proce...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...ProcessingTestMixin, prepare_image_inputs from ...test_processing_common import url_to_local_path   if is_torch_available(...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `test_slow_fast_equivalence`

Occurrences: 2

Context: ...ng     @require_vision     @require_torch     def test_slow_fast_equivalence(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `test_slow_fast_equivalence_batched`

Occurrences: 3

Context: ...ng     @require_vision     @require_torch     def test_slow_fast_equivalence_batched(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `test_slow_image_processor`

Occurrences: 3

Context: ..._slow_fast_equivalence(self):         if not self.test_slow_image_processor or not self.test_fast_image_processor:           ...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...s.image_utils import load_image from transformers.testing_utils import require_torch, require_torch_accelerator, ...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `torch`

Occurrences: 19

Context: ..._local_path   if is_torch_available():     import torch  if is_vision_available():     from PIL import Im...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ..._accelerator     @require_vision     @pytest.mark.torch_compile_test     def test_can_compile_fast_image_processor(sel...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `torch_device`

Occurrences: 3

Context: ... require_torch_accelerator, require_vision, slow, torch_device from transformers.utils import is_torch_available...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...import pytest from packaging import version  from transformers.image_utils import load_image from transformers.t...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...import pytest from packaging import version  from transformers.image_utils import load_image from transformers.testing_utils...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...m transformers.image_utils import load_image from transformers.testing_utils import require_torch, require_torch_accelerator, ...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...elerator, require_vision, slow, torch_device from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `unittest`

Occurrences: 10

Context: ...ons and # limitations under the License.   import unittest  import numpy as np import pytest from packaging ...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `url_to_local_path`

Occurrences: 4

Context: ...mage_inputs from ...test_processing_common import url_to_local_path   if is_torch_available():     import torch  if i...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

### `version`

Occurrences: 3

Context: ...t numpy as np import pytest from packaging import version  from transformers.image_utils import load_image ...

[View in documentation](test_image_processing_kosmos2_5.py_docs.md)

