# Keywords: test_processor_ovis2.py

**File**: `tests/models/ovis2/test_processor_ovis2.py`
**Keywords extracted**: 52

---

## Keyword Index

### `AutoProcessor`

Occurrences: 5

Context: ...ailable():     from transformers import (         AutoProcessor,         Ovis2ImageProcessor,         Ovis2Proces...

[View in documentation](test_processor_ovis2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_processor_ovis2.py_docs.md)

### `Ovis2ProcessorTest`

Occurrences: 1

Context: ...Qwen2TokenizerFast,     )   @require_vision class Ovis2ProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processor_ovis2.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_available():     from transformers...

[View in documentation](test_processor_ovis2.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...Ovis2ProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = Ovis2Processor      def s...

[View in documentation](test_processor_ovis2.py_docs.md)

### `add_generation_prompt`

Occurrences: 4

Context: ... %}{% endif %}{{'<|im_end|>\n'}}{% endfor %}{% if add_generation_prompt %}{{'<|im_start|>assistant\n' }}{% endif %}",    ...

[View in documentation](test_processor_ovis2.py_docs.md)

### `apply_chat_template`

Occurrences: 3

Context: ...,         ]          formatted_prompt = processor.apply_chat_template(messages, add_generation_prompt=True)         sel...

[View in documentation](test_processor_ovis2.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...rtListEqual(list(out_dict.keys()), ["input_ids", "attention_mask"]) ...

[View in documentation](test_processor_ovis2.py_docs.md)

### `chat_tempalate`

Occurrences: 1

Context: ...f.prepare_processor_dict().items():             # chat_tempalate are tested as a separate test because they are sa...

[View in documentation](test_processor_ovis2.py_docs.md)

### `chat_template`

Occurrences: 5

Context: ...ocessor_dict(self):         return {             "chat_template": "<|im_start|>system\nYou are a helpful assistan...

[View in documentation](test_processor_ovis2.py_docs.md)

### `expected_output`

Occurrences: 2

Context: ...dd_generation_prompt=True, tokenize=True)         expected_output = [[151644, 8948, 198, 2610, 525, 264, 10950, 178...

[View in documentation](test_processor_ovis2.py_docs.md)

### `expected_prompt`

Occurrences: 2

Context: ...from_pretrained("thisisiron/Ovis2-1B-hf")         expected_prompt = "<|im_start|>system\nYou are a helpful assistan...

[View in documentation](test_processor_ovis2.py_docs.md)

### `formatted_prompt`

Occurrences: 2

Context: ...             ],             },         ]          formatted_prompt = processor.apply_chat_template(messages, add_gen...

[View in documentation](test_processor_ovis2.py_docs.md)

### `formatted_prompt_tokenized`

Occurrences: 2

Context: ...             ],             },         ]          formatted_prompt_tokenized = processor.apply_chat_template(messages, add_gen...

[View in documentation](test_processor_ovis2.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...rocessor()         tokenizer = Qwen2TokenizerFast.from_pretrained("thisisiron/Ovis2-1B-hf")         processor_kwarg...

[View in documentation](test_processor_ovis2.py_docs.md)

### `get_image_processor`

Occurrences: 1

Context: ...ned(self.tmpdirname, **kwargs).tokenizer      def get_image_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processor_ovis2.py_docs.md)

### `get_processor`

Occurrences: 1

Context: ...or_to_json_string(self):         processor = self.get_processor()         obj = json.loads(processor.to_json_stri...

[View in documentation](test_processor_ovis2.py_docs.md)

### `get_tokenizer`

Occurrences: 1

Context: ...ocessor.save_pretrained(self.tmpdirname)      def get_tokenizer(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processor_ovis2.py_docs.md)

### `im_end`

Occurrences: 4

Context: ...<|im_start|>system\nYou are a helpful assistant.<|im_end|>\n{% for message in messages %}{{'<|im_start|>' ...

[View in documentation](test_processor_ovis2.py_docs.md)

### `im_start`

Occurrences: 6

Context: ...         return {             "chat_template": "<|im_start|>system\nYou are a helpful assistant.<|im_end|>\n...

[View in documentation](test_processor_ovis2.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...     self.tmpdirname = tempfile.mkdtemp()         image_processor = Ovis2ImageProcessor()         tokenizer = Qwen2...

[View in documentation](test_processor_ovis2.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...    self.assertListEqual(list(out_dict.keys()), ["input_ids", "attention_mask"]) ...

[View in documentation](test_processor_ovis2.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...av, require_vision from transformers.utils import is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processor_ovis2.py_docs.md)

### `json`

Occurrences: 4

Context: ...ions and # limitations under the License.  import json import shutil import tempfile import unittest  fr...

[View in documentation](test_processor_ovis2.py_docs.md)

### `out_dict`

Occurrences: 2

Context: ...cted_output, formatted_prompt_tokenized)          out_dict = processor.apply_chat_template(messages, add_gen...

[View in documentation](test_processor_ovis2.py_docs.md)

### `prepare_processor_dict`

Occurrences: 4

Context: ...ron/Ovis2-1B-hf")         processor_kwargs = self.prepare_processor_dict()          processor = Ovis2Processor(image_proce...

[View in documentation](test_processor_ovis2.py_docs.md)

### `processor_class`

Occurrences: 2

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = Ovis2Processor      def setUp(self):         se...

[View in documentation](test_processor_ovis2.py_docs.md)

### `processor_dict`

Occurrences: 2

Context: ...o we check if the same template is loaded         processor_dict = self.prepare_processor_dict()         self.asse...

[View in documentation](test_processor_ovis2.py_docs.md)

### `processor_dict_loaded`

Occurrences: 2

Context: ...or_class.from_pretrained(self.tmpdirname)         processor_dict_loaded = json.loads(processor_loaded.to_json_string())  ...

[View in documentation](test_processor_ovis2.py_docs.md)

### `processor_kwargs`

Occurrences: 2

Context: ...from_pretrained("thisisiron/Ovis2-1B-hf")         processor_kwargs = self.prepare_processor_dict()          processo...

[View in documentation](test_processor_ovis2.py_docs.md)

### `processor_loaded`

Occurrences: 3

Context: ...   def test_chat_template_is_saved(self):         processor_loaded = self.processor_class.from_pretrained(self.tmpdi...

[View in documentation](test_processor_ovis2.py_docs.md)

### `require_av`

Occurrences: 2

Context: ... unittest  from transformers.testing_utils import require_av, require_vision from transformers.utils import is...

[View in documentation](test_processor_ovis2.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...rom transformers.testing_utils import require_av, require_vision from transformers.utils import is_vision_availabl...

[View in documentation](test_processor_ovis2.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...sages, add_generation_prompt=True, tokenize=True, return_dict=True)         self.assertListEqual(list(out_dict....

[View in documentation](test_processor_ovis2.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...=tokenizer, **processor_kwargs)         processor.save_pretrained(self.tmpdirname)      def get_tokenizer(self, **k...

[View in documentation](test_processor_ovis2.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...e):     processor_class = Ovis2Processor      def setUp(self):         self.tmpdirname = tempfile.mkdtemp...

[View in documentation](test_processor_ovis2.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...imitations under the License.  import json import shutil import tempfile import unittest  from transformer...

[View in documentation](test_processor_ovis2.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...ocessor_dict.get("chat_template", None))      def tearDown(self):         shutil.rmtree(self.tmpdirname)    ...

[View in documentation](test_processor_ovis2.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...er the License.  import json import shutil import tempfile import unittest  from transformers.testing_utils ...

[View in documentation](test_processor_ovis2.py_docs.md)

### `test_chat_template`

Occurrences: 1

Context: ...:         shutil.rmtree(self.tmpdirname)      def test_chat_template(self):         processor = AutoProcessor.from_pre...

[View in documentation](test_processor_ovis2.py_docs.md)

### `test_chat_template_dict`

Occurrences: 1

Context: ...rompt, formatted_prompt)      @require_av     def test_chat_template_dict(self):         processor = AutoProcessor.from_pre...

[View in documentation](test_processor_ovis2.py_docs.md)

### `test_chat_template_is_saved`

Occurrences: 1

Context: ...al(getattr(processor, key, None), value)      def test_chat_template_is_saved(self):         processor_loaded = self.processor_...

[View in documentation](test_processor_ovis2.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...formers.utils import is_vision_available  from ...test_processing_common import ProcessorTesterMixin   if is_vision_availa...

[View in documentation](test_processor_ovis2.py_docs.md)

### `test_processor_to_json_string`

Occurrences: 1

Context: ...' }}{% endif %}",         }  # fmt: skip      def test_processor_to_json_string(self):         processor = self.get_processor()  ...

[View in documentation](test_processor_ovis2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...mport tempfile import unittest  from transformers.testing_utils import require_av, require_vision from transforme...

[View in documentation](test_processor_ovis2.py_docs.md)

### `that`

Occurrences: 1

Context: ...to be saved as separate file and loaded back from that file         # so we check if the same template i...

[View in documentation](test_processor_ovis2.py_docs.md)

### `to_json_string`

Occurrences: 2

Context: ...et_processor()         obj = json.loads(processor.to_json_string())         for key, value in self.prepare_process...

[View in documentation](test_processor_ovis2.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...port shutil import tempfile import unittest  from transformers.testing_utils import require_av, require_vision f...

[View in documentation](test_processor_ovis2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...port shutil import tempfile import unittest  from transformers.testing_utils import require_av, require_vision from transforme...

[View in documentation](test_processor_ovis2.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...ting_utils import require_av, require_vision from transformers.utils import is_vision_available  from ...test_processi...

[View in documentation](test_processor_ovis2.py_docs.md)

### `unittest`

Occurrences: 2

Context: ... import json import shutil import tempfile import unittest  from transformers.testing_utils import require_a...

[View in documentation](test_processor_ovis2.py_docs.md)

