# Keywords: test_processing_csm.py

**File**: `tests/models/csm/test_processing_csm.py`
**Keywords extracted**: 84

---

## Keyword Index

### `CsmProcessor`

Occurrences: 4

Context: ...nja2 import numpy as np  from transformers import CsmProcessor from transformers.testing_utils import require_to...

[View in documentation](test_processing_csm.py_docs.md)

### `CsmProcessorTest`

Occurrences: 1

Context: ...ilable():     import torch   @require_torch class CsmProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_csm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_processing_csm.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin   if is_torch_available():     import torch   @re...

[View in documentation](test_processing_csm.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...pt":             self.skipTest("CSM only supports PyTorch tensors")         processor = self.get_processor(...

[View in documentation](test_processing_csm.py_docs.md)

### `TemplateError`

Occurrences: 1

Context: ...         with self.assertRaises(jinja2.exceptions.TemplateError):             input_ids = processor.apply_chat_te...

[View in documentation](test_processing_csm.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...s CsmProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = CsmProcessor     audio_in...

[View in documentation](test_processing_csm.py_docs.md)

### `_test_apply_chat_template`

Occurrences: 1

Context: ...hat_template", None))      @require_torch     def _test_apply_chat_template(         self,         modality: str,         bat...

[View in documentation](test_processing_csm.py_docs.md)

### `add_generation_prompt`

Occurrences: 5

Context: ...t = processor.apply_chat_template(batch_messages, add_generation_prompt=True, tokenize=False)         self.assertEqual(le...

[View in documentation](test_processing_csm.py_docs.md)

### `add_special_tokens`

Occurrences: 4

Context: ..., return_tensors=return_tensors         )         add_special_tokens = True         if processor.tokenizer.bos_token i...

[View in documentation](test_processing_csm.py_docs.md)

### `apply_chat_template`

Occurrences: 9

Context: ...n be applied         formatted_prompt = processor.apply_chat_template(batch_messages, add_generation_prompt=True, token...

[View in documentation](test_processing_csm.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ... 128002, 128003]]         )         torch.testing.assert_close(input_ids, expected_ids)      @require_torch     ...

[View in documentation](test_processing_csm.py_docs.md)

### `assistant_message`

Occurrences: 2

Context: ...       # Test continue from final message         assistant_message = {             "role": "1",             "content...

[View in documentation](test_processing_csm.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...ll(key in out_dict_text for key in ["input_ids", "attention_mask"]))         self.assertEqual(len(out_dict_text["i...

[View in documentation](test_processing_csm.py_docs.md)

### `audio_eos`

Occurrences: 3

Context: ...'content']|length > 1 %}\n        {{- '<|AUDIO|><|audio_eos|>' }}\n    {%- endif %}\n{%- endfor %}\n"}  # fmt...

[View in documentation](test_processing_csm.py_docs.md)

### `audio_input_name`

Occurrences: 1

Context: ...TestCase):     processor_class = CsmProcessor     audio_input_name = "input_values"      @classmethod     def setUpC...

[View in documentation](test_processing_csm.py_docs.md)

### `audio_token`

Occurrences: 2

Context: ...essor.from_pretrained(cls.checkpoint)         cls.audio_token = processor.audio_token         cls.audio_token_i...

[View in documentation](test_processing_csm.py_docs.md)

### `audio_token_id`

Occurrences: 2

Context: ...s.audio_token = processor.audio_token         cls.audio_token_id = processor.audio_token_id         cls.pad_token_...

[View in documentation](test_processing_csm.py_docs.md)

### `batch_messages`

Occurrences: 11

Context: ...ast"):             return_tensors = "pt"          batch_messages = [             [                 {              ...

[View in documentation](test_processing_csm.py_docs.md)

### `batch_size`

Occurrences: 10

Context: ...ate(         self,         modality: str,         batch_size: int,         return_tensors: str,         input_...

[View in documentation](test_processing_csm.py_docs.md)

### `begin_of_text`

Occurrences: 3

Context: ...se)          expected_rendered = (             "<|begin_of_text|>[0]This is a test sentence 0.<|end_of_text|>"   ...

[View in documentation](test_processing_csm.py_docs.md)

### `bos_token`

Occurrences: 3

Context: ...for %}\n\n{%- for message in messages %}\n    {{- bos_token }}\n    {{- '[' + message['role'] + ']' }}\n    {...

[View in documentation](test_processing_csm.py_docs.md)

### `bos_token_id`

Occurrences: 2

Context: ...id = processor.tokenizer.pad_token_id         cls.bos_token_id = processor.tokenizer.bos_token_id         cls.tm...

[View in documentation](test_processing_csm.py_docs.md)

### `chat_template`

Occurrences: 5

Context: ...ef prepare_processor_dict(self):         return {"chat_template": "\n{%- for message in messages %}\n    {#-- Val...

[View in documentation](test_processing_csm.py_docs.md)

### `content_types`

Occurrences: 7

Context: ...n    {#-- Collect content types --#}\n    {%- set content_types = content | map(attribute='type') | list %}\n    ...

[View in documentation](test_processing_csm.py_docs.md)

### `continue_final_message`

Occurrences: 1

Context: ...t = processor.apply_chat_template(batch_messages, continue_final_message=True, tokenize=False)         for prompt in conti...

[View in documentation](test_processing_csm.py_docs.md)

### `continue_prompt`

Occurrences: 2

Context: ...batch_messages[idx] + [assistant_message]         continue_prompt = processor.apply_chat_template(batch_messages, c...

[View in documentation](test_processing_csm.py_docs.md)

### `end_of_text`

Occurrences: 3

Context: ... "<|begin_of_text|>[0]This is a test sentence 0.<|end_of_text|>"             "<|AUDIO|><|audio_eos|>"          ...

[View in documentation](test_processing_csm.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...    {{- message['content'][0]['text'] }}\n    {{- eos_token }}\n    {%- if message['content']|length > 1 %}\n...

[View in documentation](test_processing_csm.py_docs.md)

### `expected_ids`

Occurrences: 2

Context: ...o input values should give 3 audio tokens         expected_ids = torch.tensor(             [[128000, 58, 15, 60,...

[View in documentation](test_processing_csm.py_docs.md)

### `expected_output`

Occurrences: 2

Context: ...ecial_tokens=add_special_tokens         )         expected_output = tok_output.input_ids         self.assertListEqu...

[View in documentation](test_processing_csm.py_docs.md)

### `expected_rendered`

Occurrences: 2

Context: ..._chat_template(messages, tokenize=False)          expected_rendered = (             "<|begin_of_text|>[0]This is a te...

[View in documentation](test_processing_csm.py_docs.md)

### `final`

Occurrences: 1

Context: ...pe[return_tensors])          # Test continue from final message         assistant_message = {            ...

[View in documentation](test_processing_csm.py_docs.md)

### `formatted_prompt`

Occurrences: 4

Context: ...         # Test that jinja can be applied         formatted_prompt = processor.apply_chat_template(batch_messages, a...

[View in documentation](test_processing_csm.py_docs.md)

### `formatted_prompt_tokenized`

Occurrences: 2

Context: ...y with `self.tokenizer` gives same output         formatted_prompt_tokenized = processor.apply_chat_template(             batc...

[View in documentation](test_processing_csm.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...epo_name_csm-1b"         processor = CsmProcessor.from_pretrained(cls.checkpoint)         cls.audio_token = process...

[View in documentation](test_processing_csm.py_docs.md)

### `get_attributes`

Occurrences: 1

Context: ...    if processor_name not in self.processor_class.get_attributes():             self.skipTest(f"{processor_name} a...

[View in documentation](test_processing_csm.py_docs.md)

### `get_processor`

Occurrences: 1

Context: ...pports PyTorch tensors")         processor = self.get_processor()         if processor.chat_template is None:    ...

[View in documentation](test_processing_csm.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...Class(cls):         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      def prepare_processor_dict(self):     ...

[View in documentation](test_processing_csm.py_docs.md)

### `input_data`

Occurrences: 3

Context: ...t_name: str,         processor_name: str,         input_data: list[str],     ):         if return_tensors != "...

[View in documentation](test_processing_csm.py_docs.md)

### `input_ids`

Occurrences: 7

Context: ...ns         )         expected_output = tok_output.input_ids         self.assertListEqual(expected_output.toli...

[View in documentation](test_processing_csm.py_docs.md)

### `input_name`

Occurrences: 7

Context: ...h_size: int,         return_tensors: str,         input_name: str,         processor_name: str,         input_...

[View in documentation](test_processing_csm.py_docs.md)

### `input_values`

Occurrences: 1

Context: ...ssor_class = CsmProcessor     audio_input_name = "input_values"      @classmethod     def setUpClass(cls):      ...

[View in documentation](test_processing_csm.py_docs.md)

### `is_last`

Occurrences: 2

Context: ...nt | map(attribute='type') | list %}\n    {%- set is_last = loop.last %}\n\n    {#-- Last message validatio...

[View in documentation](test_processing_csm.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...port require_torch from transformers.utils import is_torch_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_csm.py_docs.md)

### `jinja2`

Occurrences: 2

Context: ...rt shutil import tempfile import unittest  import jinja2 import numpy as np  from transformers import CsmP...

[View in documentation](test_processing_csm.py_docs.md)

### `json`

Occurrences: 3

Context: ...ions and # limitations under the License.  import json import shutil import tempfile import unittest  im...

[View in documentation](test_processing_csm.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...,             tokenize=True,             padding="max_length",             truncation=True,             return...

[View in documentation](test_processing_csm.py_docs.md)

### `num_frames`

Occurrences: 1

Context: ...       return_tensors=return_tensors,             num_frames=2,  # by default no more than 2 frames, otherwise...

[View in documentation](test_processing_csm.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...rt tempfile import unittest  import jinja2 import numpy as np  from transformers import CsmProcessor from...

[View in documentation](test_processing_csm.py_docs.md)

### `out_dict`

Occurrences: 9

Context: ...nt"][0], {"type": modality, "url": url}]          out_dict = processor.apply_chat_template(             batc...

[View in documentation](test_processing_csm.py_docs.md)

### `out_dict_text`

Occurrences: 4

Context: ...` returns text related inputs in the dict         out_dict_text = processor.apply_chat_template(             batc...

[View in documentation](test_processing_csm.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...o_token_id = processor.audio_token_id         cls.pad_token_id = processor.tokenizer.pad_token_id         cls.bo...

[View in documentation](test_processing_csm.py_docs.md)

### `prepare_processor_dict`

Occurrences: 2

Context: ...tree(cls.tmpdirname, ignore_errors=True)      def prepare_processor_dict(self):         return {"chat_template": "\n{%- fo...

[View in documentation](test_processing_csm.py_docs.md)

### `processor_class`

Occurrences: 4

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = CsmProcessor     audio_input_name = "input_valu...

[View in documentation](test_processing_csm.py_docs.md)

### `processor_dict`

Occurrences: 2

Context: ...o we check if the same template is loaded         processor_dict = self.prepare_processor_dict()         self.asse...

[View in documentation](test_processing_csm.py_docs.md)

### `processor_dict_loaded`

Occurrences: 2

Context: ...or_class.from_pretrained(self.tmpdirname)         processor_dict_loaded = json.loads(processor_loaded.to_json_string())  ...

[View in documentation](test_processing_csm.py_docs.md)

### `processor_loaded`

Occurrences: 3

Context: ...   def test_chat_template_is_saved(self):         processor_loaded = self.processor_class.from_pretrained(self.tmpdi...

[View in documentation](test_processing_csm.py_docs.md)

### `processor_name`

Occurrences: 4

Context: ...rn_tensors: str,         input_name: str,         processor_name: str,         input_data: list[str],     ):      ...

[View in documentation](test_processing_csm.py_docs.md)

### `raise_exception`

Occurrences: 6

Context: ... or not message['role'].isdigit() %}\n        {{- raise_exception(\"The role must be an integer or a stringified in...

[View in documentation](test_processing_csm.py_docs.md)

### `repo_name_csm`

Occurrences: 1

Context: ...heckpoint = "hf-internal-testing/namespace-sesame-repo_name_csm-1b"         processor = CsmProcessor.from_pretrai...

[View in documentation](test_processing_csm.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...mProcessor from transformers.testing_utils import require_torch from transformers.utils import is_torch_available...

[View in documentation](test_processing_csm.py_docs.md)

### `return_dict`

Occurrences: 4

Context: ...enized_prompt_100[0]), 100)          # Test that `return_dict=True` returns text related inputs in the dict    ...

[View in documentation](test_processing_csm.py_docs.md)

### `return_tensor_to_type`

Occurrences: 2

Context: ...l(len(out_dict[input_name]), batch_size)          return_tensor_to_type = {"pt": torch.Tensor, "np": np.ndarray, None: li...

[View in documentation](test_processing_csm.py_docs.md)

### `return_tensors`

Occurrences: 14

Context: ...  modality: str,         batch_size: int,         return_tensors: str,         input_name: str,         processor_...

[View in documentation](test_processing_csm.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...tmpdirname = tempfile.mkdtemp()         processor.save_pretrained(cls.tmpdirname)      @classmethod     def tearDow...

[View in documentation](test_processing_csm.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...t_name = "input_values"      @classmethod     def setUpClass(cls):         cls.checkpoint = "hf-internal-testi...

[View in documentation](test_processing_csm.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...imitations under the License.  import json import shutil import tempfile import unittest  import jinja2 im...

[View in documentation](test_processing_csm.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...trained(cls.tmpdirname)      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname, ignor...

[View in documentation](test_processing_csm.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...er the License.  import json import shutil import tempfile import unittest  import jinja2 import numpy as np...

[View in documentation](test_processing_csm.py_docs.md)

### `test_apply_chat_template`

Occurrences: 1

Context: ...sound of"))  # no `eos` token at the end      def test_apply_chat_template(self):         # Message contains content which a...

[View in documentation](test_processing_csm.py_docs.md)

### `test_apply_chat_template_assistant_mask`

Occurrences: 1

Context: ...tant masks as an audio generation model")     def test_apply_chat_template_assistant_mask(self):         pass ...

[View in documentation](test_processing_csm.py_docs.md)

### `test_chat_template_is_saved`

Occurrences: 1

Context: ...endif %}\n{%- endfor %}\n"}  # fmt: skip      def test_chat_template_is_saved(self):         processor_loaded = self.processor_...

[View in documentation](test_processing_csm.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...sformers.utils import is_torch_available  from ...test_processing_common import ProcessorTesterMixin   if is_torch_availab...

[View in documentation](test_processing_csm.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ransformers import CsmProcessor from transformers.testing_utils import require_torch from transformers.utils impo...

[View in documentation](test_processing_csm.py_docs.md)

### `that`

Occurrences: 7

Context: ...to be saved as separate file and loaded back from that file         # so we check if the same template i...

[View in documentation](test_processing_csm.py_docs.md)

### `to_json_string`

Occurrences: 1

Context: ...ocessor_dict_loaded = json.loads(processor_loaded.to_json_string())         # chat templates aren't serialized to ...

[View in documentation](test_processing_csm.py_docs.md)

### `tok_output`

Occurrences: 2

Context: ...):             add_special_tokens = False         tok_output = processor.tokenizer(             formatted_prom...

[View in documentation](test_processing_csm.py_docs.md)

### `torch`

Occurrences: 4

Context: ...TesterMixin   if is_torch_available():     import torch   @require_torch class CsmProcessorTest(Processor...

[View in documentation](test_processing_csm.py_docs.md)

### `transformers`

Occurrences: 3

Context: ... unittest  import jinja2 import numpy as np  from transformers import CsmProcessor from transformers.testing_uti...

[View in documentation](test_processing_csm.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...as np  from transformers import CsmProcessor from transformers.testing_utils import require_torch from transformers.utils impo...

[View in documentation](test_processing_csm.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...nsformers.testing_utils import require_torch from transformers.utils import is_torch_available  from ...test_processin...

[View in documentation](test_processing_csm.py_docs.md)

### `unittest`

Occurrences: 3

Context: ... import json import shutil import tempfile import unittest  import jinja2 import numpy as np  from transform...

[View in documentation](test_processing_csm.py_docs.md)

