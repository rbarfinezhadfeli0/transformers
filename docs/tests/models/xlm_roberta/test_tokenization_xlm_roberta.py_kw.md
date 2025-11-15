# Keywords: test_tokenization_xlm_roberta.py

**File**: `tests/models/xlm_roberta/test_tokenization_xlm_roberta.py`
**Keywords extracted**: 69

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `SPIECE_UNDERLINE`

Occurrences: 19

Context: ... import cached_property  from transformers import SPIECE_UNDERLINE, XLMRobertaTokenizer, XLMRobertaTokenizerFast fro...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `SentencePiece`

Occurrences: 1

Context: ...        super().setUpClass()          # We have a SentencePiece fixture for testing         tokenizer = XLMRobert...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...taTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "FacebookAI/xlm-robert...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...rs, slow  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sen...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `XLMRobertaTokenizationTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class XLMRobertaTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `add_special_tokens`

Occurrences: 2

Context: ...tokens)          ids = tokenizer.encode(sequence, add_special_tokens=False)         rust_ids = rust_tokenizer.encode(s...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..., 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]], 'attention_mask': [[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, ...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `back_tokens`

Occurrences: 2

Context: ...nk: 2 + 1 = 3 ^             ],         )          back_tokens = tokenizer.convert_ids_to_tokens(ids)         se...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `big_tokenizer`

Occurrences: 3

