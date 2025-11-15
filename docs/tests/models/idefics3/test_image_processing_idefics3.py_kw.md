# Keywords: test_image_processing_idefics3.py

**File**: `tests/models/idefics3/test_image_processing_idefics3.py`
**Keywords extracted**: 93

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `Idefics3ImageProcessingTest`

Occurrences: 1

Context: ...mages_list   @require_torch @require_vision class Idefics3ImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `Idefics3ImageProcessingTester`

Occurrences: 2

Context: ...if is_torch_available():     import torch   class Idefics3ImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `Idefics3ImageProcessor`

Occurrences: 3

Context: ...om PIL import Image      from transformers import Idefics3ImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `Idefics3ImageProcessorFast`

Occurrences: 2

Context: ...ion_available():         from transformers import Idefics3ImageProcessorFast   if is_torch_available():     import torch   cla...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `Image`

Occurrences: 4

Context: ...h   if is_vision_available():     from PIL import Image      from transformers import Idefics3ImageProces...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin from ...test_processing_common import url_to_loca...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `PILImageResampling`

Occurrences: 6

Context: ...numpy as np  from transformers.image_utils import PILImageResampling, load_image from transformers.testing_utils impor...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ... one specifies numpify=True,         or a list of PyTorch tensors if one specifies torchify=True.          ...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = Idefics3ImageProce...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ch   class Idefics3ImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `batch_size`

Occurrences: 13

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         num_images=1, ...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...   reason="Skipping as do_center_crop is True and center_crop functions are not equivalent for fast and slow pr...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `do_center_crop`

Occurrences: 3

Context: ...         if hasattr(self.image_processor_tester, "do_center_crop") and self.image_processor_tester.do_center_crop:...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `do_convert_rgb`

Occurrences: 6

Context: ... 0.5],         image_std=[0.5, 0.5, 0.5],         do_convert_rgb=True,         do_pad=True,         do_image_split...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `do_image_splitting`

Occurrences: 11

Context: ...do_convert_rgb=True,         do_pad=True,         do_image_splitting=True,         resample=PILImageResampling.LANCZOS...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...ale=True,         rescale_factor=1 / 255,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],        ...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `do_pad`

Occurrences: 6

Context: ..., 0.5, 0.5],         do_convert_rgb=True,         do_pad=True,         do_image_splitting=True,         re...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `do_rescale`

Occurrences: 6

Context: ...  size=None,         max_image_size=None,         do_rescale=True,         rescale_factor=1 / 255,         do_...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `do_resize`

Occurrences: 7

Context: ...resolution=30,         max_resolution=40,         do_resize=True,         size=None,         max_image_size=N...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `dummy_image`

Occurrences: 5

Context: ...of the image processors is not defined")          dummy_image = load_image(url_to_local_path("http://images.coc...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `dummy_images`

Occurrences: 5

Context: ... fast and slow processors"             )          dummy_images = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `effective_nb_images`

Occurrences: 2

