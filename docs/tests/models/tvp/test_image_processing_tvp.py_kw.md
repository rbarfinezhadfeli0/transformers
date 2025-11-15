# Keywords: test_image_processing_tvp.py

**File**: `tests/models/tvp/test_image_processing_tvp.py`
**Keywords extracted**: 88

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The Intel Team Authors, The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `Image`

Occurrences: 3

Context: ...ch  if is_vision_available():     from PIL import Image      from transformers import TvpImageProcessor, ...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_video_inputs   if is_torch_available(): ...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `PaddingMode`

Occurrences: 2

Context: ... as np  from transformers.image_transforms import PaddingMode from transformers.testing_utils import require_to...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...      def test_call_pytorch(self):         # Test PyTorch tensors with both processors         for image_pr...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = TvpImageProcessor ...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `TvpImageProcessingTest`

Occurrences: 1

Context: ...         )   @require_torch @require_vision class TvpImageProcessingTest(ImageProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `TvpImageProcessingTester`

Occurrences: 2

Context: ... TvpImageProcessor, TvpImageProcessorFast   class TvpImageProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `TvpImageProcessor`

Occurrences: 3

Context: ...om PIL import Image      from transformers import TvpImageProcessor, TvpImageProcessorFast   class TvpImageProcessing...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `TvpImageProcessorFast`

Occurrences: 2

Context: ...      from transformers import TvpImageProcessor, TvpImageProcessorFast   class TvpImageProcessingTester:     def __init_...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...sorFast   class TvpImageProcessingTester:     def __init__(         self,         parent,         do_resize:...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ...e = [0.26862954, 0.26130258, 0.27577711],         batch_size=2,         min_resolution=40,         max_resolut...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...   reason="Skipping as do_center_crop is True and center_crop functions are not equivalent for fast and slow pr...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `channels_first`

Occurrences: 2

Context: ....0, 1.0, 1.0),                 input_data_format="channels_first",             ).pixel_values             self.ass...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `crop_size`

Occurrences: 3

Context: ...0},         do_center_crop: bool = False,         crop_size: dict[str, int] | None = None,         do_rescale...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `do_center_crop`

Occurrences: 9

