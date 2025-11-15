# Keywords: test_video_processing_common.py

**File**: `tests/test_video_processing_common.py`
**Keywords extracted**: 114

---

## Keyword Index

### `AutoVideoProcessor`

Occurrences: 2

Context: ...ackaging import version  from transformers import AutoVideoProcessor from transformers.testing_utils import (     chec...

[View in documentation](test_video_processing_common.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_video_processing_common.py_docs.md)

### `Image`

Occurrences: 4

Context: ...ch  if is_vision_available():     from PIL import Image   def prepare_video(num_frames, num_channels, wid...

[View in documentation](test_video_processing_common.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...              encoding.update({"input_ids": torch.LongTensor([[1, 2, 3], [4, 5, 6]])})                 encodin...

[View in documentation](test_video_processing_common.py_docs.md)

### `NumPy`

Occurrences: 1

Context: ...function prepares a video as a list of PIL images/NumPy arrays/PyTorch tensors."""      video = []     fo...

[View in documentation](test_video_processing_common.py_docs.md)

### `PyTorch`

Occurrences: 4

Context: ...ares a video as a list of PIL images/NumPy arrays/PyTorch tensors."""      video = []     for i in range(nu...

[View in documentation](test_video_processing_common.py_docs.md)

### `TemporaryDirectory`

Occurrences: 3

Context: ....video_processor_dict)              with tempfile.TemporaryDirectory() as tmpdirname:                 json_file_path =...

[View in documentation](test_video_processing_common.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...bfloat16)                  with self.assertRaises(TypeError):                     _ = video_processor(video_i...

[View in documentation](test_video_processing_common.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...total duration             with self.assertRaises(ValueError):                 metadata = VideoMetadata(**{"to...

[View in documentation](test_video_processing_common.py_docs.md)

### `VideoMetadata`

Occurrences: 4

Context: ...on_available from transformers.video_utils import VideoMetadata   if is_torch_available():     import torch  if i...

[View in documentation](test_video_processing_common.py_docs.md)

### `VideoProcessingTestMixin`

Occurrences: 1

Context: ...ts.append(video)      return video_inputs   class VideoProcessingTestMixin:     test_cast_dtype = None     fast_video_proces...

[View in documentation](test_video_processing_common.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...urn_tensors="pt"         )          torch.testing.assert_close(             output_eager[self.input_name], outpu...

[View in documentation](test_video_processing_common.py_docs.md)

### `batch_size`

Occurrences: 7

Context: ...     return video   def prepare_video_inputs(     batch_size,     num_frames,     num_channels,     min_resolu...

[View in documentation](test_video_processing_common.py_docs.md)

### `batched_metadata`

Occurrences: 3

Context: ...0, "total_num_frames": 8, "fps": 4}]]             batched_metadata = metadata * len(video_inputs)             encode...

[View in documentation](test_video_processing_common.py_docs.md)

### `catch_warnings`

Occurrences: 1

Context: ...ion method found")                  with warnings.catch_warnings(record=True) as raised_warnings:                 ...

[View in documentation](test_video_processing_common.py_docs.md)

### `channels_last`

Occurrences: 2

Context: ..._tensors="pt",                 input_data_format="channels_last",                 image_mean=0.0,                ...

[View in documentation](test_video_processing_common.py_docs.md)

### `check_json_file_has_correct_format`

Occurrences: 3

Context: ...ssor from transformers.testing_utils import (     check_json_file_has_correct_format,     require_torch,     require_torch_accelerator...

[View in documentation](test_video_processing_common.py_docs.md)

### `copy`

Occurrences: 2

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_video_processing_common.py_docs.md)

### `crop_size`

Occurrences: 3

Context: ...e": 20})         self.assertEqual(video_processor.crop_size, {"height": 18, "width": 18})          video_proc...

[View in documentation](test_video_processing_common.py_docs.md)

### `deepcopy`

Occurrences: 5

Context: ... import tempfile import warnings from copy import deepcopy  import numpy as np import pytest from packaging ...

[View in documentation](test_video_processing_common.py_docs.md)

### `do_convert_rgb`

Occurrences: 2

Context: ...[video_inputs[0]])             if video_processor.do_convert_rgb:                 expected_output_video_shape = li...

[View in documentation](test_video_processing_common.py_docs.md)

### `do_sample_frames`

Occurrences: 4

Context: ...ideo_processor(video_inputs, device=torch_device, do_sample_frames=False, return_tensors="pt")          video_proces...

[View in documentation](test_video_processing_common.py_docs.md)

### `encoded_videos`

Occurrences: 28

Context: ...             # Test not batched input             encoded_videos = video_processing(video_inputs[0], return_tensor...

[View in documentation](test_video_processing_common.py_docs.md)

### `encoded_videos_batched`

Occurrences: 7

Context: ...="pt", num_frames=3)[self.input_name]             encoded_videos_batched = video_processing(video_inputs, return_tensors="...

[View in documentation](test_video_processing_common.py_docs.md)

### `equal_resolution`

Occurrences: 10

Context: ...nels,     min_resolution,     max_resolution,     equal_resolution=False,     return_tensors="pil", ):     """This f...

[View in documentation](test_video_processing_common.py_docs.md)

### `expected_output_video_shape`

Occurrences: 36

Context: ...return_tensors="pt")[self.input_name]             expected_output_video_shape = self.video_processor_tester.expected_output_vid...

[View in documentation](test_video_processing_common.py_docs.md)

### `extra_argument`

Occurrences: 2

Context: ...ays")                     video_processor(inputs, extra_argument=True)                  messages = " ".join([str(w...

[View in documentation](test_video_processing_common.py_docs.md)

### `fast_video_processing_class`

Occurrences: 9

Context: ...ocessingTestMixin:     test_cast_dtype = None     fast_video_processing_class = None     video_processor_list = None     input_...

[View in documentation](test_video_processing_common.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 1

Context: ..._tested = True              # validation done by @filter_out_non_signature_kwargs decorator             if hasattr(video_processor....

[View in documentation](test_video_processing_common.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...ideo_processor = self.fast_video_processing_class.from_dict(self.video_processor_dict)         self.assertEqu...

[View in documentation](test_video_processing_common.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...  video_processor_second = video_processing_class.from_json_file(json_file_path)              self.assertEqual(vid...

[View in documentation](test_video_processing_common.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...  video_processor_second = video_processing_class.from_pretrained(tmpdirname)              self.assertEqual(video_p...

[View in documentation](test_video_processing_common.py_docs.md)

### `image_mean`

Occurrences: 11

Context: ...nput_data_format="channels_last",                 image_mean=0.0,                 image_std=1.0,             )...

[View in documentation](test_video_processing_common.py_docs.md)

### `image_std`

Occurrences: 2

Context: ...,                 image_mean=0.0,                 image_std=1.0,             )[self.input_name]             e...

[View in documentation](test_video_processing_common.py_docs.md)

### `input_data_format`

Occurrences: 2

Context: ...             return_tensors="pt",                 input_data_format="channels_last",                 image_mean=0.0, ...

[View in documentation](test_video_processing_common.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...n_tensors="pt")                 encoding.update({"input_ids": torch.LongTensor([[1, 2, 3], [4, 5, 6]])})     ...

[View in documentation](test_video_processing_common.py_docs.md)

### `input_name`

Occurrences: 30

Context: ..._class = None     video_processor_list = None     input_name = "pixel_values_videos"      def setUp(self):    ...

[View in documentation](test_video_processing_common.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...ions and # limitations under the License.  import inspect import json import os import tempfile import warn...

[View in documentation](test_video_processing_common.py_docs.md)

### `is_tested`

Occurrences: 4

Context: ...deo_processor_preprocess_arguments(self):         is_tested = False          for video_processing_class in se...

[View in documentation](test_video_processing_common.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...   torch_device, ) from transformers.utils import is_torch_available, is_vision_available from transformers.video_util...

[View in documentation](test_video_processing_common.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_vision_available from transformers.video_utils import VideoMetadat...

[View in documentation](test_video_processing_common.py_docs.md)

### `json`

Occurrences: 3

Context: ...tations under the License.  import inspect import json import os import tempfile import warnings from co...

[View in documentation](test_video_processing_common.py_docs.md)

### `json_file_path`

Occurrences: 3

Context: ...mporaryDirectory() as tmpdirname:                 json_file_path = os.path.join(tmpdirname, "video_processor.json"...

[View in documentation](test_video_processing_common.py_docs.md)

### `max_resolution`

Occurrences: 3

Context: ...frames,     num_channels,     min_resolution,     max_resolution,     equal_resolution=False,     return_tensors="...

[View in documentation](test_video_processing_common.py_docs.md)

### `min_resolution`

Occurrences: 2

Context: ...batch_size,     num_frames,     num_channels,     min_resolution,     max_resolution,     equal_resolution=False, ...

[View in documentation](test_video_processing_common.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ... PIL import Image   def prepare_video(num_frames, num_channels, width=10, height=10, return_tensors="pil"):     ...

[View in documentation](test_video_processing_common.py_docs.md)

### `num_frames`

Occurrences: 16

Context: ...():     from PIL import Image   def prepare_video(num_frames, num_channels, width=10, height=10, return_tensor...

[View in documentation](test_video_processing_common.py_docs.md)

### `numpy`

Occurrences: 4

Context: ...import warnings from copy import deepcopy  import numpy as np import pytest from packaging import version...

[View in documentation](test_video_processing_common.py_docs.md)

### `output_compiled`

Occurrences: 2

Context: ...(video_processor, mode="reduce-overhead")         output_compiled = video_processor(             video_inputs, devi...

[View in documentation](test_video_processing_common.py_docs.md)

### `output_eager`

Occurrences: 2

Context: ...essing_class(**self.video_processor_dict)         output_eager = video_processor(video_inputs, device=torch_devi...

[View in documentation](test_video_processing_common.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...t deepcopy  import numpy as np import pytest from packaging import version  from transformers import AutoVide...

[View in documentation](test_video_processing_common.py_docs.md)

### `pixel_values_videos`

Occurrences: 1

Context: ...    video_processor_list = None     input_name = "pixel_values_videos"      def setUp(self):         video_processor_li...

[View in documentation](test_video_processing_common.py_docs.md)

### `prepare_video`

Occurrences: 2

Context: ...sion_available():     from PIL import Image   def prepare_video(num_frames, num_channels, width=10, height=10, re...

[View in documentation](test_video_processing_common.py_docs.md)

### `prepare_video_inputs`

Occurrences: 13

Context: ...  video = np.array(video)      return video   def prepare_video_inputs(     batch_size,     num_frames,     num_channels...

[View in documentation](test_video_processing_common.py_docs.md)

### `preprocess_parameter_names`

Occurrences: 4

Context: ...r(video_processor, "preprocess"):                 preprocess_parameter_names = inspect.getfullargspec(video_processor.preproce...

[View in documentation](test_video_processing_common.py_docs.md)

### `prev_num_frames`

Occurrences: 2

Context: ...g_class(**self.video_processor_dict)              prev_num_frames = self.video_processor_tester.num_frames         ...

[View in documentation](test_video_processing_common.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...m copy import deepcopy  import numpy as np import pytest from packaging import version  from transformers ...

[View in documentation](test_video_processing_common.py_docs.md)

### `raised_warnings`

Occurrences: 3

Context: ...     with warnings.catch_warnings(record=True) as raised_warnings:                     warnings.simplefilter("alway...

[View in documentation](test_video_processing_common.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...ort (     check_json_file_has_correct_format,     require_torch,     require_torch_accelerator,     require_visio...

[View in documentation](test_video_processing_common.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...n_file_has_correct_format,     require_torch,     require_torch_accelerator,     require_vision,     slow,     torch_device, ...

[View in documentation](test_video_processing_common.py_docs.md)

### `require_vision`

Occurrences: 3

Context: ...require_torch,     require_torch_accelerator,     require_vision,     slow,     torch_device, ) from transformers....

[View in documentation](test_video_processing_common.py_docs.md)

### `return_tensors`

Occurrences: 42

Context: ...eo(num_frames, num_channels, width=10, height=10, return_tensors="pil"):     """This function prepares a video as ...

[View in documentation](test_video_processing_common.py_docs.md)

### `sample_frames`

Occurrences: 1

Context: ...num_frames": 8})                 video_processing.sample_frames(metadata=metadata, fps=3)              metadata =...

[View in documentation](test_video_processing_common.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...               saved_file = video_processor_first.save_pretrained(tmpdirname)[0]                 check_json_file_ha...

[View in documentation](test_video_processing_common.py_docs.md)

### `saved_file`

Occurrences: 4

Context: ...mporaryDirectory() as tmpdirname:                 saved_file = video_processor_first.save_pretrained(tmpdirnam...

[View in documentation](test_video_processing_common.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...e     input_name = "pixel_values_videos"      def setUp(self):         video_processor_list = []         ...

[View in documentation](test_video_processing_common.py_docs.md)

### `shortest_edge`

Occurrences: 2

Context: ...         self.assertEqual(video_processor.size, {"shortest_edge": 20})         self.assertEqual(video_processor.c...

[View in documentation](test_video_processing_common.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...nse.  import inspect import json import os import tempfile import warnings from copy import deepcopy  import...

[View in documentation](test_video_processing_common.py_docs.md)

### `test_call_numpy`

Occurrences: 1

Context: ...pected_output_video_shape)             )      def test_call_numpy(self):         for video_processing_class in self...

[View in documentation](test_video_processing_common.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 1

Context: ...ected_output_video_shape),             )      def test_call_numpy_4_channels(self):         for video_processing_class in self...

[View in documentation](test_video_processing_common.py_docs.md)

### `test_call_pil`

Occurrences: 1

Context: ...al(encoding.input_ids.dtype, torch.long)      def test_call_pil(self):         for video_processing_class in self...

[View in documentation](test_video_processing_common.py_docs.md)

### `test_call_pytorch`

Occurrences: 1

Context: ...pected_output_video_shape)             )      def test_call_pytorch(self):         for video_processing_class in self...

[View in documentation](test_video_processing_common.py_docs.md)

### `test_call_sample_frames`

Occurrences: 1

Context: ...ected_output_video_shape),             )      def test_call_sample_frames(self):         for video_processing_class in self...

[View in documentation](test_video_processing_common.py_docs.md)

### `test_can_compile_fast_video_processor`

Occurrences: 1

Context: ...ision     @pytest.mark.torch_compile_test     def test_can_compile_fast_video_processor(self):         if self.fast_video_processing_clas...

[View in documentation](test_video_processing_common.py_docs.md)

### `test_cast_dtype`

Occurrences: 2

Context: ...ideo_inputs   class VideoProcessingTestMixin:     test_cast_dtype = None     fast_video_processing_class = None    ...

[View in documentation](test_video_processing_common.py_docs.md)

### `test_cast_dtype_device`

Occurrences: 1

Context: ...)      @require_torch     @require_vision     def test_cast_dtype_device(self):         for video_processing_class in self...

[View in documentation](test_video_processing_common.py_docs.md)

### `test_init_without_params`

Occurrences: 1

Context: ...dict(), video_processor_first.to_dict())      def test_init_without_params(self):         for video_processing_class in self...

