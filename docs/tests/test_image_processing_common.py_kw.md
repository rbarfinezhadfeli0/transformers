# Keywords: test_image_processing_common.py

**File**: `tests/test_image_processing_common.py`
**Keywords extracted**: 190

---

## Keyword Index

### `AnnotationFormat`

Occurrences: 3

Context: ...BatchFeature from transformers.image_utils import AnnotationFormat, AnnotionFormat from transformers.models.auto.ima...

[View in documentation](test_image_processing_common.py_docs.md)

### `AnnotationFormatTestMixin`

Occurrences: 1

Context: ...corresponding fast processor.",         )   class AnnotationFormatTestMixin:     # this mixin adds a test to assert that usag...

[View in documentation](test_image_processing_common.py_docs.md)

### `AnnotionFormat`

Occurrences: 4

Context: ...transformers.image_utils import AnnotationFormat, AnnotionFormat from transformers.models.auto.image_processing_au...

[View in documentation](test_image_processing_common.py_docs.md)

### `AutoImageProcessor`

Occurrences: 5

Context: ...ackaging import version  from transformers import AutoImageProcessor, BatchFeature from transformers.image_utils impor...

[View in documentation](test_image_processing_common.py_docs.md)

### `BaseImageProcessorFast`

Occurrences: 2

Context: ...m transformers.image_processing_utils_fast import BaseImageProcessorFast   if is_torch_available():     import torch  if i...