Context: ...e: dict[str, int] = {"longest_edge": 40},         do_center_crop: bool = False,         crop_size: dict[str, int] ...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...     pad_mode: PaddingMode | None = None,         do_normalize: bool = True,         image_mean: float | list[fl...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `do_pad`

Occurrences: 6

Context: ...   rescale_factor: int | float = 1 / 255,         do_pad: bool = True,         pad_size: dict[str, int] = ...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `do_rescale`

Occurrences: 6

Context: ... crop_size: dict[str, int] | None = None,         do_rescale: bool = False,         rescale_factor: int | floa...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `do_resize`

Occurrences: 7

Context: ...f __init__(         self,         parent,         do_resize: bool = True,         size: dict[str, int] = {"lo...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `dummy_images`

Occurrences: 3

Context: ... fast and slow processors"             )          dummy_images = self.image_processor_tester.prepare_video_input...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `encoded_videos`

Occurrences: 16

Context: ...ter.get_expected_values(video_inputs)             encoded_videos = image_processing(video_inputs[0], return_tensor...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `encoding_fast`

Occurrences: 2

Context: ...r_slow(dummy_images, return_tensors="pt")         encoding_fast = image_processor_fast(dummy_images, return_tenso...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `encoding_slow`

Occurrences: 2

Context: ...ssing_class(**self.image_processor_dict)          encoding_slow = image_processor_slow(dummy_images, return_tenso...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `equal_resolution`

Occurrences: 8

Context: ...xpected_width      def prepare_video_inputs(self, equal_resolution=False, numpify=False, torchify=False):         re...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `expected_height`

Occurrences: 20

Context: ...       for image in image_inputs:                 expected_height, expected_width = self.get_expected_values([image...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `expected_values`

Occurrences: 4

Context: ...lf.pad_size["width"]))          else:             expected_values = []             for image in image_inputs:      ...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `expected_width`

Occurrences: 20

Context: ...in image_inputs:                 expected_height, expected_width = self.get_expected_values([image])              ...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `fast_image_processing_class`

Occurrences: 5

Context: ...eProcessor if is_vision_available() else None     fast_image_processing_class = (         TvpImageProcessorFast if is_vision_av...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...         image_processor = image_processing_class.from_dict(self.image_processor_dict)             self.asser...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `from_numpy`

Occurrences: 2

Context: ...inputs:                     tensor_video = [torch.from_numpy(frame) for frame in video]                     te...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `get_expected_values`

Occurrences: 10

Context: ...    "pad_size": self.pad_size,         }      def get_expected_values(self, image_inputs, batched=False):         """  ...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `image_inputs`

Occurrences: 2

Context: ...ize,         }      def get_expected_values(self, image_inputs, batched=False):         """         This functio...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `image_mean`

Occurrences: 8

Context: ... None,         do_normalize: bool = True,         image_mean: float | list[float] | None = [0.48145466, 0.4578...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `image_processing`

Occurrences: 26

Context: ...g_class in self.image_processor_list:             image_processing = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `image_processing_class`

Occurrences: 18

Context: ...ImageProcessingTestMixin, unittest.TestCase):     image_processing_class = TvpImageProcessor if is_vision_available() else...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...g_class in self.image_processor_list:             image_processor = image_processing_class.from_dict(self.image_pro...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `image_processor_dict`

Occurrences: 10

Context: ...mageProcessingTester(self)      @property     def image_processor_dict(self):         return self.image_processor_tester...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `image_processor_fast`

Occurrences: 2

Context: ...essing_class(**self.image_processor_dict)         image_processor_fast = self.fast_image_processing_class(**self.image_p...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `image_processor_list`

Occurrences: 6

Context: ...self):         for image_processing_class in self.image_processor_list:             image_processing = image_processing_...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `image_processor_slow`

Occurrences: 2

Context: ...ts(equal_resolution=False, torchify=True)         image_processor_slow = self.image_processing_class(**self.image_proces...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `image_processor_tester`

Occurrences: 38

Context: ...setUp(self):         super().setUp()         self.image_processor_tester = TvpImageProcessingTester(self)      @property  ...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `image_std`

Occurrences: 8

Context: ...ne = [0.48145466, 0.4578275, 0.40821073],         image_std: float | list[float] | None = [0.26862954, 0.2613...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...t unittest  import numpy as np  from transformers.image_transforms import PaddingMode from transformers.testing_util...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `input_data_format`

Occurrences: 2

Context: ...       image_std=(1.0, 1.0, 1.0),                 input_data_format="channels_first",             ).pixel_values     ...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `is_torchvision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processi...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `is_vision_available`

Occurrences: 4

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_image_processing_common import Imag...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `longest_edge`

Occurrences: 4

Context: ...ze: bool = True,         size: dict[str, int] = {"longest_edge": 40},         do_center_crop: bool = False,     ...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ... batch_size=2,         min_resolution=40,         max_resolution=80,         num_channels=3,         num_frames=2,...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `mean_atol`

Occurrences: 2

Context: ...)         # Higher max atol for video processing, mean_atol still 5e-3 -> 1e-2         self._assert_slow_fast...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...30258, 0.27577711],         batch_size=2,         min_resolution=40,         max_resolution=80,         num_channe...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `num_channels`

Occurrences: 14

Context: ...resolution=40,         max_resolution=80,         num_channels=3,         num_frames=2,     ):         self.do_r...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `num_frames`

Occurrences: 13

Context: ...ax_resolution=80,         num_channels=3,         num_frames=2,     ):         self.do_resize = do_resize     ...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `numpy`

Occurrences: 9

Context: ...ions under the License.   import unittest  import numpy as np  from transformers.image_transforms import ...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `pad_mode`

Occurrences: 3

Context: ...h": 80},         fill: int | None = None,         pad_mode: PaddingMode | None = None,         do_normalize:...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `pad_size`

Occurrences: 8

Context: ...t = 1 / 255,         do_pad: bool = True,         pad_size: dict[str, int] = {"height": 80, "width": 80},   ...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `pixel_values`

Occurrences: 10

Context: ..._processing(video_inputs[0], return_tensors="pt").pixel_values             self.assertEqual(                 enc...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 2

Context: ...ion         self.num_frames = num_frames      def prepare_image_processor_dict(self):         return {             "image_mean":...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `prepare_video_inputs`

Occurrences: 8

Context: ...rocessing_common import ImageProcessingTestMixin, prepare_video_inputs   if is_torch_available():     import torch  if i...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...addingMode from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `require_vision`

Occurrences: 4

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `rescale_factor`

Occurrences: 3

Context: ...= None,         do_rescale: bool = False,         rescale_factor: int | float = 1 / 255,         do_pad: bool = Tr...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `return_tensors`

Occurrences: 10

Context: ...ncoded_videos = image_processing(video_inputs[0], return_tensors="pt").pixel_values             self.assertEqual( ...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `setUp`

Occurrences: 2

Context: ..._torchvision_available() else None     )      def setUp(self):         super().setUp()         self.image...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `tensor_video`

Occurrences: 4

Context: ...   for video in video_inputs:                     tensor_video = [torch.from_numpy(frame) for frame in video]   ...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `tensor_video_inputs`

Occurrences: 6

Context: ...ays to tensors for fast processor                 tensor_video_inputs = []                 for video in video_inputs:  ...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `test_call_numpy`

Occurrences: 1

Context: ..._width,                 ),             )      def test_call_numpy(self):         # Test numpy with both processors ...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 1

Context: ..._width,                 ],             )      def test_call_numpy_4_channels(self):         # Test numpy with both processors ...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `test_call_pil`

Occurrences: 1

Context: ...ge_processor.size, {"longest_edge": 12})      def test_call_pil(self):         for image_processing_class in self...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `test_call_pytorch`

Occurrences: 1

Context: ....image_processor_tester.num_channels = 3      def test_call_pytorch(self):         # Test PyTorch tensors with both p...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `test_fast_image_processor`

Occurrences: 1

Context: ...if not self.test_slow_image_processor or not self.test_fast_image_processor:             self.skipTest(reason="Skipping slow/...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `test_image_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_image_processing_common import ImageProcessingTestMixin, prepare_video_in...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `test_image_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...e(hasattr(image_processing, "pad_size"))      def test_image_processor_from_dict_with_kwargs(self):         for image_processing_class in self...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `test_image_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_image_processor_dict()      def test_image_processor_properties(self):         for image_processing_class in self...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `test_inputs`

Occurrences: 8

Context: ...video_inputs.append(tensor_video)                 test_inputs = tensor_video_inputs             else:          ...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `test_slow_fast_equivalence`

Occurrences: 2

Context: ...e processors don't handle it well?"     )     def test_slow_fast_equivalence(self):         super().test_slow_fast_equivalence...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `test_slow_fast_equivalence_batched`

Occurrences: 1

Context: ...e processors don't handle it well?"     )     def test_slow_fast_equivalence_batched(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `test_slow_image_processor`

Occurrences: 1

Context: ...st_equivalence_batched(self):         if not self.test_slow_image_processor or not self.test_fast_image_processor:           ...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...e_transforms import PaddingMode from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `torch`

Occurrences: 4

Context: ...ideo_inputs   if is_torch_available():     import torch  if is_vision_available():     from PIL import Im...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ense.   import unittest  import numpy as np  from transformers.image_transforms import PaddingMode from transfor...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `transformers.image_transforms`

Occurrences: 1

Context: ...ense.   import unittest  import numpy as np  from transformers.image_transforms import PaddingMode from transformers.testing_util...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...sformers.image_transforms import PaddingMode from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...ons and # limitations under the License.   import unittest  import numpy as np  from transformers.image_tran...

[View in documentation](test_image_processing_tvp.py_docs.md)

### `video_inputs`

Occurrences: 24

Context: ...           # create random PIL videos             video_inputs = self.image_processor_tester.prepare_video_input...

[View in documentation](test_image_processing_tvp.py_docs.md)

