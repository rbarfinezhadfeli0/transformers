# Keywords: test_tokenization_qwen2.py

**File**: `tests/models/qwen2/test_tokenization_qwen2.py`
**Keywords extracted**: 73

---

## Keyword Index

### `AddedToken`

Occurrences: 2

Context: ...port os import unittest  from transformers import AddedToken, Qwen2Tokenizer, Qwen2TokenizerFast from transfor...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `AutoTokenizer`

Occurrences: 1

Context: ...需要的时间和资源。",             """```python\ntokenizer = AutoTokenizer.from_pretrained("Qwen/Qwen-tokenizer")\n"""      ...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `DistilBert`

Occurrences: 1

Context: ...purpose architectures (BERT, GPT-2, RoBERTa, XLM, DistilBert, XLNet...) for Natural "             "Language Un...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...pyright 2024 The Qwen team, Alibaba Group and the HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... languages and deep interoperability between Jax, PyTorch and TensorFlow.",             "🤗 Transformers 提供了...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `Qwen2TokenizationTest`

Occurrences: 1

Context: ... TokenizerTesterMixin   @require_tokenizers class Qwen2TokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `TensorFlow`

Occurrences: 1

Context: ...nd deep interoperability between Jax, PyTorch and TensorFlow.",             "🤗 Transformers 提供了可以轻松地下载并且训练先进的预...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...n2TokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "qwen/qwen-tokenizer" ...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...rs, slow  from ...test_tokenization_common import TokenizerTesterMixin   @require_tokenizers class Qwen2TokenizationTest...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 3

Context: ...ansformers.models.qwen2.tokenization_qwen2 import VOCAB_FILES_NAMES, bytes_to_unicode from transformers.testing_utils...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `add_tokens`

Occurrences: 1

Context: ...rue, normalized=False         )         tokenizer.add_tokens([im_start])          # `spaces_between_special_to...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...51643, 151643, 151643, 151643, 151643, 151643]], 'attention_mask': [[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, ...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `backend_tokenizer`

Occurrences: 1

Context: ...d             tokenizer_output_string = tokenizer.backend_tokenizer.normalizer.normalize_str(input_string)           ...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `bpe_tokens`

Occurrences: 2

Context: ... = self.get_input_output_texts(tokenizer)         bpe_tokens = [             "l",             "o",            ...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `bytes_to_unicode`

Occurrences: 2

Context: ...wen2.tokenization_qwen2 import VOCAB_FILES_NAMES, bytes_to_unicode from transformers.testing_utils import require_to...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...f):         # it only tests bert-base-uncased and clean_up_tokenization_spaces is not applicable to this tokenizer         pass ...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 2

Context: ... 270, 267]         self.assertListEqual(tokenizer.convert_tokens_to_ids(input_tokens), input_bpe_tokens)      @unittest.s...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `copy`

Occurrences: 4

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...#",         ]          cls.special_tokens_map = {"eos_token": "<|endoftext|>"}          cls.vocab_file = os.p...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `expected_encoding`

Occurrences: 3

Context: ... """tokenizer("世界，你好！")```""",         ]          expected_encoding = {'input_ids': [[8963, 388, 320, 69514, 3881, 43...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...e or cls.tmpdirname         return Qwen2Tokenizer.from_pretrained(pretrained_name, **kwargs)      @classmethod     ...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "qwen/qwen-tokenizer"     tokenizer_class = Qwe...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `from_pretrained_kwargs`

Occurrences: 1

Context: ...True     space_between_special_tokens = False     from_pretrained_kwargs = None     test_seq2seq = False      @classmethod...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `get_input_output_texts`

Occurrences: 2

Context: ...om_pretrained(pretrained_name, **kwargs)      def get_input_output_texts(self, tokenizer):         # this case should cove...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 2

Context: ...trained_name, **kwargs)      @classmethod     def get_rust_tokenizer(cls, pretrained_name=None, **kwargs):         _kw...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `get_tokenizer`

Occurrences: 5

Context: ...rite("\n".join(merges))      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         _kw...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `im_end`

Occurrences: 1

Context: ...         # that would be `"<|im_start|>"` and `"<|im_end|>"` in Qwen/Qwen2 Models         token_ids = [259...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `im_start`

Occurrences: 6

Context: ...`legacy_added_tokens`         # that would be `"<|im_start|>"` and `"<|im_end|>"` in Qwen/Qwen2 Models      ...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `input_bpe_tokens`

Occurrences: 2

Context: ...pe_tokens)          input_tokens = tokens         input_bpe_tokens = [75, 78, 86, 260, 259, 260, 220, 77, 68, 86, 26...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...)```""",         ]          expected_encoding = {'input_ids': [[8963, 388, 320, 69514, 3881, 438, 4510, 27414...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `input_string`

Occurrences: 3

Context: ...ese, we can make sure only NFC is applied         input_string = "\u03d2\u0301\u03d2\u0308\u017f\u0307"  # the N...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `input_text`

Occurrences: 2

Context: ...ing digits and merging symbols with \n\r)         input_text = "lower lower newer 010;}\n<|endoftext|>\u03d2\u...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `input_tokens`

Occurrences: 2

Context: ...self.assertListEqual(tokens, bpe_tokens)          input_tokens = tokens         input_bpe_tokens = [75, 78, 86, ...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `json`

Occurrences: 2

Context: ...mitations under the License.   import copy import json import os import unittest  from transformers impo...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `legacy_added_tokens`

Occurrences: 3

Context: ...l token: `"<|endfotext|>"` as eos, but it is not `legacy_added_tokens`         # special tokens in `spaces_between_spec...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `merges_file`

Occurrences: 3

Context: ...ame, VOCAB_FILES_NAMES["vocab_file"])         cls.merges_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `model_name`

