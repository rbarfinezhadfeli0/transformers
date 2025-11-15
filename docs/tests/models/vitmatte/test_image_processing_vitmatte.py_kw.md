# Keywords: test_image_processing_vitmatte.py

**File**: `tests/models/vitmatte/test_image_processing_vitmatte.py`
**Keywords extracted**: 109

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `Image`

Occurrences: 3

Context: ...h   if is_vision_available():     from PIL import Image      from transformers import VitMatteImageProces...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs from ...test_processing_com...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... test_call_pytorch(self):         # create random PyTorch tensors         image_inputs = self.image_process...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = VitMatteImageProce...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...h("Fast"):                 with self.assertRaises(TypeError):                     image_processor(image, trim...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `VitMatteImageProcessingTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class VitMatteImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `VitMatteImageProcessingTester`

Occurrences: 2

Context: ...formers import VitMatteImageProcessorFast   class VitMatteImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `VitMatteImageProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import VitMatteImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `VitMatteImageProcessorFast`

Occurrences: 2

Context: ...ion_available():         from transformers import VitMatteImageProcessorFast   class VitMatteImageProcessingTester:     def __...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...st   class VitMatteImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `all_times`

Occurrences: 3

Context: ...trimaps=trimaps, return_tensors="pt")             all_times = []             for _ in range(10):             ...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...vice, return_tensors="pt")          torch.testing.assert_close(output_eager.pixel_values, output_compiled.pixel_...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `avg_time`

Occurrences: 2

Context: ...ake the average of the fastest 3 runs             avg_time = sum(sorted(all_times[:3])) / 3.0             re...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `catch_warnings`

Occurrences: 1

Context: ...and raise a warning                 with warnings.catch_warnings(record=True) as raised_warnings:                 ...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...   reason="Skipping as do_center_crop is True and center_crop functions are not equivalent for fast and slow pr...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `channels_last`

Occurrences: 1

Context: ...rimaps=trimap,                 input_data_format="channels_last",                 image_mean=(0.0, 0.0, 0.0, 0.0)...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `do_center_crop`

Occurrences: 3

Context: ...         if hasattr(self.image_processor_tester, "do_center_crop") and self.image_processor_tester.do_center_crop:...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...    do_pad=True,         size_divisor=10,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],        ...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `do_pad`

Occurrences: 6

Context: ...rescale=True,         rescale_factor=0.5,         do_pad=True,         size_divisor=10,         do_normali...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `do_rescale`

Occurrences: 6

Context: ...esolution=30,         max_resolution=400,         do_rescale=True,         rescale_factor=0.5,         do_pad=...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `dummy_image`

Occurrences: 4

Context: ...of the image processors is not defined")          dummy_image = load_image(url_to_local_path("http://images.coc...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `dummy_images`

Occurrences: 7

Context: ...[:3])) / 3.0             return avg_time          dummy_images = torch.randint(0, 255, (4, 3, 400, 800), dtype=t...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `dummy_trimap`

Occurrences: 6

Context: ...codataset.org/val2017/000000039769.jpg"))         dummy_trimap = np.random.randint(0, 3, size=dummy_image.size[:...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `dummy_trimaps`

Occurrences: 6

Context: ...255, (4, 3, 400, 800), dtype=torch.uint8)         dummy_trimaps = torch.randint(0, 3, (4, 400, 800), dtype=torch....

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `encoded_images`

Occurrences: 20

Context: ...ng_class(**self.image_processor_dict)             encoded_images = image_processing(images=image, trimaps=trimap, ...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `encoding_fast`

Occurrences: 4

Context: ...rimaps=dummy_trimap, return_tensors="pt")         encoding_fast = image_processor_fast(dummy_image, trimaps=dummy...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `encoding_slow`

Occurrences: 4

Context: ...ssing_class(**self.image_processor_dict)          encoding_slow = image_processor_slow(dummy_image, trimaps=dummy...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `equal_resolution`

Occurrences: 9

Context: ...or,         }      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `extra_argument`

Occurrences: 3

Context: ...           image_processor(image, trimaps=trimap, extra_argument=True)             else:                 # Else we...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `fast_image_processing_class`

Occurrences: 10

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = VitMatteImageProcessorFast if is_torchvision_av...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `fast_time`

Occurrences: 2

Context: ...ssing_class(**self.image_processor_dict)          fast_time = measure_time(image_processor_fast, dummy_images...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `image_input`

Occurrences: 5

Context: ...uts(equal_resolution=True, torchify=True)         image_input = torch.stack(image_inputs, dim=0)         self.a...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `image_inputs`

Occurrences: 13

Context: ...f):         # create random numpy tensors         image_inputs = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `image_mean`

Occurrences: 7

Context: ...ze_divisor=10,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `image_processing`

Occurrences: 22

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `image_processing_class`

Occurrences: 23

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = VitMatteImageProcessor if is_vision_available()...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `image_processor`

Occurrences: 14

Context: ...g_class in self.image_processor_list:             image_processor = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `image_processor_dict`

Occurrences: 17

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `image_processor_fast`

Occurrences: 6

Context: ...essing_class(**self.image_processor_dict)         image_processor_fast = self.fast_image_processing_class(**self.image_p...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `image_processor_list`

Occurrences: 7

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `image_processor_slow`

Occurrences: 6

Context: ...t(0, 3, (4, 400, 800), dtype=torch.uint8)         image_processor_slow = self.image_processing_class(**self.image_proces...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `image_processor_tester`

Occurrences: 22

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = VitMatteImageProcessingTester(self)      @prope...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `image_std`

Occurrences: 7

Context: ...True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5],     ):         self.parent = par...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ... from packaging import version  from transformers.image_utils import load_image from transformers.testing_utils...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `input_data_format`

Occurrences: 1

Context: ...,                 trimaps=trimap,                 input_data_format="channels_last",                 image_mean=(0.0,...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `input_image`

Occurrences: 4

Context: ...to run.")          torch.compiler.reset()         input_image = torch.randint(0, 255, (3, 224, 224), dtype=torc...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...   torch_device, ) from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...ort version  from transformers.image_utils import load_image from transformers.testing_utils import (     requ...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         do_rescale=True,         rescale_fac...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `measure_time`

Occurrences: 3

Context: ...he image processors is not defined")          def measure_time(image_processor, images, trimaps):             # ...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         do_rescal...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...port time import unittest import warnings  import numpy as np import pytest from packaging import version...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `output_compiled`

Occurrences: 2

Context: ...(image_processor, mode="reduce-overhead")         output_compiled = image_processor(input_image, dummy_trimap, devi...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `output_eager`

Occurrences: 2

Context: ...essing_class(**self.image_processor_dict)         output_eager = image_processor(input_image, dummy_trimap, devi...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...t warnings  import numpy as np import pytest from packaging import version  from transformers.image_utils imp...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `pad_image`

Occurrences: 2

Context: ...dn(3, 249, 491)         images = image_processing.pad_image(image)         assert images.shape == (3, 256, 51...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `pixel_values`

Occurrences: 11

Context: ...mages=image, trimaps=trimap, return_tensors="pt").pixel_values              # Verify that width and height can b...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `prepare_image_inputs`

Occurrences: 10

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs from ...test_processing_common import url_to_loca...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ..._mean         self.image_std = image_std      def prepare_image_processor_dict(self):         return {             "image_mean":...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...ittest import warnings  import numpy as np import pytest from packaging import version  from transformers....

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `raised_warnings`

Occurrences: 3

Context: ...     with warnings.catch_warnings(record=True) as raised_warnings:                     warnings.simplefilter("alway...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...mage from transformers.testing_utils import (     require_torch,     require_torch_accelerator,     require_visio...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...ers.testing_utils import (     require_torch,     require_torch_accelerator,     require_vision,     slow,     torch_device, ...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `require_vision`

Occurrences: 3

Context: ...require_torch,     require_torch_accelerator,     require_vision,     slow,     torch_device, ) from transformers....

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `rescale_factor`

Occurrences: 6

Context: ..._resolution=400,         do_rescale=True,         rescale_factor=0.5,         do_pad=True,         size_divisor=10...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `return_tensors`

Occurrences: 13

Context: ... = image_processing(images=image, trimaps=trimap, return_tensors="pt").pixel_values              # Verify that wid...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... if is_torchvision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `size_divisibility`

Occurrences: 5

Context: ... # Verify that width and height can be divided by size_divisibility and that correct dimensions got merged           ...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `size_divisor`

Occurrences: 16

Context: ... rescale_factor=0.5,         do_pad=True,         size_divisor=10,         do_normalize=True,         image_mean...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `slow_time`

Occurrences: 2

Context: ...cessor_fast, dummy_images, dummy_trimaps)         slow_time = measure_time(image_processor_slow, dummy_images...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `test_call_numpy`

Occurrences: 1

Context: ...sattr(image_processing, "size_divisor"))      def test_call_numpy(self):         # create random numpy tensors     ...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 1

Context: ...ssertTrue(encoded_images.shape[-3] == 4)      def test_call_numpy_4_channels(self):         # Test that can process images whi...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `test_call_pil`

Occurrences: 1

Context: ...ssertTrue(encoded_images.shape[-3] == 4)      def test_call_pil(self):         # create random PIL images        ...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `test_call_pytorch`

Occurrences: 1

Context: ...ssertTrue(encoded_images.shape[-3] == 4)      def test_call_pytorch(self):         # create random PyTorch tensors   ...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `test_can_compile_fast_image_processor`

Occurrences: 1

Context: ...ision     @pytest.mark.torch_compile_test     def test_can_compile_fast_image_processor(self):         # override as trimaps are needed f...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `test_fast_image_processor`

Occurrences: 3

Context: ...if not self.test_slow_image_processor or not self.test_fast_image_processor:             self.skipTest(reason="Skipping speed...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `test_fast_is_faster_than_slow`

Occurrences: 1

Context: ...s test needs a more deep investigation.")     def test_fast_is_faster_than_slow(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `test_image_processor_preprocess_arguments`

Occurrences: 1

Context: ...    assert images.shape == (3, 256, 512)      def test_image_processor_preprocess_arguments(self):         # vitmatte require additional trim...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `test_padding_fast`

Occurrences: 1

Context: ...    assert images.shape == (3, 256, 512)      def test_padding_fast(self):         # extra test because name is diffe...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `test_padding_slow`

Occurrences: 1

Context: ...ssertTrue(encoded_images.shape[-3] == 5)      def test_padding_slow(self):         image_processing = self.image_proc...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...ProcessingTestMixin, prepare_image_inputs from ...test_processing_common import url_to_local_path   if is_torch_available(...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `test_slow_fast_equivalence`

Occurrences: 1

Context: ...lf.assertLessEqual(fast_time, slow_time)      def test_slow_fast_equivalence(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `test_slow_fast_equivalence_batched`

Occurrences: 1

Context: ...ixel_values, encoding_fast.pixel_values)      def test_slow_fast_equivalence_batched(self):         # this only checks on equal resolu...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `test_slow_image_processor`

Occurrences: 3

Context: ...st_is_faster_than_slow(self):         if not self.test_slow_image_processor or not self.test_fast_image_processor:           ...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...s.image_utils import load_image from transformers.testing_utils import (     require_torch,     require_torch_acc...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `time`

Occurrences: 5

Context: ...ons and # limitations under the License.   import time import unittest import warnings  import numpy as ...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `torch`

Occurrences: 20

Context: ..._local_path   if is_torch_available():     import torch   if is_vision_available():     from PIL import I...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ..._accelerator     @require_vision     @pytest.mark.torch_compile_test     def test_can_compile_fast_image_processor(sel...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `torch_device`

Occurrences: 3

Context: ...ch_accelerator,     require_vision,     slow,     torch_device, ) from transformers.utils import is_torch_availa...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...import pytest from packaging import version  from transformers.image_utils import load_image from transformers.t...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...import pytest from packaging import version  from transformers.image_utils import load_image from transformers.testing_utils...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...m transformers.image_utils import load_image from transformers.testing_utils import (     require_torch,     require_torch_acc...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...equire_vision,     slow,     torch_device, ) from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `trimap_input`

Occurrences: 3

Context: ...e[0]] + [1] + list(image_input.shape)[2:]         trimap_input = torch.randint(0, 3, trimap_shape, dtype=torch.u...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `trimap_shape`

Occurrences: 2

Context: ...lf.assertTrue(image_input.shape[1] == 3)          trimap_shape = [image_input.shape[0]] + [1] + list(image_input...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...mitations under the License.   import time import unittest import warnings  import numpy as np import pytest...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `url_to_local_path`

Occurrences: 2

Context: ...mage_inputs from ...test_processing_common import url_to_local_path   if is_torch_available():     import torch   if ...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `version`

Occurrences: 3

Context: ...t numpy as np import pytest from packaging import version  from transformers.image_utils import load_image ...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

### `warnings`

Occurrences: 3

Context: ...the License.   import time import unittest import warnings  import numpy as np import pytest from packaging ...

[View in documentation](test_image_processing_vitmatte.py_docs.md)

