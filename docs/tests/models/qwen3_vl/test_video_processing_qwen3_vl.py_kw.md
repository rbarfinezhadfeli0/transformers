# Keywords: test_video_processing_qwen3_vl.py

**File**: `tests/models/qwen3_vl/test_video_processing_qwen3_vl.py`
**Keywords extracted**: 90

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `IMAGENET_STANDARD_MEAN`

Occurrences: 2

Context: ...numpy as np  from transformers.image_utils import IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_STD from transformers.testing_...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `Image`

Occurrences: 5

Context: ...ts   if is_torch_available():     from PIL import Image  if is_vision_available() and is_torchvision_avai...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `Qwen3VLVideoProcessingTest`

Occurrences: 1

Context: ...urn videos   @require_torch @require_vision class Qwen3VLVideoProcessingTest(VideoProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `Qwen3VLVideoProcessingTester`

Occurrences: 2

Context: ...o_processing_qwen3_vl import smart_resize   class Qwen3VLVideoProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `Qwen3VLVideoProcessor`

Occurrences: 2

Context: ...hvision_available():     from transformers import Qwen3VLVideoProcessor     from transformers.models.qwen3_vl.video_proce...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(VideoProcessingTestMixin, unittest.TestCase):     fast_video_processing_class = Qwen3VLVideoP...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `VideoProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_video_processing_common import VideoProcessingTestMixin, prepare_video_inputs   if is_torch_available(): ...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ize   class Qwen3VLVideoProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=5,         num_frames=8,         num_channels=3, ...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `batched_metadata`

Occurrences: 2

Context: ...[[{"total_num_frames": 8, "fps": 4}]]             batched_metadata = metadata * len(video_inputs)              encod...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `channels_last`

Occurrences: 2

Context: ..._tensors="pt",                 input_data_format="channels_last",                 image_mean=(0.0, 0.0, 0.0, 0.0)...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `do_convert_rgb`

Occurrences: 5

Context: ...         image_std=IMAGENET_STANDARD_STD,         do_convert_rgb=True,     ):         size = size if size is not N...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `do_normalize`

Occurrences: 5

Context: ...       do_resize=True,         size=None,         do_normalize=True,         image_mean=IMAGENET_STANDARD_MEAN, ...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `do_resize`

Occurrences: 5

Context: ...     patch_size=16,         merge_size=2,         do_resize=True,         size=None,         do_normalize=Tru...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `do_sample_frames`

Occurrences: 2

Context: ...o_convert_rgb": self.do_convert_rgb,             "do_sample_frames": True,         }      def prepare_video_metadata...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `encoded_videos`

Occurrences: 25

Context: ....prepare_video_metadata(video_inputs)             encoded_videos = video_processing(                 video_inputs[...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `encoded_videos_batched`

Occurrences: 3

Context: ...        self.input_name             ]             encoded_videos_batched = video_processing(                 video_inputs,...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `equal_resolution`

Occurrences: 9

Context: ..., hidden_dim]      def prepare_video_inputs(self, equal_resolution=False, return_tensors="pil"):         videos = pr...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `expected_output_video_shape`

Occurrences: 31

Context: ...(metadata)         return video_metadata      def expected_output_video_shape(self, videos):         grid_t = self.num_frames /...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `fast_video_processing_class`

Occurrences: 3

Context: ...VideoProcessingTestMixin, unittest.TestCase):     fast_video_processing_class = Qwen3VLVideoProcessor if is_torchvision_availab...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...ideo_processor = self.fast_video_processing_class.from_dict(self.video_processor_dict)         self.assertEqu...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `grid_h`

Occurrences: 2

Context: ...f.size["longest_edge"],             )             grid_h, grid_w = resized_height // self.patch_size, resi...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `grid_t`

Occurrences: 2

Context: ...xpected_output_video_shape(self, videos):         grid_t = self.num_frames // self.temporal_patch_size    ...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `grid_w`

Occurrences: 2

Context: ...longest_edge"],             )             grid_h, grid_w = resized_height // self.patch_size, resized_widt...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `hidden_dim`

Occurrences: 2

Context: ...lf.num_frames // self.temporal_patch_size         hidden_dim = self.num_channels * self.temporal_patch_size * ...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `image_mean`

Occurrences: 7

Context: ...    size=None,         do_normalize=True,         image_mean=IMAGENET_STANDARD_MEAN,         image_std=IMAGENE...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `image_std`

Occurrences: 7

Context: ...       image_mean=IMAGENET_STANDARD_MEAN,         image_std=IMAGENET_STANDARD_STD,         do_convert_rgb=Tru...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...t unittest  import numpy as np  from transformers.image_utils import IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `input_data_format`

Occurrences: 2

Context: ...             return_tensors="pt",                 input_data_format="channels_last",                 image_mean=(0.0,...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `input_name`

Occurrences: 14

Context: ...essor if is_torchvision_available() else None     input_name = "pixel_values_videos"      def setUp(self):    ...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_video_processi...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_video_processing_common import Vide...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `longest_edge`

Occurrences: 6

Context: ...):         size = size if size is not None else {"longest_edge": 20, "shortest_edge": 10}         self.parent = ...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `max_pixels`

Occurrences: 1

Context: ...ixels=self.size["shortest_edge"],                 max_pixels=self.size["longest_edge"],             )         ...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `max_resolution`

Occurrences: 8

Context: ...um_channels=3,         min_resolution=32,         max_resolution=80,         temporal_patch_size=2,         patch_...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `merge_size`

Occurrences: 4

Context: ...oral_patch_size=2,         patch_size=16,         merge_size=2,         do_resize=True,         size=None,    ...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `min_pixels`

Occurrences: 1

Context: ...elf.patch_size * self.merge_size,                 min_pixels=self.size["shortest_edge"],                 max_p...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `min_resolution`

Occurrences: 12

Context: ...    num_frames=8,         num_channels=3,         min_resolution=32,         max_resolution=80,         temporal_p...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `num_channels`

Occurrences: 7

Context: ...      batch_size=5,         num_frames=8,         num_channels=3,         min_resolution=32,         max_resolut...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `num_frames`

Occurrences: 18

Context: ...lf,         parent,         batch_size=5,         num_frames=8,         num_channels=3,         min_resolution...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...tions under the License.  import unittest  import numpy as np  from transformers.image_utils import IMAGE...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `patch_size`

Occurrences: 8

Context: ...lution=80,         temporal_patch_size=2,         patch_size=16,         merge_size=2,         do_resize=True,...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `pixel_values_videos`

Occurrences: 1

Context: ...rchvision_available() else None     input_name = "pixel_values_videos"      def setUp(self):         super().setUp()   ...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `prepare_video_inputs`

Occurrences: 9

Context: ...rocessing_common import VideoProcessingTestMixin, prepare_video_inputs   if is_torch_available():     from PIL import Im...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `prepare_video_metadata`

Occurrences: 5

Context: ...     "do_sample_frames": True,         }      def prepare_video_metadata(self, videos):         video_metadata = []       ...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `prepare_video_processor_dict`

Occurrences: 2

Context: ...ize         self.merge_size = merge_size      def prepare_video_processor_dict(self):         return {             "do_resize": ...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `prev_max_resolution`

Occurrences: 3

Context: ...essor_tester, "min_resolution", None)             prev_max_resolution = getattr(self.video_processor_tester, "max_resol...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `prev_min_resolution`

Occurrences: 3

Context: ...video_processor_tester.num_frames = 8             prev_min_resolution = getattr(self.video_processor_tester, "min_resol...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `prev_num_frames`

Occurrences: 2

Context: ...essing_class(**video_processor_dict)              prev_num_frames = self.video_processor_tester.num_frames         ...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...ANDARD_STD from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `resized_height`

Occurrences: 2

Context: ....min_resolution, self.min_resolution              resized_height, resized_width = smart_resize(                 t,...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `resized_width`

Occurrences: 2

Context: ... self.min_resolution              resized_height, resized_width = smart_resize(                 t,               ...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `return_tensors`

Occurrences: 22

Context: ...repare_video_inputs(self, equal_resolution=False, return_tensors="pil"):         videos = prepare_video_inputs(   ...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `seq_len`

Occurrences: 3

Context: ..._size * self.patch_size * self.patch_size         seq_len = 0         for video in videos:             if i...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...e     input_name = "pixel_values_videos"      def setUp(self):         super().setUp()         self.video...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `shortest_edge`

Occurrences: 6

Context: ...ze if size is not None else {"longest_edge": 20, "shortest_edge": 10}         self.parent = parent         self.b...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `smart_resize`

Occurrences: 2

Context: ....models.qwen3_vl.video_processing_qwen3_vl import smart_resize   class Qwen3VLVideoProcessingTester:     def __i...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `temporal_patch_size`

Occurrences: 9

Context: ...resolution=32,         max_resolution=80,         temporal_patch_size=2,         patch_size=16,         merge_size=2,  ...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `test_call_numpy`

Occurrences: 1

Context: ...eos.shape), expected_output_video_shape)      def test_call_numpy(self):         for video_processing_class in self...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 1

Context: ..., the test needs adjustment for Qwen3VL")     def test_call_numpy_4_channels(self):         for video_processing_class in self...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `test_call_pil`

Occurrences: 1

Context: ...longest_edge": 42, "shortest_edge": 42})      def test_call_pil(self):         for video_processing_class in self...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `test_call_pytorch`

Occurrences: 1

Context: ...eos.shape), expected_output_video_shape)      def test_call_pytorch(self):         for video_processing_class in self...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `test_call_sample_frames`

Occurrences: 1

Context: ...eos.shape), expected_output_video_shape)      def test_call_sample_frames(self):         for video_processing_class in self...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `test_nested_input`

Occurrences: 1

Context: ...eos.shape), expected_output_video_shape)      def test_nested_input(self):         """Tests that the processor can wo...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `test_num_frames_equal_temporal_patch_size_plus_two`

Occurrences: 1

Context: ...ter.max_resolution = prev_max_resolution      def test_num_frames_equal_temporal_patch_size_plus_two(self):         for video_processing_class in self...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `test_video_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_video_processing_common import VideoProcessingTestMixin, prepare_video_in...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `test_video_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...or_tester.prepare_video_processor_dict()      def test_video_processor_from_dict_with_kwargs(self):         video_processor = self.fast_video_...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ARD_MEAN, IMAGENET_STANDARD_STD from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `total_num_frames`

Occurrences: 2

Context: ...     "duration": num_frames / 2,                 "total_num_frames": num_frames,             }             video_met...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...cense.  import unittest  import numpy as np  from transformers.image_utils import IMAGENET_STANDARD_MEAN, IMAGEN...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...cense.  import unittest  import numpy as np  from transformers.image_utils import IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `transformers.models.qwen3_vl.video_processing_qwen3_vl`

Occurrences: 1

Context: ...ransformers import Qwen3VLVideoProcessor     from transformers.models.qwen3_vl.video_processing_qwen3_vl import smart_resize   class Qwen3VLVideoProcessin...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...MAGENET_STANDARD_MEAN, IMAGENET_STANDARD_STD from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ions and # limitations under the License.  import unittest  import numpy as np  from transformers.image_util...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `video_grid_thw`

Occurrences: 3

Context: ... temporal_patch_size * 3 * 16 * 16])              video_grid_thw = video_processed["video_grid_thw"]             s...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `video_inputs`

Occurrences: 35

Context: ...ng_class(**self.video_processor_dict)             video_inputs = self.video_processor_tester.prepare_video_input...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `video_inputs_nested`

Occurrences: 3

Context: ...e, return_tensors="np"             )              video_inputs_nested = [list(video) for video in video_inputs]        ...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `video_metadata`

Occurrences: 25

Context: ...def prepare_video_metadata(self, videos):         video_metadata = []         for video in videos:             if ...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `video_processed`

Occurrences: 3

Context: ... dtype=np.uint8)) for _ in range(n)]              video_processed = video_processing(video_inputs, return_tensors="...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `video_processing`

Occurrences: 18

Context: ...g_class in self.video_processor_list:             video_processing = video_processing_class(**self.video_processor_d...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `video_processing_class`

Occurrences: 14

Context: ...": 42})      def test_call_pil(self):         for video_processing_class in self.video_processor_list:             video_p...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `video_processor`

Occurrences: 7

Context: ...eo_processor_from_dict_with_kwargs(self):         video_processor = self.fast_video_processing_class.from_dict(self...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `video_processor_dict`

Occurrences: 17

Context: ...ideoProcessingTester(self)      @property     def video_processor_dict(self):         return self.video_processor_tester...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `video_processor_list`

Occurrences: 7

Context: ...self):         for video_processing_class in self.video_processor_list:             video_processing = video_processing_...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

### `video_processor_tester`

Occurrences: 32

Context: ...setUp(self):         super().setUp()         self.video_processor_tester = Qwen3VLVideoProcessingTester(self)      @proper...

[View in documentation](test_video_processing_qwen3_vl.py_docs.md)

