# Keywords: test_processing_llava_onevision.py

**File**: `tests/models/llava_onevision/test_processing_llava_onevision.py`
**Keywords extracted**: 72

---

## Keyword Index

### `AutoProcessor`

Occurrences: 4

Context: ...ailable():     from transformers import (         AutoProcessor,         LlavaOnevisionImageProcessor,         Ll...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `LlavaOnevisionImageProcessor`

Occurrences: 2

Context: ...nsformers import (         AutoProcessor,         LlavaOnevisionImageProcessor,         LlavaOnevisionProcessor,         Qwen2To...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `LlavaOnevisionProcessor`

Occurrences: 3

Context: ...or,         LlavaOnevisionImageProcessor,         LlavaOnevisionProcessor,         Qwen2TokenizerFast,     )      if is_tor...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `LlavaOnevisionProcessorTest`

Occurrences: 1

Context: ...oProcessor   @require_vision @require_torch class LlavaOnevisionProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `LlavaOnevisionVideoProcessor`

Occurrences: 2

Context: ...ion_available():         from transformers import LlavaOnevisionVideoProcessor   @require_vision @require_torch class LlavaOnevi...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `LlavaProcessorTest`

Occurrences: 2

Context: ...ied from tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens     def test_get_num_v...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_available():     from transformers...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...isionProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = LlavaOnevisionProcessor  ...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...or %}{% endif %}{{'<|im_end|>'}}{% endfor %}{% if add_generation_prompt %}{{ '<|im_start|>assistant\n' }}{% endif %}",   ...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...ned("Qwen/Qwen2-0.5B-Instruct")         tokenizer.add_special_tokens({"additional_special_tokens": ["<image>", "<video...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `additional_special_tokens`

Occurrences: 1

Context: ...Instruct")         tokenizer.add_special_tokens({"additional_special_tokens": ["<image>", "<video>"]})         processor_kwar...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ...  inputs = processor(             text=[processor.apply_chat_template(messages)],             images=[image],          ...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `chat_template`

Occurrences: 4

Context: ...e_processor_dict():         return {             "chat_template": "{% for message in messages %}{{'<|im_start|>' ...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...egy = "default"         processor.image_processor.crop_size = {"height": 336, "width": 336}         processor...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `expected_image_tokens`

Occurrences: 2

Context: ...mage = torch.randint(0, 2, (3, 503, 316))         expected_image_tokens = 1525         image_token_index = processor.imag...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...rocessor()         tokenizer = Qwen2TokenizerFast.from_pretrained("Qwen/Qwen2-0.5B-Instruct")         tokenizer.add...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `get_image_processor`

Occurrences: 1

Context: ...ned(self.tmpdirname, **kwargs).tokenizer      def get_image_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `get_processor`

Occurrences: 1

Context: ...sed internally in vLLM"          processor = self.get_processor()          output = processor._get_num_multimodal...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `get_tokenizer`

Occurrences: 1

Context: ... cls.video_token = processor.video_token      def get_tokenizer(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `get_video_processor`

Occurrences: 1

Context: ...lf.tmpdirname, **kwargs).image_processor      def get_video_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...Class(cls):         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      @staticmethod     def prepare_processo...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `im_end`

Occurrences: 1

Context: ... }}{% endgeneration %}{% endfor %}{% endif %}{{'<|im_end|>'}}{% endfor %}{% if add_generation_prompt %}{{ ...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `im_start`

Occurrences: 2

Context: ...hat_template": "{% for message in messages %}{{'<|im_start|>' + message['role'] + ' '}}{# Render all images ...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `image_grid_pinpoints`

Occurrences: 1

Context: ...est_edge": 336}         processor.image_processor.image_grid_pinpoints = [[672, 336]]         processor.num_image_tokens...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `image_processor`

Occurrences: 8

Context: ...      cls.tmpdirname = tempfile.mkdtemp()         image_processor = LlavaOnevisionImageProcessor()         video_pr...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `image_sizes`

Occurrences: 1

Context: ...    output = processor._get_num_multimodal_tokens(image_sizes=[(100, 100), (300, 100), (500, 30)])         self...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `image_token`

Occurrences: 2

Context: ...essor.save_pretrained(cls.tmpdirname)         cls.image_token = processor.image_token         cls.video_token =...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `image_token_id`

Occurrences: 1

Context: ...kens = 1525         image_token_index = processor.image_token_id          messages = [             {              ...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `image_token_index`

Occurrences: 2

Context: ...16))         expected_image_tokens = 1525         image_token_index = processor.image_token_id          messages = [ ...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `image_tokens`

Occurrences: 2

Context: ...           return_tensors="pt",         )         image_tokens = (inputs["input_ids"] == image_token_index).sum(...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...s="pt",         )         image_tokens = (inputs["input_ids"] == image_token_index).sum().item()         self...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `is_torchvision_available`

Occurrences: 2

Context: ...ch, require_vision from transformers.utils import is_torchvision_available, is_vision_available  from ...test_processing_com...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ansformers.utils import is_torchvision_available, is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `json`

Occurrences: 3

Context: ...ions and # limitations under the License.  import json import shutil import tempfile import unittest  im...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `num_image_patches`

Occurrences: 2

Context: ...num_image_tokens"]), 3)          self.assertTrue("num_image_patches" in output)         self.assertEqual(len(output["...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `num_image_tokens`

Occurrences: 4

Context: ..._start|>assistant\n' }}{% endif %}",             "num_image_tokens": 6,             "vision_feature_select_strategy"...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `patch_size`

Occurrences: 2

Context: ...rom_pretrained(self.tmpdirname)         processor.patch_size = 14         processor.vision_feature_select_stra...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `prepare_processor_dict`

Occurrences: 3

Context: ...ge>", "<video>"]})         processor_kwargs = cls.prepare_processor_dict()          processor = LlavaOnevisionProcessor(  ...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `processor_class`

Occurrences: 3

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = LlavaOnevisionProcessor      @classmethod     d...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `processor_dict`

Occurrences: 2

Context: ...o we check if the same template is loaded         processor_dict = self.prepare_processor_dict()         self.asse...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `processor_dict_loaded`

Occurrences: 2

Context: ...or_class.from_pretrained(self.tmpdirname)         processor_dict_loaded = json.loads(processor_loaded.to_json_string())  ...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `processor_kwargs`

Occurrences: 2

Context: ...special_tokens": ["<image>", "<video>"]})         processor_kwargs = cls.prepare_processor_dict()          processor...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `processor_loaded`

Occurrences: 3

Context: ...   def test_chat_template_is_saved(self):         processor_loaded = self.processor_class.from_pretrained(self.tmpdi...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...ort torch  from transformers.testing_utils import require_torch, require_vision from transformers.utils import is...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision from transformers.utils import is_torchvision_ava...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...ssages)],             images=[image],             return_tensors="pt",         )         image_tokens = (inputs["i...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...r, **processor_kwargs         )         processor.save_pretrained(cls.tmpdirname)         cls.image_token = process...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...LlavaOnevisionProcessor      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `shortest_edge`

Occurrences: 2

Context: ...: 336}         processor.image_processor.size = {"shortest_edge": 336}         processor.image_processor.image_gr...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...imitations under the License.  import json import shutil import tempfile import unittest  import torch  fr...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...kwargs).video_processor      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname, ignor...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...er the License.  import json import shutil import tempfile import unittest  import torch  from transformers....

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `test_chat_template_is_saved`

Occurrences: 2

Context: ...ls.llava.test_processing_llava.LlavaProcessorTest.test_chat_template_is_saved     def test_chat_template_is_saved(self):       ...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `test_get_num_vision_tokens`

Occurrences: 2

Context: ...ls.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens     def test_get_num_vision_tokens(self):        ...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `test_image_token_filling`

Occurrences: 1

Context: ...ocessor_dict.get("chat_template", None))      def test_image_token_filling(self):         processor = self.processor_class.f...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...rchvision_available, is_vision_available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_availa...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `test_processing_llava`

