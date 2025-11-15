# Keywords: test_image_processing_aria.py

**File**: `tests/models/aria/test_image_processing_aria.py`
**Keywords extracted**: 75

---

## Keyword Index

### `AriaImageProcessingTest`

Occurrences: 1

Context: ...mages_list   @require_torch @require_vision class AriaImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_aria.py_docs.md)

### `AriaImageProcessingTester`

Occurrences: 2

Context: ...if is_torch_available():     import torch   class AriaImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_aria.py_docs.md)

### `AriaImageProcessor`

Occurrences: 3

Context: ...om PIL import Image      from transformers import AriaImageProcessor   if is_torch_available():     import torch   cla...

[View in documentation](test_image_processing_aria.py_docs.md)

### `ChannelDimension`

Occurrences: 4

Context: ...numpy as np  from transformers.image_utils import ChannelDimension, PILImageResampling from transformers.testing_uti...

[View in documentation](test_image_processing_aria.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_aria.py_docs.md)

### `Image`

Occurrences: 4

Context: ...n   if is_vision_available():     from PIL import Image      from transformers import AriaImageProcessor ...

[View in documentation](test_image_processing_aria.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin   if is_vision_available():     from PIL import I...

[View in documentation](test_image_processing_aria.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ... one specifies numpify=True,         or a list of PyTorch tensors if one specifies torchify=True.          ...

[View in documentation](test_image_processing_aria.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = AriaImageProcessor...

[View in documentation](test_image_processing_aria.py_docs.md)

### `__init__`

Occurrences: 1

Context: ... torch   class AriaImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_aria.py_docs.md)

### `batch_size`

Occurrences: 14

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         num_images=1, ...

[View in documentation](test_image_processing_aria.py_docs.md)

### `data_format`

Occurrences: 1

Context: ...       input_data_format = image_processing_class.data_format             else:                 numpify = True ...

[View in documentation](test_image_processing_aria.py_docs.md)

### `do_convert_rgb`

Occurrences: 6

Context: ... 0.5],         image_std=[0.5, 0.5, 0.5],         do_convert_rgb=True,         resample=PILImageResampling.BICUBIC...

[View in documentation](test_image_processing_aria.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...solutions=None,         split_image=True,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],        ...

[View in documentation](test_image_processing_aria.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...ng images to AriaImageProcessor,         assuming do_resize is set to True. The expected size in that case th...

[View in documentation](test_image_processing_aria.py_docs.md)

### `encoded_image_shape`

Occurrences: 4

Context: ...nput, image_shape, input_data_format)             encoded_image_shape = (                 encoded_images.shape[:-1] if ...

[View in documentation](test_image_processing_aria.py_docs.md)

### `encoded_images`

Occurrences: 22

Context: ...             # Test not batched input             encoded_images = image_processing(image_inputs[0], return_tensor...

[View in documentation](test_image_processing_aria.py_docs.md)

### `equal_resolution`

Occurrences: 7

Context: ...m_images=None,         size_divisor=None,         equal_resolution=False,         numpify=False,         torchify=Fa...

[View in documentation](test_image_processing_aria.py_docs.md)

### `expected_output_image_shape`

Occurrences: 25

Context: ...self.max_image_size, self.max_image_size      def expected_output_image_shape(self, images):         height, width = self.get_e...

[View in documentation](test_image_processing_aria.py_docs.md)

### `fast_image_processing_class`

Occurrences: 1

Context: ...st:             if image_processing_class == self.fast_image_processing_class:                 numpify = False                 ...

[View in documentation](test_image_processing_aria.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...   if torchify:             images_list = [[torch.from_numpy(image) for image in images] for images in images_...

[View in documentation](test_image_processing_aria.py_docs.md)

### `get_expected_values`

Occurrences: 2

Context: ...    "resample": self.resample,         }      def get_expected_values(self, image_inputs, batched=False):         """  ...

[View in documentation](test_image_processing_aria.py_docs.md)

### `get_number_of_image_patches`

Occurrences: 3

Context: ..._dict)             num_patches = image_processing.get_number_of_image_patches(height=100, width=100, images_kwargs={})         ...

[View in documentation](test_image_processing_aria.py_docs.md)

### `image_input`

Occurrences: 4

Context: ...            # Create odd-sized images             image_input = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_aria.py_docs.md)

### `image_inputs`

Occurrences: 25

Context: ...ple,         }      def get_expected_values(self, image_inputs, batched=False):         """         This functio...

[View in documentation](test_image_processing_aria.py_docs.md)

### `image_mean`

Occurrences: 6

Context: ...it_image=True,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5...

[View in documentation](test_image_processing_aria.py_docs.md)

### `image_processing`

Occurrences: 31

Context: ...ef test_image_processor_properties(self):         image_processing = self.image_processing_class(**self.image_proces...

[View in documentation](test_image_processing_aria.py_docs.md)

### `image_processing_class`

Occurrences: 16

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = AriaImageProcessor if is_vision_available() els...

[View in documentation](test_image_processing_aria.py_docs.md)

### `image_processor_dict`

Occurrences: 10

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_aria.py_docs.md)

### `image_processor_list`

Occurrences: 6

Context: ...self):         for image_processing_class in self.image_processor_list:             # Initialize image_processing       ...

[View in documentation](test_image_processing_aria.py_docs.md)

### `image_processor_tester`

Occurrences: 19

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = AriaImageProcessingTester(self)      @property ...

[View in documentation](test_image_processing_aria.py_docs.md)

### `image_shape`

Occurrences: 6

Context: ...0, 3)])              # Test odd-width             image_shape = (400, 601)             encoded_images = image_p...

