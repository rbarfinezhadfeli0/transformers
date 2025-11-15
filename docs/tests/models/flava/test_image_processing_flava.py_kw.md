# Keywords: test_image_processing_flava.py

**File**: `tests/models/flava/test_image_processing_flava.py`
**Keywords extracted**: 102

---

## Keyword Index

### `FlavaImageProcessingTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class FlavaImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_flava.py_docs.md)

### `FlavaImageProcessingTester`

Occurrences: 2

Context: ...CODEBOOK_MEAN = FLAVA_CODEBOOK_STD = None   class FlavaImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_flava.py_docs.md)

### `FlavaImageProcessor`

Occurrences: 2

Context: ...e():     import PIL      from transformers import FlavaImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_flava.py_docs.md)

### `FlavaImageProcessorFast`

Occurrences: 2

Context: ...ion_available():         from transformers import FlavaImageProcessorFast     from transformers.image_utils import PILImage...

[View in documentation](test_image_processing_flava.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 Meta Platforms authors and HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_flava.py_docs.md)

### `Image`

Occurrences: 6

Context: ...mport numpy as np import requests from PIL import Image  from transformers.testing_utils import require_t...

[View in documentation](test_image_processing_flava.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available(): ...

[View in documentation](test_image_processing_flava.py_docs.md)

### `PILImageResampling`

Occurrences: 3

Context: ...ssorFast     from transformers.image_utils import PILImageResampling     from transformers.models.flava.image_processi...

[View in documentation](test_image_processing_flava.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = FlavaImageProcesso...

[View in documentation](test_image_processing_flava.py_docs.md)

### `__init__`

Occurrences: 1

Context: ... None   class FlavaImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_flava.py_docs.md)

### `_test_call_framework`

Occurrences: 4

Context: ..._width,                 ),             )      def _test_call_framework(self, instance_class, prepare_kwargs):         fo...

[View in documentation](test_image_processing_flava.py_docs.md)

### `batch_size`

Occurrences: 12

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         min_resolution...

[View in documentation](test_image_processing_flava.py_docs.md)

### `bool_masked_pos`

Occurrences: 5

Context: ... no bool masked pos             self.assertFalse("bool_masked_pos" in encoded_images)              expected_height,...

[View in documentation](test_image_processing_flava.py_docs.md)

### `codebook_crop_size`

Occurrences: 12

Context: ...ne,         codebook_do_center_crop=True,         codebook_crop_size=None,         codebook_do_map_pixels=True,       ...

[View in documentation](test_image_processing_flava.py_docs.md)

### `codebook_do_center_crop`

Occurrences: 6

Context: ...ize=None,         codebook_resample=None,         codebook_do_center_crop=True,         codebook_crop_size=None,         co...

[View in documentation](test_image_processing_flava.py_docs.md)

### `codebook_do_map_pixels`

Occurrences: 6

Context: ...op=True,         codebook_crop_size=None,         codebook_do_map_pixels=True,         codebook_do_normalize=True,        ...

[View in documentation](test_image_processing_flava.py_docs.md)

### `codebook_do_normalize`

Occurrences: 6

Context: ...one,         codebook_do_map_pixels=True,         codebook_do_normalize=True,         codebook_image_mean=FLAVA_CODEBOOK_...

[View in documentation](test_image_processing_flava.py_docs.md)

### `codebook_do_resize`

Occurrences: 6

Context: ...        mask_group_max_aspect_ratio=None,         codebook_do_resize=True,         codebook_size=None,         codeboo...

[View in documentation](test_image_processing_flava.py_docs.md)

### `codebook_image_mean`

Occurrences: 6

Context: ...True,         codebook_do_normalize=True,         codebook_image_mean=FLAVA_CODEBOOK_MEAN,         codebook_image_std=F...

[View in documentation](test_image_processing_flava.py_docs.md)

### `codebook_image_std`

Occurrences: 6

Context: ... codebook_image_mean=FLAVA_CODEBOOK_MEAN,         codebook_image_std=FLAVA_CODEBOOK_STD,     ):         size = size if...

[View in documentation](test_image_processing_flava.py_docs.md)

### `codebook_pixel_values`

Occurrences: 4

