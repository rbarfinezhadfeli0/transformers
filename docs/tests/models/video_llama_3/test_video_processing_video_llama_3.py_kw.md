# Keywords: test_video_processing_video_llama_3.py

**File**: `tests/models/video_llama_3/test_video_processing_video_llama_3.py`
**Keywords extracted**: 91

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 the HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `IMAGENET_STANDARD_MEAN`

Occurrences: 2

Context: ...numpy as np  from transformers.image_utils import IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_STD from transformers.testing_...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `Image`

Occurrences: 5

Context: ...ch  if is_vision_available():     from PIL import Image      from transformers.image_utils import get_ima...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...video_processor_dict)             # create random PyTorch tensors             video_inputs = self.video_pro...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(VideoProcessingTestMixin, unittest.TestCase):     fast_video_processing_class = VideoLlama3Vi...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...in input video             with self.assertRaises(ValueError):                 encoded_videos = video_processi...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `VideoLlama3VideoProcessingTest`

Occurrences: 1

Context: ...urn videos   @require_torch @require_vision class VideoLlama3VideoProcessingTest(VideoProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `VideoLlama3VideoProcessingTester`

Occurrences: 2

Context: ...sformers import VideoLlama3VideoProcessor   class VideoLlama3VideoProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `VideoLlama3VideoProcessor`

Occurrences: 2

Context: ...ion_available():         from transformers import VideoLlama3VideoProcessor   class VideoLlama3VideoProcessingTester:     def...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `VideoProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_video_processing_common import VideoProcessingTestMixin, prepare_video_inputs   if is_torch_available(): ...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...  class VideoLlama3VideoProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=5,         num_frames=8,         num_channels=3, ...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `batched_metadata`

Occurrences: 2

Context: ...0, "total_num_frames": 8, "fps": 4}]]             batched_metadata = metadata * len(video_inputs)             encode...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...       self.assertTrue(hasattr(video_processing, "center_crop"))         self.assertTrue(hasattr(video_processi...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `channels_last`

Occurrences: 2

Context: ..._tensors="pt",                 input_data_format="channels_last",                 image_mean=0,                 i...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `crop_size`

Occurrences: 8

Context: ...  size=None,         do_center_crop=True,         crop_size=None,         do_normalize=True,         image_me...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `do_center_crop`

Occurrences: 6

Context: ...       do_resize=True,         size=None,         do_center_crop=True,         crop_size=None,         do_normaliz...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `do_convert_rgb`

Occurrences: 6

Context: ...         image_std=IMAGENET_STANDARD_STD,         do_convert_rgb=True,         temporal_patch_size=2,         patc...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...center_crop=True,         crop_size=None,         do_normalize=True,         image_mean=IMAGENET_STANDARD_MEAN, ...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...resolution=30,         max_resolution=80,         do_resize=True,         size=None,         do_center_crop=T...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `do_sample_frames`

Occurrences: 2

Context: ... `num_frames` exists             video_processing.do_sample_frames = False              encoded_videos = video_proce...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `encoded_videos`

Occurrences: 27

Context: ...             # Test not batched input             encoded_videos = video_processing(video_inputs[0], return_tensor...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `encoded_videos_batched`

Occurrences: 7

Context: ...="pt", num_frames=3)[self.input_name]             encoded_videos_batched = video_processing(video_inputs, return_tensors="...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `equal_resolution`

Occurrences: 9

Context: ..., hidden_dim]      def prepare_video_inputs(self, equal_resolution=False, return_tensors="pil"):         videos = pr...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `expected_output_video_shape`

Occurrences: 43

Context: ...erge_size,         }      @require_vision     def expected_output_video_shape(self, videos, num_frames=None):         num_frame...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `expected_output_video_shape_batched`

Occurrences: 6

Context: ...output_video_shape([video_inputs[0]])             expected_output_video_shape_batched = self.video_processor_tester.expected_output_vid...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `fast_video_processing_class`

Occurrences: 2

Context: ...VideoProcessingTestMixin, unittest.TestCase):     fast_video_processing_class = VideoLlama3VideoProcessor if is_torchvision_ava...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ...         video_processor = video_processing_class.from_dict(                 self.video_processor_dict, min_p...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `get_image_size`

Occurrences: 2

Context: ...t Image      from transformers.image_utils import get_image_size     from transformers.models.video_llama_3.video_...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `grid_h`

Occurrences: 2

Context: ...pixels=self.max_pixels,             )             grid_h, grid_w = resized_height // self.patch_size, resi...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `grid_t`

Occurrences: 2

Context: ...m_frames is not None else self.num_frames         grid_t = num_frames // self.temporal_patch_size         ...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `grid_w`

Occurrences: 2

Context: ...elf.max_pixels,             )             grid_h, grid_w = resized_height // self.patch_size, resized_widt...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `hidden_dim`

Occurrences: 2

Context: ... = num_frames // self.temporal_patch_size         hidden_dim = self.num_channels * self.temporal_patch_size * ...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `image_mean`

Occurrences: 8

Context: ...rop_size=None,         do_normalize=True,         image_mean=IMAGENET_STANDARD_MEAN,         image_std=IMAGENE...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `image_std`

Occurrences: 8

Context: ...       image_mean=IMAGENET_STANDARD_MEAN,         image_std=IMAGENET_STANDARD_STD,         do_convert_rgb=Tru...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `image_utils`

Occurrences: 2

Context: ...t unittest  import numpy as np  from transformers.image_utils import IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `input_data_format`

Occurrences: 2

Context: ...             return_tensors="pt",                 input_data_format="channels_last",                 image_mean=0,   ...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `input_name`

Occurrences: 18

Context: ...essing(video_inputs[0], return_tensors="pt")[self.input_name]             expected_output_video_shape = self.v...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  f...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available  from ...test_video_processi...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available  from ...test_video_processing_common import Vide...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `max_pixels`

Occurrences: 11

Context: ...atch_size=14,         min_pixels=20 * 20,         max_pixels=100 * 100 * 8,         merge_size=2,     ):      ...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...um_channels=3,         min_resolution=30,         max_resolution=80,         do_resize=True,         size=None,   ...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `merge_size`

Occurrences: 6

Context: ...0 * 20,         max_pixels=100 * 100 * 8,         merge_size=2,     ):         size = size if size is not None...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `min_pixels`

Occurrences: 11

Context: ...oral_patch_size=2,         patch_size=14,         min_pixels=20 * 20,         max_pixels=100 * 100 * 8,       ...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...    num_frames=8,         num_channels=3,         min_resolution=30,         max_resolution=80,         do_resize=...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `num_channels`

Occurrences: 7

Context: ...      batch_size=5,         num_frames=8,         num_channels=3,         min_resolution=30,         max_resolut...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `num_frames`

Occurrences: 26

Context: ...lf,         parent,         batch_size=5,         num_frames=8,         num_channels=3,         min_resolution...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...tions under the License.  import unittest  import numpy as np  from transformers.image_utils import IMAGE...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `patch_size`

Occurrences: 10

Context: ..._rgb=True,         temporal_patch_size=2,         patch_size=14,         min_pixels=20 * 20,         max_pixel...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `prepare_video_inputs`

Occurrences: 9

Context: ...rocessing_common import VideoProcessingTestMixin, prepare_video_inputs   if is_torch_available():     import torch  if i...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `prepare_video_processor_dict`

Occurrences: 2

Context: ...els         self.merge_size = merge_size      def prepare_video_processor_dict(self):         return {             "do_resize": ...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `prev_num_frames`

Occurrences: 2

Context: ...g_class(**self.video_processor_dict)              prev_num_frames = self.video_processor_tester.num_frames         ...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...ANDARD_STD from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `require_vision`

Occurrences: 3

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `resized_height`

Occurrences: 2

Context: ...height, width = get_image_size(video)             resized_height, resized_width = smart_resize(                 he...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `resized_width`

Occurrences: 2

Context: ...get_image_size(video)             resized_height, resized_width = smart_resize(                 height,          ...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `return_tensors`

Occurrences: 27

Context: ...repare_video_inputs(self, equal_resolution=False, return_tensors="pil"):         videos = prepare_video_inputs(   ...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `seq_len`

Occurrences: 3

Context: ..._size * self.patch_size * self.patch_size         seq_len = 0         for video in videos:             if i...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... if is_torchvision_available() else None      def setUp(self):         super().setUp()         self.video...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `shortest_edge`

Occurrences: 1

Context: ...):         size = size if size is not None else {"shortest_edge": 20}         crop_size = crop_size if crop_size ...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `smart_resize`

Occurrences: 2

Context: ...deo_llama_3.video_processing_video_llama_3 import smart_resize      if is_torchvision_available():         from ...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `temporal_patch_size`

Occurrences: 7

Context: ...TANDARD_STD,         do_convert_rgb=True,         temporal_patch_size=2,         patch_size=14,         min_pixels=20 *...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `test_call_numpy`

Occurrences: 1

Context: ...eos.shape), expected_output_video_shape)      def test_call_numpy(self):         for video_processing_class in self...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 1

Context: ...w, the test needs adjustment fo Qwen2VL")     def test_call_numpy_4_channels(self):         for video_processing_class in self...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `test_call_pil`

Occurrences: 1

Context: ...l(video_processor.max_pixels, 640 * 640)      def test_call_pil(self):         for video_processing_class in self...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `test_call_pytorch`

Occurrences: 1

Context: ...eos.shape), expected_output_video_shape)      def test_call_pytorch(self):         for video_processing_class in self...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `test_call_sample_frames`

Occurrences: 1

Context: ...eos.shape), expected_output_video_shape)      def test_call_sample_frames(self):         for video_processing_class in self...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `test_nested_input`

Occurrences: 1

Context: ...pected_output_video_shape,             )      def test_nested_input(self):         """Tests that the processor can wo...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `test_video_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_video_processing_common import VideoProcessingTestMixin, prepare_video_in...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `test_video_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...ttr(video_processing, "do_convert_rgb"))      def test_video_processor_from_dict_with_kwargs(self):         for video_processing_class in self...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `test_video_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_video_processor_dict()      def test_video_processor_properties(self):         video_processing = self.fast_video...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ARD_MEAN, IMAGENET_STANDARD_STD from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `torch`

Occurrences: 4

Context: ...ideo_inputs   if is_torch_available():     import torch  if is_vision_available():     from PIL import Im...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `total_num_frames`

Occurrences: 1

Context: ...hed)              metadata = [[{"duration": 2.0, "total_num_frames": 8, "fps": 4}]]             batched_metadata = m...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...cense.  import unittest  import numpy as np  from transformers.image_utils import IMAGENET_STANDARD_MEAN, IMAGEN...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `transformers.image_utils`