[View in documentation](test_video_processing_common.py_docs.md)

### `test_nested_input`

Occurrences: 1

Context: ...ssor_tester.num_frames = prev_num_frames      def test_nested_input(self):         """Tests that the processor can wo...

[View in documentation](test_video_processing_common.py_docs.md)

### `test_override_instance_attributes_does_not_affect_other_instances`

Occurrences: 1

Context: ...lidation found for `preprocess` method")      def test_override_instance_attributes_does_not_affect_other_instances(self):         if self.fast_video_processing_clas...

[View in documentation](test_video_processing_common.py_docs.md)

### `test_video_processor_from_and_save_pretrained`

Occurrences: 1

Context: ....crop_size, {"height": 84, "width": 84})      def test_video_processor_from_and_save_pretrained(self):         for video_processing_class in self...

[View in documentation](test_video_processing_common.py_docs.md)

### `test_video_processor_from_dict_with_kwargs`

Occurrences: 1

Context: ...dict(), video_processor_first.to_dict())      def test_video_processor_from_dict_with_kwargs(self):         video_processor = self.fast_video_...

[View in documentation](test_video_processing_common.py_docs.md)

### `test_video_processor_preprocess_arguments`

Occurrences: 1

Context: ...pected_output_video_shape)             )      def test_video_processor_preprocess_arguments(self):         is_tested = False          for vid...

[View in documentation](test_video_processing_common.py_docs.md)

### `test_video_processor_save_load_with_autovideoprocessor`

Occurrences: 1

Context: ...dict(), video_processor_first.to_dict())      def test_video_processor_save_load_with_autovideoprocessor(self):         for video_processing_class in self...

[View in documentation](test_video_processing_common.py_docs.md)

### `test_video_processor_to_json_file`

Occurrences: 1

Context: ...       self.assertEqual(obj[key], value)      def test_video_processor_to_json_file(self):         for video_processing_class in self...

[View in documentation](test_video_processing_common.py_docs.md)

### `test_video_processor_to_json_string`

Occurrences: 1

Context: ...eo_processor_list = video_processor_list      def test_video_processor_to_json_string(self):         for video_processing_class in self...

[View in documentation](test_video_processing_common.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rmers import AutoVideoProcessor from transformers.testing_utils import (     check_json_file_has_correct_format, ...

[View in documentation](test_video_processing_common.py_docs.md)

### `to_dict`

Occurrences: 6

Context: ...          self.assertEqual(video_processor_second.to_dict(), video_processor_first.to_dict())      def test...

[View in documentation](test_video_processing_common.py_docs.md)

### `to_json_file`

Occurrences: 1

Context: ...ssor.json")                 video_processor_first.to_json_file(json_file_path)                 video_processor_s...

[View in documentation](test_video_processing_common.py_docs.md)

### `to_json_string`

Occurrences: 1

Context: ...ict)             obj = json.loads(video_processor.to_json_string())             for key, value in self.video_proce...

[View in documentation](test_video_processing_common.py_docs.md)

### `torch`

Occurrences: 28

Context: ...deoMetadata   if is_torch_available():     import torch  if is_vision_available():     from PIL import Im...

[View in documentation](test_video_processing_common.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ..._accelerator     @require_vision     @pytest.mark.torch_compile_test     def test_can_compile_fast_video_processor(sel...

[View in documentation](test_video_processing_common.py_docs.md)

### `torch_device`

Occurrences: 3

Context: ...ch_accelerator,     require_vision,     slow,     torch_device, ) from transformers.utils import is_torch_availa...

[View in documentation](test_video_processing_common.py_docs.md)

### `total`

Occurrences: 1

Context: ... requires metadata to infer number of frames from total duration             with self.assertRaises(Value...

[View in documentation](test_video_processing_common.py_docs.md)

### `total_num_frames`

Occurrences: 3

Context: ...or):                 metadata = VideoMetadata(**{"total_num_frames": 8})                 video_processing.sample_fra...

[View in documentation](test_video_processing_common.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...import pytest from packaging import version  from transformers import AutoVideoProcessor from transformers.testi...

[View in documentation](test_video_processing_common.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... from transformers import AutoVideoProcessor from transformers.testing_utils import (     check_json_file_has_correct_format, ...

[View in documentation](test_video_processing_common.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...equire_vision,     slow,     torch_device, ) from transformers.utils import is_torch_available, is_vision_available fr...

[View in documentation](test_video_processing_common.py_docs.md)

### `transformers.video_utils`

Occurrences: 1

Context: ...port is_torch_available, is_vision_available from transformers.video_utils import VideoMetadata   if is_torch_available():  ...

[View in documentation](test_video_processing_common.py_docs.md)

### `use_fast`

Occurrences: 3

Context: ...e_has_correct_format(saved_file)                  use_fast = video_processing_class.__name__.endswith("Fast"...

[View in documentation](test_video_processing_common.py_docs.md)

### `valid_processor_keys`

Occurrences: 3

Context: ...preprocess_parameter_names.sort()                 valid_processor_keys = video_processor._valid_processor_keys          ...

[View in documentation](test_video_processing_common.py_docs.md)

### `version`

Occurrences: 3

Context: ...t numpy as np import pytest from packaging import version  from transformers import AutoVideoProcessor from...

[View in documentation](test_video_processing_common.py_docs.md)

### `video_inputs`

Occurrences: 54

Context: ...s are of the same resolution or not.     """      video_inputs = []     for i in range(batch_size):         if e...