Occurrences: 2

Context: ...# fmt: skip      # Copied from tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens    ...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ... import unittest  import torch  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `tests.models.llava.test_processing_llava.LlavaProcessorTest.test_chat_template_is_saved`

Occurrences: 1

Context: ...tput["num_image_patches"]), 3)      # Copied from tests.models.llava.test_processing_llava.LlavaProcessorTest.test_chat_template_is_saved     def test_chat_template_is_saved(self):       ...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens`

Occurrences: 1

Context: ...efault"         }  # fmt: skip      # Copied from tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens     def test_get_num_vision_tokens(self):        ...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `that`

Occurrences: 1

Context: ...to be saved as separate file and loaded back from that file         # so we check if the same template i...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `to_json_string`

Occurrences: 1

Context: ...ocessor_dict_loaded = json.loads(processor_loaded.to_json_string())         # chat templates aren't serialized to ...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `torch`

Occurrences: 2

Context: ...rt shutil import tempfile import unittest  import torch  from transformers.testing_utils import require_t...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...port tempfile import unittest  import torch  from transformers.testing_utils import require_torch, require_visio...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...port tempfile import unittest  import torch  from transformers.testing_utils import require_torch, require_vision from transfo...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g_utils import require_torch, require_vision from transformers.utils import is_torchvision_available, is_vision_availa...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `unittest`

Occurrences: 2

Context: ... import json import shutil import tempfile import unittest  import torch  from transformers.testing_utils im...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `video_processor`

Occurrences: 4

Context: ...rocessor = LlavaOnevisionImageProcessor()         video_processor = LlavaOnevisionVideoProcessor()         tokenize...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `video_token`

Occurrences: 2

Context: ...s.image_token = processor.image_token         cls.video_token = processor.video_token      def get_tokenizer(se...

[View in documentation](test_processing_llava_onevision.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 2

Context: ...,             "num_image_tokens": 6,             "vision_feature_select_strategy": "default"         }  # fmt: skip      # Copied ...

[View in documentation](test_processing_llava_onevision.py_docs.md)