[View in documentation](test_image_processing_common.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...ion  from transformers import AutoImageProcessor, BatchFeature from transformers.image_utils import AnnotationFo...

[View in documentation](test_image_processing_common.py_docs.md)

### `BatchFeatures`

Occurrences: 1

Context: ...ssors and compare                 # the resulting BatchFeatures                 first_encoding = image_processor_...

[View in documentation](test_image_processing_common.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_image_processing_common.py_docs.md)

### `IMAGE_PROCESSOR_MAPPING_NAMES`

Occurrences: 3

Context: ...sformers.models.auto.image_processing_auto import IMAGE_PROCESSOR_MAPPING_NAMES from transformers.testing_utils import (     chec...

[View in documentation](test_image_processing_common.py_docs.md)

### `Image`

Occurrences: 8

Context: ...ch  if is_vision_available():     from PIL import Image   def prepare_image_inputs(     batch_size,     m...

[View in documentation](test_image_processing_common.py_docs.md)

### `ImageProcessingTestMixin`

Occurrences: 1

Context: ...ts.append(video)      return video_inputs   class ImageProcessingTestMixin:     test_cast_dtype = None     image_processing_...

[View in documentation](test_image_processing_common.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...              encoding.update({"input_ids": torch.LongTensor([[1, 2, 3], [4, 5, 6]])})                 encodin...

[View in documentation](test_image_processing_common.py_docs.md)

### `NumPy`

Occurrences: 1

Context: ...function prepares a video as a list of PIL images/NumPy arrays/PyTorch tensors."""      video = []     fo...

[View in documentation](test_image_processing_common.py_docs.md)

### `PyTorch`

Occurrences: 7

Context: ...s if one specifies numpify=True,     or a list of PyTorch tensors if one specifies torchify=True.      One ...

[View in documentation](test_image_processing_common.py_docs.md)

### `TemporaryDirectory`

Occurrences: 8

Context: ....image_processor_dict)              with tempfile.TemporaryDirectory() as tmpdirname:                 json_file_path =...

[View in documentation](test_image_processing_common.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...bfloat16)                  with self.assertRaises(TypeError):                     _ = image_processor(image_i...

[View in documentation](test_image_processing_common.py_docs.md)

### `_assert_slow_fast_tensors_equivalence`

Occurrences: 4

Context: ...ge_processor_list = image_processor_list      def _assert_slow_fast_tensors_equivalence(self, slow_tensor, fast_tensor, atol=1e-1, rtol=1...

[View in documentation](test_image_processing_common.py_docs.md)

### `_compare`

Occurrences: 4

Context: ...ANOPTIC, panoptic_params),         ]          def _compare(a, b) -> None:             if isinstance(a, (dict...

[View in documentation](test_image_processing_common.py_docs.md)

### `_is_old_model_by_commit_date`

Occurrences: 2

Context: ..."No image processing class defined")          def _is_old_model_by_commit_date(model_type, date_cutoff=(2025, 9, 1)):           ...

[View in documentation](test_image_processing_common.py_docs.md)

### `all_times`

Occurrences: 3

Context: ...processor(image, return_tensors="pt")             all_times = []             for _ in range(10):             ...

[View in documentation](test_image_processing_common.py_docs.md)

### `annotation_format`

Occurrences: 3

Context: ...              self.assertEqual(a, b)          for annotation_format, params in test_cases:             with self.subT...

[View in documentation](test_image_processing_common.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...rtol=1e-3, mean_atol=5e-3):         torch.testing.assert_close(slow_tensor, fast_tensor, atol=atol, rtol=rtol)  ...

[View in documentation](test_image_processing_common.py_docs.md)

### `avg_time`

Occurrences: 2

Context: ...ake the average of the fastest 3 runs             avg_time = sum(sorted(all_times[:3])) / 3.0             re...

[View in documentation](test_image_processing_common.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ... PIL import Image   def prepare_image_inputs(     batch_size,     min_resolution,     max_resolution,     num_...

[View in documentation](test_image_processing_common.py_docs.md)

### `capture_output`

Occurrences: 1

Context: ...e=iso", slow_processor_file],                     capture_output=True,                     text=True,             ...

[View in documentation](test_image_processing_common.py_docs.md)

### `catch_warnings`

Occurrences: 1

Context: ...ion method found")                  with warnings.catch_warnings(record=True) as raised_warnings:                 ...

[View in documentation](test_image_processing_common.py_docs.md)

### `channels_last`

Occurrences: 2

Context: ..._tensors="pt",                 input_data_format="channels_last",                 image_mean=[0.0, 0.0, 0.0, 0.0]...

[View in documentation](test_image_processing_common.py_docs.md)

### `check_json_file_has_correct_format`

Occurrences: 3

Context: ...AMES from transformers.testing_utils import (     check_json_file_has_correct_format,     require_torch,     require_torch_accelerator...

[View in documentation](test_image_processing_common.py_docs.md)

### `coco_annotations`

Occurrences: 1

Context: ...les" / "COCO"          with open(fixtures_path / "coco_annotations.txt") as f:             detection_target = json.l...

[View in documentation](test_image_processing_common.py_docs.md)

### `coco_detection`

Occurrences: 1

Context: ...,         }          test_cases = [             ("coco_detection", detection_params),             ("coco_panoptic"...

[View in documentation](test_image_processing_common.py_docs.md)

### `coco_panoptic`

Occurrences: 2

Context: ...       masks_path = pathlib.Path(fixtures_path / "coco_panoptic")          panoptic_params = {             "image...

[View in documentation](test_image_processing_common.py_docs.md)

### `coco_panoptic_annotations`

Occurrences: 1

Context: ...t",         }          with open(fixtures_path / "coco_panoptic_annotations.txt") as f:             panoptic_target = json.lo...

[View in documentation](test_image_processing_common.py_docs.md)

### `commit_date`

Occurrences: 2

Context: ...[0]  # Extract just the date part                 commit_date = datetime.strptime(date_part, "%Y-%m-%d")       ...

[View in documentation](test_image_processing_common.py_docs.md)

### `copy`

Occurrences: 2

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_image_processing_common.py_docs.md)

### `cutoff_date`

Occurrences: 2

Context: ... committed before the cutoff date                 cutoff_date = datetime(*date_cutoff)                 return c...

[View in documentation](test_image_processing_common.py_docs.md)

### `data_format`

Occurrences: 8

Context: ...eys are None, except for `default_to_square` and `data_format` which are only set in fast processors         se...

[View in documentation](test_image_processing_common.py_docs.md)

### `date_cutoff`

Occurrences: 2

Context: ...     def _is_old_model_by_commit_date(model_type, date_cutoff=(2025, 9, 1)):             try:                 #...

[View in documentation](test_image_processing_common.py_docs.md)

### `date_part`

Occurrences: 2

Context: ...ult.stdout.strip().split("\n")[0]                 date_part = first_line.split(" ")[0]  # Extract just the da...

[View in documentation](test_image_processing_common.py_docs.md)

### `datetime`

Occurrences: 4

Context: ...st import warnings from copy import deepcopy from datetime import datetime  import httpx import numpy as np ...

[View in documentation](test_image_processing_common.py_docs.md)

### `deepcopy`

Occurrences: 5

Context: ... import unittest import warnings from copy import deepcopy from datetime import datetime  import httpx impor...

[View in documentation](test_image_processing_common.py_docs.md)

### `default_to_square`

Occurrences: 8

Context: ...ck that all additional keys are None, except for `default_to_square` and `data_format` which are only set in fast pro...

[View in documentation](test_image_processing_common.py_docs.md)

### `defined`

Occurrences: 8

Context: ... not None:                 # If `size_divisor` is defined, the image needs to have width/size >= `size_divi...

[View in documentation](test_image_processing_common.py_docs.md)

### `detection_annotations`

Occurrences: 2

Context: ... detection_target = json.loads(f.read())          detection_annotations = {"image_id": 39769, "annotations": detection_ta...

[View in documentation](test_image_processing_common.py_docs.md)

### `detection_params`

Occurrences: 4

Context: ... 39769, "annotations": detection_target}          detection_params = {             "images": Image.open(fixtures_pat...

[View in documentation](test_image_processing_common.py_docs.md)

### `detection_target`

Occurrences: 2

Context: ..._path / "coco_annotations.txt") as f:             detection_target = json.loads(f.read())          detection_annotat...

[View in documentation](test_image_processing_common.py_docs.md)

### `dummy_image`

Occurrences: 3

Context: ...of the image processors is not defined")          dummy_image = Image.open(             io.BytesIO(            ...

[View in documentation](test_image_processing_common.py_docs.md)

### `dummy_images`

Occurrences: 6

Context: ...of the image processors is not defined")          dummy_images = self.image_processor_tester.prepare_image_input...

[View in documentation](test_image_processing_common.py_docs.md)

### `encoded_images`

Occurrences: 16

Context: ...             # Test not batched input             encoded_images = image_processing(image_inputs[0], return_tensor...

[View in documentation](test_image_processing_common.py_docs.md)

### `encoding_fast`

Occurrences: 4

Context: ...or_slow(dummy_image, return_tensors="pt")         encoding_fast = image_processor_fast(dummy_image, return_tensor...

[View in documentation](test_image_processing_common.py_docs.md)

### `encoding_slow`

Occurrences: 4

Context: ...ssing_class(**self.image_processor_dict)          encoding_slow = image_processor_slow(dummy_image, return_tensor...

[View in documentation](test_image_processing_common.py_docs.md)

### `equal_resolution`

Occurrences: 10

Context: ...ion,     num_channels,     size_divisor=None,     equal_resolution=False,     numpify=False,     torchify=False, ): ...

[View in documentation](test_image_processing_common.py_docs.md)

### `expected_output_image_shape`

Occurrences: 24

Context: ...0], return_tensors="pt").pixel_values             expected_output_image_shape = self.image_processor_tester.expected_output_ima...

[View in documentation](test_image_processing_common.py_docs.md)

### `extra_argument`

Occurrences: 2

Context: ...ays")                     image_processor(inputs, extra_argument=True)                  messages = " ".join([str(w...

[View in documentation](test_image_processing_common.py_docs.md)

### `fast`

Occurrences: 23

Context: ...:             self.skipTest(reason="Skipping slow/fast equivalence test")          if self.image_process...

[View in documentation](test_image_processing_common.py_docs.md)

### `fast_image_processing_class`

Occurrences: 19

Context: ...type = None     image_processing_class = None     fast_image_processing_class = None     image_processors_list = None     test_...

[View in documentation](test_image_processing_common.py_docs.md)

### `fast_tensor`

Occurrences: 3

Context: ..._slow_fast_tensors_equivalence(self, slow_tensor, fast_tensor, atol=1e-1, rtol=1e-3, mean_atol=5e-3):         t...

[View in documentation](test_image_processing_common.py_docs.md)

### `fast_time`

Occurrences: 2

Context: ...ssing_class(**self.image_processor_dict)          fast_time = measure_time(image_processor_fast, dummy_images...

[View in documentation](test_image_processing_common.py_docs.md)

### `file_name`

Occurrences: 1

Context: ...loads(f.read())          panoptic_annotations = {"file_name": "000000039769.png", "image_id": 39769, "segment...

[View in documentation](test_image_processing_common.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 1

Context: ..._tested = True              # validation done by @filter_out_non_signature_kwargs decorator             if hasattr(image_processor....

[View in documentation](test_image_processing_common.py_docs.md)

### `first_encoding`

Occurrences: 2

Context: ...    # the resulting BatchFeatures                 first_encoding = image_processor_first(**params)                ...

[View in documentation](test_image_processing_common.py_docs.md)

### `first_line`

Occurrences: 2

Context: ... the first line (earliest commit)                 first_line = result.stdout.strip().split("\n")[0]           ...

[View in documentation](test_image_processing_common.py_docs.md)

### `fixtures_path`

Occurrences: 6

Context: ...sor_tester.prepare_image_processor_dict()         fixtures_path = pathlib.Path(__file__).parent / "fixtures" / "t...

[View in documentation](test_image_processing_common.py_docs.md)

### `follow_redirects`

Occurrences: 1

Context: ...images.cocodataset.org/val2017/000000039769.jpg", follow_redirects=True).content             )         )         ima...

[View in documentation](test_image_processing_common.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...  image_processor_second = image_processing_class.from_json_file(json_file_path)              self.assertEqual(ima...

[View in documentation](test_image_processing_common.py_docs.md)

### `from_numpy`

Occurrences: 2

Context: ...]      if torchify:         image_inputs = [torch.from_numpy(image) for image in image_inputs]      if numpify...

[View in documentation](test_image_processing_common.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ...  image_processor_second = image_processing_class.from_pretrained(tmpdirname)              self.assertEqual(image_p...

[View in documentation](test_image_processing_common.py_docs.md)

### `httpx`

Occurrences: 2

Context: ...rt deepcopy from datetime import datetime  import httpx import numpy as np import pytest from packaging i...

[View in documentation](test_image_processing_common.py_docs.md)

### `image_id`

Occurrences: 2

Context: ...oads(f.read())          detection_annotations = {"image_id": 39769, "annotations": detection_target}        ...

[View in documentation](test_image_processing_common.py_docs.md)

### `image_inputs`

Occurrences: 38

Context: ... numpy and PyTorch tensors at the same time"      image_inputs = []     for i in range(batch_size):         if e...

[View in documentation](test_image_processing_common.py_docs.md)

### `image_mean`

Occurrences: 11

Context: ...nput_data_format="channels_last",                 image_mean=[0.0, 0.0, 0.0, 0.0],                 image_std=[...

[View in documentation](test_image_processing_common.py_docs.md)

### `image_processing`

Occurrences: 13

Context: ...lf.image_processor_list:             # Initialize image_processing             image_processing = image_processing_c...

[View in documentation](test_image_processing_common.py_docs.md)

### `image_processing_`

Occurrences: 1

Context: ...ssor_file = f"src/transformers/models/{model_dir}/image_processing_{model_dir}.py"                 # Check if the fil...

[View in documentation](test_image_processing_common.py_docs.md)

### `image_processing_auto`

Occurrences: 1

Context: ...mat, AnnotionFormat from transformers.models.auto.image_processing_auto import IMAGE_PROCESSOR_MAPPING_NAMES from transfo...

[View in documentation](test_image_processing_common.py_docs.md)

### `image_processing_class`

Occurrences: 48

Context: ...ocessingTestMixin:     test_cast_dtype = None     image_processing_class = None     fast_image_processing_class = None    ...

[View in documentation](test_image_processing_common.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...is_torchvision_available():     from transformers.image_processing_utils_fast import BaseImageProcessorFast   if is_torch_avail...

[View in documentation](test_image_processing_common.py_docs.md)

### `image_processor`

Occurrences: 33

Context: ...essors is not defined")          def measure_time(image_processor, image):             # Warmup             for _ i...

[View in documentation](test_image_processing_common.py_docs.md)

### `image_processor_1`

Occurrences: 12

Context: ..._class = self.fast_image_processing_class         image_processor_1 = image_processing_class()         image_processo...

[View in documentation](test_image_processing_common.py_docs.md)

### `image_processor_dict`

Occurrences: 27

Context: ...ocessor_slow = self.image_processing_class(**self.image_processor_dict)         image_processor_fast = self.fast_image_p...

[View in documentation](test_image_processing_common.py_docs.md)

### `image_processor_fast`

Occurrences: 6

Context: ...essing_class(**self.image_processor_dict)         image_processor_fast = self.fast_image_processing_class(**self.image_p...

[View in documentation](test_image_processing_common.py_docs.md)

### `image_processor_first`

Occurrences: 14

Context: ...g_class in self.image_processor_list:             image_processor_first = image_processing_class(**self.image_processor_d...

[View in documentation](test_image_processing_common.py_docs.md)

### `image_processor_list`

Occurrences: 17

Context: ...ge_processor = True      def setUp(self):         image_processor_list = []          if self.test_slow_image_processor a...

[View in documentation](test_image_processing_common.py_docs.md)

### `image_processor_name`

Occurrences: 4

Context: ...kip the test                 return None          image_processor_name = self.image_processing_class.__name__         mo...

[View in documentation](test_image_processing_common.py_docs.md)

### `image_processor_params`

Occurrences: 2

Context: ... self.subTest(annotation_format):                 image_processor_params = {**image_processor_dict, **{"format": annotatio...

[View in documentation](test_image_processing_common.py_docs.md)

### `image_processor_second`

Occurrences: 9

Context: ...irst.to_json_file(json_file_path)                 image_processor_second = image_processing_class.from_json_file(json_file...

[View in documentation](test_image_processing_common.py_docs.md)

### `image_processor_slow`

Occurrences: 6

Context: ...cts=True).content             )         )         image_processor_slow = self.image_processing_class(**self.image_proces...

[View in documentation](test_image_processing_common.py_docs.md)

### `image_processor_tester`

Occurrences: 26

Context: ...ors is not defined")          dummy_images = self.image_processor_tester.prepare_image_inputs(equal_resolution=False, torc...

[View in documentation](test_image_processing_common.py_docs.md)

### `image_processors_list`

Occurrences: 1

Context: ...= None     fast_image_processing_class = None     image_processors_list = None     test_slow_image_processor = True     t...

[View in documentation](test_image_processing_common.py_docs.md)

### `image_std`

Occurrences: 2

Context: ... image_mean=[0.0, 0.0, 0.0, 0.0],                 image_std=[1.0, 1.0, 1.0, 1.0],             ).pixel_values ...

[View in documentation](test_image_processing_common.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...utoImageProcessor, BatchFeature from transformers.image_utils import AnnotationFormat, AnnotionFormat from tran...

[View in documentation](test_image_processing_common.py_docs.md)

### `input_data_format`

Occurrences: 2

Context: ...             return_tensors="pt",                 input_data_format="channels_last",                 image_mean=[0.0,...

[View in documentation](test_image_processing_common.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...n_tensors="pt")                 encoding.update({"input_ids": torch.LongTensor([[1, 2, 3], [4, 5, 6]])})     ...

[View in documentation](test_image_processing_common.py_docs.md)

### `input_image`

Occurrences: 3

Context: ...to run.")          torch.compiler.reset()         input_image = torch.randint(0, 255, (3, 224, 224), dtype=torc...

[View in documentation](test_image_processing_common.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...sions and # limitations under the License. import inspect import io import json import os import pathlib im...

[View in documentation](test_image_processing_common.py_docs.md)

### `is_fast`

Occurrences: 3

Context: ...**self.image_processor_dict)              # Check is_fast is set correctly             if is_torchvision_av...

[View in documentation](test_image_processing_common.py_docs.md)

### `is_old_model`

Occurrences: 3

Context: ...ed after 2024-01-01) based on git history         is_old_model = _is_old_model_by_commit_date(model_type)       ...

[View in documentation](test_image_processing_common.py_docs.md)

### `is_tested`

Occurrences: 4

Context: ...age_processor_preprocess_arguments(self):         is_tested = False          for image_processing_class in se...

[View in documentation](test_image_processing_common.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...   torch_device, ) from transformers.utils import is_torch_available, is_torchvision_available, is_vision_available   ...

[View in documentation](test_image_processing_common.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available, is_vision_available   if is_torchvision_availabl...

[View in documentation](test_image_processing_common.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ort is_torch_available, is_torchvision_available, is_vision_available   if is_torchvision_available():     from transfo...

[View in documentation](test_image_processing_common.py_docs.md)

### `json`

Occurrences: 5

Context: ...nder the License. import inspect import io import json import os import pathlib import subprocess import...

[View in documentation](test_image_processing_common.py_docs.md)

### `json_file_path`

Occurrences: 3

Context: ...mporaryDirectory() as tmpdirname:                 json_file_path = os.path.join(tmpdirname, "image_processor.json"...

[View in documentation](test_image_processing_common.py_docs.md)

### `mapping_model_type`

Occurrences: 2

Context: ...ss.__name__         model_type = None         for mapping_model_type, (slow_class, _) in IMAGE_PROCESSOR_MAPPING_NAMES...

[View in documentation](test_image_processing_common.py_docs.md)

### `masks_path`

Occurrences: 3

Context: ...39769, "segments_info": panoptic_target}          masks_path = pathlib.Path(fixtures_path / "coco_panoptic")  ...

[View in documentation](test_image_processing_common.py_docs.md)

### `max_resolution`

Occurrences: 6

Context: ...e_inputs(     batch_size,     min_resolution,     max_resolution,     num_channels,     size_divisor=None,     equ...

[View in documentation](test_image_processing_common.py_docs.md)

### `mean_atol`

Occurrences: 3

Context: ..., slow_tensor, fast_tensor, atol=1e-1, rtol=1e-3, mean_atol=5e-3):         torch.testing.assert_close(slow_te...

[View in documentation](test_image_processing_common.py_docs.md)

### `measure_time`

Occurrences: 3

Context: ...he image processors is not defined")          def measure_time(image_processor, image):             # Warmup    ...

[View in documentation](test_image_processing_common.py_docs.md)

### `min_resolution`

Occurrences: 6

Context: ...e   def prepare_image_inputs(     batch_size,     min_resolution,     max_resolution,     num_channels,     size_d...

[View in documentation](test_image_processing_common.py_docs.md)

### `model_dir`

Occurrences: 3

Context: ...tory name and construct file path                 model_dir = model_type.replace("-", "_")                 sl...

[View in documentation](test_image_processing_common.py_docs.md)

### `model_type`

Occurrences: 9

Context: ...fined")          def _is_old_model_by_commit_date(model_type, date_cutoff=(2025, 9, 1)):             try:     ...

[View in documentation](test_image_processing_common.py_docs.md)

### `num_channels`

Occurrences: 8

Context: ...size,     min_resolution,     max_resolution,     num_channels,     size_divisor=None,     equal_resolution=Fals...

[View in documentation](test_image_processing_common.py_docs.md)

### `num_frames`

Occurrences: 5

Context: ...uts]      return image_inputs   def prepare_video(num_frames, num_channels, width=10, height=10, numpify=False...

[View in documentation](test_image_processing_common.py_docs.md)

### `numpy`

Occurrences: 7

Context: ...rom datetime import datetime  import httpx import numpy as np import pytest from packaging import version...

[View in documentation](test_image_processing_common.py_docs.md)

### `output_compiled`

Occurrences: 2

Context: ...(image_processor, mode="reduce-overhead")         output_compiled = image_processor(input_image, device=torch_devic...

[View in documentation](test_image_processing_common.py_docs.md)

### `output_eager`

Occurrences: 2

Context: ...essing_class(**self.image_processor_dict)         output_eager = image_processor(input_image, device=torch_devic...

[View in documentation](test_image_processing_common.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...mport httpx import numpy as np import pytest from packaging import version  from transformers import AutoImag...

[View in documentation](test_image_processing_common.py_docs.md)

### `panoptic_annotations`

Occurrences: 2

Context: ...  panoptic_target = json.loads(f.read())          panoptic_annotations = {"file_name": "000000039769.png", "image_id": 3...

[View in documentation](test_image_processing_common.py_docs.md)

### `panoptic_params`

Occurrences: 4

Context: ...ib.Path(fixtures_path / "coco_panoptic")          panoptic_params = {             "images": Image.open(fixtures_pat...

[View in documentation](test_image_processing_common.py_docs.md)

### `panoptic_target`

Occurrences: 2

Context: ...coco_panoptic_annotations.txt") as f:             panoptic_target = json.loads(f.read())          panoptic_annotati...

[View in documentation](test_image_processing_common.py_docs.md)

### `pathlib`

Occurrences: 3

Context: ...rt inspect import io import json import os import pathlib import subprocess import tempfile import time imp...

[View in documentation](test_image_processing_common.py_docs.md)

### `pixel_values`

Occurrences: 22

Context: ...ssert_slow_fast_tensors_equivalence(encoding_slow.pixel_values, encoding_fast.pixel_values)      @require_vision...

[View in documentation](test_image_processing_common.py_docs.md)

### `prepare_image_inputs`

Occurrences: 9

Context: ...sion_available():     from PIL import Image   def prepare_image_inputs(     batch_size,     min_resolution,     max_reso...

[View in documentation](test_image_processing_common.py_docs.md)

### `prepare_image_processor_dict`

Occurrences: 3

Context: ...mage_processor_dict = self.image_processor_tester.prepare_image_processor_dict()         image_processor_slow_0 = self.image_pro...

[View in documentation](test_image_processing_common.py_docs.md)

### `prepare_video`

Occurrences: 2

Context: ...e in image_inputs]      return image_inputs   def prepare_video(num_frames, num_channels, width=10, height=10, nu...

[View in documentation](test_image_processing_common.py_docs.md)

### `prepare_video_inputs`

Occurrences: 3

Context: ...rame) for frame in video]      return video   def prepare_video_inputs(     batch_size,     num_frames,     num_channels...

[View in documentation](test_image_processing_common.py_docs.md)

### `preprocess_parameter_names`

Occurrences: 4

Context: ...r(image_processor, "preprocess"):                 preprocess_parameter_names = inspect.getfullargspec(image_processor.preproce...

[View in documentation](test_image_processing_common.py_docs.md)

### `pytest`

Occurrences: 2

Context: ... datetime  import httpx import numpy as np import pytest from packaging import version  from transformers ...

[View in documentation](test_image_processing_common.py_docs.md)

### `raised_warnings`

Occurrences: 3

Context: ...     with warnings.catch_warnings(record=True) as raised_warnings:                     warnings.simplefilter("alway...

[View in documentation](test_image_processing_common.py_docs.md)

### `require_torch`

Occurrences: 5

Context: ...ort (     check_json_file_has_correct_format,     require_torch,     require_torch_accelerator,     require_visio...

[View in documentation](test_image_processing_common.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...n_file_has_correct_format,     require_torch,     require_torch_accelerator,     require_vision,     slow,     torch_device, ...

[View in documentation](test_image_processing_common.py_docs.md)

### `require_vision`

Occurrences: 6

Context: ...require_torch,     require_torch_accelerator,     require_vision,     slow,     torch_device, ) from transformers....

[View in documentation](test_image_processing_common.py_docs.md)

### `return_tensors`

Occurrences: 23

Context: ...encoding_slow = image_processor_slow(dummy_image, return_tensors="pt")         encoding_fast = image_processor_fas...

[View in documentation](test_image_processing_common.py_docs.md)

### `save_pretrained`

Occurrences: 7

Context: ...               saved_file = image_processor_first.save_pretrained(tmpdirname)[0]                 check_json_file_ha...

[View in documentation](test_image_processing_common.py_docs.md)

### `saved_file`

Occurrences: 4

Context: ...mporaryDirectory() as tmpdirname:                 saved_file = image_processor_first.save_pretrained(tmpdirnam...

[View in documentation](test_image_processing_common.py_docs.md)

### `second_encoding`

Occurrences: 2

Context: ...= image_processor_first(**params)                 second_encoding = image_processor_second(**params)               ...

[View in documentation](test_image_processing_common.py_docs.md)

### `segments_info`

Occurrences: 1

Context: ...le_name": "000000039769.png", "image_id": 39769, "segments_info": panoptic_target}          masks_path = pathlib....

[View in documentation](test_image_processing_common.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...rue     test_fast_image_processor = True      def setUp(self):         image_processor_list = []         ...

[View in documentation](test_image_processing_common.py_docs.md)

### `size_divisor`

Occurrences: 5

Context: ...lution,     max_resolution,     num_channels,     size_divisor=None,     equal_resolution=False,     numpify=Fal...

[View in documentation](test_image_processing_common.py_docs.md)

### `slow`

Occurrences: 16

Context: ...equire_torch_accelerator,     require_vision,     slow,     torch_device, ) from transformers.utils impo...

[View in documentation](test_image_processing_common.py_docs.md)

### `slow_class`

Occurrences: 2

Context: ...odel_type = None         for mapping_model_type, (slow_class, _) in IMAGE_PROCESSOR_MAPPING_NAMES.items():    ...

[View in documentation](test_image_processing_common.py_docs.md)

### `slow_processor_file`

Occurrences: 3

Context: ...ir = model_type.replace("-", "_")                 slow_processor_file = f"src/transformers/models/{model_dir}/image_pro...

[View in documentation](test_image_processing_common.py_docs.md)

### `slow_tensor`

Occurrences: 3

Context: ...  def _assert_slow_fast_tensors_equivalence(self, slow_tensor, fast_tensor, atol=1e-1, rtol=1e-3, mean_atol=5e-...

[View in documentation](test_image_processing_common.py_docs.md)

### `slow_time`

Occurrences: 2

Context: ..._time(image_processor_fast, dummy_images)         slow_time = measure_time(image_processor_slow, dummy_images...

[View in documentation](test_image_processing_common.py_docs.md)

### `subprocess`

Occurrences: 2

Context: ...rt io import json import os import pathlib import subprocess import tempfile import time import unittest impor...

[View in documentation](test_image_processing_common.py_docs.md)

### `tempfile`

Occurrences: 9

Context: ...import os import pathlib import subprocess import tempfile import time import unittest import warnings from ...

[View in documentation](test_image_processing_common.py_docs.md)

### `test_call_numpy`

Occurrences: 1

Context: ...pected_output_image_shape)             )      def test_call_numpy(self):         for image_processing_class in self...

[View in documentation](test_image_processing_common.py_docs.md)

### `test_call_numpy_4_channels`

Occurrences: 1

Context: ...ected_output_image_shape),             )      def test_call_numpy_4_channels(self):         for image_processing_class in self...

[View in documentation](test_image_processing_common.py_docs.md)

### `test_call_pil`

Occurrences: 1

Context: ...al(encoding.input_ids.dtype, torch.long)      def test_call_pil(self):         for image_processing_class in self...

[View in documentation](test_image_processing_common.py_docs.md)

### `test_call_pytorch`

Occurrences: 1

Context: ...pected_output_image_shape)             )      def test_call_pytorch(self):         for image_processing_class in self...

[View in documentation](test_image_processing_common.py_docs.md)

### `test_can_compile_fast_image_processor`

Occurrences: 1

Context: ...ision     @pytest.mark.torch_compile_test     def test_can_compile_fast_image_processor(self):         if self.fast_image_processing_clas...

[View in documentation](test_image_processing_common.py_docs.md)

### `test_cases`

Occurrences: 2

Context: ...     "masks_path": masks_path,         }          test_cases = [             ("coco_detection", detection_para...

[View in documentation](test_image_processing_common.py_docs.md)

### `test_cast_dtype`

Occurrences: 2

Context: ...ideo_inputs   class ImageProcessingTestMixin:     test_cast_dtype = None     image_processing_class = None     fast...

[View in documentation](test_image_processing_common.py_docs.md)

### `test_cast_dtype_device`

Occurrences: 1

Context: ...)      @require_torch     @require_vision     def test_cast_dtype_device(self):         for image_processing_class in self...

[View in documentation](test_image_processing_common.py_docs.md)

### `test_fast_image_processor`

Occurrences: 5

Context: ...t = None     test_slow_image_processor = True     test_fast_image_processor = True      def setUp(self):         image_proces...

[View in documentation](test_image_processing_common.py_docs.md)

### `test_fast_is_faster_than_slow`

Occurrences: 1

Context: ...s test needs a more deep investigation.")     def test_fast_is_faster_than_slow(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_common.py_docs.md)

### `test_image_processor_from_and_save_pretrained`

Occurrences: 1

Context: ...dict(), image_processor_first.to_dict())      def test_image_processor_from_and_save_pretrained(self):         for image_processing_class in self...

[View in documentation](test_image_processing_common.py_docs.md)

### `test_image_processor_preprocess_arguments`

Occurrences: 1

Context: ...pected_output_image_shape)             )      def test_image_processor_preprocess_arguments(self):         is_tested = False          for ima...

[View in documentation](test_image_processing_common.py_docs.md)

### `test_image_processor_save_load_with_autoimageprocessor`

Occurrences: 1

Context: ...dict(), image_processor_first.to_dict())      def test_image_processor_save_load_with_autoimageprocessor(self):         for i, image_processing_class in e...

[View in documentation](test_image_processing_common.py_docs.md)

### `test_image_processor_to_json_file`

Occurrences: 1

Context: ...       self.assertEqual(obj[key], value)      def test_image_processor_to_json_file(self):         for image_processing_class in self...

[View in documentation](test_image_processing_common.py_docs.md)

### `test_image_processor_to_json_string`

Occurrences: 1

Context: ...elf.assertFalse(image_processor.is_fast)      def test_image_processor_to_json_string(self):         for image_processing_class in self...

[View in documentation](test_image_processing_common.py_docs.md)

### `test_init_without_params`

Occurrences: 1

Context: ...lf.assertEqual(dict_fast_0, dict_fast_1)      def test_init_without_params(self):         for image_processing_class in self...

[View in documentation](test_image_processing_common.py_docs.md)

### `test_is_fast`

Occurrences: 1

Context: ...lf.assertLessEqual(fast_time, slow_time)      def test_is_fast(self):         for image_processing_class in self...

[View in documentation](test_image_processing_common.py_docs.md)

### `test_new_models_require_fast_image_processor`

Occurrences: 1

Context: ...e-4, rtol=1e-4, mean_atol=1e-5         )      def test_new_models_require_fast_image_processor(self):         """         Test that new models h...

[View in documentation](test_image_processing_common.py_docs.md)

### `test_override_instance_attributes_does_not_affect_other_instances`

Occurrences: 1

Context: ...lidation found for `preprocess` method")      def test_override_instance_attributes_does_not_affect_other_instances(self):         if self.fast_image_processing_clas...

[View in documentation](test_image_processing_common.py_docs.md)

### `test_processor_can_use_legacy_annotation_format`

Occurrences: 1

Context: ...to be     # supported for the time being      def test_processor_can_use_legacy_annotation_format(self):         image_processor_dict = self.image_...

[View in documentation](test_image_processing_common.py_docs.md)

### `test_save_load_fast_slow`

Occurrences: 1

Context: ...dict(), image_processor_first.to_dict())      def test_save_load_fast_slow(self):         "Test that we can load a fast imag...

[View in documentation](test_image_processing_common.py_docs.md)

### `test_save_load_fast_slow_auto`

Occurrences: 1

Context: ...lf.assertEqual(dict_fast_0, dict_fast_1)      def test_save_load_fast_slow_auto(self):         "Test that we can load a fast imag...

[View in documentation](test_image_processing_common.py_docs.md)

### `test_slow_fast_equivalence`

Occurrences: 1

Context: ...)      @require_vision     @require_torch     def test_slow_fast_equivalence(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_common.py_docs.md)

### `test_slow_fast_equivalence_batched`

Occurrences: 1

Context: ...)      @require_vision     @require_torch     def test_slow_fast_equivalence_batched(self):         if not self.test_slow_image_proces...

[View in documentation](test_image_processing_common.py_docs.md)

### `test_slow_image_processor`

Occurrences: 6

Context: ...class = None     image_processors_list = None     test_slow_image_processor = True     test_fast_image_processor = True      ...

[View in documentation](test_image_processing_common.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...t IMAGE_PROCESSOR_MAPPING_NAMES from transformers.testing_utils import (     check_json_file_has_correct_format, ...

[View in documentation](test_image_processing_common.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...h = pathlib.Path(__file__).parent / "fixtures" / "tests_samples" / "COCO"          with open(fixtures_path / "coc...

[View in documentation](test_image_processing_common.py_docs.md)

### `time`

Occurrences: 8

Context: ... pathlib import subprocess import tempfile import time import unittest import warnings from copy import ...

[View in documentation](test_image_processing_common.py_docs.md)

### `to_dict`

Occurrences: 17

Context: ...          self.assertEqual(image_processor_second.to_dict(), image_processor_first.to_dict())      def test...

[View in documentation](test_image_processing_common.py_docs.md)

### `to_json_file`

Occurrences: 1

Context: ...ssor.json")                 image_processor_first.to_json_file(json_file_path)                 image_processor_s...

[View in documentation](test_image_processing_common.py_docs.md)

### `to_json_string`

Occurrences: 1

Context: ...ict)             obj = json.loads(image_processor.to_json_string())             for key, value in self.image_proce...

[View in documentation](test_image_processing_common.py_docs.md)

### `torch`

Occurrences: 31

Context: ...ocessorFast   if is_torch_available():     import torch  if is_vision_available():     from PIL import Im...

[View in documentation](test_image_processing_common.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ..._accelerator     @require_vision     @pytest.mark.torch_compile_test     def test_can_compile_fast_image_processor(sel...

[View in documentation](test_image_processing_common.py_docs.md)

### `torch_device`

Occurrences: 3

Context: ...ch_accelerator,     require_vision,     slow,     torch_device, ) from transformers.utils import is_torch_availa...

[View in documentation](test_image_processing_common.py_docs.md)

### `transformers`

Occurrences: 8

Context: ...import pytest from packaging import version  from transformers import AutoImageProcessor, BatchFeature from tran...

[View in documentation](test_image_processing_common.py_docs.md)

### `transformers.image_processing_utils_fast`

Occurrences: 1

Context: ...ailable   if is_torchvision_available():     from transformers.image_processing_utils_fast import BaseImageProcessorFast   if is_torch_avail...

[View in documentation](test_image_processing_common.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...mers import AutoImageProcessor, BatchFeature from transformers.image_utils import AnnotationFormat, AnnotionFormat from tran...

[View in documentation](test_image_processing_common.py_docs.md)

### `transformers.models.auto.image_processing_auto`

Occurrences: 1

Context: ...tils import AnnotationFormat, AnnotionFormat from transformers.models.auto.image_processing_auto import IMAGE_PROCESSOR_MAPPING_NAMES from transfo...

[View in documentation](test_image_processing_common.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ng_auto import IMAGE_PROCESSOR_MAPPING_NAMES from transformers.testing_utils import (     check_json_file_has_correct_format, ...

[View in documentation](test_image_processing_common.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...equire_vision,     slow,     torch_device, ) from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_image_processing_common.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ort subprocess import tempfile import time import unittest import warnings from copy import deepcopy from da...

[View in documentation](test_image_processing_common.py_docs.md)

### `use_fast`

Occurrences: 5

Context: ...e_has_correct_format(saved_file)                  use_fast = i == 1 or not self.test_slow_image_processor   ...

[View in documentation](test_image_processing_common.py_docs.md)

### `valid_processor_keys`

Occurrences: 3

Context: ...preprocess_parameter_names.sort()                 valid_processor_keys = image_processor._valid_processor_keys          ...

[View in documentation](test_image_processing_common.py_docs.md)

### `version`

Occurrences: 3

Context: ...t numpy as np import pytest from packaging import version  from transformers import AutoImageProcessor, Bat...

[View in documentation](test_image_processing_common.py_docs.md)

### `video_inputs`

Occurrences: 3

Context: ... numpy and PyTorch tensors at the same time"      video_inputs = []     for _ in range(batch_size):         if e...

[View in documentation](test_image_processing_common.py_docs.md)

### `warnings`

Occurrences: 3

Context: ...mport tempfile import time import unittest import warnings from copy import deepcopy from datetime import da...

[View in documentation](test_image_processing_common.py_docs.md)