[View in documentation](test_video_processing_common.py_docs.md)

### `video_metadata`

Occurrences: 3

Context: ...sing(video_inputs[0], return_tensors="pt", fps=3, video_metadata=metadata)[                 self.input_name       ...

[View in documentation](test_video_processing_common.py_docs.md)

### `video_processing`

Occurrences: 29

Context: ...lf.video_processor_list:             # Initialize video_processing             video_processing = video_processing_c...

[View in documentation](test_video_processing_common.py_docs.md)

### `video_processing_class`

Occurrences: 32

Context: ...video_processor_to_json_string(self):         for video_processing_class in self.video_processor_list:             video_p...

[View in documentation](test_video_processing_common.py_docs.md)

### `video_processor`

Occurrences: 35

Context: ...g_class in self.video_processor_list:             video_processor = video_processing_class(**self.video_processor_d...

[View in documentation](test_video_processing_common.py_docs.md)

### `video_processor_1`

Occurrences: 12

Context: ..._class = self.fast_video_processing_class         video_processor_1 = video_processing_class()         video_processo...

[View in documentation](test_video_processing_common.py_docs.md)

### `video_processor_dict`

Occurrences: 16

Context: ...  video_processor = video_processing_class(**self.video_processor_dict)             obj = json.loads(video_processor.to_...

[View in documentation](test_video_processing_common.py_docs.md)

### `video_processor_first`

Occurrences: 9

Context: ...g_class in self.video_processor_list:             video_processor_first = video_processing_class(**self.video_processor_d...

[View in documentation](test_video_processing_common.py_docs.md)

### `video_processor_list`

Occurrences: 18

Context: ...= None     fast_video_processing_class = None     video_processor_list = None     input_name = "pixel_values_videos"    ...

[View in documentation](test_video_processing_common.py_docs.md)

### `video_processor_second`

Occurrences: 6

Context: ...irst.to_json_file(json_file_path)                 video_processor_second = video_processing_class.from_json_file(json_file...

[View in documentation](test_video_processing_common.py_docs.md)

### `video_processor_tester`

Occurrences: 31

Context: ...orch.compiler.reset()         video_inputs = self.video_processor_tester.prepare_video_inputs(equal_resolution=False, retu...

[View in documentation](test_video_processing_common.py_docs.md)

### `video_utils`

Occurrences: 1

Context: ..._available, is_vision_available from transformers.video_utils import VideoMetadata   if is_torch_available():  ...

[View in documentation](test_video_processing_common.py_docs.md)

### `warnings`

Occurrences: 3

Context: ...pect import json import os import tempfile import warnings from copy import deepcopy  import numpy as np imp...

[View in documentation](test_video_processing_common.py_docs.md)