Context: ... self.assertEqual(                 encoded_images.codebook_pixel_values.shape,                 (1, self.image_processor_t...

[View in documentation](test_image_processing_flava.py_docs.md)

### `codebook_resample`

Occurrences: 7

Context: ..._resize=True,         codebook_size=None,         codebook_resample=None,         codebook_do_center_crop=True,      ...

[View in documentation](test_image_processing_flava.py_docs.md)

### `codebook_size`

Occurrences: 14

Context: ...io=None,         codebook_do_resize=True,         codebook_size=None,         codebook_resample=None,         cod...

[View in documentation](test_image_processing_flava.py_docs.md)

### `crop_size`

Occurrences: 12

Context: ...  size=None,         do_center_crop=True,         crop_size=None,         resample=None,         do_rescale=T...

[View in documentation](test_image_processing_flava.py_docs.md)

### `do_center_crop`

Occurrences: 6

Context: ...       do_resize=True,         size=None,         do_center_crop=True,         crop_size=None,         resample=No...

[View in documentation](test_image_processing_flava.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...ale=True,         rescale_factor=1 / 255,         do_normalize=True,         image_mean=FLAVA_IMAGE_MEAN,       ...

[View in documentation](test_image_processing_flava.py_docs.md)

### `do_rescale`

Occurrences: 6

Context: ...   crop_size=None,         resample=None,         do_rescale=True,         rescale_factor=1 / 255,         do_...

[View in documentation](test_image_processing_flava.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...esolution=30,         max_resolution=400,         do_resize=True,         size=None,         do_center_crop=T...

[View in documentation](test_image_processing_flava.py_docs.md)

### `dummy_image`

Occurrences: 3

Context: ...of the image processors is not defined")          dummy_image = Image.open(             requests.get("http://im...

[View in documentation](test_image_processing_flava.py_docs.md)

### `encoded_images`

Occurrences: 22

Context: ...             # Test not batched input             encoded_images = image_processing(image_inputs[0], return_tensor...

[View in documentation](test_image_processing_flava.py_docs.md)

### `encoding_fast`

Occurrences: 3

Context: ...ls=True, return_image_mask=True         )         encoding_fast = image_processor_fast(             dummy_image, ...

[View in documentation](test_image_processing_flava.py_docs.md)

### `encoding_slow`

Occurrences: 3

Context: ...ssing_class(**self.image_processor_dict)          encoding_slow = image_processor_slow(             dummy_image, ...

[View in documentation](test_image_processing_flava.py_docs.md)

### `equal_resolution`

Occurrences: 7

Context: ...ize["width"])      def prepare_image_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_flava.py_docs.md)

### `expected_height`

Occurrences: 20

Context: ..."bool_masked_pos" in encoded_images)              expected_height, expected_width = self.image_processor_tester.get...

[View in documentation](test_image_processing_flava.py_docs.md)

### `expected_width`

Occurrences: 20

Context: ... in encoded_images)              expected_height, expected_width = self.image_processor_tester.get_expected_image_...

[View in documentation](test_image_processing_flava.py_docs.md)

### `fast_image_processing_class`

Occurrences: 3

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = FlavaImageProcessorFast if is_torchvision_avail...

[View in documentation](test_image_processing_flava.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...         image_processor = image_processing_class.from_dict(self.image_processor_dict)             self.asser...

[View in documentation](test_image_processing_flava.py_docs.md)

### `get_expected_codebook_image_size`

Occurrences: 3

Context: ...  else self.input_size_patches         )      def get_expected_codebook_image_size(self):         return (self.codebook_size["height...

[View in documentation](test_image_processing_flava.py_docs.md)

### `get_expected_image_size`

Occurrences: 7

Context: ...std": self.codebook_image_std,         }      def get_expected_image_size(self):         return (self.size["height"], self....

[View in documentation](test_image_processing_flava.py_docs.md)

### `get_expected_mask_size`

Occurrences: 3

Context: ...self.size["height"], self.size["width"])      def get_expected_mask_size(self):         return (             (self.input_s...

[View in documentation](test_image_processing_flava.py_docs.md)

### `image_inputs`

Occurrences: 16

Context: ...           # create random PIL images             image_inputs = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_flava.py_docs.md)

### `image_mean`

Occurrences: 6

Context: ...actor=1 / 255,         do_normalize=True,         image_mean=FLAVA_IMAGE_MEAN,         image_std=FLAVA_IMAGE_S...

[View in documentation](test_image_processing_flava.py_docs.md)

### `image_processing`

Occurrences: 37

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_flava.py_docs.md)

### `image_processing_class`

Occurrences: 18

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = FlavaImageProcessor if is_vision_available() el...

[View in documentation](test_image_processing_flava.py_docs.md)

### `image_processing_flava`

Occurrences: 1

Context: ...mageResampling     from transformers.models.flava.image_processing_flava import (         FLAVA_CODEBOOK_MEAN,         FLA...

[View in documentation](test_image_processing_flava.py_docs.md)

### `image_processor`

Occurrences: 10

Context: ...g_class in self.image_processor_list:             image_processor = image_processing_class.from_dict(self.image_pro...

[View in documentation](test_image_processing_flava.py_docs.md)

### `image_processor_dict`

Occurrences: 10

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_flava.py_docs.md)

### `image_processor_fast`

Occurrences: 2

Context: ...essing_class(**self.image_processor_dict)         image_processor_fast = self.fast_image_processing_class(**self.image_p...

[View in documentation](test_image_processing_flava.py_docs.md)

### `image_processor_list`

Occurrences: 6

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_flava.py_docs.md)

### `image_processor_slow`

Occurrences: 2

Context: ...00039769.jpg", stream=True).raw         )         image_processor_slow = self.image_processing_class(**self.image_proces...

[View in documentation](test_image_processing_flava.py_docs.md)

### `image_processor_tester`

Occurrences: 31

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = FlavaImageProcessingTester(self)      @property...

[View in documentation](test_image_processing_flava.py_docs.md)

### `image_std`

Occurrences: 6

Context: ...rue,         image_mean=FLAVA_IMAGE_MEAN,         image_std=FLAVA_IMAGE_STD,         input_size_patches=14,  ...

[View in documentation](test_image_processing_flava.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ort FlavaImageProcessorFast     from transformers.image_utils import PILImageResampling     from transformers.m...

[View in documentation](test_image_processing_flava.py_docs.md)

### `input_size_patches`

Occurrences: 9

Context: ..._MEAN,         image_std=FLAVA_IMAGE_STD,         input_size_patches=14,         total_mask_patches=75,         mask_g...

[View in documentation](test_image_processing_flava.py_docs.md)

### `instance_class`

Occurrences: 2

Context: ...            )      def _test_call_framework(self, instance_class, prepare_kwargs):         for image_processing_cl...

[View in documentation](test_image_processing_flava.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_image_processing_flava.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_flava.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_flava.py_docs.md)

### `mask_group_max_aspect_ratio`

Occurrences: 4

Context: ...         mask_group_min_aspect_ratio=0.3,         mask_group_max_aspect_ratio=None,         codebook_do_resize=True,         co...

[View in documentation](test_image_processing_flava.py_docs.md)

### `mask_group_max_patches`

Occurrences: 5

Context: ...atches=14,         total_mask_patches=75,         mask_group_max_patches=None,         mask_group_min_patches=16,         ...

[View in documentation](test_image_processing_flava.py_docs.md)

### `mask_group_min_aspect_ratio`

Occurrences: 6

Context: ...=None,         mask_group_min_patches=16,         mask_group_min_aspect_ratio=0.3,         mask_group_max_aspect_ratio=None,   ...

[View in documentation](test_image_processing_flava.py_docs.md)

### `mask_group_min_patches`

Occurrences: 5

Context: ...=75,         mask_group_max_patches=None,         mask_group_min_patches=16,         mask_group_min_aspect_ratio=0.3,     ...

[View in documentation](test_image_processing_flava.py_docs.md)

### `masking_generator`

Occurrences: 1

Context: ...       self.assertTrue(hasattr(image_processing, "masking_generator"))             self.assertTrue(hasattr(image_proc...

[View in documentation](test_image_processing_flava.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...um_channels=3,         min_resolution=30,         max_resolution=400,         do_resize=True,         size=None,  ...

[View in documentation](test_image_processing_flava.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...    batch_size=7,         num_channels=3,         min_resolution=30,         max_resolution=400,         do_resize...

[View in documentation](test_image_processing_flava.py_docs.md)

### `num_channels`

Occurrences: 15

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         min_resolution=30,         max_resolut...

[View in documentation](test_image_processing_flava.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...e License.  import random import unittest  import numpy as np import requests from PIL import Image  from...

[View in documentation](test_image_processing_flava.py_docs.md)

### `pixel_values`

Occurrences: 8

Context: ... self.assertEqual(                 encoded_images.pixel_values.shape,                 (1, self.image_processor_t...

[View in documentation](test_image_processing_flava.py_docs.md)

### `prepare_image_inputs`

Occurrences: 7

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_image_inputs   if is_torch_available():     import torch  if i...

[View in documentation](test_image_processing_flava.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ....codebook_image_std = codebook_image_std      def prepare_image_processor_dict(self):         return {             "image_mean":...

[View in documentation](test_image_processing_flava.py_docs.md)

### `prepare_kwargs`

Occurrences: 5

Context: ...   def _test_call_framework(self, instance_class, prepare_kwargs):         for image_processing_class in self.imag...

[View in documentation](test_image_processing_flava.py_docs.md)

### `random`

Occurrences: 5

Context: ...ions and # limitations under the License.  import random import unittest  import numpy as np import reques...

[View in documentation](test_image_processing_flava.py_docs.md)

### `requests`

Occurrences: 2

Context: ...random import unittest  import numpy as np import requests from PIL import Image  from transformers.testing_...

[View in documentation](test_image_processing_flava.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...ort Image  from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_flava.py_docs.md)

### `require_vision`

Occurrences: 3

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_image_processing_flava.py_docs.md)

### `rescale_factor`

Occurrences: 6

Context: ...  resample=None,         do_rescale=True,         rescale_factor=1 / 255,         do_normalize=True,         image...

[View in documentation](test_image_processing_flava.py_docs.md)

### `return_codebook_pixels`

Occurrences: 4

Context: ...ncoded_images = image_processing(image_inputs[0], return_codebook_pixels=True, return_tensors="pt")             expected_h...

[View in documentation](test_image_processing_flava.py_docs.md)

### `return_image_mask`

Occurrences: 5

Context: ...  encoded_images = image_processing(image_inputs, return_image_mask=True, return_tensors="pt")              expected_...

[View in documentation](test_image_processing_flava.py_docs.md)

### `return_tensors`

Occurrences: 11

Context: ...ncoded_images = image_processing(image_inputs[0], return_tensors="pt")              # Test no bool masked pos     ...

[View in documentation](test_image_processing_flava.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...available() else None     maxDiff = None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_flava.py_docs.md)

### `test_call_numpy`

Occurrences: 1

Context: ..._width,                 ),             )      def test_call_numpy(self):         self._test_call_framework(np.ndarr...

[View in documentation](test_image_processing_flava.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 1

Context: ...array, prepare_kwargs={"numpify": True})      def test_call_numpy_4_channels(self):         self.image_processing_class.num_ch...

[View in documentation](test_image_processing_flava.py_docs.md)

### `test_call_pil`

Occurrences: 1

Context: ..._crop_size, {"height": 66, "width": 66})      def test_call_pil(self):         for image_processing_class in self...

[View in documentation](test_image_processing_flava.py_docs.md)

### `test_call_pytorch`

Occurrences: 1

Context: ....image_processing_class.num_channels = 3      def test_call_pytorch(self):         self._test_call_framework(torch.Te...

[View in documentation](test_image_processing_flava.py_docs.md)

### `test_codebook_pixels`

Occurrences: 1

Context: ...images.bool_masked_pos.sum().item(), 75)      def test_codebook_pixels(self):         for image_processing_class in self...

[View in documentation](test_image_processing_flava.py_docs.md)

### `test_fast_image_processor`

Occurrences: 1

Context: ...if not self.test_slow_image_processor or not self.test_fast_image_processor:             self.skipTest(reason="Skipping slow/...

[View in documentation](test_image_processing_flava.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_image_in...

[View in documentation](test_image_processing_flava.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...image_processing, "codebook_image_std"))      def test_image_processor_from_dict_with_kwargs(self):         for image_processing_class in self...

[View in documentation](test_image_processing_flava.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_flava.py_docs.md)

### `test_masking`

Occurrences: 1

Context: ...nsor, prepare_kwargs={"torchify": True})      def test_masking(self):         for image_processing_class in self...

[View in documentation](test_image_processing_flava.py_docs.md)

### `test_slow_fast_equivalence`

Occurrences: 1

Context: ...)      @require_vision     @require_torch     def test_slow_fast_equivalence(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_flava.py_docs.md)

### `test_slow_image_processor`

Occurrences: 1

Context: ..._slow_fast_equivalence(self):         if not self.test_slow_image_processor or not self.test_fast_image_processor:           ...

[View in documentation](test_image_processing_flava.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...requests from PIL import Image  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_flava.py_docs.md)

### `torch`

Occurrences: 3

Context: ...mage_inputs   if is_torch_available():     import torch  if is_vision_available():     import PIL      fr...

[View in documentation](test_image_processing_flava.py_docs.md)

### `total_mask_patches`

Occurrences: 5

Context: ...IMAGE_STD,         input_size_patches=14,         total_mask_patches=75,         mask_group_max_patches=None,         ...

[View in documentation](test_image_processing_flava.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...as np import requests from PIL import Image  from transformers.testing_utils import require_torch, require_visio...

[View in documentation](test_image_processing_flava.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...nsformers import FlavaImageProcessorFast     from transformers.image_utils import PILImageResampling     from transformers.m...

[View in documentation](test_image_processing_flava.py_docs.md)

### `transformers.models.flava.image_processing_flava`

Occurrences: 1

Context: ...rs.image_utils import PILImageResampling     from transformers.models.flava.image_processing_flava import (         FLAVA_CODEBOOK_MEAN,         FLA...

[View in documentation](test_image_processing_flava.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...as np import requests from PIL import Image  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_flava.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_flava.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...itations under the License.  import random import unittest  import numpy as np import requests from PIL impo...

[View in documentation](test_image_processing_flava.py_docs.md)

