# Keywords: test_image_processing_idefics2.py

**File**: `tests/models/idefics2/test_image_processing_idefics2.py`
**Keywords extracted**: 91

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `Idefics2ImageProcessingTest`

Occurrences: 1

Context: ...mages_list   @require_torch @require_vision class Idefics2ImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `Idefics2ImageProcessingTester`

Occurrences: 2

Context: ...if is_torch_available():     import torch   class Idefics2ImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `Idefics2ImageProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import Idefics2ImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `Idefics2ImageProcessorFast`

Occurrences: 2

Context: ...ion_available():         from transformers import Idefics2ImageProcessorFast  if is_torch_available():     import torch   clas...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `Image`

Occurrences: 8

Context: ...n   if is_vision_available():     from PIL import Image      from transformers import Idefics2ImageProces...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin   if is_vision_available():     from PIL import I...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...and torchify), "You cannot specify both numpy and PyTorch tensors at the same time"          batch_size = b...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = Idefics2ImageProce...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ch   class Idefics2ImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `aspect_ratio`

Occurrences: 3

Context: ..., w = image.shape[1], image.shape[2]              aspect_ratio = w / h             if w > h and w >= longest_edg...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `batch_size`

Occurrences: 13

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         num_images=1, ...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...   reason="Skipping as do_center_crop is True and center_crop functions are not equivalent for fast and slow pr...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `channels_last`

Occurrences: 2

Context: ...              image_inputs[0], input_data_format="channels_last", return_tensors="pt"             ).pixel_values ...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `do_center_crop`

Occurrences: 3

Context: ...         if hasattr(self.image_processor_tester, "do_center_crop") and self.image_processor_tester.do_center_crop:...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `do_convert_rgb`

Occurrences: 10

Context: ... 0.5],         image_std=[0.5, 0.5, 0.5],         do_convert_rgb=True,         do_pad=True,         do_image_split...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `do_image_splitting`

Occurrences: 10

Context: ...do_convert_rgb=True,         do_pad=True,         do_image_splitting=True,     ):         size = size if size is not N...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...ale=True,         rescale_factor=1 / 255,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],        ...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `do_pad`

Occurrences: 8

Context: ..., 0.5, 0.5],         do_convert_rgb=True,         do_pad=True,         do_image_splitting=True,     ):    ...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `do_rescale`

Occurrences: 6

Context: ...       do_resize=True,         size=None,         do_rescale=True,         rescale_factor=1 / 255,         do_...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...esolution=30,         max_resolution=400,         do_resize=True,         size=None,         do_rescale=True,...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `dummy_images`

Occurrences: 5

Context: ... fast and slow processors"             )          dummy_images = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `effective_nb_images`

Occurrences: 2

Context: ...get_expected_values(images, batched=True)         effective_nb_images = self.num_images * 5 if self.do_image_splitting ...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `encoded_images`

Occurrences: 16

Context: ...             # Test not batched input             encoded_images = image_processing(image_inputs[0], return_tensor...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `encoding_fast`

Occurrences: 3

Context: ...r_slow(dummy_images, return_tensors="pt")         encoding_fast = image_processor_fast(dummy_images, return_tenso...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `encoding_slow`

Occurrences: 3

Context: ...ssing_class(**self.image_processor_dict)          encoding_slow = image_processor_slow(dummy_images, return_tenso...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `equal_resolution`

Occurrences: 10

Context: ...m_images=None,         size_divisor=None,         equal_resolution=False,         numpify=False,         torchify=Fa...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `equal_size_inputs`

Occurrences: 2

Context: ...essing_class(**image_processor_dict)              equal_size_inputs = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `expected_height`

Occurrences: 5

Context: ...            h = max(h, shortest_edge)             expected_height = h             expected_width = w         else: ...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `expected_output_image_shape`

Occurrences: 25

Context: ...  return expected_height, expected_width      def expected_output_image_shape(self, images):         height, width = self.get_e...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `expected_values`

Occurrences: 4

Context: ...     expected_width = w         else:             expected_values = []             for images in image_inputs:     ...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `expected_width`

Occurrences: 5

Context: ...edge)             expected_height = h             expected_width = w         else:             expected_values = [...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `fast_image_processing_class`

Occurrences: 3

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = Idefics2ImageProcessorFast if is_torchvision_av...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...   if torchify:             images_list = [[torch.from_numpy(image) for image in images] for images in images_...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `get_expected_values`

Occurrences: 3

Context: ...ing": self.do_image_splitting,         }      def get_expected_values(self, image_inputs, batched=False):         if no...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `image_inputs`

Occurrences: 32

Context: ...ing,         }      def get_expected_values(self, image_inputs, batched=False):         if not batched:         ...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `image_mean`

Occurrences: 7

Context: ...actor=1 / 255,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `image_processing`

Occurrences: 40

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `image_processing_class`

Occurrences: 22

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = Idefics2ImageProcessor if is_vision_available()...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `image_processor_dict`

Occurrences: 31

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `image_processor_fast`

Occurrences: 2

Context: ...essing_class(**self.image_processor_dict)         image_processor_fast = self.fast_image_processing_class(**self.image_p...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `image_processor_list`

Occurrences: 8

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `image_processor_slow`

Occurrences: 2

Context: ...e:                 dummy_images[i].pop()          image_processor_slow = self.image_processing_class(**self.image_proces...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `image_processor_tester`

Occurrences: 26

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = Idefics2ImageProcessingTester(self)      @prope...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    num_channels=3,         num_images=1,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `image_std`

Occurrences: 7

Context: ...True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5],         do_convert_rgb=True,    ...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `images_list`

Occurrences: 9

Context: ..._images is not None else self.num_images          images_list = []         for i in range(batch_size):         ...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `indices_to_pop`

Occurrences: 2

Context: ...me images to have non homogenous batches:         indices_to_pop = [i if np.random.random() < 0.5 else None for i ...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `input_data_format`

Occurrences: 2

Context: ...mage_processing(                 image_inputs[0], input_data_format="channels_last", return_tensors="pt"             ...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `longest_edge`

Occurrences: 7

Context: ... if size is not None else {"shortest_edge": 378, "longest_edge": 980}         self.parent = parent         self....

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `max_resolution`

Occurrences: 10

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         do_resize=True,         size=None,  ...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `min_resolution`

Occurrences: 11

Context: ...     num_images=1,         image_size=18,         min_resolution=30,         max_resolution=400,         do_resize...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `num_channels`

Occurrences: 12

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         num_images=1,         image_size=18,  ...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `num_images`

Occurrences: 12

Context: ...    batch_size=7,         num_channels=3,         num_images=1,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `numpy`

Occurrences: 4

Context: ...tions under the License.  import unittest  import numpy as np  from transformers.testing_utils import req...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `pixel_attention_mask`

Occurrences: 5

Context: ..., return_tensors="pt")             self.assertIn("pixel_attention_mask", result)              self.assertEqual(result.pi...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `pixel_values`

Occurrences: 18

Context: ..._processing(image_inputs[0], return_tensors="pt").pixel_values             expected_output_image_shape = self.im...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `prepare_image_inputs`

Occurrences: 9

Context: ...images, self.num_channels, height, width      def prepare_image_inputs(         self,         batch_size=None,         m...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ....do_image_splitting = do_image_splitting      def prepare_image_processor_dict(self):         return {             "do_convert_r...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...mpy as np  from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `rescale_factor`

Occurrences: 6

Context: ...      size=None,         do_rescale=True,         rescale_factor=1 / 255,         do_normalize=True,         image...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `return_tensors`

Occurrences: 17

Context: ...ncoded_images = image_processing(image_inputs[0], return_tensors="pt").pixel_values             expected_output_im...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `rgb_image`

Occurrences: 4

Context: ....assertIsNotNone(result.pixel_values)             rgb_image = rgba_image.convert("RGB")              image_pr...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `rgba_image`

Occurrences: 3

Context: ...g_class in self.image_processor_list:             rgba_image = Image.new("RGBA", (100, 100), (255, 0, 0, 128))...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `sample_images`

Occurrences: 4

Context: ...l_resolution=False, numpify=True)             for sample_images in image_inputs:                 for image in sam...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... if is_torchvision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `shortest_edge`

Occurrences: 5

Context: ...):         size = size if size is not None else {"shortest_edge": 378, "longest_edge": 980}         self.parent =...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `size_divisor`

Occurrences: 3

Context: ...m_channels=None,         num_images=None,         size_divisor=None,         equal_resolution=False,         num...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `test_call_numpy`

Occurrences: 1

Context: ...image_processing, "do_image_splitting"))      def test_call_numpy(self):         for image_processing_class in self...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 1

Context: ...pected_output_image_shape)             )      def test_call_numpy_4_channels(self):         for image_processing_class in self...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `test_call_pil`

Occurrences: 1

Context: ...pected_output_image_shape)             )      def test_call_pil(self):         for image_processing_class in self...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `test_call_pytorch`

Occurrences: 1

Context: ...pected_output_image_shape)             )      def test_call_pytorch(self):         for image_processing_class in self...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `test_convert_rgb`

Occurrences: 1

Context: ...ertNotIn("pixel_attention_mask", result)      def test_convert_rgb(self):         for image_processing_class in self...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `test_fast_image_processor`

Occurrences: 1

Context: ...if not self.test_slow_image_processor or not self.test_fast_image_processor:             self.skipTest(reason="Skipping slow/...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin   if is_vision_av...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `test_image_splitting`

Occurrences: 1

Context: ...ected_output_image_shape),             )      def test_image_splitting(self):         for image_processing_class in self...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `test_pixel_attention_mask`

Occurrences: 1

Context: ...elf.image_processor_tester.num_channels)      def test_pixel_attention_mask(self):         for image_processing_class in self...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `test_slow_fast_equivalence_batched`

Occurrences: 1

Context: ...elf.assertIsNotNone(result.pixel_values)      def test_slow_fast_equivalence_batched(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `test_slow_image_processor`

Occurrences: 1

Context: ...st_equivalence_batched(self):         if not self.test_slow_image_processor or not self.test_fast_image_processor:           ...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...t unittest  import numpy as np  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `torch`

Occurrences: 3

Context: ...rocessorFast  if is_torch_available():     import torch   class Idefics2ImageProcessingTester:     def __...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...cense.  import unittest  import numpy as np  from transformers.testing_utils import require_torch, require_visio...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...cense.  import unittest  import numpy as np  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_idefics2.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  import numpy as np  from transformers.testing_ut...

[View in documentation](test_image_processing_idefics2.py_docs.md)