[View in documentation](test_image_processing_aria.py_docs.md)

### `image_std`

Occurrences: 6

Context: ...True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5],         do_convert_rgb=True,    ...

[View in documentation](test_image_processing_aria.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...t unittest  import numpy as np  from transformers.image_utils import ChannelDimension, PILImageResampling from ...

[View in documentation](test_image_processing_aria.py_docs.md)

### `images_kwargs`

Occurrences: 3

Context: ...et_number_of_image_patches(height=100, width=100, images_kwargs={})             self.assertEqual(num_patches, 1) ...

[View in documentation](test_image_processing_aria.py_docs.md)

### `images_list`

Occurrences: 9

Context: ..._images is not None else self.num_images          images_list = []         for i in range(batch_size):         ...

[View in documentation](test_image_processing_aria.py_docs.md)

### `input_data_format`

Occurrences: 6

Context: ...e                 torchify = True                 input_data_format = image_processing_class.data_format             ...

[View in documentation](test_image_processing_aria.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_aria.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_aria.py_docs.md)

### `longest_edge`

Occurrences: 1

Context: ...      self.size = size if size is not None else {"longest_edge": max_resolution}         self.parent = parent   ...

[View in documentation](test_image_processing_aria.py_docs.md)

### `max_image_size`

Occurrences: 9

Context: ...    max_resolution=40,         size=None,         max_image_size=980,         min_image_size=336,         split_re...

[View in documentation](test_image_processing_aria.py_docs.md)

### `max_resolution`

Occurrences: 12

Context: ... num_images=1,         min_resolution=30,         max_resolution=40,         size=None,         max_image_size=980...

[View in documentation](test_image_processing_aria.py_docs.md)

### `min_image_size`

Occurrences: 6

Context: ...   size=None,         max_image_size=980,         min_image_size=336,         split_resolutions=None,         spli...

[View in documentation](test_image_processing_aria.py_docs.md)

### `min_resolution`

Occurrences: 11

Context: ...    num_channels=3,         num_images=1,         min_resolution=30,         max_resolution=40,         size=None,...

[View in documentation](test_image_processing_aria.py_docs.md)

### `num_channels`

Occurrences: 10

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         num_images=1,         min_resolution=3...

[View in documentation](test_image_processing_aria.py_docs.md)

### `num_images`

Occurrences: 10

Context: ...    batch_size=7,         num_channels=3,         num_images=1,         min_resolution=30,         max_resolut...

[View in documentation](test_image_processing_aria.py_docs.md)

### `num_patches`

Occurrences: 6

Context: ...ng_class(**self.image_processor_dict)             num_patches = image_processing.get_number_of_image_patches(he...

[View in documentation](test_image_processing_aria.py_docs.md)

### `numpy`

Occurrences: 5

Context: ...ions under the License.   import unittest  import numpy as np  from transformers.image_utils import Chann...

[View in documentation](test_image_processing_aria.py_docs.md)

### `pixel_values`

Occurrences: 8

Context: ..._processing(image_inputs[0], return_tensors="pt").pixel_values             expected_output_image_shape = self.im...

[View in documentation](test_image_processing_aria.py_docs.md)

### `prepare_image_inputs`

Occurrences: 6

Context: ... return self.num_channels, height, width      def prepare_image_inputs(         self,         batch_size=None,         m...

[View in documentation](test_image_processing_aria.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ...    self.do_convert_rgb = do_convert_rgb      def prepare_image_processor_dict(self):         return {             "image_mean":...

[View in documentation](test_image_processing_aria.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...Resampling from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_aria.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_image_processing_aria.py_docs.md)

### `return_tensors`

Occurrences: 8

Context: ...ncoded_images = image_processing(image_inputs[0], return_tensors="pt").pixel_values             expected_output_im...

[View in documentation](test_image_processing_aria.py_docs.md)

### `sample_images`

Occurrences: 4

Context: ...l_resolution=False, numpify=True)             for sample_images in image_inputs:                 for image in sam...

[View in documentation](test_image_processing_aria.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...essor if is_vision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_aria.py_docs.md)

### `size_divisor`

Occurrences: 5

Context: ...m_channels=None,         num_images=None,         size_divisor=None,         equal_resolution=False,         num...

[View in documentation](test_image_processing_aria.py_docs.md)

### `split_image`

Occurrences: 8

Context: ...size=336,         split_resolutions=None,         split_image=True,         do_normalize=True,         image_me...

[View in documentation](test_image_processing_aria.py_docs.md)

### `split_resolutions`

Occurrences: 6

Context: ...age_size=980,         min_image_size=336,         split_resolutions=None,         split_image=True,         do_normal...

[View in documentation](test_image_processing_aria.py_docs.md)

### `test_call_numpy`

Occurrences: 1

Context: ...asattr(image_processing, "split_image"))      def test_call_numpy(self):         for image_processing_class in self...

[View in documentation](test_image_processing_aria.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 1

Context: ...pected_output_image_shape)             )      def test_call_numpy_4_channels(self):         # Aria always processes images as ...

[View in documentation](test_image_processing_aria.py_docs.md)

### `test_call_pil`

Occurrences: 1

Context: ...pected_output_image_shape)             )      def test_call_pil(self):         for image_processing_class in self...

