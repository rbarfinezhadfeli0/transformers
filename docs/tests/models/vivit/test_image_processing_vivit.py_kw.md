# Keywords: test_image_processing_vivit.py

**File**: `tests/models/vivit/test_image_processing_vivit.py`
**Keywords extracted**: 63

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `Image`

Occurrences: 3

Context: ...ch  if is_vision_available():     from PIL import Image      from transformers import VivitImageProcessor...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_video_inputs   if is_torch_available(): ...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...elf.image_processor_dict)         # create random PyTorch tensors         video_inputs = self.image_process...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = VivitImageProcesso...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `ViVit`

Occurrences: 1

Context: ...dth": 84})      def test_rescale(self):         # ViVit optionally rescales between -1 and 1 instead of t...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `VivitImageProcessingTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class VivitImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `VivitImageProcessingTester`

Occurrences: 2

Context: ...m transformers import VivitImageProcessor   class VivitImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `VivitImageProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import VivitImageProcessor   class VivitImageProcessingTester:     def __ini...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...essor   class VivitImageProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ...f __init__(         self,         parent,         batch_size=7,         num_channels=3,         num_frames=10,...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `channels_first`

Occurrences: 2

Context: ...0, 1.0, 1.0, 1.0),             input_data_format="channels_first",         ).pixel_values         expected_output_...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `crop_size`

Occurrences: 13

Context: ... 0.5],         image_std=[0.5, 0.5, 0.5],         crop_size=None,     ):         size = size if size is not N...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `do_center_crop`

Occurrences: 1

Context: ...       self.assertTrue(hasattr(image_processing, "do_center_crop"))         self.assertTrue(hasattr(image_processi...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...       do_resize=True,         size=None,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],        ...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...esolution=30,         max_resolution=400,         do_resize=True,         size=None,         do_normalize=Tru...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `encoded_videos`

Occurrences: 24

Context: ....Image)          # Test not batched input         encoded_videos = image_processing(video_inputs[0], return_tensor...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `equal_resolution`

Occurrences: 7

Context: ...size["width"]      def prepare_video_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `expected_image`

Occurrences: 4

Context: ...processor.rescale(image, scale=1 / 127.5)         expected_image = (image * (1 / 127.5)).astype(np.float32) - 1   ...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `expected_output_image_shape`

Occurrences: 9

Context: ...  "crop_size": self.crop_size,         }      def expected_output_image_shape(self, images):         return self.num_frames, se...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `expected_output_video_shape`

Occurrences: 16

Context: ...uts[0], return_tensors="pt").pixel_values         expected_output_video_shape = self.image_processor_tester.expected_output_ima...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...    image_processor = self.image_processing_class.from_dict(self.image_processor_dict)         self.assertEqu...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `image_mean`

Occurrences: 8

Context: ...    size=None,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `image_processing`

Occurrences: 23

Context: ...ef test_image_processor_properties(self):         image_processing = self.image_processing_class(**self.image_proces...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `image_processing_class`

Occurrences: 9

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = VivitImageProcessor if is_vision_available() el...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `image_processor`

Occurrences: 9

Context: ...ge_processor_from_dict_with_kwargs(self):         image_processor = self.image_processing_class.from_dict(self.imag...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `image_processor_dict`

Occurrences: 9

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `image_processor_tester`

Occurrences: 20

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = VivitImageProcessingTester(self)      @property...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...   num_channels=3,         num_frames=10,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `image_std`

Occurrences: 8

Context: ...True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5],         crop_size=None,     ):  ...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `input_data_format`

Occurrences: 2

Context: ...      image_std=(1.0, 1.0, 1.0, 1.0),             input_data_format="channels_first",         ).pixel_values         ...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...image_size=18,         min_resolution=30,         max_resolution=400,         do_resize=True,         size=None,  ...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...    num_frames=10,         image_size=18,         min_resolution=30,         max_resolution=400,         do_resize...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `num_channels`

Occurrences: 8

Context: ...lf,         parent,         batch_size=7,         num_channels=3,         num_frames=10,         image_size=18, ...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `num_frames`

Occurrences: 6

Context: ...    batch_size=7,         num_channels=3,         num_frames=10,         image_size=18,         min_resolution...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...ions under the License.   import unittest  import numpy as np  from transformers.testing_utils import req...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `pixel_values`

Occurrences: 8

Context: ..._processing(video_inputs[0], return_tensors="pt").pixel_values         expected_output_video_shape = self.image_...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ...e_std         self.crop_size = crop_size      def prepare_image_processor_dict(self):         return {             "image_mean":...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `prepare_video_inputs`

Occurrences: 7

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_video_inputs   if is_torch_available():     import torch  if i...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...mpy as np  from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `rescaled_image`

Occurrences: 4

Context: ...ssing_class(**self.image_processor_dict)          rescaled_image = image_processor.rescale(image, scale=1 / 127.5)...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `return_tensors`

Occurrences: 8

Context: ...ncoded_videos = image_processing(video_inputs[0], return_tensors="pt").pixel_values         expected_output_video_...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...essor if is_vision_available() else None      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `shortest_edge`

Occurrences: 3

Context: ...):         size = size if size is not None else {"shortest_edge": 18}         crop_size = crop_size if crop_size ...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `test_call_numpy`

Occurrences: 1

Context: ... *expected_output_video_shape)         )      def test_call_numpy(self):         # Initialize image_processing     ...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 1

Context: ... *expected_output_video_shape)         )      def test_call_numpy_4_channels(self):         # Initialize image_processing     ...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `test_call_pil`

Occurrences: 1

Context: ...llclose(rescaled_image, expected_image))      def test_call_pil(self):         # Initialize image_processing     ...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `test_call_pytorch`

Occurrences: 1

Context: ....image_processor_tester.num_channels = 3      def test_call_pytorch(self):         # Initialize image_processing     ...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_video_in...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...tTrue(hasattr(image_processing, "size"))      def test_image_processor_from_dict_with_kwargs(self):         image_processor = self.image_proce...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         image_processing = self.image_proc...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `test_rescale`

Occurrences: 1

Context: ....crop_size, {"height": 84, "width": 84})      def test_rescale(self):         # ViVit optionally rescales betwee...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...t unittest  import numpy as np  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `torch`

Occurrences: 2

Context: ...ideo_inputs   if is_torch_available():     import torch  if is_vision_available():     from PIL import Im...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...ense.   import unittest  import numpy as np  from transformers.testing_utils import require_torch, require_visio...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ense.   import unittest  import numpy as np  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ons and # limitations under the License.   import unittest  import numpy as np  from transformers.testing_ut...

[View in documentation](test_image_processing_vivit.py_docs.md)

### `video_inputs`

Occurrences: 16

Context: ..._dict)         # create random PIL videos         video_inputs = self.image_processor_tester.prepare_video_input...

[View in documentation](test_image_processing_vivit.py_docs.md)

