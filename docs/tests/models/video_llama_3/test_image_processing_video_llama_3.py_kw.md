# Keywords: test_image_processing_video_llama_3.py

**File**: `tests/models/video_llama_3/test_image_processing_video_llama_3.py`
**Keywords extracted**: 107

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `IMAGENET_STANDARD_MEAN`

Occurrences: 2

Context: ...rt requests  from transformers.image_utils import IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_STD from transformers.models.v...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `Image`

Occurrences: 5

Context: ...ch  if is_vision_available():     from PIL import Image      from transformers import VideoLlama3ImagePro...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs, prepare_video_inputs   if ...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...image_processor_dict)             # create random PyTorch tensors             image_inputs = self.image_pro...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...f.image_processor_dict)             with tempfile.TemporaryDirectory() as tmpdirname:                 image_processing...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = VideoLlama3ImagePr...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `VideoLlama3ImageProcessingTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class VideoLlama3ImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `VideoLlama3ImageProcessingTester`

Occurrences: 2

Context: ...mers import VideoLlama3ImageProcessorFast   class VideoLlama3ImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `VideoLlama3ImageProcessor`

Occurrences: 4

Context: ...om PIL import Image      from transformers import VideoLlama3ImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `VideoLlama3ImageProcessorFast`

Occurrences: 2

Context: ...ion_available():         from transformers import VideoLlama3ImageProcessorFast   class VideoLlama3ImageProcessingTester:     def...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...  class VideoLlama3ImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `a_pixels`

Occurrences: 3

Context: ... self.image_processor_dict.copy()             for a_pixels, b_pixels in pixel_choices:                 image...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `b_pixels`

Occurrences: 3

Context: ...e_processor_dict.copy()             for a_pixels, b_pixels in pixel_choices:                 image_processor...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `batch_size`

Occurrences: 7

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         num_frames=10,...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `best_resolution`

Occurrences: 2

Context: ...    # Test with a final resize resolution         best_resolution = smart_resize(561, 278, factor=28)         self....

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...   reason="Skipping as do_center_crop is True and center_crop functions are not equivalent for fast and slow pr...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `do_center_crop`

Occurrences: 3

Context: ...         if hasattr(self.image_processor_tester, "do_center_crop") and self.image_processor_tester.do_center_crop:...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `do_convert_rgb`

Occurrences: 4

Context: ...     patch_size=14,         merge_size=1,         do_convert_rgb=True,     ):         self.parent = parent        ...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `do_normalize`

Occurrences: 4

Context: ...* 16,         max_pixels=14 * 14 * 16384,         do_normalize=True,         image_mean=IMAGENET_STANDARD_MEAN, ...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...         image_std=IMAGENET_STANDARD_STD,         do_resize=True,         patch_size=14,         merge_size=1...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `dummy_image`

Occurrences: 3

Context: ...    def test_slow_fast_equivalence(self):         dummy_image = Image.open(             requests.get("http://im...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `dummy_images`

Occurrences: 3

Context: ... fast and slow processors"             )          dummy_images = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `encoded_images`

Occurrences: 15

Context: ...image_inputs[0], return_tensors="pt")             encoded_images = process_out.pixel_values             image_grid...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `encoded_images_nested`

Occurrences: 3

Context: ...e_inputs_nested, return_tensors="pt")             encoded_images_nested = process_out.pixel_values             image_grid...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `encoding_fast`

Occurrences: 8

