# Keywords: test_image_processing_llava_next.py

**File**: `tests/models/llava_next/test_image_processing_llava_next.py`
**Keywords extracted**: 91

---

## Keyword Index

### `ChannelDimension`

Occurrences: 4

Context: ...e_utils import OPENAI_CLIP_MEAN, OPENAI_CLIP_STD, ChannelDimension from transformers.models.llava_next.image_process...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `Image`

Occurrences: 4

Context: ...ch  if is_vision_available():     from PIL import Image      from transformers import LlavaNextImageProce...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available(): ...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `LlavaNext`

Occurrences: 1

Context: ...ing_clip.CLIPImageProcessingTest.setUp with CLIP->LlavaNext     def setUp(self):         super().setUp()     ...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `LlavaNextImageProcessingTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class LlavaNextImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `LlavaNextImageProcessingTester`

Occurrences: 2

Context: ...ormers import LlavaNextImageProcessorFast   class LlavaNextImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `LlavaNextImageProcessor`

Occurrences: 3

Context: ...om PIL import Image      from transformers import LlavaNextImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `LlavaNextImageProcessorFast`

Occurrences: 2

Context: ...ion_available():         from transformers import LlavaNextImageProcessorFast   class LlavaNextImageProcessingTester:     def _...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `OPENAI_CLIP_MEAN`

Occurrences: 2

Context: ...numpy as np  from transformers.image_utils import OPENAI_CLIP_MEAN, OPENAI_CLIP_STD, ChannelDimension from transform...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...image_processor_dict)             # create random PyTorch tensors             image_inputs = self.image_pro...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = LlavaNextImageProc...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...t   class LlavaNextImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `best_resolution`

Occurrences: 2

Context: ...        # Test with a square aspect ratio         best_resolution = select_best_resolution((336, 336), possible_res...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...       self.assertTrue(hasattr(image_processing, "center_crop"))             self.assertTrue(hasattr(image_proc...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `crop_size`

Occurrences: 13

Context: ...  size=None,         do_center_crop=True,         crop_size=None,         do_normalize=True,         image_me...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `data_format`

Occurrences: 1

Context: ...       input_data_format = image_processing_class.data_format             else:                 numpify = True ...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `do_center_crop`

Occurrences: 6

Context: ...       do_resize=True,         size=None,         do_center_crop=True,         crop_size=None,         do_normaliz...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `do_convert_rgb`

Occurrences: 6

Context: ..._MEAN,         image_std=OPENAI_CLIP_STD,         do_convert_rgb=True,     ):         super().__init__()         s...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...center_crop=True,         crop_size=None,         do_normalize=True,         image_mean=OPENAI_CLIP_MEAN,       ...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `do_pad`

Occurrences: 2

Context: ...ncoded_images = image_processing(image_inputs[0], do_pad=False).pixel_values             self.assertEqual(...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...esolution=30,         max_resolution=400,         do_resize=True,         size=None,         do_center_crop=T...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `encoded_image_shape`

Occurrences: 4

Context: ...nput, image_shape, input_data_format)             encoded_image_shape = (                 encoded_images.shape[:-1] if ...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `encoded_images`

Occurrences: 25

Context: ...             # Test not batched input             encoded_images = image_processing(image_inputs[0], return_tensor...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `encoded_images_nested`

Occurrences: 3

Context: ... [image_inputs[:3], image_inputs[3:]]             encoded_images_nested = image_processing(image_inputs_nested, return_te...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `equal_resolution`

Occurrences: 9

Context: ...e_image_inputs     def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `expected_output_image_shape`

Occurrences: 18

Context: ...t_image_processing_clip.CLIPImageProcessingTester.expected_output_image_shape     def expected_output_image_shape(self, images)...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `fast_image_processing_class`

Occurrences: 2

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = LlavaNextImageProcessorFast if is_torchvision_a...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...         image_processor = image_processing_class.from_dict(self.image_processor_dict)             self.asser...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `image_grid_pinpoints`

Occurrences: 1

Context: ...       self.assertTrue(hasattr(image_processing, "image_grid_pinpoints"))      # Copied from tests.models.clip.test_imag...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `image_input`

Occurrences: 4

Context: ...            # Create odd-sized images             image_input = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `image_inputs`

Occurrences: 20

Context: ...           # create random PIL images             image_inputs = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `image_inputs_nested`

Occurrences: 2

Context: ...ages, where each sublist is one batch             image_inputs_nested = [image_inputs[:3], image_inputs[3:]]           ...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `image_mean`

Occurrences: 6

Context: ...rop_size=None,         do_normalize=True,         image_mean=OPENAI_CLIP_MEAN,         image_std=OPENAI_CLIP_S...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `image_processing`

Occurrences: 32

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `image_processing_class`

Occurrences: 20

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = LlavaNextImageProcessor if is_vision_available(...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `image_processing_llava_next`

Occurrences: 1

Context: ...nnelDimension from transformers.models.llava_next.image_processing_llava_next import select_best_resolution from transformers.t...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ...g_class in self.image_processor_list:             image_processor = image_processing_class.from_dict(self.image_pro...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `image_processor_dict`

Occurrences: 11

Context: ...est_image_processing_clip.CLIPImageProcessingTest.image_processor_dict     def image_processor_dict(self):         retur...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `image_processor_list`

Occurrences: 8

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `image_processor_tester`

Occurrences: 8

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = LlavaNextImageProcessingTester(self)      @prop...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `image_shape`

Occurrences: 6

Context: ...0, 3)])              # Test odd-width             image_shape = (400, 601)             encoded_images = image_p...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `image_std`

Occurrences: 6

Context: ...rue,         image_mean=OPENAI_CLIP_MEAN,         image_std=OPENAI_CLIP_STD,         do_convert_rgb=True,    ...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...t unittest  import numpy as np  from transformers.image_utils import OPENAI_CLIP_MEAN, OPENAI_CLIP_STD, Channel...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `input_data_format`

Occurrences: 6

Context: ...e                 torchify = True                 input_data_format = image_processing_class.data_format             ...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `llava_next`

Occurrences: 1

Context: ...IP_STD, ChannelDimension from transformers.models.llava_next.image_processing_llava_next import select_best_re...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         do_resize=True,         size=None,  ...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=400,         do_resize...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...tions under the License.  import unittest  import numpy as np  from transformers.image_utils import OPENA...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `pixel_values`

Occurrences: 10

Context: ..._processing(image_inputs[0], return_tensors="pt").pixel_values             expected_output_image_shape = (1, 144...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `possible_resolutions`

Occurrences: 2

Context: ...   def test_select_best_resolution(self):         possible_resolutions = [[672, 336], [336, 672], [672, 672], [336, 1008...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `prepare_image_inputs`

Occurrences: 10

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available():     import torch  if i...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ...    self.do_convert_rgb = do_convert_rgb      def prepare_image_processor_dict(self):         return {             "do_resize": ...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...resolution from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `return_tensors`

Occurrences: 8

Context: ...ncoded_images = image_processing(image_inputs[0], return_tensors="pt").pixel_values             expected_output_im...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `select_best_resolution`

Occurrences: 2

Context: ...els.llava_next.image_processing_llava_next import select_best_resolution from transformers.testing_utils import require_to...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `setUp`

Occurrences: 3

Context: ...est_image_processing_clip.CLIPImageProcessingTest.setUp with CLIP->LlavaNext     def setUp(self):        ...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `shortest_edge`

Occurrences: 3

Context: ...()         size = size if size is not None else {"shortest_edge": 20}         crop_size = crop_size if crop_size ...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `test_call_numpy`

Occurrences: 1

Context: ...ges.shape), expected_output_image_shape)      def test_call_numpy(self):         for image_processing_class in self...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 1

Context: ...umpy consistently yet"     )  # FIXME Amy     def test_call_numpy_4_channels(self):         pass      def test_nested_input(se...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `test_call_pil`

Occurrences: 1

Context: ...assertEqual(best_resolution, (672, 336))      def test_call_pil(self):         for image_processing_class in self...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `test_call_pytorch`

Occurrences: 1

Context: ...ges.shape), expected_output_image_shape)      def test_call_pytorch(self):         for image_processing_class in self...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `test_call_without_padding`

Occurrences: 1

Context: ...tEqual(encoded_image_shape, image_shape)      def test_call_without_padding(self):         for image_processing_class in self...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `test_image_processing_clip`

Occurrences: 5

Context: ...b,         }      # Copied from tests.models.clip.test_image_processing_clip.CLIPImageProcessingTester.expected_output_image_s...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 2

Context: ...est_image_processing_clip.CLIPImageProcessingTest.test_image_processor_from_dict_with_kwargs     def test_image_processor_from_dict_with_kwarg...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `test_nested_input`

Occurrences: 1

Context: ...all_numpy_4_channels(self):         pass      def test_nested_input(self):         for image_processing_class in self...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `test_pad_for_patching`

Occurrences: 1

Context: ..._images_nested == encoded_images).all())      def test_pad_for_patching(self):         for image_processing_class in self...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `test_select_best_resolution`

Occurrences: 1

Context: ....crop_size, {"height": 84, "width": 84})      def test_select_best_resolution(self):         possible_resolutions = [[672, 336]...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...t import select_best_resolution from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `tests.models.clip.test_image_processing_clip.CLIPImageProcessingTest.image_processor_dict`

Occurrences: 1

Context: ...singTester(self)      @property     # Copied from tests.models.clip.test_image_processing_clip.CLIPImageProcessingTest.image_processor_dict     def image_processor_dict(self):         retur...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `tests.models.clip.test_image_processing_clip.CLIPImageProcessingTest.setUp`

Occurrences: 1

Context: ...chvision_available() else None      # Copied from tests.models.clip.test_image_processing_clip.CLIPImageProcessingTest.setUp with CLIP->LlavaNext     def setUp(self):        ...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `tests.models.clip.test_image_processing_clip.CLIPImageProcessingTest.test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...sing, "image_grid_pinpoints"))      # Copied from tests.models.clip.test_image_processing_clip.CLIPImageProcessingTest.test_image_processor_from_dict_with_kwargs     def test_image_processor_from_dict_with_kwarg...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `tests.models.clip.test_image_processing_clip.CLIPImageProcessingTester.expected_output_image_shape`

