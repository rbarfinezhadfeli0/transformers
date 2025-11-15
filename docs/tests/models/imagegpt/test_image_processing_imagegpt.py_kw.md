# Keywords: test_image_processing_imagegpt.py

**File**: `tests/models/imagegpt/test_image_processing_imagegpt.py`
**Keywords extracted**: 106

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 2

Context: ...ackaging import version  from transformers import AutoImageProcessor from transformers.testing_utils import (     chec...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `Image`

Occurrences: 4

Context: ...ch  if is_vision_available():     from PIL import Image      from transformers import ImageGPTImageProces...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `ImageGPTImageProcessingTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class ImageGPTImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `ImageGPTImageProcessingTester`

Occurrences: 2

Context: ...formers import ImageGPTImageProcessorFast   class ImageGPTImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `ImageGPTImageProcessor`

Occurrences: 3

Context: ...om PIL import Image      from transformers import ImageGPTImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `ImageGPTImageProcessorFast`

Occurrences: 2

Context: ...ion_available():         from transformers import ImageGPTImageProcessorFast   class ImageGPTImageProcessingTester:     def __...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `ImageGPTImageProcessorIntegrationTest`

Occurrences: 1

Context: ...urn images   @require_vision @require_torch class ImageGPTImageProcessorIntegrationTest(unittest.TestCase):     @slow     def test_image(...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 5

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available(): ...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...  self.assertIsInstance(encoding.input_ids, torch.LongTensor)         self.assertEqual(encoding.input_ids.shap...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...image_processor_dict)             # create random PyTorch tensors             image_inputs = self.image_pro...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `TemporaryDirectory`

Occurrences: 3

Context: ....image_processor_dict)              with tempfile.TemporaryDirectory() as tmpdirname:                 json_file_path =...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = ImageGPTImageProce...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...st   class ImageGPTImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `array_equal`

Occurrences: 4

Context: ...clusters":                     self.assertTrue(np.array_equal(value, obj[key]))                 else:          ...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...   reason="Skipping as do_center_crop is True and center_crop functions are not equivalent for fast and slow pr...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `check_json_file_has_correct_format`

Occurrences: 2

Context: ...ssor from transformers.testing_utils import (     check_json_file_has_correct_format,     require_torch,     require_torch_accelerator...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `datasets`

Occurrences: 2

Context: ...rt numpy as np import pytest import requests from datasets import load_dataset from packaging import version...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `do_center_crop`

Occurrences: 3

Context: ...         if hasattr(self.image_processor_tester, "do_center_crop") and self.image_processor_tester.do_center_crop:...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...       do_resize=True,         size=None,         do_normalize=True,     ):         size = size if size is not N...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...esolution=30,         max_resolution=400,         do_resize=True,         size=None,         do_normalize=Tru...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `dummy_image`

Occurrences: 3

Context: ...of the image processors is not defined")          dummy_image = Image.open(             requests.get("http://im...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `dummy_images`

Occurrences: 3

Context: ... fast and slow processors"             )          dummy_images = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `encoded_images`

Occurrences: 14

Context: ...             # Test not batched input             encoded_images = image_processing(image_inputs[0], return_tensor...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `encoding_fast`

Occurrences: 4

Context: ...or_slow(dummy_image, return_tensors="pt")         encoding_fast = image_processor_fast(dummy_image, return_tensor...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `encoding_slow`

Occurrences: 4

Context: ...ssing_class(**self.image_processor_dict)          encoding_slow = image_processor_slow(dummy_image, return_tensor...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `equal_resolution`

Occurrences: 7

Context: ...ze["width"],)      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `expected_output_image_shape`

Occurrences: 13

Context: ...normalize": self.do_normalize,         }      def expected_output_image_shape(self, images):         return (self.size["height"...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ...ual(encoding.input_ids.shape, (1, 1024))          expected_slice = [306, 191, 191]         self.assertEqual(encodi...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `fast_image_processing_class`

Occurrences: 7

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = ImageGPTImageProcessorFast if is_torchvision_av...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `fixtures_image_utils`

Occurrences: 2

Context: ...     # https://hf.co/datasets/hf-internal-testing/fixtures_image_utils/discussions/1     dataset = load_dataset("hf-inte...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...         image_processor = image_processing_class.from_dict(self.image_processor_dict)             self.asser...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...  image_processor_second = image_processing_class.from_json_file(json_file_path).to_dict()              image_proc...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...  image_processor_second = image_processing_class.from_pretrained(tmpdirname).to_dict()              image_processo...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `image_inputs`

Occurrences: 13

Context: ...           # create random PIL images             image_inputs = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `image_processing`

Occurrences: 20

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `image_processing_class`

Occurrences: 26

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = ImageGPTImageProcessor if is_vision_available()...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `image_processor`

Occurrences: 12

Context: ...g_class in self.image_processor_list:             image_processor = image_processing_class.from_dict(self.image_pro...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `image_processor_dict`

Occurrences: 17

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `image_processor_fast`

Occurrences: 4

Context: ...essing_class(**self.image_processor_dict)         image_processor_fast = self.fast_image_processing_class(**self.image_p...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `image_processor_first`

Occurrences: 16

Context: ...g_class in self.image_processor_list:             image_processor_first = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `image_processor_list`

Occurrences: 9

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `image_processor_second`

Occurrences: 8

Context: ...irst.to_json_file(json_file_path)                 image_processor_second = image_processing_class.from_json_file(json_file...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `image_processor_slow`

Occurrences: 4

Context: ...00039769.jpg", stream=True).raw         )         image_processor_slow = self.image_processing_class(**self.image_proces...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `image_processor_tester`

Occurrences: 14

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = ImageGPTImageProcessingTester(self)      @prope...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `input_ids`

Occurrences: 21

Context: ... ImageProcessingTestMixin as ImageGPT model takes input_ids as input     def test_call_pil(self):         for...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `input_image`

Occurrences: 3

Context: ...to run.")          torch.compiler.reset()         input_image = torch.randint(0, 255, (3, 224, 224), dtype=torc...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...   torch_device, ) from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `json`

Occurrences: 3

Context: ...ons and # limitations under the License.   import json import os import tempfile import unittest  import...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `json_file_path`

Occurrences: 3

Context: ...mporaryDirectory() as tmpdirname:                 json_file_path = os.path.join(tmpdirname, "image_processor.json"...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...mport pytest import requests from datasets import load_dataset from packaging import version  from transformers ...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         do_resize=True,         size=None,  ...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         do_resize...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `num_channels`

Occurrences: 5

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...import os import tempfile import unittest  import numpy as np import pytest import requests from datasets...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `output_compiled`

Occurrences: 2

Context: ...(image_processor, mode="reduce-overhead")         output_compiled = image_processor(input_image, device=torch_devic...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `output_eager`

Occurrences: 2

Context: ...essing_class(**self.image_processor_dict)         output_eager = image_processor(input_image, device=torch_devic...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...t requests from datasets import load_dataset from packaging import version  from transformers import AutoImag...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `prepare_image_inputs`

Occurrences: 7

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available():     import torch  if i...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ...        self.do_normalize = do_normalize      def prepare_image_processor_dict(self):         return {             # here we cre...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `prepare_images`

Occurrences: 2

Context: ...put_ids.float(), atol=1.0, rtol=0         )   def prepare_images():     # we use revision="refs/pr/1" until the PR...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...mpfile import unittest  import numpy as np import pytest import requests from datasets import load_dataset...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `requests`

Occurrences: 2

Context: ...unittest  import numpy as np import pytest import requests from datasets import load_dataset from packaging ...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `require_torch`

Occurrences: 5

Context: ...ort (     check_json_file_has_correct_format,     require_torch,     require_torch_accelerator,     require_visio...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...n_file_has_correct_format,     require_torch,     require_torch_accelerator,     require_vision,     slow,     torch_device, ...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `require_vision`

Occurrences: 6

Context: ...require_torch,     require_torch_accelerator,     require_vision,     slow,     torch_device, ) from transformers....

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `return_tensors`

Occurrences: 14

Context: ...ncoded_images = image_processing(image_inputs[0], return_tensors="pt").input_ids             expected_output_image...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...tmpdirname:                 image_processor_first.save_pretrained(tmpdirname)                 image_processor_secon...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `saved_file`

Occurrences: 2

Context: ...mporaryDirectory() as tmpdirname:                 saved_file = image_processor_first.save_pretrained(tmpdirnam...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... if is_torchvision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...under the License.   import json import os import tempfile import unittest  import numpy as np import pytest...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `test_call_numpy`

Occurrences: 1

Context: ...s ImageGPT model takes input_ids as input     def test_call_numpy(self):         for image_processing_class in self...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 1

Context: ...mageGPT assumes clusters for 3 channels")     def test_call_numpy_4_channels(self):         pass      # Override the test from...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `test_call_pil`

Occurrences: 1

Context: ...s ImageGPT model takes input_ids as input     def test_call_pil(self):         for image_processing_class in self...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `test_call_pytorch`

Occurrences: 1

Context: ...s ImageGPT model takes input_ids as input     def test_call_pytorch(self):         for image_processing_class in self...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `test_can_compile_fast_image_processor`

Occurrences: 1

Context: ...ision     @pytest.mark.torch_compile_test     def test_can_compile_fast_image_processor(self):         if self.fast_image_processing_clas...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `test_fast_image_processor`

Occurrences: 2

Context: ...if not self.test_slow_image_processor or not self.test_fast_image_processor:             self.skipTest(reason="Skipping slow/...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `test_image`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_image(self):         image_processing = ImageGPTImagePr...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `test_image_processor_from_and_save_pretrained`

Occurrences: 1

Context: ...Equal(image_processor_first[key], value)      def test_image_processor_from_and_save_pretrained(self):         for image_processing_class in self...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...sattr(image_processing, "do_normalize"))      def test_image_processor_from_dict_with_kwargs(self):         for image_processing_class in self...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `test_image_processor_save_load_with_autoimageprocessor`

Occurrences: 1

Context: ...          self.assertEqual(value, value)      def test_image_processor_save_load_with_autoimageprocessor(self):         for image_processing_class in self...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `test_image_processor_to_json_file`

Occurrences: 1

Context: ...       self.assertEqual(obj[key], value)      def test_image_processor_to_json_file(self):         for image_processing_class in self...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `test_image_processor_to_json_string`

Occurrences: 1

Context: ...essor.size, {"height": 42, "width": 42})      def test_image_processor_to_json_string(self):         for image_processing_class in self...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `test_init_without_params`

Occurrences: 1

Context: ...GPT requires clusters at initialization")     def test_init_without_params(self):         pass      # Override the test from...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `test_slow_fast_equivalence`

Occurrences: 1

Context: ...es     @require_vision     @require_torch     def test_slow_fast_equivalence(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `test_slow_fast_equivalence_batched`

Occurrences: 1

Context: ...)      @require_vision     @require_torch     def test_slow_fast_equivalence_batched(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `test_slow_image_processor`

Occurrences: 2

Context: ..._slow_fast_equivalence(self):         if not self.test_slow_image_processor or not self.test_fast_image_processor:           ...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rmers import AutoImageProcessor from transformers.testing_utils import (     check_json_file_has_correct_format, ...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `to_dict`

Occurrences: 6

Context: ...e_processing_class.from_json_file(json_file_path).to_dict()              image_processor_first = image_proc...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `to_json_file`

Occurrences: 1

Context: ...ssor.json")                 image_processor_first.to_json_file(json_file_path)                 image_processor_s...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `to_json_string`

Occurrences: 1

Context: ...ict)             obj = json.loads(image_processor.to_json_string())             for key, value in self.image_proce...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `torch`

Occurrences: 10

Context: ...mage_inputs   if is_torch_available():     import torch  if is_vision_available():     from PIL import Im...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ..._accelerator     @require_vision     @pytest.mark.torch_compile_test     def test_can_compile_fast_image_processor(sel...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `torch_device`

Occurrences: 3

Context: ...ch_accelerator,     require_vision,     slow,     torch_device, ) from transformers.utils import is_torch_availa...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `transformers`

Occurrences: 5

Context: ... load_dataset from packaging import version  from transformers import AutoImageProcessor from transformers.testi...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... from transformers import AutoImageProcessor from transformers.testing_utils import (     check_json_file_has_correct_format, ...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...equire_vision,     slow,     torch_device, ) from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `unittest`

Occurrences: 5

Context: ...e.   import json import os import tempfile import unittest  import numpy as np import pytest import requests...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

### `version`

Occurrences: 3

Context: ...atasets import load_dataset from packaging import version  from transformers import AutoImageProcessor from...

[View in documentation](test_image_processing_imagegpt.py_docs.md)

