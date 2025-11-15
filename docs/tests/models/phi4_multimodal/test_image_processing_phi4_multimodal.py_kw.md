# Keywords: test_image_processing_phi4_multimodal.py

**File**: `tests/models/phi4_multimodal/test_image_processing_phi4_multimodal.py`
**Keywords extracted**: 92

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `Image`

Occurrences: 5

Context: ...ch  if is_vision_available():     from PIL import Image      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available(): ...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...              encoding.update({"input_ids": torch.LongTensor([[1, 2, 3], [4, 5, 6]])})                 encodin...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `Phi4MultimodalImageProcessingTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class Phi4MultimodalImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `Phi4MultimodalImageProcessingTester`

Occurrences: 2

Context: ...s import Phi4MultimodalImageProcessorFast   class Phi4MultimodalImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `Phi4MultimodalImageProcessorFast`

Occurrences: 3

Context: ...ion_available():         from transformers import Phi4MultimodalImageProcessorFast   class Phi4MultimodalImageProcessingTester:     ...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ..._processor_dict)                  # create random PyTorch tensors                 image_inputs = self.image...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     fast_image_processing_class = Phi4Multimoda...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...bfloat16)                  with self.assertRaises(TypeError):                     _ = image_processor(image_i...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...lass Phi4MultimodalImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...vice, return_tensors="pt")          torch.testing.assert_close(             output_eager.image_pixel_values, out...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=100...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `catch_warnings`

Occurrences: 1

Context: ...ion method found")                  with warnings.catch_warnings(record=True) as raised_warnings:                 ...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...       self.assertTrue(hasattr(image_processing, "center_crop"))             self.assertTrue(hasattr(image_proc...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `do_center_crop`

Occurrences: 1

Context: ...       self.assertTrue(hasattr(image_processing, "do_center_crop"))             self.assertTrue(hasattr(image_proc...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `do_convert_rgb`

Occurrences: 6

Context: ... 0.5],         image_std=[0.5, 0.5, 0.5],         do_convert_rgb=True,     ):         super().__init__()         s...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...        size=None,         patch_size=14,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],        ...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...ax_resolution=400,         dynamic_hd=36,         do_resize=True,         size=None,         patch_size=14,  ...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `dynamic_hd`

Occurrences: 6

Context: ...esolution=30,         max_resolution=400,         dynamic_hd=36,         do_resize=True,         size=None,   ...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `encoded_images`

Occurrences: 12

Context: ...             # Test not batched input             encoded_images = image_processing(image_inputs[0], return_tensor...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `equal_resolution`

Occurrences: 7

Context: ...size["width"]      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `expected_output_image_shape`

Occurrences: 19

Context: ...ert_rgb": self.do_convert_rgb,         }      def expected_output_image_shape(self, images):         max_num_patches = 0       ...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `extra_argument`

Occurrences: 2

Context: ...ays")                     image_processor(inputs, extra_argument=True)                  messages = " ".join([str(w...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `fast_image_processing_class`

Occurrences: 3

Context: ...ImageProcessingTestMixin, unittest.TestCase):     fast_image_processing_class = Phi4MultimodalImageProcessorFast if is_torchvis...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 1

Context: ..._tested = True              # validation done by @filter_out_non_signature_kwargs decorator             if hasattr(image_processor....

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...         image_processor = image_processing_class.from_dict(self.image_processor_dict)             self.asser...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `h_crop_num`

Occurrences: 2

Context: ...il(width / float(self.size["width"]))             h_crop_num = math.ceil(height / float(self.size["height"])) ...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `image_inputs`

Occurrences: 24

Context: ...  # create random PyTorch tensors                 image_inputs = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `image_mean`

Occurrences: 6

Context: ...patch_size=14,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `image_pixel_values`

Occurrences: 16

Context: ...ibility                 self.assertEqual(encoding.image_pixel_values.device, torch.device("cpu"))                 self...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `image_processing`

Occurrences: 21

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `image_processing_class`

Occurrences: 15

Context: ...est_image_processor_properties(self):         for image_processing_class in self.image_processor_list:             image_p...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `image_processor`

Occurrences: 23

Context: ...g_class in self.image_processor_list:             image_processor = image_processing_class.from_dict(self.image_pro...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `image_processor_dict`

Occurrences: 10

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `image_processor_list`

Occurrences: 7

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `image_processor_tester`

Occurrences: 19

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = Phi4MultimodalImageProcessingTester(self)      ...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         image_size=100,         min_resolution=30,         max_resol...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `image_std`

Occurrences: 6

Context: ...True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5],         do_convert_rgb=True,    ...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...n_tensors="pt")                 encoding.update({"input_ids": torch.LongTensor([[1, 2, 3], [4, 5, 6]])})     ...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `input_image`

Occurrences: 3

Context: ...to run.")          torch.compiler.reset()         input_image = torch.randint(0, 255, (3, 224, 224), dtype=torc...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...ons and # limitations under the License.   import inspect import math import unittest import warnings  impo...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `is_tested`

Occurrences: 4

Context: ...age_processor_preprocess_arguments(self):         is_tested = False          for image_processing_class in se...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...slow, torch_device from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `math`

Occurrences: 3

Context: ...ations under the License.   import inspect import math import unittest import warnings  import numpy as ...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `max_num_patches`

Occurrences: 4

Context: ...xpected_output_image_shape(self, images):         max_num_patches = 0         for image in images:             if i...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...mage_size=100,         min_resolution=30,         max_resolution=400,         dynamic_hd=36,         do_resize=Tru...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...  num_channels=3,         image_size=100,         min_resolution=30,         max_resolution=400,         dynamic_h...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=100,         min_resolution...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `num_patches`

Occurrences: 4

Context: ...(height / float(self.size["height"]))             num_patches = min(w_crop_num * h_crop_num + 1, self.dynamic_h...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...port math import unittest import warnings  import numpy as np import pytest from packaging import version...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `output_compiled`

Occurrences: 2

Context: ...(image_processor, mode="reduce-overhead")         output_compiled = image_processor(input_image, device=torch_devic...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `output_eager`

Occurrences: 2

Context: ...essing_class(**self.image_processor_dict)         output_eager = image_processor(input_image, device=torch_devic...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...t warnings  import numpy as np import pytest from packaging import version  from transformers.testing_utils i...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `patch_size`

Occurrences: 5

Context: ...       do_resize=True,         size=None,         patch_size=14,         do_normalize=True,         image_mean...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `prepare_image_inputs`

Occurrences: 9

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available():     import torch  if i...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ...    self.do_convert_rgb = do_convert_rgb      def prepare_image_processor_dict(self):         return {             "do_resize": ...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `prepare_video_inputs`

Occurrences: 2

Context: ...       elif hasattr(self.image_processor_tester, "prepare_video_inputs"):                     inputs = self.image_proces...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `preprocess_parameter_names`

Occurrences: 4

Context: ...r(image_processor, "preprocess"):                 preprocess_parameter_names = inspect.getfullargspec(image_processor.preproce...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...ittest import warnings  import numpy as np import pytest from packaging import version  from transformers....

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `raised_warnings`

Occurrences: 3

Context: ...     with warnings.catch_warnings(record=True) as raised_warnings:                     warnings.simplefilter("alway...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...t version  from transformers.testing_utils import require_torch, require_vision, slow, torch_device from transfor...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision, slow, torch_device from transformers.utils impor...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `return_tensors`

Occurrences: 13

Context: ...         encoding = image_processor(image_inputs, return_tensors="pt")                 # for layoutLM compatibilit...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...ne     test_slow_image_processor = False      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `test_call_numpy`

Occurrences: 1

Context: ...pected_output_image_shape)             )      def test_call_numpy(self):         for image_processing_class in self...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 1

Context: ... channel PIL and numpy consistently yet")     def test_call_numpy_4_channels(self):         pass      def test_cast_dtype_devi...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `test_call_pil`

Occurrences: 1

Context: ...al(encoding.input_ids.dtype, torch.long)      def test_call_pil(self):         for image_processing_class in self...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `test_call_pytorch`

Occurrences: 1

Context: ...pected_output_image_shape)             )      def test_call_pytorch(self):         for image_processing_class in self...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `test_can_compile_fast_image_processor`

Occurrences: 1

Context: ...@slow     @pytest.mark.torch_compile_test     def test_can_compile_fast_image_processor(self):         if self.fast_image_processing_clas...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `test_cast_dtype`

Occurrences: 1

Context: ...in self.image_processor_list:             if self.test_cast_dtype is not None:                 # Initialize image_p...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `test_cast_dtype_device`

Occurrences: 1

Context: ...all_numpy_4_channels(self):         pass      def test_cast_dtype_device(self):         for image_processing_class in self...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...ttr(image_processing, "do_convert_rgb"))      def test_image_processor_from_dict_with_kwargs(self):         for image_processing_class in self...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `test_image_processor_preprocess_arguments`

Occurrences: 1

Context: ...ected_output_image_shape),             )      def test_image_processor_preprocess_arguments(self):         is_tested = False          for ima...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `test_slow_image_processor`

Occurrences: 1

Context: ...rFast if is_torchvision_available() else None     test_slow_image_processor = False      def setUp(self):         super().set...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ... from packaging import version  from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `torch`

Occurrences: 24

Context: ...mage_inputs   if is_torch_available():     import torch  if is_vision_available():     from PIL import Im...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ...`preprocess` method")      @slow     @pytest.mark.torch_compile_test     def test_can_compile_fast_image_processor(sel...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `torch_device`

Occurrences: 3

Context: ...utils import require_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...import pytest from packaging import version  from transformers.testing_utils import require_torch, require_visio...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...import pytest from packaging import version  from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...re_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `unittest`

Occurrences: 3

Context: ... the License.   import inspect import math import unittest import warnings  import numpy as np import pytest...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `valid_processor_keys`

Occurrences: 3

Context: ...preprocess_parameter_names.sort()                 valid_processor_keys = image_processor._valid_processor_keys          ...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `version`

Occurrences: 3

Context: ...t numpy as np import pytest from packaging import version  from transformers.testing_utils import require_t...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `w_crop_num`

Occurrences: 2

Context: ...     height, width = image.shape[-2:]             w_crop_num = math.ceil(width / float(self.size["width"]))   ...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

### `warnings`

Occurrences: 3

Context: ...import inspect import math import unittest import warnings  import numpy as np import pytest from packaging ...

[View in documentation](test_image_processing_phi4_multimodal.py_docs.md)

