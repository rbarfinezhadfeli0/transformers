# Keywords: test_processing_cohere2_vision.py

**File**: `tests/models/cohere2_vision/test_processing_cohere2_vision.py`
**Keywords extracted**: 48

---

## Keyword Index

### `AutoProcessor`

Occurrences: 4

Context: ...empfile import unittest  from transformers import AutoProcessor, AutoTokenizer, Cohere2VisionProcessor from trans...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...unittest  from transformers import AutoProcessor, AutoTokenizer, Cohere2VisionProcessor from transformers.testing...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `Cohere2VisionImageProcessorFast`

Occurrences: 2

Context: ...hvision_available():     from transformers import Cohere2VisionImageProcessorFast   @require_read_token @require_vision @unittest.s...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `Cohere2VisionProcessorTest`

Occurrences: 1

Context: ...n @unittest.skip("Model not released yet!") class Cohere2VisionProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `CohereLabs`

Occurrences: 1

Context: ...       tokenizer = AutoTokenizer.from_pretrained("CohereLabs/command-a-vision-07-2025")          processor_kwa...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin, url_to_local_path   if is_torch_available():    ...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...isionProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = Cohere2VisionProcessor   ...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `add_generation_prompt`

Occurrences: 2

Context: ..._chat_template(             messages,             add_generation_prompt=True,             tokenize=True,             retu...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `apply_chat_template`

Occurrences: 2

Context: ... ],         ]          inputs_batched = processor.apply_chat_template(             messages,             add_generation...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...put_ids are left padded             torch.testing.assert_close(                 inputs["input_ids"][0], inputs_b...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...es=3,         )         tokenizer = AutoTokenizer.from_pretrained("CohereLabs/command-a-vision-07-2025")          p...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `get_image_processor`

Occurrences: 1

Context: ...ned(self.tmpdirname, **kwargs).tokenizer      def get_image_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `get_processor`

Occurrences: 2

Context: ...lf.tmpdirname, **kwargs).image_processor      def get_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `get_tokenizer`

Occurrences: 1

Context: ...pare_processor_dict():         return {}      def get_tokenizer(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...Class(cls):         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      @require_torch     def test_process_in...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...      cls.tmpdirname = tempfile.mkdtemp()         image_processor = Cohere2VisionImageProcessorFast(             si...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `image_token`

Occurrences: 2

Context: ...essor.save_pretrained(cls.tmpdirname)         cls.image_token = processor.image_token      @staticmethod     de...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `images_patches_index`

Occurrences: 4

Context: ...n the correct order when batched together         images_patches_index = 0         for i, message in enumerate(messages)...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `input_ids`

Occurrences: 6

Context: ...n batched inputs to check if the pixel_values and input_ids are reconstructed in the correct order when batch...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `inputs_batched`

Occurrences: 3

Context: ...              }             ],         ]          inputs_batched = processor.apply_chat_template(             mess...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torch_available, is_torchvision_available  from ...test_processin...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `is_torchvision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_torchvision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `max_patches`

Occurrences: 1

Context: ...    size={"height": 20, "width": 20},             max_patches=3,         )         tokenizer = AutoTokenizer.fr...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `pixel_values`

Occurrences: 5

Context: ...     # Process non batched inputs to check if the pixel_values and input_ids are reconstructed in the correct or...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `prepare_processor_dict`

Occurrences: 2

Context: ...-vision-07-2025")          processor_kwargs = cls.prepare_processor_dict()         processor = Cohere2VisionProcessor(    ...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `processor_class`

Occurrences: 1

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = Cohere2VisionProcessor      @classmethod     de...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `processor_kwargs`

Occurrences: 2

Context: ...d("CohereLabs/command-a-vision-07-2025")          processor_kwargs = cls.prepare_processor_dict()         processor ...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `require_read_token`

Occurrences: 2

Context: ...nProcessor from transformers.testing_utils import require_read_token, require_torch, require_vision from transformers....

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...sformers.testing_utils import require_read_token, require_torch, require_vision from transformers.utils import is...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...g_utils import require_read_token, require_torch, require_vision from transformers.utils import is_torch_available...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...ompt=True,             tokenize=True,             return_dict=True,             return_tensors="pt",           ...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...e=True,             return_dict=True,             return_tensors="pt",             padding=True,         )        ...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...  **processor_kwargs,         )         processor.save_pretrained(cls.tmpdirname)         cls.image_token = process...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ... Cohere2VisionProcessor      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...ions and # limitations under the License.  import shutil import tempfile import unittest  from transformer...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...f.tmpdirname, **kwargs)      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname, ignor...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...itations under the License.  import shutil import tempfile import unittest  from transformers import AutoPro...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `test_process_interleaved_images_videos`

Occurrences: 1

Context: ..., ignore_errors=True)      @require_torch     def test_process_interleaved_images_videos(self):         processor = self.get_processor()  ...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...orch_available, is_torchvision_available  from ...test_processing_common import ProcessorTesterMixin, url_to_local_path   ...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...kenizer, Cohere2VisionProcessor from transformers.testing_utils import require_read_token, require_torch, require...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `torch`

Occurrences: 3

Context: ..._local_path   if is_torch_available():     import torch  if is_torchvision_available():     from transfor...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...port shutil import tempfile import unittest  from transformers import AutoProcessor, AutoTokenizer, Cohere2Visio...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...essor, AutoTokenizer, Cohere2VisionProcessor from transformers.testing_utils import require_read_token, require_torch, require...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...re_read_token, require_torch, require_vision from transformers.utils import is_torch_available, is_torchvision_availab...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...he License.  import shutil import tempfile import unittest  from transformers import AutoProcessor, AutoToke...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

### `url_to_local_path`

Occurrences: 4

Context: ...st_processing_common import ProcessorTesterMixin, url_to_local_path   if is_torch_available():     import torch  if i...

[View in documentation](test_processing_cohere2_vision.py_docs.md)

