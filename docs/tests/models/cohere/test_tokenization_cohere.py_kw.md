# Keywords: test_tokenization_cohere.py

**File**: `tests/models/cohere/test_tokenization_cohere.py`
**Keywords extracted**: 70

---

## Keyword Index

### `CohereTokenizationTest`

Occurrences: 1

Context: ... TokenizerTesterMixin   @require_tokenizers class CohereTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     slo...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `CohereTokenizerFast`

Occurrences: 5

Context: ...rt copy import unittest  from transformers import CohereTokenizerFast from transformers.testing_utils import (     requ...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...reTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     slow_tokenizer_class = None     rust_tokeni...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...rator, )  from ...test_tokenization_common import TokenizerTesterMixin   @require_tokenizers class CohereTokenizationTes...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ...p2, max_length=max_length)                 except ValueError:                     self.fail("Cohere Tokenizer ...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `add_generation_prompt`

Occurrences: 2

Context: ...ls=tools,             tokenize=False,             add_generation_prompt=True,         )          expected_prompt = '''<BO...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `add_prefix_space`

Occurrences: 2

Context: ...     tokenizer_w_prefix = self.get_rust_tokenizer(add_prefix_space=True)         tokenizer_wo_prefix = self.get_rust...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `apply_grounded_generation_template`

Occurrences: 1

Context: ...]          grounded_generation_prompt = tokenizer.apply_grounded_generation_template(             conversation,             documents=...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `apply_tool_use_template`

Occurrences: 1

Context: ...},         ]          tool_use_prompt = tokenizer.apply_tool_use_template(             conversation,             tools=tool...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...|>",         ]         decoded_tokens = tokenizer.batch_decode(computed_tokens)         self.assertListEqual(dec...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `batch_encode_plus`

Occurrences: 5

Context: ...],         ]          computed_tokens = tokenizer.batch_encode_plus(INPUT_SENTENCES)["input_ids"]         self.assert...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ...eForCausalLM"     special_tokens_map = {         "bos_token": "<BOS_TOKEN>",         "eos_token": "<|END_OF_T...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `citation_mode`

Occurrences: 1

Context: ...ion,             documents=documents,             citation_mode="accurate",  # or "fast"             tokenize=Fal...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `computed_tokens`

Occurrences: 3

Context: ...6, 257, 930, 97, 239, 435, 8],         ]          computed_tokens = tokenizer.batch_encode_plus(INPUT_SENTENCES)["i...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `decoded_tokens`

Occurrences: 2

Context: ...lazy dog<|END_OF_TURN_TOKEN|>",         ]         decoded_tokens = tokenizer.batch_decode(computed_tokens)        ...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `directly_answer`

Occurrences: 2

Context: ...        },             {                 "name": "directly_answer",                 "description": "Calls a standar...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `document`

Occurrences: 6

Context: ...       "description": "Returns a list of relevant document snippets for a textual query retrieved from the i...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `encode_plus`

Occurrences: 3

Context: ...ength=max_length)                     tokenizer_r.encode_plus(s, max_length=max_length)                      to...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ... = {         "bos_token": "<BOS_TOKEN>",         "eos_token": "<|END_OF_TURN_TOKEN|>",         "unk_token": "...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `expected_prompt`

Occurrences: 4

Context: ...   add_generation_prompt=True,         )          expected_prompt = '''<BOS_TOKEN><|START_OF_TURN_TOKEN|><|SYSTEM_T...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...UpClass()         tokenizer = CohereTokenizerFast.from_pretrained("hf-internal-testing/tiny-random-CohereForCausalL...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ... from_pretrained_vocab_key = "tokenizer_file"     from_pretrained_id = "hf-internal-testing/tiny-random-CohereForCausa...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `from_pretrained_vocab_key`

Occurrences: 1

Context: ...enizer = True     test_slow_tokenizer = False     from_pretrained_vocab_key = "tokenizer_file"     from_pretrained_id = "hf-i...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 7

Context: ...trained(cls.tmpdirname)      @classmethod     def get_rust_tokenizer(cls, pretrained_name=None, **kwargs):         _kw...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `grounded_generation_prompt`

Occurrences: 2

Context: ...ns only live in Antarctica."},         ]          grounded_generation_prompt = tokenizer.apply_grounded_generation_template(  ...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...s = tokenizer.batch_encode_plus(INPUT_SENTENCES)["input_ids"]         self.assertListEqual(TARGET_TOKENS, com...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `internet_search`

Occurrences: 2

Context: ... tools = [             {                 "name": "internet_search",                 "description": "Returns a list ...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `max_length`

Occurrences: 29

Context: ...NPUT_SENTENCES_W_BOS)      def test_padding(self, max_length=10):         for tokenizer, pretrained_name, kwar...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `max_model_input_sizes`

Occurrences: 1

Context: ... test_pretrained_model_lists(self):         # No `max_model_input_sizes` for Cohere model         self.assertGreaterEqual...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `pad_token`

Occurrences: 3

Context: ..._TOKEN|>",         "unk_token": "<UNK>",         "pad_token": "<PAD>",     }      @classmethod     def setUpC...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `parameter_definitions`

Occurrences: 2

Context: ...ry retrieved from the internet",                 "parameter_definitions": {                     "query": {"description": ...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `pretrained_name`

Occurrences: 7

Context: ...     @classmethod     def get_rust_tokenizer(cls, pretrained_name=None, **kwargs):         _kwargs = copy.deepcopy(...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `pretrained_vocab_files_map`

Occurrences: 2

Context: ... self.assertGreaterEqual(len(self.tokenizer_class.pretrained_vocab_files_map), 1)         self.assertGreaterEqual(len(list(sel...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `require_jinja`

Occurrences: 3

Context: ...Fast from transformers.testing_utils import (     require_jinja,     require_tokenizers,     require_torch_multi_...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...ers.testing_utils import (     require_jinja,     require_tokenizers,     require_torch_multi_accelerator, )  from ......

[View in documentation](test_tokenization_cohere.py_docs.md)

### `require_torch_multi_accelerator`

Occurrences: 2

Context: ... (     require_jinja,     require_tokenizers,     require_torch_multi_accelerator, )  from ...test_tokenization_common import Token...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 1

Context: ...st.TestCase):     slow_tokenizer_class = None     rust_tokenizer_class = CohereTokenizerFast     tokenizer_class = Coher...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...tiny-random-CohereForCausalLM")         tokenizer.save_pretrained(cls.tmpdirname)      @classmethod     def get_rus...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ..._token": "<PAD>",     }      @classmethod     def setUpClass(cls):         super().setUpClass()         tokeni...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     slow_tokenizer_class = None     rust_tokenizer_class = CohereTokenizer...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `special_tokens_map`

Occurrences: 2

Context: ...ternal-testing/tiny-random-CohereForCausalLM"     special_tokens_map = {         "bos_token": "<BOS_TOKEN>",         "...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `test_add_prefix_space_fast`

Occurrences: 1

Context: ...nded_generation_prompt, expected_prompt)      def test_add_prefix_space_fast(self):         tokenizer_w_prefix = self.get_rust...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `test_encode_decode_with_spaces`

Occurrences: 1

Context: ...ow tokenizer. Cohere does not have one!")     def test_encode_decode_with_spaces(self):         return      def test_encodings_fro...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `test_encodings_from_sample_data`

Occurrences: 1

Context: ...decode_with_spaces(self):         return      def test_encodings_from_sample_data(self):         """         Assert that the create...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `test_padding`

Occurrences: 1

Context: ...l(decoded_tokens, INPUT_SENTENCES_W_BOS)      def test_padding(self, max_length=10):         for tokenizer, pret...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `test_pretrained_model_lists`

Occurrences: 1

Context: ... padding="max_length",                 )      def test_pretrained_model_lists(self):         # No `max_model_input_sizes` for C...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...ast     tokenizer_class = CohereTokenizerFast     test_rust_tokenizer = True     test_slow_tokenizer = False     from_p...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `test_slow_tokenizer`

Occurrences: 1

Context: ...eTokenizerFast     test_rust_tokenizer = True     test_slow_tokenizer = False     from_pretrained_vocab_key = "tokenize...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...,     require_torch_multi_accelerator, )  from ...test_tokenization_common import TokenizerTesterMixin   @require_tokenizers...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `test_tokenization_for_grounded_generation`

Occurrences: 1

Context: ...mpt, expected_prompt)      @require_jinja     def test_tokenization_for_grounded_generation(self):         tokenizer = self.get_rust_tokenize...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `test_tokenization_for_tool_use`

Occurrences: 1

Context: ...map.values())[0]), 1)      @require_jinja     def test_tokenization_for_tool_use(self):         tokenizer = self.get_rust_tokenize...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `test_torch_encode_plus_sent_to_model`

Occurrences: 2

Context: ...ugh.     @require_torch_multi_accelerator     def test_torch_encode_plus_sent_to_model(self):         super().test_torch_encode_plus_sen...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...mers import CohereTokenizerFast from transformers.testing_utils import (     require_jinja,     require_tokenizer...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `tokenizer_class`

Occurrences: 3

Context: ...   rust_tokenizer_class = CohereTokenizerFast     tokenizer_class = CohereTokenizerFast     test_rust_tokenizer = T...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `tokenizer_file`

Occurrences: 1

Context: ...okenizer = False     from_pretrained_vocab_key = "tokenizer_file"     from_pretrained_id = "hf-internal-testing/ti...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `tokenizer_r`

Occurrences: 14

Context: ....__name__} ({pretrained_name})"):                 tokenizer_r = self.get_rust_tokenizer(pretrained_name, **kwar...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `tokenizer_w_prefix`

Occurrences: 2

Context: ...    def test_add_prefix_space_fast(self):         tokenizer_w_prefix = self.get_rust_tokenizer(add_prefix_space=True) ...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `tokenizer_wo_prefix`

Occurrences: 2

Context: ...get_rust_tokenizer(add_prefix_space=True)         tokenizer_wo_prefix = self.get_rust_tokenizer(add_prefix_space=False)...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `tokenizers_list`

Occurrences: 1

Context: ...   for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with self.subTest(f"{tokenizer.__cla...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `tokens_w_prefix`

Occurrences: 2

Context: ...et_rust_tokenizer(add_prefix_space=False)         tokens_w_prefix = tokenizer_w_prefix.tokenize("Hey")         toke...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `tokens_wo_prefix`

Occurrences: 2

Context: ...efix = tokenizer_w_prefix.tokenize("Hey")         tokens_wo_prefix = tokenizer_wo_prefix.tokenize("Hey")         sel...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `tool_name`

Occurrences: 1

Context: ...on objects, for example: ```json [     {         "tool_name": title of the tool in the specification,        ...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `tool_use_prompt`

Occurrences: 2

Context: ...finitions": {},             },         ]          tool_use_prompt = tokenizer.apply_tool_use_template(             ...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...r the License.  import copy import unittest  from transformers import CohereTokenizerFast from transformers.test...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...from transformers import CohereTokenizerFast from transformers.testing_utils import (     require_jinja,     require_tokenizer...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...imitations under the License.  import copy import unittest  from transformers import CohereTokenizerFast fro...

[View in documentation](test_tokenization_cohere.py_docs.md)

### `unk_token`

Occurrences: 1

Context: ...   "eos_token": "<|END_OF_TURN_TOKEN|>",         "unk_token": "<UNK>",         "pad_token": "<PAD>",     }   ...

[View in documentation](test_tokenization_cohere.py_docs.md)