Occurrences: 1

Context: ... expected_encoding=expected_encoding,             model_name="Qwen/Qwen-tokenizer",             revision="5909...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `normalize_str`

Occurrences: 1

Context: ...t_string = tokenizer.backend_tokenizer.normalizer.normalize_str(input_string)             self.assertEqual(tokeni...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `output_string`

Occurrences: 3

Context: ...\u03d2\u0308\u017f\u0307"  # the NFD form         output_string = "\u03d3\u03d4\u1e9b"  # the NFC form          i...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `output_text`

Occurrences: 2

Context: ...r newer 010;}\n<|endoftext|>\u03d2\u0301"         output_text = "lower lower newer 010;}\n<|endoftext|>\u03d3" ...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `prepare_for_tokenization`

Occurrences: 1

Context: ...           tokenizer_output_string, _ = tokenizer.prepare_for_tokenization(input_string)             self.assertEqual(tokeni...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `pretrained_name`

Occurrences: 8

Context: ...es))      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         _kwargs = copy.deepcopy(...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...to_unicode from transformers.testing_utils import require_tokenizers, slow  from ...test_tokenization_common import To...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 1

Context: ...kenizer"     tokenizer_class = Qwen2Tokenizer     rust_tokenizer_class = Qwen2TokenizerFast     test_slow_tokenizer = Tr...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `sequence_with_space`

Occurrences: 2

Context: ...ence = " lower<|endoftext|><|im_start|>;"         sequence_with_space = " lower<|endoftext|> <|im_start|> ;"          t...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...   test_seq2seq = False      @classmethod     def setUpClass(cls):         super().setUpClass()          # thi...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `single_word`

Occurrences: 1

Context: ...m_start = AddedToken(             "<|im_start|>", single_word=False, lstrip=False, rstrip=False, special=True, ...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `space_between_special_tokens`

Occurrences: 1

Context: ...kenizer = True     test_rust_tokenizer = True     space_between_special_tokens = False     from_pretrained_kwargs = None     tes...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `spaces_between_special_tokens`

Occurrences: 4

Context: ...f):         # Qwen2Tokenizer changes the default `spaces_between_special_tokens` in `decode` to False         if not self.test_sl...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `special_tokens_map`

Occurrences: 3

Context: ...120 #",             "# #",         ]          cls.special_tokens_map = {"eos_token": "<|endoftext|>"}          cls.voc...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `test_clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ization spaces as it is not applicable.")     def test_clean_up_tokenization_spaces(self):         # it only tests bert-base-uncased ...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `test_nfc_normalization`

Occurrences: 1

Context: ...pplicable to this tokenizer         pass      def test_nfc_normalization(self):         # per https://unicode.org/faq/norm...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `test_pretokenized_inputs`

Occurrences: 1

Context: ...retokenization as it is not reversible.")     def test_pretokenized_inputs(self):         # the test case in parent class us...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `test_python_full_tokenizer`

Occurrences: 1

Context: ..."         return input_text, output_text      def test_python_full_tokenizer(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 2

Context: ...2TokenizerFast     test_slow_tokenizer = True     test_rust_tokenizer = True     space_between_special_tokens = False  ...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `test_slow_tokenizer`

Occurrences: 6

Context: ...    rust_tokenizer_class = Qwen2TokenizerFast     test_slow_tokenizer = True     test_rust_tokenizer = True     space_b...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `test_slow_tokenizer_decode_spaces_between_special_tokens_default`

Occurrences: 1

Context: ...okenizer.tokenize(sequence)), token_ids)      def test_slow_tokenizer_decode_spaces_between_special_tokens_default(self):         # Qwen2Tokenizer changes the defau...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `test_slow_tokenizer_token_with_number_sign`