Occurrences: 1

Context: ...self.do_convert_rgb,         }      # Copied from tests.models.clip.test_image_processing_clip.CLIPImageProcessingTester.expected_output_image_shape     def expected_output_image_shape(self, images)...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `tests.models.clip.test_image_processing_clip.CLIPImageProcessingTester.prepare_image_inputs`

Occurrences: 1

Context: ...ght"], self.crop_size["width"]      # Copied from tests.models.clip.test_image_processing_clip.CLIPImageProcessingTester.prepare_image_inputs     def prepare_image_inputs(self, equal_resoluti...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `torch`

Occurrences: 2

Context: ...mage_inputs   if is_torch_available():     import torch  if is_vision_available():     from PIL import Im...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...cense.  import unittest  import numpy as np  from transformers.image_utils import OPENAI_CLIP_MEAN, OPENAI_CLIP_...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...cense.  import unittest  import numpy as np  from transformers.image_utils import OPENAI_CLIP_MEAN, OPENAI_CLIP_STD, Channel...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `transformers.models.llava_next.image_processing_llava_next`

Occurrences: 1

Context: ...CLIP_MEAN, OPENAI_CLIP_STD, ChannelDimension from transformers.models.llava_next.image_processing_llava_next import select_best_resolution from transformers.t...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ing_llava_next import select_best_resolution from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_llava_next.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ions and # limitations under the License.  import unittest  import numpy as np  from transformers.image_util...

[View in documentation](test_image_processing_llava_next.py_docs.md)

