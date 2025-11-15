# Keywords: test_processing_llava.py

**File**: `tests/models/llava/test_processing_llava.py`
**Keywords extracted**: 61

---

## Keyword Index

### `AutoProcessor`

Occurrences: 3

Context: ...empfile import unittest  from transformers import AutoProcessor, AutoTokenizer, LlamaTokenizerFast, LlavaProcesso...

[View in documentation](test_processing_llava.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...unittest  from transformers import AutoProcessor, AutoTokenizer, LlamaTokenizerFast, LlavaProcessor from transfor...

[View in documentation](test_processing_llava.py_docs.md)

### `CLIPImageProcessor`

Occurrences: 2

Context: ..._vision_available():     from transformers import CLIPImageProcessor   @require_vision class LlavaProcessorTest(Proces...

[View in documentation](test_processing_llava.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_llava.py_docs.md)

### `LlamaTokenizerFast`

Occurrences: 2

Context: ...transformers import AutoProcessor, AutoTokenizer, LlamaTokenizerFast, LlavaProcessor from transformers.testing_utils i...

[View in documentation](test_processing_llava.py_docs.md)

### `LlavaProcessor`

Occurrences: 5

Context: ...AutoProcessor, AutoTokenizer, LlamaTokenizerFast, LlavaProcessor from transformers.testing_utils import require_vi...

[View in documentation](test_processing_llava.py_docs.md)

### `LlavaProcessorTest`

Occurrences: 1

Context: ...import CLIPImageProcessor   @require_vision class LlavaProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_llava.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_available():     from transformers...

[View in documentation](test_processing_llava.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...LlavaProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = LlavaProcessor      @clas...

[View in documentation](test_processing_llava.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...g=True,         )          with self.assertRaises(ValueError):             _ = processor(                 text...

[View in documentation](test_processing_llava.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...ration %}{% endfor %}{% endif %}{% endfor %}{% if add_generation_prompt %}{{ 'ASSISTANT:' }}{% endif %}",             "pa...

[View in documentation](test_processing_llava.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...etrained("huggyllama/llama-7b")         tokenizer.add_special_tokens({"additional_special_tokens": ["<image>"]})      ...

[View in documentation](test_processing_llava.py_docs.md)

### `additional_special_tokens`

Occurrences: 1

Context: ...llama-7b")         tokenizer.add_special_tokens({"additional_special_tokens": ["<image>"]})         processor_kwargs = cls.pr...

[View in documentation](test_processing_llava.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...f")          input_str = self.prepare_text_inputs(batch_size=2, modalities="image")         image_input = self...

[View in documentation](test_processing_llava.py_docs.md)

### `chat_template`

Occurrences: 4

Context: ...e_processor_dict():         return {             "chat_template": "{% for message in messages %}{% if message['ro...

[View in documentation](test_processing_llava.py_docs.md)

### `do_center_crop`

Occurrences: 1

Context: ...p()          image_processor = CLIPImageProcessor(do_center_crop=False)         tokenizer = LlamaTokenizerFast.fro...

[View in documentation](test_processing_llava.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ...rop=False)         tokenizer = LlamaTokenizerFast.from_pretrained("huggyllama/llama-7b")         tokenizer.add_spec...

[View in documentation](test_processing_llava.py_docs.md)

### `get_image_processor`

Occurrences: 1

Context: ...ned(self.tmpdirname, **kwargs).tokenizer      def get_image_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_llava.py_docs.md)

### `get_processor`

Occurrences: 1

Context: ...sed internally in vLLM"          processor = self.get_processor()          output = processor._get_num_multimodal...

[View in documentation](test_processing_llava.py_docs.md)

### `get_tokenizer`

Occurrences: 1

Context: ... cls.image_token = processor.image_token      def get_tokenizer(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_llava.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...Class(cls):         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      @staticmethod     def prepare_processo...

[View in documentation](test_processing_llava.py_docs.md)

### `image_input`

Occurrences: 3

Context: ..._inputs(batch_size=2, modalities="image")         image_input = self.prepare_image_inputs(batch_size=2)        ...

[View in documentation](test_processing_llava.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...     cls.tmpdirname = tempfile.mkdtemp()          image_processor = CLIPImageProcessor(do_center_crop=False)       ...

[View in documentation](test_processing_llava.py_docs.md)

### `image_sizes`

Occurrences: 1

Context: ...    output = processor._get_num_multimodal_tokens(image_sizes=[(100, 100), (300, 100), (500, 30)])         self...

[View in documentation](test_processing_llava.py_docs.md)

### `image_token`

Occurrences: 2

Context: ...essor.save_pretrained(cls.tmpdirname)         cls.image_token = processor.image_token      def get_tokenizer(se...

[View in documentation](test_processing_llava.py_docs.md)

### `input_str`

Occurrences: 3

Context: ...m_pretrained("llava-hf/llava-1.5-7b-hf")          input_str = self.prepare_text_inputs(batch_size=2, modaliti...

[View in documentation](test_processing_llava.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ort require_vision from transformers.utils import is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_llava.py_docs.md)

### `json`

Occurrences: 3

Context: ...sions and # limitations under the License. import json import shutil import tempfile import unittest  fr...

[View in documentation](test_processing_llava.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...ue,                 padding=True,                 max_length=5,             ) ...

[View in documentation](test_processing_llava.py_docs.md)

### `num_image_patches`

Occurrences: 2

Context: ...num_image_tokens"]), 3)          self.assertTrue("num_image_patches" in output)         self.assertEqual(len(output["...

[View in documentation](test_processing_llava.py_docs.md)

### `num_image_tokens`

Occurrences: 2

Context: ... (300, 100), (500, 30)])         self.assertTrue("num_image_tokens" in output)         self.assertEqual(len(output["...

[View in documentation](test_processing_llava.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...pt %}{{ 'ASSISTANT:' }}{% endif %}",             "patch_size": 128,             "vision_feature_select_strateg...

[View in documentation](test_processing_llava.py_docs.md)

### `prepare_image_inputs`

Occurrences: 1

Context: ...2, modalities="image")         image_input = self.prepare_image_inputs(batch_size=2)          _ = processor(            ...

[View in documentation](test_processing_llava.py_docs.md)

### `prepare_processor_dict`

Occurrences: 3

Context: ...ns": ["<image>"]})         processor_kwargs = cls.prepare_processor_dict()         processor = LlavaProcessor(image_proces...

[View in documentation](test_processing_llava.py_docs.md)

### `prepare_text_inputs`

Occurrences: 1

Context: ...va-hf/llava-1.5-7b-hf")          input_str = self.prepare_text_inputs(batch_size=2, modalities="image")         image_i...

[View in documentation](test_processing_llava.py_docs.md)

### `processor_class`

Occurrences: 2

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = LlavaProcessor      @classmethod     def setUpC...

[View in documentation](test_processing_llava.py_docs.md)

### `processor_dict`

Occurrences: 2

Context: ...o we check if the same template is loaded         processor_dict = self.prepare_processor_dict()         self.asse...

[View in documentation](test_processing_llava.py_docs.md)

### `processor_dict_loaded`

Occurrences: 2

Context: ...or_class.from_pretrained(self.tmpdirname)         processor_dict_loaded = json.loads(processor_loaded.to_json_string())  ...

[View in documentation](test_processing_llava.py_docs.md)

### `processor_kwargs`

Occurrences: 2

Context: ...additional_special_tokens": ["<image>"]})         processor_kwargs = cls.prepare_processor_dict()         processor ...

[View in documentation](test_processing_llava.py_docs.md)

### `processor_loaded`

Occurrences: 3

Context: ...   def test_chat_template_is_saved(self):         processor_loaded = self.processor_class.from_pretrained(self.tmpdi...

[View in documentation](test_processing_llava.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...aProcessor from transformers.testing_utils import require_vision from transformers.utils import is_vision_availabl...

[View in documentation](test_processing_llava.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ..._str,             images=image_input,             return_tensors="pt",             truncation=None,             pa...

[View in documentation](test_processing_llava.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ... tokenizer, **processor_kwargs)         processor.save_pretrained(cls.tmpdirname)         cls.image_token = process...

[View in documentation](test_processing_llava.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ..._class = LlavaProcessor      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_llava.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...limitations under the License. import json import shutil import tempfile import unittest  from transformer...

[View in documentation](test_processing_llava.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...kwargs).image_processor      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname, ignor...

[View in documentation](test_processing_llava.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...der the License. import json import shutil import tempfile import unittest  from transformers import AutoPro...

[View in documentation](test_processing_llava.py_docs.md)

### `test_can_load_various_tokenizers`

Occurrences: 1

Context: ...ocessor_dict.get("chat_template", None))      def test_can_load_various_tokenizers(self):         for checkpoint in ["Intel/llava-ge...

[View in documentation](test_processing_llava.py_docs.md)

### `test_chat_template_is_saved`

Occurrences: 1

Context: ...ual(len(output["num_image_patches"]), 3)      def test_chat_template_is_saved(self):         processor_loaded = self.processor_...

[View in documentation](test_processing_llava.py_docs.md)

### `test_get_num_vision_tokens`

Occurrences: 1

Context: ...ategy": "default"         }  # fmt: skip      def test_get_num_vision_tokens(self):         "Tests general functionality of th...

[View in documentation](test_processing_llava.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...formers.utils import is_vision_available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_availa...

[View in documentation](test_processing_llava.py_docs.md)

### `test_special_mm_token_truncation`

Occurrences: 1

Context: ...okenizer.__class__, tokenizer.__class__)      def test_special_mm_token_truncation(self):         """Tests that special vision token...

[View in documentation](test_processing_llava.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...maTokenizerFast, LlavaProcessor from transformers.testing_utils import require_vision from transformers.utils imp...

[View in documentation](test_processing_llava.py_docs.md)

### `that`

Occurrences: 2

Context: ...to be saved as separate file and loaded back from that file         # so we check if the same template i...

[View in documentation](test_processing_llava.py_docs.md)

### `to_json_string`

Occurrences: 1

Context: ...ocessor_dict_loaded = json.loads(processor_loaded.to_json_string())         # chat templates aren't serialized to ...

[View in documentation](test_processing_llava.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...port shutil import tempfile import unittest  from transformers import AutoProcessor, AutoTokenizer, LlamaTokeniz...

[View in documentation](test_processing_llava.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...okenizer, LlamaTokenizerFast, LlavaProcessor from transformers.testing_utils import require_vision from transformers.utils imp...

[View in documentation](test_processing_llava.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...sformers.testing_utils import require_vision from transformers.utils import is_vision_available  from ...test_processi...

[View in documentation](test_processing_llava.py_docs.md)

### `unittest`

Occurrences: 2

Context: ... import json import shutil import tempfile import unittest  from transformers import AutoProcessor, AutoToke...

[View in documentation](test_processing_llava.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 1

Context: ... %}",             "patch_size": 128,             "vision_feature_select_strategy": "default"         }  # fmt: skip      def test_...

[View in documentation](test_processing_llava.py_docs.md)

