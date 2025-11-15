# Keywords: test_tokenization_xlnet.py

**File**: `tests/models/xlnet/test_tokenization_xlnet.py`
**Keywords extracted**: 51

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `SPIECE_UNDERLINE`

Occurrences: 37

Context: ...cense.  import unittest  from transformers import SPIECE_UNDERLINE, XLNetTokenizer, XLNetTokenizerFast from transfor...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `SentencePiece`

Occurrences: 1

Context: ...        super().setUpClass()          # We have a SentencePiece fixture for testing         tokenizer = XLNetToke...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...etTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "xlnet/xlnet-base-case...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...rs, slow  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sen...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `XLNetTokenizationTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class XLNetTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `add_special_tokens`

Occurrences: 2

Context: ...     text = tokenizer.encode("sequence builders", add_special_tokens=False)         text_2 = tokenizer.encode("multi-s...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..., 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2]], 'attention_mask': [[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, ...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `back_tokens`

Occurrences: 2

Context: ...7, 347, 3, 12, 66, 46, 72, 80, 6, 0, 4])          back_tokens = tokenizer.convert_ids_to_tokens(ids)         se...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ...kens=False)          encoded_sentence = tokenizer.build_inputs_with_special_tokens(text)         encoded_pair = tokenizer.build_inpu...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...2, 80, 6, 0, 4])          back_tokens = tokenizer.convert_ids_to_tokens(ids)         self.assertListEqual(             ba...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 2

Context: ..., "est"])          self.assertListEqual(tokenizer.convert_tokens_to_ids(tokens), [285, 46, 10, 170, 382])          tokens...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `do_lower_case`

Occurrences: 2

Context: ...         tokenizer = XLNetTokenizer(SAMPLE_VOCAB, do_lower_case=True)         tokens = tokenizer.tokenize("I was ...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `encoded_pair`

Occurrences: 2

Context: ...er.build_inputs_with_special_tokens(text)         encoded_pair = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `encoded_sentence`

Occurrences: 2

Context: ...quence build", add_special_tokens=False)          encoded_sentence = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `expected_encoding`

Occurrences: 3

Context: ...    def test_tokenizer_integration(self):         expected_encoding = {'input_ids': [[17, 21442, 270, 17, 10, 14645, ...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...uilders(self):         tokenizer = XLNetTokenizer.from_pretrained("xlnet/xlnet-base-cased")          text = tokeniz...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "xlnet/xlnet-base-cased"     tokenizer_class = ...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ...enizerFast from transformers.testing_utils import get_tests_dir, require_sentencepiece, require_tokenizers, slow ...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `get_tokenizer`

Occurrences: 4

Context: ...      token_id = 1          self.assertEqual(self.get_tokenizer()._convert_token_to_id(token), token_id)         ...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())          self.assertEqual(vocab_keys[0]...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ..._integration(self):         expected_encoding = {'input_ids': [[17, 21442, 270, 17, 10, 14645, 318, 34, 17, 4...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `keep_accents`

Occurrences: 2

Context: ...         tokenizer = XLNetTokenizer(SAMPLE_VOCAB, keep_accents=True)         tokenizer.save_pretrained(cls.tmpdi...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `model_name`

Occurrences: 1

Context: ... expected_encoding=expected_encoding,             model_name="xlnet/xlnet-base-cased",             revision="c...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ... transformers.testing_utils import get_tests_dir, require_sentencepiece, require_tokenizers, slow  from ...test_tokenizat...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...tils import get_tests_dir, require_sentencepiece, require_tokenizers, slow  from ...test_tokenization_common import To...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 1

Context: ...e-cased"     tokenizer_class = XLNetTokenizer     rust_tokenizer_class = XLNetTokenizerFast     test_rust_tokenizer = Tr...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...AMPLE_VOCAB, keep_accents=True)         tokenizer.save_pretrained(cls.tmpdirname)      def test_convert_token_and_i...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...st_sentencepiece = True      @classmethod     def setUpClass(cls):         super().setUpClass()          # We ...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `test_convert_token_and_id`

Occurrences: 1

Context: ...okenizer.save_pretrained(cls.tmpdirname)      def test_convert_token_and_id(self):         """Test ``_convert_token_to_id`` a...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ...(self.get_tokenizer().vocab_size, 1_000)      def test_full_tokenizer(self):         tokenizer = XLNetTokenizer(SAMPLE_...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `test_get_vocab`

Occurrences: 1

Context: ...)._convert_id_to_token(token_id), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokeniz...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...    rust_tokenizer_class = XLNetTokenizerFast     test_rust_tokenizer = True     test_sentencepiece = True      @classm...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `test_sentencepiece`

Occurrences: 2

Context: ...terMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sentencepiece.model")   @require_sentencepiece @require_tokeniz...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `test_sequence_builders`

Occurrences: 1

Context: ... ".",             ],         )      @slow     def test_sequence_builders(self):         tokenizer = XLNetTokenizer.from_pr...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ..._sentencepiece, require_tokenizers, slow  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `test_tokenizer_integration`

Occurrences: 1

Context: ...= text + [4] + text_2 + [4, 3]      @slow     def test_tokenizer_integration(self):         expected_encoding = {'input_ids': ...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `test_tokenizer_lower`

Occurrences: 1

Context: ...           ".",             ],         )      def test_tokenizer_lower(self):         tokenizer = XLNetTokenizer(SAMPLE_...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `test_tokenizer_no_lower`

Occurrences: 1

Context: ...enize("H\u00e9llo"), ["▁he", "ll", "o"])      def test_tokenizer_no_lower(self):         tokenizer = XLNetTokenizer(SAMPLE_...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `test_vocab_size`

Occurrences: 1

Context: ...self.assertEqual(len(vocab_keys), 1_006)      def test_vocab_size(self):         self.assertEqual(self.get_tokenize...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...etTokenizer, XLNetTokenizerFast from transformers.testing_utils import get_tests_dir, require_sentencepiece, requ...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `token_id`

Occurrences: 3

Context: ...t_id_to_token``."""         token = "<s>"         token_id = 1          self.assertEqual(self.get_tokenizer(...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...13894, 3380, 23, 95, 18, 17634, 2288, 9, 4, 3]], 'token_type_ids': [[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, ...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...from_pretrained_id = "xlnet/xlnet-base-cased"     tokenizer_class = XLNetTokenizer     rust_tokenizer_class = XLNet...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `tokenizer_integration_test_util`

Occurrences: 1

Context: ...1, 1, 1, 1, 1, 1, 1]]}  # fmt: skip          self.tokenizer_integration_test_util(             expected_encoding=expected_encoding,...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...tations under the License.  import unittest  from transformers import SPIECE_UNDERLINE, XLNetTokenizer, XLNetTok...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...NDERLINE, XLNetTokenizer, XLNetTokenizerFast from transformers.testing_utils import get_tests_dir, require_sentencepiece, requ...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  from transformers import SPIECE_UNDERLINE, XLNet...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `vocab_keys`

Occurrences: 5

Context: ...d), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())  ...

[View in documentation](test_tokenization_xlnet.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...f):         self.assertEqual(self.get_tokenizer().vocab_size, 1_000)      def test_full_tokenizer(self):      ...

[View in documentation](test_tokenization_xlnet.py_docs.md)

