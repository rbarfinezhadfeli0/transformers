# Keywords: test_video_processing_videomae.py

**File**: `tests/models/videomae/test_video_processing_videomae.py`
**Keywords extracted**: 64

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `IMAGENET_STANDARD_MEAN`

Occurrences: 2

Context: ...mport Image  from transformers.image_utils import IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_STD from transformers.testing_...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `Image`

Occurrences: 2

Context: ...e.  import unittest  import torch from PIL import Image  from transformers.image_utils import IMAGENET_ST...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ProcessingTest(VideoProcessingTestMixin, unittest.TestCase):     fast_video_processing_class = VideoMAEVideo...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `TorchCodec`

Occurrences: 1

Context: ...  """         Verify that VideoMAEVideoProcessor (TorchCodec-based) produces pixel tensors         numerically...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `VideoMAEImageProcessor`

Occurrences: 4

Context: ...ion_available():         from transformers import VideoMAEImageProcessor, VideoMAEVideoProcessor   class VideoMAEVideoProc...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `VideoMAEVideoProcessingTest`

Occurrences: 1

Context: ..._torch @require_vision @require_torchvision class VideoMAEVideoProcessingTest(VideoProcessingTestMixin, unittest.TestCase):    ...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `VideoMAEVideoProcessingTester`

Occurrences: 2

Context: ...MAEImageProcessor, VideoMAEVideoProcessor   class VideoMAEVideoProcessingTester:     def __init__(         self,         parent, ...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `VideoProcessingTestMixin`

Occurrences: 2

Context: ...able  from ...test_video_processing_common import VideoProcessingTestMixin, prepare_video_inputs   if is_vision_available():...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...or   class VideoMAEVideoProcessingTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ..._pil, return_tensors="pt")          torch.testing.assert_close(             video_out["pixel_values"],          ...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=5,         num_frames=8,         num_channels=3, ...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...       self.assertTrue(hasattr(video_processing, "center_crop"))         self.assertTrue(hasattr(video_processi...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `crop_size`

Occurrences: 10

Context: ...  size=None,         do_center_crop=True,         crop_size=None,         do_rescale=True,         rescale_fa...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `do_center_crop`

Occurrences: 6

Context: ...       do_resize=True,         size=None,         do_center_crop=True,         crop_size=None,         do_rescale=...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `do_convert_rgb`

Occurrences: 6

Context: ...         image_std=IMAGENET_STANDARD_STD,         do_convert_rgb=True,     ):         super().__init__()         s...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `do_normalize`

Occurrences: 6

Context: ...ale=True,         rescale_factor=1 / 255,         do_normalize=True,         image_mean=IMAGENET_STANDARD_MEAN, ...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `do_rescale`

Occurrences: 5

Context: ...center_crop=True,         crop_size=None,         do_rescale=True,         rescale_factor=1 / 255,         do_...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `do_resize`

Occurrences: 6

Context: ...resolution=30,         max_resolution=80,         do_resize=True,         size=None,         do_center_crop=T...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `equal_resolution`

Occurrences: 3

Context: ...size["width"]      def prepare_video_inputs(self, equal_resolution=False, return_tensors="pil"):         videos = pr...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `expected_output_video_shape`

Occurrences: 1

Context: ...ert_rgb": self.do_convert_rgb,         }      def expected_output_video_shape(self, videos):         return self.num_frames, se...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `fast_video_processing_class`

Occurrences: 2

Context: ...VideoProcessingTestMixin, unittest.TestCase):     fast_video_processing_class = VideoMAEVideoProcessor if is_torchvision_availa...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `image_mean`

Occurrences: 6

Context: ...actor=1 / 255,         do_normalize=True,         image_mean=IMAGENET_STANDARD_MEAN,         image_std=IMAGENE...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `image_out`

Occurrences: 2

Context: ...or(video_frames_pil, return_tensors="pt")         image_out = image_processor(video_frames_pil, return_tensor...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...deoProcessor(**self.video_processor_dict)         image_processor = VideoMAEImageProcessor(**self.video_processor_d...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    num_frames=8,         num_channels=3,         image_size=18,         min_resolution=30,         max_resolu...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `image_std`

Occurrences: 6

Context: ...       image_mean=IMAGENET_STANDARD_MEAN,         image_std=IMAGENET_STANDARD_STD,         do_convert_rgb=Tru...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...rt torch from PIL import Image  from transformers.image_utils import IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `input_name`

Occurrences: 1

Context: ...essor if is_torchvision_available() else None     input_name = "pixel_values"      def setUp(self):         su...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...on, require_vision from transformers.utils import is_torchvision_available, is_vision_available  from ...test_video_processi...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ansformers.utils import is_torchvision_available, is_vision_available  from ...test_video_processing_common import Vide...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `max_resolution`

Occurrences: 5

Context: ...image_size=18,         min_resolution=30,         max_resolution=80,         do_resize=True,         size=None,   ...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `min_resolution`

Occurrences: 5

Context: ...   num_channels=3,         image_size=18,         min_resolution=30,         max_resolution=80,         do_resize=...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `model_input_names`

Occurrences: 2

Context: ...       self.assertTrue(hasattr(video_processing, "model_input_names"))         self.assertIn("pixel_values", video_pr...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...      batch_size=5,         num_frames=8,         num_channels=3,         image_size=18,         min_resolution=...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `num_frames`

Occurrences: 6

Context: ...lf,         parent,         batch_size=5,         num_frames=8,         num_channels=3,         image_size=18,...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ...rchvision_available() else None     input_name = "pixel_values"      def setUp(self):         super().setUp()   ...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `prepare_video_inputs`

Occurrences: 4

Context: ...rocessing_common import VideoProcessingTestMixin, prepare_video_inputs   if is_vision_available():     if is_torchvision...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `prepare_video_processor_dict`

Occurrences: 2

Context: ...    self.do_convert_rgb = do_convert_rgb      def prepare_video_processor_dict(self):         return {             "do_resize": ...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...ANDARD_STD from transformers.testing_utils import require_torch, require_torchvision, require_vision from transfo...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `require_torchvision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_torchvision, require_vision from transformers.utils import is...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ..._utils import require_torch, require_torchvision, require_vision from transformers.utils import is_torchvision_ava...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `rescale_factor`

Occurrences: 5

Context: ... crop_size=None,         do_rescale=True,         rescale_factor=1 / 255,         do_normalize=True,         image...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `return_tensors`

Occurrences: 6

Context: ...repare_video_inputs(self, equal_resolution=False, return_tensors="pil"):         videos = prepare_video_inputs(   ...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...lse None     input_name = "pixel_values"      def setUp(self):         super().setUp()         self.video...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `shortest_edge`

Occurrences: 1

Context: ...()         size = size if size is not None else {"shortest_edge": 20}         crop_size = crop_size if crop_size ...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `test_pixel_value_identity`

Occurrences: 1

Context: ...es", video_processing.model_input_names)      def test_pixel_value_identity(self):         """         Verify that VideoMAEVi...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `test_video_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_video_processing_common import VideoProcessingTestMixin, prepare_video_in...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `test_video_processor_properties`

Occurrences: 1

Context: ...or_tester.prepare_video_processor_dict()      def test_video_processor_properties(self):         video_processing = self.fast_video...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ARD_MEAN, IMAGENET_STANDARD_STD from transformers.testing_utils import require_torch, require_torchvision, requir...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `torch`

Occurrences: 2

Context: ...tions under the License.  import unittest  import torch from PIL import Image  from transformers.image_ut...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...nittest  import torch from PIL import Image  from transformers.image_utils import IMAGENET_STANDARD_MEAN, IMAGEN...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...nittest  import torch from PIL import Image  from transformers.image_utils import IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...MAGENET_STANDARD_MEAN, IMAGENET_STANDARD_STD from transformers.testing_utils import require_torch, require_torchvision, requir...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...e_torch, require_torchvision, require_vision from transformers.utils import is_torchvision_available, is_vision_availa...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  import torch from PIL import Image  from transfo...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `video_frames_np`

Occurrences: 2

Context: ...geProcessor(**self.video_processor_dict)          video_frames_np = video[0]         video_frames_pil = [Image.from...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `video_frames_pil`

Occurrences: 3

Context: ...dict)          video_frames_np = video[0]         video_frames_pil = [Image.fromarray(frame.astype("uint8")) for fra...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `video_out`

Occurrences: 2

Context: ...e("uint8")) for frame in video_frames_np]         video_out = video_processor(video_frames_pil, return_tensor...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `video_processing`

Occurrences: 11

Context: ...ef test_video_processor_properties(self):         video_processing = self.fast_video_processing_class(**self.video_p...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `video_processor`

Occurrences: 2

Context: ...prepare_video_inputs(return_tensors="np")         video_processor = VideoMAEVideoProcessor(**self.video_processor_d...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `video_processor_dict`

Occurrences: 4

Context: ...ideoProcessingTester(self)      @property     def video_processor_dict(self):         return self.video_processor_tester...

[View in documentation](test_video_processing_videomae.py_docs.md)

### `video_processor_tester`

Occurrences: 3

Context: ...setUp(self):         super().setUp()         self.video_processor_tester = VideoMAEVideoProcessingTester(self)      @prope...

[View in documentation](test_video_processing_videomae.py_docs.md)

