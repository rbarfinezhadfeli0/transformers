# Keywords: test_tokenization_xglm.py

**File**: `tests/models/xglm/test_tokenization_xglm.py`
**Keywords extracted**: 55

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `SPIECE_UNDERLINE`

Occurrences: 19

Context: ... import cached_property  from transformers import SPIECE_UNDERLINE, XGLMTokenizer, XGLMTokenizerFast from transforme...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `SentencePiece`

Occurrences: 1

Context: ...        super().setUpClass()          # We have a SentencePiece fixture for testing         tokenizer = XGLMToken...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...LMTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "facebook/xglm-564M"  ...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...rs, slow  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sen...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `XGLMTokenizationTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class XGLMTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `add_special_tokens`

Occurrences: 2

Context: ...tokens)          ids = tokenizer.encode(sequence, add_special_tokens=False)         rust_ids = rust_tokenizer.encode(s...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...31, 7, 597, 32, 24, 3688, 9865, 5]],             'attention_mask': [[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, ...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `back_tokens`

Occurrences: 2

Context: ...2, 80, 6, 2, 4]             ],         )          back_tokens = tokenizer.convert_ids_to_tokens(ids)         se...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `big_tokenizer`

Occurrences: 3

Context: ...       ],         )      @cached_property     def big_tokenizer(self):         return XGLMTokenizer.from_pretrain...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ...e License.  import unittest from functools import cached_property  from transformers import SPIECE_UNDERLINE, XGLMT...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...    ],         )          back_tokens = tokenizer.convert_ids_to_tokens(ids)         self.assertListEqual(             ba...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 2

Context: ...      self.assertListEqual(             tokenizer.convert_tokens_to_ids(tokens),             [value + tokenizer.fairseq_o...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `expected_encoding`

Occurrences: 3

Context: ...zer_integration(self):         # fmt: off         expected_encoding = {             'input_ids': [[2, 108825, 1163, 1...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `fairseq_offset`

Occurrences: 2

Context: ...ns_to_ids(tokens),             [value + tokenizer.fairseq_offset for value in [285, 46, 10, 170, 382]],         ) ...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...big_tokenizer(self):         return XGLMTokenizer.from_pretrained("facebook/xglm-564M")      def test_rust_and_pyth...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "facebook/xglm-564M"     tokenizer_class = XGLM...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `functools`

Occurrences: 1

Context: ...itations under the License.  import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 2

Context: ...elf.get_tokenizer()         rust_tokenizer = self.get_rust_tokenizer()          sequence = "I was born in 92000, and t...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ...enizerFast from transformers.testing_utils import get_tests_dir, require_sentencepiece, require_tokenizers, slow ...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `get_tokenizer`

Occurrences: 5

Context: ...      token_id = 1          self.assertEqual(self.get_tokenizer()._convert_token_to_id(token), token_id)         ...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())          self.assertEqual(vocab_keys[0]...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...t: off         expected_encoding = {             'input_ids': [[2, 108825, 1163, 15, 88010, 473, 15898, 157, ...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `keep_accents`

Occurrences: 2

Context: ...g         tokenizer = XGLMTokenizer(SAMPLE_VOCAB, keep_accents=True)         tokenizer.save_pretrained(cls.tmpdi...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `model_name`

Occurrences: 1

Context: ... expected_encoding=expected_encoding,             model_name="facebook/xglm-564M",             padding=False, ...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `original_tokenizer_encodings`

Occurrences: 4

Context: ...s(self):         symbols = "Hello World!"         original_tokenizer_encodings = [2, 31227, 4447, 35]          self.assertListEq...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ... transformers.testing_utils import get_tests_dir, require_sentencepiece, require_tokenizers, slow  from ...test_tokenizat...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...tils import get_tests_dir, require_sentencepiece, require_tokenizers, slow  from ...test_tokenization_common import To...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `rust_ids`

Occurrences: 4

Context: ...ncode(sequence, add_special_tokens=False)         rust_ids = rust_tokenizer.encode(sequence, add_special_tok...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `rust_tokenizer`

Occurrences: 5

Context: ...         tokenizer = self.get_tokenizer()         rust_tokenizer = self.get_rust_tokenizer()          sequence = "...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 1

Context: ...glm-564M"     tokenizer_class = XGLMTokenizer     rust_tokenizer_class = XGLMTokenizerFast     test_rust_tokenizer = Tru...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `rust_tokens`

Occurrences: 2

Context: ...    tokens = tokenizer.tokenize(sequence)         rust_tokens = rust_tokenizer.tokenize(sequence)         self....

[View in documentation](test_tokenization_xglm.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...AMPLE_VOCAB, keep_accents=True)         tokenizer.save_pretrained(cls.tmpdirname)      def test_convert_token_and_i...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...st_sentencepiece = True      @classmethod     def setUpClass(cls):         super().setUpClass()          # We ...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `test_convert_token_and_id`

Occurrences: 1

Context: ...okenizer.save_pretrained(cls.tmpdirname)      def test_convert_token_and_id(self):         """Test ``_convert_token_to_id`` a...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ...(self.get_tokenizer().vocab_size, 1_008)      def test_full_tokenizer(self):         tokenizer = XGLMTokenizer(SAMPLE_V...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `test_get_vocab`

Occurrences: 1

Context: ...)._convert_id_to_token(token_id), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokeniz...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `test_rust_and_python_full_tokenizers`

Occurrences: 1

Context: ...er.from_pretrained("facebook/xglm-564M")      def test_rust_and_python_full_tokenizers(self):         if not self.test_rust_tokenizer:  ...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 3

Context: ...     rust_tokenizer_class = XGLMTokenizerFast     test_rust_tokenizer = True     test_sentencepiece = True      @classm...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `test_sentencepiece`

Occurrences: 2

Context: ...terMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sentencepiece.model")   @require_sentencepiece @require_tokeniz...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `test_tokenization_base_easy_symbols`

Occurrences: 1

Context: ...assertListEqual(ids, rust_ids)      @slow     def test_tokenization_base_easy_symbols(self):         symbols = "Hello World!"         o...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `test_tokenization_base_hard_symbols`

Occurrences: 1

Context: ...big_tokenizer.encode(symbols))      @slow     def test_tokenization_base_hard_symbols(self):         symbols = (             'This is a...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ..._sentencepiece, require_tokenizers, slow  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `test_tokenizer_integration`

Occurrences: 1

Context: ...big_tokenizer.encode(symbols))      @slow     def test_tokenizer_integration(self):         # fmt: off         expected_encodi...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `test_vocab_size`

Occurrences: 1

Context: ...self.assertEqual(len(vocab_keys), 1_008)      def test_vocab_size(self):         self.assertEqual(self.get_tokenize...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...GLMTokenizer, XGLMTokenizerFast from transformers.testing_utils import get_tests_dir, require_sentencepiece, requ...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `token_id`

Occurrences: 3

Context: ...id_to_token``."""         token = "<pad>"         token_id = 1          self.assertEqual(self.get_tokenizer(...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...    from_pretrained_id = "facebook/xglm-564M"     tokenizer_class = XGLMTokenizer     rust_tokenizer_class = XGLMTo...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `tokenizer_integration_test_util`

Occurrences: 1

Context: ...  }  # noqa: E501         # fmt: on          self.tokenizer_integration_test_util(             expected_encoding=expected_encoding,...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...ttest from functools import cached_property  from transformers import SPIECE_UNDERLINE, XGLMTokenizer, XGLMToken...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ..._UNDERLINE, XGLMTokenizer, XGLMTokenizerFast from transformers.testing_utils import get_tests_dir, require_sentencepiece, requ...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest from functools import cached_property  from trans...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `vocab_keys`

Occurrences: 4

Context: ...d), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())  ...

[View in documentation](test_tokenization_xglm.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...f):         self.assertEqual(self.get_tokenizer().vocab_size, 1_008)      def test_full_tokenizer(self):      ...

[View in documentation](test_tokenization_xglm.py_docs.md)

