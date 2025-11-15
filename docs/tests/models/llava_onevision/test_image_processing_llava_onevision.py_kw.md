# Keywords: test_image_processing_llava_onevision.py

**File**: `tests/models/llava_onevision/test_image_processing_llava_onevision.py`
**Keywords extracted**: 87

---

## Keyword Index

### `ChannelDimension`

Occurrences: 4

Context: ...e_utils import OPENAI_CLIP_MEAN, OPENAI_CLIP_STD, ChannelDimension from transformers.testing_utils import require_to...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `Image`

Occurrences: 4

Context: ...ch  if is_vision_available():     from PIL import Image      from transformers import LlavaOnevisionImage...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available(): ...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `LlavaOnevision`

Occurrences: 1

Context: ...ing_clip.CLIPImageProcessingTest.setUp with CLIP->LlavaOnevision     def setUp(self):         super().setUp()     ...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `LlavaOnevisionImageProcessingTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class LlavaOnevisionImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `LlavaOnevisionImageProcessingTester`

Occurrences: 2

Context: ...s import LlavaOnevisionImageProcessorFast   class LlavaOnevisionImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `LlavaOnevisionImageProcessor`

Occurrences: 3

Context: ...om PIL import Image      from transformers import LlavaOnevisionImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `LlavaOnevisionImageProcessorFast`

Occurrences: 3

Context: ...ion_available():         from transformers import LlavaOnevisionImageProcessorFast   class LlavaOnevisionImageProcessingTester:     ...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `OPENAI_CLIP_MEAN`

Occurrences: 2

Context: ...port pytest  from transformers.image_utils import OPENAI_CLIP_MEAN, OPENAI_CLIP_STD, ChannelDimension from transform...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...image_processor_dict)             # create random PyTorch tensors             image_inputs = self.image_pro...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = LlavaOnevisionImag...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...lass LlavaOnevisionImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `batch_size`

Occurrences: 7

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=20,...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `data_format`

Occurrences: 1

Context: ...       input_data_format = image_processing_class.data_format             else:                 numpify = True ...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `do_convert_rgb`

Occurrences: 6

Context: ..._MEAN,         image_std=OPENAI_CLIP_STD,         do_convert_rgb=True,     ):         super().__init__()         s...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...       do_resize=True,         size=None,         do_normalize=True,         image_mean=OPENAI_CLIP_MEAN,       ...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `do_pad`

Occurrences: 2

Context: ...ncoded_images = image_processing(image_inputs[0], do_pad=False).pixel_values             self.assertEqual(...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...esolution=30,         max_resolution=400,         do_resize=True,         size=None,         do_normalize=Tru...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `encoded_image_shape`

Occurrences: 4

Context: ...nput, image_shape, input_data_format)             encoded_image_shape = (                 encoded_images.shape[:-1] if ...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `encoded_images`

Occurrences: 27

Context: ...             # Test not batched input             encoded_images = image_processing(image_inputs[0], return_tensor...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `encoded_images_nested`

Occurrences: 3

Context: ...put] for image_input in image_inputs]             encoded_images_nested = image_processing(image_inputs_nested, return_te...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `equal_resolution`

Occurrences: 11

Context: ...e_image_inputs     def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `expected_num_patches`

Occurrences: 2

Context: ...nly single image should be patchified             expected_num_patches = scale_single**2 + 1  # +1 for base image patch ...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `expected_output_image_shape`

Occurrences: 19

Context: ...ert_rgb": self.do_convert_rgb,         }      def expected_output_image_shape(self, images):         return self.num_channels, ...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `fast_image_processing_class`

Occurrences: 2

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = LlavaOnevisionImageProcessorFast if is_torchvis...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...         image_processor = image_processing_class.from_dict(self.image_processor_dict)             self.asser...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `image_grid_pinpoints`

Occurrences: 1

Context: ...       self.assertTrue(hasattr(image_processing, "image_grid_pinpoints"))      def test_image_processor_from_dict_with_k...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `image_input`

Occurrences: 6

Context: ... is one batch             image_inputs_nested = [[image_input] for image_input in image_inputs]             enc...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `image_inputs`

Occurrences: 21

Context: ...           # create random PIL images             image_inputs = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `image_inputs_nested`

Occurrences: 2

Context: ...ages, where each sublist is one batch             image_inputs_nested = [[image_input] for image_input in image_inputs]...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `image_mean`

Occurrences: 6

Context: ...    size=None,         do_normalize=True,         image_mean=OPENAI_CLIP_MEAN,         image_std=OPENAI_CLIP_S...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `image_processing`

Occurrences: 32

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `image_processing_class`

Occurrences: 22

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = LlavaOnevisionImageProcessor if is_vision_avail...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...g_class in self.image_processor_list:             image_processor = image_processing_class.from_dict(self.image_pro...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `image_processor_dict`

Occurrences: 14

Context: ...est_image_processing_clip.CLIPImageProcessingTest.image_processor_dict     def image_processor_dict(self):         retur...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `image_processor_list`

Occurrences: 9

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `image_processor_tester`

Occurrences: 9

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = LlavaOnevisionImageProcessingTester(self)      ...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `image_shape`

Occurrences: 6

Context: ...0, 3)])              # Test odd-width             image_shape = (400, 601)             encoded_images = image_p...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         image_size=20,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `image_std`

Occurrences: 6

Context: ...rue,         image_mean=OPENAI_CLIP_MEAN,         image_std=OPENAI_CLIP_STD,         do_convert_rgb=True,    ...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...port numpy as np import pytest  from transformers.image_utils import OPENAI_CLIP_MEAN, OPENAI_CLIP_STD, Channel...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `input_data_format`

Occurrences: 6

Context: ...e                 torchify = True                 input_data_format = image_processing_class.data_format             ...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `max_resolution`

Occurrences: 7

Context: ...image_size=20,         min_resolution=30,         max_resolution=400,         do_resize=True,         size=None,  ...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `min_resolution`

Occurrences: 7

Context: ...   num_channels=3,         image_size=20,         min_resolution=30,         max_resolution=400,         do_resize...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `num_channels`

Occurrences: 8

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=20,         min_resolution=...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...tions under the License.  import unittest  import numpy as np import pytest  from transformers.image_util...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `pixel_values`

Occurrences: 11

Context: ..._processing(image_inputs[0], return_tensors="pt").pixel_values             expected_output_image_shape = (1, 152...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `prepare_image_inputs`

Occurrences: 12

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available():     import torch  if i...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 3

Context: ...    self.do_convert_rgb = do_convert_rgb      def prepare_image_processor_dict(self):         return {             "do_resize": ...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...ense.  import unittest  import numpy as np import pytest  from transformers.image_utils import OPENAI_CLIP...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...lDimension from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `return_tensors`

Occurrences: 9

Context: ...ncoded_images = image_processing(image_inputs[0], return_tensors="pt").pixel_values             expected_output_im...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `scale_multi`

Occurrences: 2

Context: ...self):         length = 384         scale_single, scale_multi = 2, 3         image_processor_dict = self.image_...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `scale_single`

Occurrences: 3

Context: ..._multi_images(self):         length = 384         scale_single, scale_multi = 2, 3         image_processor_dict ...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `setUp`

Occurrences: 3

Context: ...est_image_processing_clip.CLIPImageProcessingTest.setUp with CLIP->LlavaOnevision     def setUp(self):   ...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `shortest_edge`

Occurrences: 1

Context: ...         self.assertEqual(image_processor.size, {"shortest_edge": 42})      def test_call_pil(self):         for ...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `test_call_numpy`

Occurrences: 1

Context: ...ges.shape), expected_output_image_shape)      def test_call_numpy(self):         for image_processing_class in self...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 1

Context: ... consistently yet"     )  # FIXME raushan     def test_call_numpy_4_channels(self):         pass      def test_nested_input(se...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `test_call_pil`

Occurrences: 1

Context: ...e_processor.size, {"shortest_edge": 42})      def test_call_pil(self):         for image_processing_class in self...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `test_call_pytorch`

Occurrences: 1

Context: ...ges.shape), expected_output_image_shape)      def test_call_pytorch(self):         for image_processing_class in self...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `test_call_without_padding`

Occurrences: 1

Context: ...tEqual(encoded_image_shape, image_shape)      def test_call_without_padding(self):         for image_processing_class in self...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `test_can_compile_fast_image_processor`

Occurrences: 1

Context: ... yoni     @pytest.mark.torch_compile_test     def test_can_compile_fast_image_processor(self):         pass      def test_pad_for_patchin...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `test_image_processing_clip`

Occurrences: 3

Context: ...ize["width"]      # Copied from tests.models.clip.test_image_processing_clip.CLIPImageProcessingTester.prepare_image_inputs   ...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...age_processing, "image_grid_pinpoints"))      def test_image_processor_from_dict_with_kwargs(self):         for image_processing_class in self...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `test_multi_images`

Occurrences: 1

Context: ..._images_nested == encoded_images).all())      def test_multi_images(self):         length = 384         scale_single,...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `test_nested_input`

Occurrences: 1

Context: ...all_numpy_4_channels(self):         pass      def test_nested_input(self):         for image_processing_class in self...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `test_pad_for_patching`

Occurrences: 1

Context: ...fast_image_processor(self):         pass      def test_pad_for_patching(self):         for image_processing_class in self...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ENAI_CLIP_STD, ChannelDimension from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `tests.models.clip.test_image_processing_clip.CLIPImageProcessingTest.image_processor_dict`

Occurrences: 1

Context: ...singTester(self)      @property     # Copied from tests.models.clip.test_image_processing_clip.CLIPImageProcessingTest.image_processor_dict     def image_processor_dict(self):         retur...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `tests.models.clip.test_image_processing_clip.CLIPImageProcessingTest.setUp`

Occurrences: 1

Context: ...chvision_available() else None      # Copied from tests.models.clip.test_image_processing_clip.CLIPImageProcessingTest.setUp with CLIP->LlavaOnevision     def setUp(self):   ...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `tests.models.clip.test_image_processing_clip.CLIPImageProcessingTester.prepare_image_inputs`

Occurrences: 1

Context: ...["height"], self.size["width"]      # Copied from tests.models.clip.test_image_processing_clip.CLIPImageProcessingTester.prepare_image_inputs     def prepare_image_inputs(self, equal_resoluti...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `torch`

Occurrences: 2

Context: ...mage_inputs   if is_torch_available():     import torch  if is_vision_available():     from PIL import Im...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ... transforms"     )  # FIXME yoni     @pytest.mark.torch_compile_test     def test_can_compile_fast_image_processor(sel...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `transformers`

Occurrences: 5

Context: ... unittest  import numpy as np import pytest  from transformers.image_utils import OPENAI_CLIP_MEAN, OPENAI_CLIP_...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ... unittest  import numpy as np import pytest  from transformers.image_utils import OPENAI_CLIP_MEAN, OPENAI_CLIP_STD, Channel...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...CLIP_MEAN, OPENAI_CLIP_STD, ChannelDimension from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `transforms`

Occurrences: 1

Context: ...ast doesn't compile (infinitely) when using class transforms"     )  # FIXME yoni     @pytest.mark.torch_compi...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...ions and # limitations under the License.  import unittest  import numpy as np import pytest  from transform...

[View in documentation](test_image_processing_llava_onevision.py_docs.md)