Occurrences: 1

Context: ...(tokenizer_output_string, output_string)      def test_slow_tokenizer_token_with_number_sign(self):         if not self.test_slow_tokenizer:  ...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...ng_utils import require_tokenizers, slow  from ...test_tokenization_common import TokenizerTesterMixin   @require_tokenizers...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `test_tokenizer_integration`

Occurrences: 1

Context: ...ns=True), sequence_with_space)      @slow     def test_tokenizer_integration(self):         sequences = [             "Transfo...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...B_FILES_NAMES, bytes_to_unicode from transformers.testing_utils import require_tokenizers, slow  from ...test_tok...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `token_ids`

Occurrences: 5

Context: ...set to False")          sequence = " ###"         token_ids = [268, 269]          tokenizer = self.get_tokeni...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...   from_pretrained_id = "qwen/qwen-tokenizer"     tokenizer_class = Qwen2Tokenizer     rust_tokenizer_class = Qwen2...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `tokenizer_integration_test_util`

Occurrences: 1

Context: ... 0, 0, 0, 0, 0, 0, 0]]}  # fmt: off          self.tokenizer_integration_test_util(             expected_encoding=expected_encoding,...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `tokenizer_output_string`

Occurrences: 4

Context: ...     tokenizer = self.get_tokenizer()             tokenizer_output_string, _ = tokenizer.prepare_for_tokenization(input_str...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `transformers`

Occurrences: 4

Context: ... copy import json import os import unittest  from transformers import AddedToken, Qwen2Tokenizer, Qwen2Tokenizer...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `transformers.models.qwen2.tokenization_qwen2`

Occurrences: 1

Context: ...dedToken, Qwen2Tokenizer, Qwen2TokenizerFast from transformers.models.qwen2.tokenization_qwen2 import VOCAB_FILES_NAMES, bytes_to_unicode from t...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...2 import VOCAB_FILES_NAMES, bytes_to_unicode from transformers.testing_utils import require_tokenizers, slow  from ...test_tok...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...cense.   import copy import json import os import unittest  from transformers import AddedToken, Qwen2Tokeni...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `uses`

Occurrences: 1

Context: ...ts(self):         # the test case in parent class uses str.split to "pretokenize",         # which eats ...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `vocab_file`

Occurrences: 3

Context: ...map = {"eos_token": "<|endoftext|>"}          cls.vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_qwen2.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: ...           "##",             ]         )          vocab_tokens = dict(zip(vocab, range(len(vocab))))          # ...

[View in documentation](test_tokenization_qwen2.py_docs.md)