Context: ...get_expected_values(images, batched=True)         effective_nb_images = (             self.num_images * 5 if self.do_im...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `encoded_images`

Occurrences: 16

Context: ...             # Test not batched input             encoded_images = image_processing(image_inputs[0], return_tensor...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `encoding_fast`

Occurrences: 10

Context: ...n_tensors="pt", return_row_col_info=True)         encoding_fast = image_processor_fast(dummy_image, return_tensor...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `encoding_slow`

Occurrences: 10

Context: ...ple=PILImageResampling.BICUBIC         )          encoding_slow = image_processor_slow(dummy_image, return_tensor...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `equal_resolution`

Occurrences: 7

Context: ...m_images=None,         size_divisor=None,         equal_resolution=False,         numpify=False,         torchify=Fa...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `expected_output_image_shape`

Occurrences: 25

Context: ...e"], self.max_image_size["longest_edge"]      def expected_output_image_shape(self, images):         height, width = self.get_e...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `fast_image_processing_class`

Occurrences: 5

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = Idefics3ImageProcessorFast if is_torchvision_av...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...   if torchify:             images_list = [[torch.from_numpy(image) for image in images] for images in images_...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `get_expected_values`

Occurrences: 2

Context: ...ing": self.do_image_splitting,         }      def get_expected_values(self, image_inputs, batched=False):         """  ...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `get_number_of_image_patches`

Occurrences: 4

Context: ...      num_patches_and_row_cols = image_processing.get_number_of_image_patches(                 height=100, width=100, images_kw...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `image_inputs`

Occurrences: 25

Context: ...ing,         }      def get_expected_values(self, image_inputs, batched=False):         """         This functio...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `image_mean`

Occurrences: 6

Context: ...actor=1 / 255,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `image_processing`

Occurrences: 35

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `image_processing_class`

Occurrences: 17

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = Idefics3ImageProcessor if is_vision_available()...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `image_processor_dict`

Occurrences: 13

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `image_processor_fast`

Occurrences: 4

Context: ...mple=PILImageResampling.BICUBIC         )         image_processor_fast = self.fast_image_processing_class(             *...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `image_processor_list`

Occurrences: 6

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `image_processor_slow`

Occurrences: 4

Context: ...my_image = dummy_image.resize((100, 150))         image_processor_slow = self.image_processing_class(             **self...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `image_processor_tester`

Occurrences: 21

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = Idefics3ImageProcessingTester(self)      @prope...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    num_channels=3,         num_images=1,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `image_std`

Occurrences: 6

Context: ...True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5],         do_convert_rgb=True,    ...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...t unittest  import numpy as np  from transformers.image_utils import PILImageResampling, load_image from transf...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `images_kwargs`

Occurrences: 4

Context: ...e_patches(                 height=100, width=100, images_kwargs={}             )             self.assertEqual(num...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `images_list`

Occurrences: 9

Context: ..._images is not None else self.num_images          images_list = []         for i in range(batch_size):         ...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `indices_to_pop`

Occurrences: 2

Context: ...me images to have non homogenous batches:         indices_to_pop = [i if np.random.random() < 0.5 else None for i ...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...ansformers.image_utils import PILImageResampling, load_image from transformers.testing_utils import require_to...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `longest_edge`

Occurrences: 5

Context: ...      self.size = size if size is not None else {"longest_edge": max_resolution}         self.parent = parent   ...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `max_image_size`

Occurrences: 10

Context: ...       do_resize=True,         size=None,         max_image_size=None,         do_rescale=True,         rescale_fa...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `max_resolution`

Occurrences: 11

Context: ...image_size=18,         min_resolution=30,         max_resolution=40,         do_resize=True,         size=None,   ...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `min_resolution`

Occurrences: 11

Context: ...     num_images=1,         image_size=18,         min_resolution=30,         max_resolution=40,         do_resize=...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `num_channels`

Occurrences: 10

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         num_images=1,         image_size=18,  ...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `num_images`

Occurrences: 11

Context: ...    batch_size=7,         num_channels=3,         num_images=1,         image_size=18,         min_resolution=...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `num_patches_and_row_cols`

Occurrences: 8

Context: ...ng_class(**self.image_processor_dict)             num_patches_and_row_cols = image_processing.get_number_of_image_patches(  ...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `numpy`

Occurrences: 5

Context: ...ions under the License.   import unittest  import numpy as np  from transformers.image_utils import PILIm...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `pixel_attention_mask`

Occurrences: 4

Context: ...st_tensors_equivalence(             encoding_slow.pixel_attention_mask.float(), encoding_fast.pixel_attention_mask.float...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `pixel_values`

Occurrences: 12

Context: ..._processing(image_inputs[0], return_tensors="pt").pixel_values             expected_output_image_shape = self.im...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `prepare_image_inputs`

Occurrences: 6

Context: ...images, self.num_channels, height, width      def prepare_image_inputs(         self,         batch_size=None,         m...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ...convert_rgb         self.do_pad = do_pad      def prepare_image_processor_dict(self):         return {             "do_convert_r...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...load_image from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `require_vision`

Occurrences: 4

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `rescale_factor`

Occurrences: 6

Context: ...image_size=None,         do_rescale=True,         rescale_factor=1 / 255,         do_normalize=True,         image...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `return_row_col_info`

Occurrences: 4

Context: ..._processor_slow(dummy_image, return_tensors="pt", return_row_col_info=True)         encoding_fast = image_processor_fas...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `return_tensors`

Occurrences: 12

Context: ...ncoded_images = image_processing(image_inputs[0], return_tensors="pt").pixel_values             expected_output_im...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `sample_images`

Occurrences: 4

Context: ...l_resolution=False, numpify=True)             for sample_images in image_inputs:                 for image in sam...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... if is_torchvision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `size_divisor`

Occurrences: 5

Context: ...m_channels=None,         num_images=None,         size_divisor=None,         equal_resolution=False,         num...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `test_call_numpy`

Occurrences: 1

Context: ...image_processing, "do_image_splitting"))      def test_call_numpy(self):         for image_processing_class in self...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 1

Context: ...pected_output_image_shape)             )      def test_call_numpy_4_channels(self):         # Idefics3 always processes images...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `test_call_pil`

Occurrences: 1

Context: ...pected_output_image_shape)             )      def test_call_pil(self):         for image_processing_class in self...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `test_call_pytorch`

Occurrences: 1

Context: ...pected_output_image_shape)             )      def test_call_pytorch(self):         for image_processing_class in self...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `test_fast_image_processor`

Occurrences: 2

Context: ...if not self.test_slow_image_processor or not self.test_fast_image_processor:             self.skipTest(reason="Skipping slow/...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `test_get_num_patches_without_images`

Occurrences: 1

Context: ...(encoding_slow.cols, encoding_fast.cols)      def test_get_num_patches_without_images(self):         for image_processing_class in self...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin from ...test_proc...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...ng_common import ImageProcessingTestMixin from ...test_processing_common import url_to_local_path   if is_vision_available...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `test_slow_fast_equivalence`

Occurrences: 1

Context: ...)      @require_vision     @require_torch     def test_slow_fast_equivalence(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `test_slow_fast_equivalence_batched`

Occurrences: 1

Context: ...)      @require_vision     @require_torch     def test_slow_fast_equivalence_batched(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `test_slow_image_processor`

Occurrences: 2

Context: ..._slow_fast_equivalence(self):         if not self.test_slow_image_processor or not self.test_fast_image_processor:           ...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ... PILImageResampling, load_image from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `torch`

Occurrences: 3

Context: ...ocessorFast   if is_torch_available():     import torch   class Idefics3ImageProcessingTester:     def __...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...ense.   import unittest  import numpy as np  from transformers.image_utils import PILImageResampling, load_image...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...ense.   import unittest  import numpy as np  from transformers.image_utils import PILImageResampling, load_image from transf...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ..._utils import PILImageResampling, load_image from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ons and # limitations under the License.   import unittest  import numpy as np  from transformers.image_util...

[View in documentation](test_image_processing_idefics3.py_docs.md)

### `url_to_local_path`

Occurrences: 2

Context: ...ngTestMixin from ...test_processing_common import url_to_local_path   if is_vision_available():     from PIL import I...

[View in documentation](test_image_processing_idefics3.py_docs.md)