Context: ...rmtree(tmpdirname2)      @cached_property     def big_tokenizer(self):         return XLMRobertaTokenizer.from_pr...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ...rt tempfile import unittest from functools import cached_property  from transformers import SPIECE_UNDERLINE, XLMRo...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...    ],         )          back_tokens = tokenizer.convert_ids_to_tokens(ids)         self.assertListEqual(             ba...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 2

Context: ...      self.assertListEqual(             tokenizer.convert_tokens_to_ids(tokens),             [value + tokenizer.fairseq_o...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `expected_encoding`

Occurrences: 3

Context: ...    def test_tokenizer_integration(self):         expected_encoding = {'input_ids': [[0, 11062, 82772, 7, 15, 82772, ...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `fairseq_offset`

Occurrences: 2

Context: ...ns_to_ids(tokens),             [value + tokenizer.fairseq_offset for value in [285, 46, 10, 170, 382]],         ) ...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ...me way                 tokenizer_rp = tokenizer_r.from_pretrained(tmpdirname2)                 tokenizer_pp = token...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "FacebookAI/xlm-roberta-base"     tokenizer_cla...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `functools`

Occurrences: 1

Context: ...mport shutil import tempfile import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 3

Context: ...ined_name})"):                 tokenizer_r = self.get_rust_tokenizer(pretrained_name, **kwargs)                 tokeni...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ...enizerFast from transformers.testing_utils import get_tests_dir, require_sentencepiece, require_tokenizers, slow ...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `get_tokenizer`

Occurrences: 6

Context: ...      token_id = 1          self.assertEqual(self.get_tokenizer()._convert_token_to_id(token), token_id)         ...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())          self.assertEqual(vocab_keys[0]...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ..._integration(self):         expected_encoding = {'input_ids': [[0, 11062, 82772, 7, 15, 82772, 538, 51529, 23...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `keep_accents`

Occurrences: 2

Context: ...    tokenizer = XLMRobertaTokenizer(SAMPLE_VOCAB, keep_accents=True)         tokenizer.save_pretrained(cls.tmpdi...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `legacy_format`

Occurrences: 4

Context: ...dirname2)                  # Save tokenizer rust, legacy_format=True                 tmpdirname2 = tempfile.mkdte...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `model_name`

Occurrences: 1

Context: ... expected_encoding=expected_encoding,             model_name="FacebookAI/xlm-roberta-base",             revisi...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `original_tokenizer_encodings`

Occurrences: 4

Context: ...s(self):         symbols = "Hello World!"         original_tokenizer_encodings = [0, 35378, 6661, 38, 2]         # xlmr = torch....

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `pretrained_name`

Occurrences: 4

Context: ...ing/tiny-xlm-roberta", {})         for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ... transformers.testing_utils import get_tests_dir, require_sentencepiece, require_tokenizers, slow  from ...test_tokenizat...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...tils import get_tests_dir, require_sentencepiece, require_tokenizers, slow  from ...test_tokenization_common import To...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `rust_ids`

Occurrences: 4

Context: ...ncode(sequence, add_special_tokens=False)         rust_ids = rust_tokenizer.encode(sequence, add_special_tok...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `rust_tokenizer`

Occurrences: 5

Context: ...         tokenizer = self.get_tokenizer()         rust_tokenizer = self.get_rust_tokenizer()          sequence = "...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 2

Context: ...se"     tokenizer_class = XLMRobertaTokenizer     rust_tokenizer_class = XLMRobertaTokenizerFast     test_rust_tokenizer...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `rust_tokens`

Occurrences: 2

Context: ...    tokens = tokenizer.tokenize(sequence)         rust_tokens = rust_tokenizer.tokenize(sequence)         self....

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `save_pretrained`

Occurrences: 7

Context: ...AMPLE_VOCAB, keep_accents=True)         tokenizer.save_pretrained(cls.tmpdirname)      def test_convert_token_and_i...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...st_sentencepiece = True      @classmethod     def setUpClass(cls):         super().setUpClass()          # We ...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `shutil`

Occurrences: 4

Context: ...ions and # limitations under the License.  import shutil import tempfile import unittest from functools im...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `special_tokens_map`

Occurrences: 3

Context: ...nd Python                 for key in tokenizer_pp.special_tokens_map:                     self.assertTrue(hasattr(toke...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...itations under the License.  import shutil import tempfile import unittest from functools import cached_prop...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `test_convert_token_and_id`

Occurrences: 1

Context: ...okenizer.save_pretrained(cls.tmpdirname)      def test_convert_token_and_id(self):         """Test ``_convert_token_to_id`` a...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ...(self.get_tokenizer().vocab_size, 1_002)      def test_full_tokenizer(self):         tokenizer = XLMRobertaTokenizer(SA...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `test_get_vocab`

Occurrences: 1

Context: ...)._convert_id_to_token(token_id), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokeniz...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `test_rust_and_python_full_tokenizers`

Occurrences: 1

Context: ...retrained("FacebookAI/xlm-roberta-base")      def test_rust_and_python_full_tokenizers(self):         if not self.test_rust_tokenizer:  ...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 3

Context: ...ust_tokenizer_class = XLMRobertaTokenizerFast     test_rust_tokenizer = True     test_sentencepiece = True      @classm...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `test_save_pretrained`

Occurrences: 1

Context: ...test_tokenization_common to speed up test     def test_save_pretrained(self):         if not self.test_slow_tokenizer:  ...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `test_sentencepiece`

Occurrences: 2

Context: ...terMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sentencepiece.model")   @require_sentencepiece @require_tokeniz...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `test_slow_tokenizer`

Occurrences: 2

Context: ...f test_save_pretrained(self):         if not self.test_slow_tokenizer:             # as we don't have a slow version, w...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `test_tokenization_base_easy_symbols`

Occurrences: 1

Context: ...assertListEqual(ids, rust_ids)      @slow     def test_tokenization_base_easy_symbols(self):         symbols = "Hello World!"         o...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `test_tokenization_base_hard_symbols`

Occurrences: 1

Context: ...big_tokenizer.encode(symbols))      @slow     def test_tokenization_base_hard_symbols(self):         symbols = (             'This is a...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `test_tokenization_common`

Occurrences: 2

Context: ..._sentencepiece, require_tokenizers, slow  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `test_tokenizer_integration`

Occurrences: 1

Context: ...big_tokenizer.encode(symbols))      @slow     def test_tokenizer_integration(self):         expected_encoding = {'input_ids': ...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `test_vocab_size`

Occurrences: 1

Context: ...self.assertEqual(len(vocab_keys), 1_002)      def test_vocab_size(self):         self.assertEqual(self.get_tokenize...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...enizer, XLMRobertaTokenizerFast from transformers.testing_utils import get_tests_dir, require_sentencepiece, requ...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `token_id`

Occurrences: 3

Context: ...id_to_token``."""         token = "<pad>"         token_id = 1          self.assertEqual(self.get_tokenizer(...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...pretrained_id = "FacebookAI/xlm-roberta-base"     tokenizer_class = XLMRobertaTokenizer     rust_tokenizer_class = ...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `tokenizer_integration_test_util`

Occurrences: 1

Context: ...0, 0, 0, 0, 0, 0, 0]]}  # fmt: skip          self.tokenizer_integration_test_util(             expected_encoding=expected_encoding,...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `tokenizer_p`

Occurrences: 7

Context: ...enizer(pretrained_name, **kwargs)                 tokenizer_p = self.get_tokenizer(pretrained_name, **kwargs)  ...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `tokenizer_p_files`

Occurrences: 5

Context: ...er_r.save_pretrained(tmpdirname2)                 tokenizer_p_files = tokenizer_p.save_pretrained(tmpdirname2)       ...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `tokenizer_pp`

Occurrences: 8

Context: ...er_r.from_pretrained(tmpdirname2)                 tokenizer_pp = tokenizer_p.from_pretrained(tmpdirname2)       ...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `tokenizer_r`

Occurrences: 7

Context: ....__name__} ({pretrained_name})"):                 tokenizer_r = self.get_rust_tokenizer(pretrained_name, **kwar...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `tokenizer_r_files`

Occurrences: 9

Context: ...tmpdirname2 = tempfile.mkdtemp()                  tokenizer_r_files = tokenizer_r.save_pretrained(tmpdirname2)       ...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `tokenizer_rp`

Occurrences: 8

Context: ...g loads correctly in the same way                 tokenizer_rp = tokenizer_r.from_pretrained(tmpdirname2)       ...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `tokenizers_list`

Occurrences: 2

Context: ...st_slow_tokenizer is set to False")          self.tokenizers_list[0] = (self.rust_tokenizer_class, "hf-internal-tes...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...ttest from functools import cached_property  from transformers import SPIECE_UNDERLINE, XLMRobertaTokenizer, XLM...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...XLMRobertaTokenizer, XLMRobertaTokenizerFast from transformers.testing_utils import get_tests_dir, require_sentencepiece, requ...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...he License.  import shutil import tempfile import unittest from functools import cached_property  from trans...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `vocab_keys`

Occurrences: 5

Context: ...d), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())  ...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...f):         self.assertEqual(self.get_tokenizer().vocab_size, 1_002)      def test_full_tokenizer(self):      ...

[View in documentation](test_tokenization_xlm_roberta.py_docs.md)

