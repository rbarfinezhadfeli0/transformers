# Keywords: test_image_processing_pixtral.py

**File**: `tests/models/pixtral/test_image_processing_pixtral.py`
**Keywords extracted**: 98

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `Image`

Occurrences: 5

Context: ...ch  if is_vision_available():     from PIL import Image      from transformers import PixtralImageProcess...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs from ...test_processing_com...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `PixtralImageProcessingTest`

Occurrences: 1

Context: ...urn images   @require_torch @require_vision class PixtralImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `PixtralImageProcessingTester`

Occurrences: 2

Context: ...sformers import PixtralImageProcessorFast   class PixtralImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `PixtralImageProcessor`

Occurrences: 4

Context: ...om PIL import Image      from transformers import PixtralImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `PixtralImageProcessorFast`

Occurrences: 2

Context: ...ion_available():         from transformers import PixtralImageProcessorFast   class PixtralImageProcessingTester:     def __i...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...image_processor_dict)             # create random PyTorch tensors             image_inputs_list = self.imag...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = PixtralImageProces...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ast   class PixtralImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `batch_encoded_images`

Occurrences: 4

Context: ...ge_shape)              # Test batched             batch_encoded_images = image_processing(image_inputs_list, return_tens...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `batch_size`

Occurrences: 7

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...   reason="Skipping as do_center_crop is True and center_crop functions are not equivalent for fast and slow pr...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `do_center_crop`

Occurrences: 3

Context: ...         if hasattr(self.image_processor_tester, "do_center_crop") and self.image_processor_tester.do_center_crop:...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `do_convert_rgb`

Occurrences: 6