Context: ...or_slow(dummy_image, return_tensors="pt")         encoding_fast = image_processor_fast(dummy_image, return_tensor...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `encoding_slow`

Occurrences: 8

Context: ...ssing_class(**self.image_processor_dict)          encoding_slow = image_processor_slow(dummy_image, return_tensor...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `equal_resolution`

Occurrences: 12

Context: ...ze,         }      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         im...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `expected_image_grid_thws`

Occurrences: 17

Context: ...cted_output_image_shape = (5329, 588)             expected_image_grid_thws = torch.Tensor([[1, 73, 73]])             self.as...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `expected_output_image_shape`

Occurrences: 16

Context: ...rid_thws = process_out.image_grid_thw             expected_output_image_shape = (5329, 588)             expected_image_grid_thw...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `expected_output_video_shape`

Occurrences: 2

Context: ...ed(image_inputs, return_tensors="pt")             expected_output_video_shape = [112, 588]             self.assertListEqual(lis...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `fast_image_processing_class`

Occurrences: 5

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = VideoLlama3ImageProcessorFast if is_torchvision...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...         image_processor = image_processing_class.from_dict(self.image_processor_dict)             self.asser...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...  image_processor_loaded = image_processing_class.from_pretrained(                     tmpdirname, max_pixels=56 * ...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `get_number_of_image_patches`

Occurrences: 3

Context: ..._dict)             num_patches = image_processing.get_number_of_image_patches(height=100, width=100, images_kwargs={})         ...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `image_grid_thw`

Occurrences: 16

Context: ..._values             image_grid_thws = process_out.image_grid_thw             expected_output_image_shape = (5329, ...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `image_grid_thws`

Occurrences: 15

Context: ...ded_images = process_out.pixel_values             image_grid_thws = process_out.image_grid_thw             expected...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `image_grid_thws_nested`

Occurrences: 2

Context: ...ges_nested = process_out.pixel_values             image_grid_thws_nested = process_out.image_grid_thw             expected...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `image_inputs`

Occurrences: 20

Context: ...           # create random PIL images             image_inputs = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `image_inputs_nested`

Occurrences: 2

Context: ...ages, where each sublist is one batch             image_inputs_nested = image_inputs[:3] + image_inputs[3:]            ...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `image_mean`

Occurrences: 8

Context: ... * 14 * 16384,         do_normalize=True,         image_mean=IMAGENET_STANDARD_MEAN,         image_std=IMAGENE...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `image_processing`

Occurrences: 31

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `image_processing_class`

Occurrences: 25

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = VideoLlama3ImageProcessor if is_vision_availabl...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `image_processor`

Occurrences: 8

Context: ...g_class in self.image_processor_list:             image_processor = image_processing_class.from_dict(self.image_pro...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `image_processor_dict`

Occurrences: 19

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `image_processor_fast`

Occurrences: 4

Context: ...essing_class(**self.image_processor_dict)         image_processor_fast = self.fast_image_processing_class(**self.image_p...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `image_processor_list`

Occurrences: 9

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `image_processor_loaded`

Occurrences: 2

Context: ...ssing.save_pretrained(tmpdirname)                 image_processor_loaded = image_processing_class.from_pretrained(        ...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `image_processor_slow`

Occurrences: 4

Context: ...of the image processors is not defined")          image_processor_slow = self.image_processing_class(**self.image_proces...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `image_processor_tester`

Occurrences: 11

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = VideoLlama3ImageProcessingTester(self)      @pr...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `image_std`

Occurrences: 8

Context: ...       image_mean=IMAGENET_STANDARD_MEAN,         image_std=IMAGENET_STANDARD_STD,         do_resize=True,   ...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...rt numpy as np import requests  from transformers.image_utils import IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `images_kwargs`

Occurrences: 3

Context: ...et_number_of_image_patches(height=100, width=100, images_kwargs={})             self.assertEqual(num_patches, 49)...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `itertools`

Occurrences: 2

Context: ...ions and # limitations under the License.  import itertools import tempfile import unittest  import numpy as ...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `max_pixels`

Occurrences: 11

Context: ...on=1024,         min_pixels=14 * 14 * 16,         max_pixels=14 * 14 * 16384,         do_normalize=True,      ...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `max_resolution`

Occurrences: 7

Context: ...num_frames=10,         min_resolution=56,         max_resolution=1024,         min_pixels=14 * 14 * 16,         ma...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `merge_size`

Occurrences: 6

Context: ...   do_resize=True,         patch_size=14,         merge_size=1,         do_convert_rgb=True,     ):         se...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `min_pixels`

Occurrences: 11

Context: ...solution=56,         max_resolution=1024,         min_pixels=14 * 14 * 16,         max_pixels=14 * 14 * 16384,...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `min_resolution`

Occurrences: 7

Context: ...   num_channels=3,         num_frames=10,         min_resolution=56,         max_resolution=1024,         min_pixe...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `num_channels`

Occurrences: 7

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         num_frames=10,         min_resolution=...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `num_frames`

Occurrences: 5

Context: ...    batch_size=7,         num_channels=3,         num_frames=10,         min_resolution=56,         max_resolu...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `num_patches`

Occurrences: 6

Context: ...ng_class(**self.image_processor_dict)             num_patches = image_processing.get_number_of_image_patches(he...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...itertools import tempfile import unittest  import numpy as np import requests  from transformers.image_ut...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `patch_size`

Occurrences: 7

Context: ...NET_STANDARD_STD,         do_resize=True,         patch_size=14,         merge_size=1,         do_convert_rgb=...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `pixel_choices`

Occurrences: 2

Context: ...shape)      def test_custom_pixels(self):         pixel_choices = frozenset(itertools.product((100, 150, 200, 200...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `pixel_values`

Occurrences: 13

Context: ...rs="pt")             encoded_images = process_out.pixel_values             image_grid_thws = process_out.image_g...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `prepare_image_inputs`

Occurrences: 10

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs, prepare_video_inputs   if is_torch_available(): ...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ...    self.do_convert_rgb = do_convert_rgb      def prepare_image_processor_dict(self):         return {             "do_resize": ...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `prepare_video_inputs`

Occurrences: 3

Context: ...t ImageProcessingTestMixin, prepare_image_inputs, prepare_video_inputs   if is_torch_available():     import torch  if i...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `process_out`

Occurrences: 26

Context: ...             # Test not batched input             process_out = image_processing(image_inputs[0], return_tensor...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `requests`

Occurrences: 2

Context: ...mpfile import unittest  import numpy as np import requests  from transformers.image_utils import IMAGENET_ST...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...art_resize from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `require_vision`

Occurrences: 4

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `return_tensors`

Occurrences: 14

Context: ...  process_out = image_processing(image_inputs[0], return_tensors="pt")             encoded_images = process_out.pi...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...) as tmpdirname:                 image_processing.save_pretrained(tmpdirname)                 image_processor_loade...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... if is_torchvision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `smart_resize`

Occurrences: 2

Context: ...deo_llama_3.image_processing_video_llama_3 import smart_resize from transformers.testing_utils import require_to...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...tions under the License.  import itertools import tempfile import unittest  import numpy as np import reques...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `test_call_numpy`

Occurrences: 1

Context: ...thws == expected_image_grid_thws).all())      def test_call_numpy(self):         for image_processing_class in self...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 1

Context: ... channel PIL and numpy consistently yet")     def test_call_numpy_4_channels(self):         pass      def test_nested_input(se...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `test_call_pil`

Occurrences: 1

Context: ...assertEqual(best_resolution, (560, 280))      def test_call_pil(self):         for image_processing_class in self...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `test_call_pytorch`

Occurrences: 1

Context: ...thws == expected_image_grid_thws).all())      def test_call_pytorch(self):         for image_processing_class in self...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `test_custom_image_size`

Occurrences: 1

Context: ...ef test_video_inputs(self):         pass      def test_custom_image_size(self):         for image_processing_class in self...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `test_custom_pixels`

Occurrences: 1

Context: ...ues.shape), expected_output_video_shape)      def test_custom_pixels(self):         pixel_choices = frozenset(itertool...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `test_fast_image_processor`

Occurrences: 2

Context: ...if not self.test_slow_image_processor or not self.test_fast_image_processor:             self.skipTest(reason="Skipping slow/...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `test_get_num_patches_without_images`

Occurrences: 1

Context: ...ng_fast.image_grid_thw.float()         )      def test_get_num_patches_without_images(self):         for image_processing_class in self...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...hasattr(image_processing, "merge_size"))      def test_image_processor_from_dict_with_kwargs(self):         for image_processing_class in self...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `test_nested_input`

Occurrences: 1

Context: ...all_numpy_4_channels(self):         pass      def test_nested_input(self):         for image_processing_class in self...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `test_select_best_resolution`

Occurrences: 1

Context: ...l(image_processor.max_pixels, 640 * 640)      def test_select_best_resolution(self):         # Test with a final resize resolut...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `test_slow_fast_equivalence`

Occurrences: 1

Context: ...)      @require_vision     @require_torch     def test_slow_fast_equivalence(self):         dummy_image = Image.open(         ...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `test_slow_fast_equivalence_batched`

Occurrences: 1

Context: ...)      @require_vision     @require_torch     def test_slow_fast_equivalence_batched(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `test_slow_image_processor`

Occurrences: 2

Context: ..., stream=True).raw         )          if not self.test_slow_image_processor or not self.test_fast_image_processor:           ...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `test_video_inputs`

Occurrences: 1

Context: ...nd doesn't process videos anymore."     )     def test_video_inputs(self):         pass      def test_custom_image_si...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...deo_llama_3 import smart_resize from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `torch`

Occurrences: 10

Context: ...ideo_inputs   if is_torch_available():     import torch  if is_vision_available():     from PIL import Im...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...nittest  import numpy as np import requests  from transformers.image_utils import IMAGENET_STANDARD_MEAN, IMAGEN...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...nittest  import numpy as np import requests  from transformers.image_utils import IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `transformers.models.video_llama_3.image_processing_video_llama_3`

Occurrences: 1

Context: ...MAGENET_STANDARD_MEAN, IMAGENET_STANDARD_STD from transformers.models.video_llama_3.image_processing_video_llama_3 import smart_resize from transformers.testing_uti...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...processing_video_llama_3 import smart_resize from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...License.  import itertools import tempfile import unittest  import numpy as np import requests  from transfo...

[View in documentation](test_image_processing_video_llama_3.py_docs.md)

