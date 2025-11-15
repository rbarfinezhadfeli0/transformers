# Keywords: test_image_processing_mllama.py

**File**: `tests/models/mllama/test_image_processing_mllama.py`
**Keywords extracted**: 80

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `Image`

Occurrences: 15

Context: ...n   if is_vision_available():     from PIL import Image      from transformers import MllamaImageProcesso...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin   if is_vision_available():     from PIL import I...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `MllamaImageProcessingTest`

Occurrences: 1

Context: ...mage_shape   @require_torch @require_vision class MllamaImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `MllamaImageProcessingTester`

Occurrences: 2

Context: ...if is_torch_available():     import torch   class MllamaImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `MllamaImageProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import MllamaImageProcessor      if is_torchvision_available():         from ...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `MllamaImageProcessorFast`

Occurrences: 2

Context: ...ion_available():         from transformers import MllamaImageProcessorFast   if is_torch_available():     import torch   cla...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ... one specifies numpify=True,         or a list of PyTorch tensors if one specifies torchify=True.          ...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = MllamaImageProcess...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...orch   class MllamaImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `aspect_ratio_ids`

Occurrences: 18

Context: ..._tiles, [False, False, False, False])             aspect_ratio_ids = inputs.aspect_ratio_ids[0, 0]             self....

[View in documentation](test_image_processing_mllama.py_docs.md)

### `aspect_ratio_mask`

Occurrences: 19

Context: ...self.assertEqual(aspect_ratio_ids, 6)             aspect_ratio_mask = inputs.aspect_ratio_mask[0, 0].tolist()        ...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `batch_size`

Occurrences: 14

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         image_size=18,...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `channels_last`

Occurrences: 1

Context: ...e_inputs, return_tensors="pt", input_data_format="channels_last"             ).pixel_values             expected_...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `do_convert_rgb`

Occurrences: 6

Context: ... 0.5],         image_std=[0.5, 0.5, 0.5],         do_convert_rgb=True,         do_pad=True,         max_image_tile...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...ale=True,         rescale_factor=1 / 255,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],        ...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `do_pad`

Occurrences: 6

Context: ..., 0.5, 0.5],         do_convert_rgb=True,         do_pad=True,         max_image_tiles=4,     ):         s...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `do_rescale`

Occurrences: 6

Context: ...       do_resize=True,         size=None,         do_rescale=True,         rescale_factor=1 / 255,         do_...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...esolution=30,         max_resolution=400,         do_resize=True,         size=None,         do_rescale=True,...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `empty_tiles`

Occurrences: 12

Context: ...   pixel_values = inputs.pixel_values             empty_tiles = get_empty_tiles(pixel_values)[0, 0].tolist()   ...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `encoded_images`

Occurrences: 18

Context: ...             # Test not batched input             encoded_images = image_processing(image_inputs[0], return_tensor...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `equal_resolution`

Occurrences: 5

Context: ...m_images=None,         size_divisor=None,         equal_resolution=False,         numpify=False,         torchify=Fa...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `expected_aspect_ratio_ids`

Occurrences: 2

Context: ...ds = inputs.aspect_ratio_ids.tolist()             expected_aspect_ratio_ids = [[6, 0], [3, 1]]             self.assertEqual(a...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `expected_aspect_ratio_mask`

Occurrences: 2

Context: ...k = inputs.aspect_ratio_mask.tolist()             expected_aspect_ratio_mask = [                 [                     [1, 1, ...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `expected_empty_tiles`

Occurrences: 2

Context: ...et_empty_tiles(pixel_values).tolist()             expected_empty_tiles = [                 # sample 1 with 1 image 2x2 g...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `expected_output_image_shape`

Occurrences: 31

Context: ...images_list]          return images_list      def expected_output_image_shape(self, images):         expected_output_image_shap...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `fast_image_processing_class`

Occurrences: 1

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = MllamaImageProcessorFast if is_torchvision_avai...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...        image_inputs = [[np.full(shape=(1, 1, 3), fill_value=1.0, dtype=float)]]             encoded_images = ...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...   if torchify:             images_list = [[torch.from_numpy(image) for image in images] for images in images_...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `get_empty_tiles`

Occurrences: 7

Context: ...def test_image_correctly_tiled(self):         def get_empty_tiles(pixel_values):             # image has shape batc...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `image_inputs`

Occurrences: 28

Context: ...        # create random numpy tensors             image_inputs = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `image_mean`

Occurrences: 6

Context: ...actor=1 / 255,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `image_processing`

Occurrences: 32

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `image_processing_class`

Occurrences: 17

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = MllamaImageProcessor if is_vision_available() e...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `image_processor`

Occurrences: 7

Context: ...  "max_image_tiles": 4,             }             image_processor = image_processing_class(**image_processor_dict) ...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `image_processor_dict`

Occurrences: 11

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `image_processor_list`

Occurrences: 8

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `image_processor_tester`

Occurrences: 21

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = MllamaImageProcessingTester(self)      @propert...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    batch_size=7,         num_channels=3,         image_size=18,         num_images=18,         min_resolution...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `image_std`

Occurrences: 6

Context: ...True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5],         do_convert_rgb=True,    ...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `images_list`

Occurrences: 7

Context: ..._images is not None else self.num_images          images_list = []         for i in range(batch_size):         ...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `input_data_format`

Occurrences: 1

Context: ...               image_inputs, return_tensors="pt", input_data_format="channels_last"             ).pixel_values       ...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `max_image_tiles`

Occurrences: 11

Context: ...do_convert_rgb=True,         do_pad=True,         max_image_tiles=4,     ):         size = size if size is not None...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `max_num_images`

Occurrences: 2

Context: ...alues):             # image has shape batch_size, max_num_images, max_image_tiles, num_channels, height, width    ...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `max_resolution`

Occurrences: 10

Context: ...num_images=18,         min_resolution=30,         max_resolution=400,         do_resize=True,         size=None,  ...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `min_resolution`

Occurrences: 11

Context: ...    image_size=18,         num_images=18,         min_resolution=30,         max_resolution=400,         do_resize...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `num_channels`

Occurrences: 12

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         image_size=18,         num_images=18, ...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `num_images`

Occurrences: 9

Context: ...   num_channels=3,         image_size=18,         num_images=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `num_tiles`

Occurrences: 2

Context: ...self.assertEqual(aspect_ratio_ids, 3)             num_tiles = inputs.aspect_ratio_mask[0, 0].sum()           ...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `numpy`

Occurrences: 4

Context: ...ions under the License.   import unittest  import numpy as np  from transformers.testing_utils import req...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `pixel_values`

Occurrences: 29

Context: ..._processing(image_inputs[0], return_tensors="pt").pixel_values             expected_output_image_shape = self.im...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `prepare_image_inputs`

Occurrences: 4

Context: ..._tiles": self.max_image_tiles,         }      def prepare_image_inputs(         self,         batch_size=None,         m...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ...convert_rgb         self.do_pad = do_pad      def prepare_image_processor_dict(self):         return {             "do_convert_r...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...mpy as np  from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `rescale_factor`

Occurrences: 6

Context: ...      size=None,         do_rescale=True,         rescale_factor=1 / 255,         do_normalize=True,         image...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `return_tensors`

Occurrences: 15

Context: ...ncoded_images = image_processing(image_inputs[0], return_tensors="pt").pixel_values             expected_output_im...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `sample_images`

Occurrences: 2

Context: ...l_resolution=False, numpify=True)             for sample_images in image_inputs:                 for image in sam...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... if is_torchvision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `size_divisor`

Occurrences: 5

Context: ...m_channels=None,         num_images=None,         size_divisor=None,         equal_resolution=False,         num...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `test_ambiguous_channel_pil_image`

Occurrences: 1

Context: ...ape), (1, *expected_output_image_shape))      def test_ambiguous_channel_pil_image(self):         for image_processing_class in self...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `test_call_channels_last`

Occurrences: 1

Context: ...pected_output_image_shape)             )      def test_call_channels_last(self):         for image_processing_class in self...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `test_call_numpy`

Occurrences: 1

Context: ...tr(image_processing, "max_image_tiles"))      def test_call_numpy(self):         for image_processing_class in self...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 1

Context: ...ected_output_image_shape),             )      def test_call_numpy_4_channels(self):         self.skipTest("4 channels input is...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `test_call_pil`

Occurrences: 1

Context: ...pected_output_image_shape)             )      def test_call_pil(self):         for image_processing_class in self...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `test_call_pytorch`

Occurrences: 1

Context: ...ape), (1, *expected_output_image_shape))      def test_call_pytorch(self):         for image_processing_class in self...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `test_image_correctly_tiled`

Occurrences: 1

Context: ..."4 channels input is not supported yet")      def test_image_correctly_tiled(self):         def get_empty_tiles(pixel_values):...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin   if is_vision_av...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `test_resize_impractical_aspect_ratio`

Occurrences: 1

Context: ...ape), (2, *expected_output_image_shape))      def test_resize_impractical_aspect_ratio(self):         for image_processing_class in self...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...t unittest  import numpy as np  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `torch`

Occurrences: 4

Context: ...ocessorFast   if is_torch_available():     import torch   class MllamaImageProcessingTester:     def __in...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ense.   import unittest  import numpy as np  from transformers.testing_utils import require_torch, require_visio...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ense.   import unittest  import numpy as np  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_mllama.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ons and # limitations under the License.   import unittest  import numpy as np  from transformers.testing_ut...

[View in documentation](test_image_processing_mllama.py_docs.md)