Context: ...std=[0.26862954, 0.26130258, 0.27577711],         do_convert_rgb=True,     ):         super().__init__()         s...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...      size=None,         patch_size=None,         do_normalize=True,         image_mean=[0.48145466, 0.4578275, ...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `do_rescale`

Occurrences: 1

Context: ...       self.assertTrue(hasattr(image_processing, "do_rescale"))             self.assertTrue(hasattr(image_proc...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...esolution=30,         max_resolution=400,         do_resize=True,         size=None,         patch_size=None,...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `dummy_image`

Occurrences: 3

Context: ...    def test_slow_fast_equivalence(self):         dummy_image = load_image(url_to_local_path("http://images.coc...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `dummy_images`

Occurrences: 3

Context: ...test_slow_fast_equivalence_batched(self):         dummy_images = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `encoded_images`

Occurrences: 8

Context: ...             # Test not batched input             encoded_images = image_processing(image_inputs_list[0], return_t...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `encoding_fast`

Occurrences: 4

Context: ...or_slow(dummy_image, return_tensors="pt")         encoding_fast = image_processor_fast(dummy_image, return_tensor...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `encoding_slow`

Occurrences: 5

Context: ...ssing_class(**self.image_processor_dict)          encoding_slow = image_processor_slow(dummy_image, return_tensor...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `equal_resolution`

Occurrences: 4

Context: ... return_width      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         im...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `expected_output_image_shape`

Occurrences: 19

Context: ...ert_rgb": self.do_convert_rgb,         }      def expected_output_image_shape(self, images):         if not isinstance(images, ...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `fast_image_processing_class`

Occurrences: 7

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = PixtralImageProcessorFast if is_torchvision_ava...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `image_inputs_list`

Occurrences: 18

Context: ...           # create random PIL images             image_inputs_list = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `image_mean`

Occurrences: 6

Context: ...tch_size=None,         do_normalize=True,         image_mean=[0.48145466, 0.4578275, 0.40821073],         imag...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `image_processing`

Occurrences: 22

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `image_processing_class`

Occurrences: 13

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = PixtralImageProcessor if is_vision_available() ...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `image_processor`

Occurrences: 5

Context: ...0, 255, (3, 224, 224), dtype=torch.uint8)         image_processor = self.fast_image_processing_class(**self.image_p...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `image_processor_dict`

Occurrences: 10

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `image_processor_fast`

Occurrences: 4

Context: ...essing_class(**self.image_processor_dict)         image_processor_fast = self.fast_image_processing_class(**self.image_p...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `image_processor_list`

Occurrences: 4

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `image_processor_slow`

Occurrences: 4

Context: ...of the image processors is not defined")          image_processor_slow = self.image_processing_class(**self.image_proces...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `image_processor_tester`

Occurrences: 14

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = PixtralImageProcessingTester(self)      @proper...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         image_size=18,         max_num_images_per_sample=3,         ...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `image_std`

Occurrences: 6

Context: ...mean=[0.48145466, 0.4578275, 0.40821073],         image_std=[0.26862954, 0.26130258, 0.27577711],         do_...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ... from packaging import version  from transformers.image_utils import load_image from transformers.testing_utils...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `input_image`

Occurrences: 3

Context: ...to run.")          torch.compiler.reset()         input_image = torch.randint(0, 255, (3, 224, 224), dtype=torc...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...slow, torch_device from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...ort version  from transformers.image_utils import load_image from transformers.testing_utils import require_to...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `longest_edge`

Occurrences: 2

Context: ...()         size = size if size is not None else {"longest_edge": 24}         patch_size = patch_size if patch_si...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `max_height`

Occurrences: 2

Context: ...    height, width = image.shape[-2:]              max_height = max_width = self.size.get("longest_edge")      ...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `max_num_images_per_sample`

Occurrences: 3

Context: ...   num_channels=3,         image_size=18,         max_num_images_per_sample=3,         min_resolution=30,         max_resolut...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ..._per_sample=3,         min_resolution=30,         max_resolution=400,         do_resize=True,         size=None,  ...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `max_width`

Occurrences: 2

Context: ...idth = image.shape[-2:]              max_height = max_width = self.size.get("longest_edge")              rati...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `mean_atol`

Occurrences: 1

Context: ...ompiled.pixel_values[0][0], atol=1e-4, rtol=1e-4, mean_atol=1e-5         )      @unittest.skip(reason="Pixtra...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...=18,         max_num_images_per_sample=3,         min_resolution=30,         max_resolution=400,         do_resize...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=18,         max_num_images_...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `num_height_tokens`

Occurrences: 2

Context: ...e["height"], self.patch_size["width"]             num_height_tokens = (height - 1) // patch_height + 1             nu...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `num_width_tokens`

Occurrences: 2

Context: ...ns = (height - 1) // patch_height + 1             num_width_tokens = (width - 1) // patch_width + 1              ret...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...tions under the License.  import unittest  import numpy as np import pytest from packaging import version...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `output_compiled`

Occurrences: 2

Context: ...(image_processor, mode="reduce-overhead")         output_compiled = image_processor(input_image, device=torch_devic...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `output_eager`

Occurrences: 2

Context: ...essing_class(**self.image_processor_dict)         output_eager = image_processor(input_image, device=torch_devic...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...t unittest  import numpy as np import pytest from packaging import version  from transformers.image_utils imp...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `patch_height`

Occurrences: 3

Context: ...width = int(np.floor(width / ratio))              patch_height, patch_width = self.patch_size["height"], self.pa...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `patch_size`

Occurrences: 11

Context: ...       do_resize=True,         size=None,         patch_size=None,         do_normalize=True,         image_me...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `patch_width`

Occurrences: 3

Context: ....floor(width / ratio))              patch_height, patch_width = self.patch_size["height"], self.patch_size["wid...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `pixel_values`

Occurrences: 13

Context: ...essing(image_inputs_list[0], return_tensors="pt").pixel_values             expected_output_image_shape = self.im...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `prepare_image_inputs`

Occurrences: 7

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs from ...test_processing_common import url_to_loca...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ...    self.do_convert_rgb = do_convert_rgb      def prepare_image_processor_dict(self):         return {             "do_resize": ...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...ense.  import unittest  import numpy as np import pytest from packaging import version  from transformers....

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...load_image from transformers.testing_utils import require_torch, require_torch_gpu, require_vision, slow, torch_d...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `require_torch_gpu`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_torch_gpu, require_vision, slow, torch_device from transfor...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `require_vision`

Occurrences: 5

Context: ...ng_utils import require_torch, require_torch_gpu, require_vision, slow, torch_device from transformers.utils impor...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `rescale_factor`

Occurrences: 1

Context: ...       self.assertTrue(hasattr(image_processing, "rescale_factor"))             self.assertTrue(hasattr(image_proc...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `return_height`

Occurrences: 4

Context: ...images]          batch_size = len(images)         return_height, return_width = 0, 0         for image in images:...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `return_tensors`

Occurrences: 12

Context: ...d_images = image_processing(image_inputs_list[0], return_tensors="pt").pixel_values             expected_output_im...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `return_width`

Occurrences: 4

Context: ...  batch_size = len(images)         return_height, return_width = 0, 0         for image in images:             i...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... if is_torchvision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `test_call_numpy`

Occurrences: 1

Context: ...ges.shape), expected_output_image_shape)      def test_call_numpy(self):         for image_processing_class in self...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 1

Context: ...and numpy consistently yet")  # FIXME Amy     def test_call_numpy_4_channels(self):         pass ...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `test_call_pil`

Occurrences: 1

Context: ...oesn't support returning batched tensors      def test_call_pil(self):         for image_processing_class in self...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `test_call_pytorch`

Occurrences: 1

Context: ...ges.shape), expected_output_image_shape)      def test_call_pytorch(self):         for image_processing_class in self...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `test_can_compile_fast_image_processor`

Occurrences: 1

Context: ...ision     @pytest.mark.torch_compile_test     def test_can_compile_fast_image_processor(self):         if self.fast_image_processing_clas...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `test_fast_image_processor`

Occurrences: 2

Context: ...if not self.test_slow_image_processor or not self.test_fast_image_processor:             self.skipTest(reason="Skipping slow/...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...ProcessingTestMixin, prepare_image_inputs from ...test_processing_common import url_to_local_path   if is_torch_available(...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `test_slow_fast_equivalence`

Occurrences: 1

Context: ...)      @require_vision     @require_torch     def test_slow_fast_equivalence(self):         dummy_image = load_image(url_to_lo...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `test_slow_fast_equivalence_batched`

Occurrences: 1

Context: ...)      @require_vision     @require_torch     def test_slow_fast_equivalence_batched(self):         dummy_images = self.image_processo...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `test_slow_image_processor`

Occurrences: 2

Context: .../val2017/000000039769.jpg"))          if not self.test_slow_image_processor or not self.test_fast_image_processor:           ...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...s.image_utils import load_image from transformers.testing_utils import require_torch, require_torch_gpu, require_...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `torch`

Occurrences: 9

Context: ..._local_path   if is_torch_available():     import torch  if is_vision_available():     from PIL import Im...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ...re_torch_gpu     @require_vision     @pytest.mark.torch_compile_test     def test_can_compile_fast_image_processor(sel...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `torch_device`

Occurrences: 3

Context: ...e_torch, require_torch_gpu, require_vision, slow, torch_device from transformers.utils import is_torch_available...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...import pytest from packaging import version  from transformers.image_utils import load_image from transformers.t...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...import pytest from packaging import version  from transformers.image_utils import load_image from transformers.testing_utils...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...m transformers.image_utils import load_image from transformers.testing_utils import require_torch, require_torch_gpu, require_...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...orch_gpu, require_vision, slow, torch_device from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ions and # limitations under the License.  import unittest  import numpy as np import pytest from packaging ...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `url_to_local_path`

Occurrences: 2

Context: ...mage_inputs from ...test_processing_common import url_to_local_path   if is_torch_available():     import torch  if i...

[View in documentation](test_image_processing_pixtral.py_docs.md)

### `version`

Occurrences: 3

Context: ...t numpy as np import pytest from packaging import version  from transformers.image_utils import load_image ...

[View in documentation](test_image_processing_pixtral.py_docs.md)