[View in documentation](test_image_processing_aria.py_docs.md)

### `test_call_pytorch`

Occurrences: 1

Context: ...pected_output_image_shape)             )      def test_call_pytorch(self):         for image_processing_class in self...

[View in documentation](test_image_processing_aria.py_docs.md)

### `test_get_num_patches_without_images`

Occurrences: 1

Context: ...tEqual(encoded_image_shape, image_shape)      def test_get_num_patches_without_images(self):         for image_processing_class in self...

[View in documentation](test_image_processing_aria.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin   if is_vision_av...

[View in documentation](test_image_processing_aria.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         image_processing = self.image_proc...

[View in documentation](test_image_processing_aria.py_docs.md)

### `test_pad_for_patching`

Occurrences: 1

Context: ...ected_output_image_shape),             )      def test_pad_for_patching(self):         for image_processing_class in self...

[View in documentation](test_image_processing_aria.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...elDimension, PILImageResampling from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_aria.py_docs.md)

### `torch`

Occurrences: 3

Context: ...geProcessor   if is_torch_available():     import torch   class AriaImageProcessingTester:     def __init...

[View in documentation](test_image_processing_aria.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ense.   import unittest  import numpy as np  from transformers.image_utils import ChannelDimension, PILImageResa...

[View in documentation](test_image_processing_aria.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...ense.   import unittest  import numpy as np  from transformers.image_utils import ChannelDimension, PILImageResampling from ...

[View in documentation](test_image_processing_aria.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... import ChannelDimension, PILImageResampling from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_aria.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_image_processing_aria.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ons and # limitations under the License.   import unittest  import numpy as np  from transformers.image_util...

[View in documentation](test_image_processing_aria.py_docs.md)