Occurrences: 2

Context: ...cense.  import unittest  import numpy as np  from transformers.image_utils import IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `transformers.models.video_llama_3.video_processing_video_llama_3`

Occurrences: 1

Context: ...ormers.image_utils import get_image_size     from transformers.models.video_llama_3.video_processing_video_llama_3 import smart_resize      if is_torchvision_availa...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...MAGENET_STANDARD_MEAN, IMAGENET_STANDARD_STD from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ions and # limitations under the License.  import unittest  import numpy as np  from transformers.image_util...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `video_inputs`

Occurrences: 43

Context: ...ng_class(**self.video_processor_dict)             video_inputs = self.video_processor_tester.prepare_video_input...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `video_inputs_nested`

Occurrences: 3

Context: ...             # Test not batched input             video_inputs_nested = [list(video) for video in video_inputs]        ...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `video_metadata`

Occurrences: 2

Context: ...sing(video_inputs[0], return_tensors="pt", fps=3, video_metadata=metadata)[                 self.input_name       ...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `video_processing`

Occurrences: 36

Context: ...ef test_video_processor_properties(self):         video_processing = self.fast_video_processing_class(**self.video_p...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `video_processing_class`

Occurrences: 15

Context: ...rocessor_from_dict_with_kwargs(self):         for video_processing_class in self.video_processor_list:             video_p...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `video_processor`

Occurrences: 9

Context: ...g_class in self.video_processor_list:             video_processor = video_processing_class(**self.video_processor_d...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `video_processor_dict`

Occurrences: 10

Context: ...ideoProcessingTester(self)      @property     def video_processor_dict(self):         return self.video_processor_tester...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `video_processor_list`

Occurrences: 7

Context: ...self):         for video_processing_class in self.video_processor_list:             video_processor = video_processing_c...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

### `video_processor_tester`

Occurrences: 30

Context: ...setUp(self):         super().setUp()         self.video_processor_tester = VideoLlama3VideoProcessingTester(self)      @pr...

[View in documentation](test_video_processing_video_llama_3.py_docs.md)

