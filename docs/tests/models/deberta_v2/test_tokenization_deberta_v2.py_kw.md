# Keywords: test_tokenization_deberta_v2.py

**File**: `tests/models/deberta_v2/test_tokenization_deberta_v2.py`
**Keywords extracted**: 70

---

## Keyword Index

### `DebertaV2TokenizationTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class DebertaV2TokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `DebertaV2Tokenizer`

Occurrences: 11

Context: ...cense.  import unittest  from transformers import DebertaV2Tokenizer, DebertaV2TokenizerFast from transformers.testing...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `SentencePiece`

Occurrences: 1

Context: ...        super().setUpClass()          # We have a SentencePiece fixture for testing         tokenizer = DebertaV2...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...V2TokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "microsoft/deberta-v2-...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...rs, slow  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/spiece.m...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `add_special_tokens`

Occurrences: 20

Context: ....convert_ids_to_tokens(tokenizer.encode(sequence, add_special_tokens=False))          self.assertListEqual(tokens, tok...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..., 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]], 'attention_mask': [[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, ...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `back_tokens`

Occurrences: 4

Context: ...lf.assertListEqual(tokens, tokens_target)         back_tokens = tokenizer.convert_ids_to_tokens(ids)         se...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `back_tokens_target`

Occurrences: 6

Context: ...= ["▁", "T", "his", "▁is", "▁a", "▁test"]         back_tokens_target = ["▁", "<unk>", "his", "▁is", "▁a", "▁test"]    ...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ...nce build")          encoded_sentence = tokenizer.build_inputs_with_special_tokens(text)         encoded_pair = tokenizer.build_inpu...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `cls_token_id`

Occurrences: 2

Context: ...ext, text_2)          self.assertEqual([tokenizer.cls_token_id] + text + [tokenizer.sep_token_id], encoded_sente...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 18

Context: ...", do_lower_case=True)         tokens = tokenizer.convert_ids_to_tokens(tokenizer.encode(sequence, add_special_tokens=Fal...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `do_lower_case`

Occurrences: 10

Context: ...bertaV2Tokenizer(SAMPLE_VOCAB, unk_token="<unk>", do_lower_case=True)         tokens = tokenizer.convert_ids_to_t...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `encoded_pair`

Occurrences: 2

Context: ...er.build_inputs_with_special_tokens(text)         encoded_pair = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `encoded_sentence`

Occurrences: 2

Context: ...tokenizer.encode("multi-sequence build")          encoded_sentence = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `expected_encoding`

Occurrences: 3

Context: ...    def test_tokenizer_integration(self):         expected_encoding = {'input_ids': [[1, 39867, 36, 19390, 486, 27, 3...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "microsoft/deberta-v2-xlarge"     tokenizer_cla...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `get_input_output_texts`

Occurrences: 1

Context: ...okenizer.save_pretrained(cls.tmpdirname)      def get_input_output_texts(self, tokenizer):         input_text = "this is a...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 2

Context: ...elf.get_tokenizer()         rust_tokenizer = self.get_rust_tokenizer()          sequence = "I was born in 92000, and t...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ...enizerFast from transformers.testing_utils import get_tests_dir, require_sentencepiece, require_tokenizers, slow ...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `get_tokenizer`

Occurrences: 5

Context: ...      token_id = 0          self.assertEqual(self.get_tokenizer()._convert_token_to_id(token), token_id)         ...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())         self.assertEqual(vocab_keys[0],...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `ids_target`

Occurrences: 6

Context: ...elf):         sequence = "This is a test"         ids_target = [13, 1, 4398, 25, 21, 1289]         tokens_targ...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ..._integration(self):         expected_encoding = {'input_ids': [[1, 39867, 36, 19390, 486, 27, 35052, 81436, 1...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `input_text`

Occurrences: 2

Context: ... get_input_output_texts(self, tokenizer):         input_text = "this is a test"         output_text = "this is...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `keep_accents`

Occurrences: 2

Context: ...bertaV2Tokenizer(SAMPLE_VOCAB, unk_token="<unk>", keep_accents=True)         rust_tokenizer = DebertaV2Tokenizer...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `model_name`

Occurrences: 1

Context: ... expected_encoding=expected_encoding,             model_name="microsoft/deberta-v2-xlarge",             revisi...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `output_text`

Occurrences: 2

Context: ...r):         input_text = "this is a test"         output_text = "this is a test"         return input_text, out...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ... transformers.testing_utils import get_tests_dir, require_sentencepiece, require_tokenizers, slow  from ...test_tokenizat...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...tils import get_tests_dir, require_sentencepiece, require_tokenizers, slow  from ...test_tokenization_common import To...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `rust_back_tokens`

Occurrences: 4

Context: ...sertListEqual(rust_tokens, tokens_target)         rust_back_tokens = rust_tokenizer.convert_ids_to_tokens(rust_ids) ...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `rust_ids`

Occurrences: 10

Context: ...ncode(sequence, add_special_tokens=False)         rust_ids = rust_tokenizer.encode(sequence, add_special_tok...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `rust_tokenizer`

Occurrences: 31

Context: ...f.assertListEqual(tokens, tokens_target)          rust_tokenizer = DebertaV2TokenizerFast(SAMPLE_VOCAB, unk_token=...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 1

Context: ...rge"     tokenizer_class = DebertaV2Tokenizer     rust_tokenizer_class = DebertaV2TokenizerFast     test_sentencepiece =...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `rust_tokens`

Occurrences: 18

Context: ...B, unk_token="<unk>", do_lower_case=True)         rust_tokens = rust_tokenizer.convert_ids_to_tokens(rust_token...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...AMPLE_VOCAB, unk_token="<unk>")         tokenizer.save_pretrained(cls.tmpdirname)      def get_input_output_texts(s...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `sep_token_id`

Occurrences: 3

Context: ...qual([tokenizer.cls_token_id] + text + [tokenizer.sep_token_id], encoded_sentence)         self.assertEqual(    ...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...iece_ignore_case = True      @classmethod     def setUpClass(cls):         super().setUpClass()          # We ...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `split_by_punct`

Occurrences: 10

Context: ...bertaV2Tokenizer(SAMPLE_VOCAB, unk_token="<unk>", split_by_punct=True)         tokens = tokenizer.convert_ids_to_t...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `test_convert_token_and_id`

Occurrences: 1

Context: ..."         return input_text, output_text      def test_convert_token_and_id(self):         """Test ``_convert_token_to_id`` a...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `test_do_lower_case`

Occurrences: 1

Context: ...self.get_tokenizer().vocab_size, 30_000)      def test_do_lower_case(self):         # fmt: off         sequence = " \t...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `test_do_lower_case_false_split_by_punct`

Occurrences: 1

Context: ...ertListEqual(rust_tokens, tokens_target)      def test_do_lower_case_false_split_by_punct(self):         # fmt: off         sequence = "I w...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `test_do_lower_case_false_split_by_punct_false`

Occurrences: 1

Context: ...ertListEqual(rust_tokens, tokens_target)      def test_do_lower_case_false_split_by_punct_false(self):         # fmt: off         sequence = " \t...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `test_do_lower_case_split_by_punct`

Occurrences: 1

Context: ...ertListEqual(rust_tokens, tokens_target)      def test_do_lower_case_split_by_punct(self):         # fmt: off         sequence = "I w...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `test_do_lower_case_split_by_punct_false`

Occurrences: 1

Context: ...ertListEqual(rust_tokens, tokens_target)      def test_do_lower_case_split_by_punct_false(self):         # fmt: off         sequence = "I w...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ...     self.assertListEqual(ids, rust_ids)      def test_full_tokenizer(self):         sequence = "This is a test"       ...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `test_get_vocab`

Occurrences: 1

Context: ...)._convert_id_to_token(token_id), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokeniz...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `test_rust_and_python_full_tokenizers`

Occurrences: 1

Context: ...ertListEqual(rust_tokens, tokens_target)      def test_rust_and_python_full_tokenizers(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `test_sentencepiece`

Occurrences: 1

Context: ...rust_tokenizer_class = DebertaV2TokenizerFast     test_sentencepiece = True     test_sentencepiece_ignore_case = True ...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `test_sentencepiece_ignore_case`

Occurrences: 1

Context: ...V2TokenizerFast     test_sentencepiece = True     test_sentencepiece_ignore_case = True      @classmethod     def setUpClass(cls):...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `test_sentencepiece_tokenize_and_convert_tokens_to_string`

Occurrences: 1

Context: ...tokenizer due to a bug in the fast one.")     def test_sentencepiece_tokenize_and_convert_tokens_to_string(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `test_sentencepiece_tokenize_and_decode`

Occurrences: 1

Context: ...tokenizer due to a bug in the fast one.")     def test_sentencepiece_tokenize_and_decode(self):         pass      def test_split_by_punct(...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `test_sequence_builders`

Occurrences: 1

Context: ...al(rust_back_tokens, back_tokens_target)      def test_sequence_builders(self):         tokenizer = DebertaV2Tokenizer(SAM...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `test_split_by_punct`

Occurrences: 1

Context: ..._tokenize_and_decode(self):         pass      def test_split_by_punct(self):         # fmt: off         sequence = "I w...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ..._sentencepiece, require_tokenizers, slow  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `test_tokenizer_integration`

Occurrences: 1

Context: ...       encoded_pair,         )      @slow     def test_tokenizer_integration(self):         expected_encoding = {'input_ids': ...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `test_vocab_size`

Occurrences: 1

Context: ...elf.assertEqual(len(vocab_keys), 30_001)      def test_vocab_size(self):         self.assertEqual(self.get_tokenize...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...kenizer, DebertaV2TokenizerFast from transformers.testing_utils import get_tests_dir, require_sentencepiece, requ...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `token_id`

Occurrences: 3

Context: ...id_to_token``."""         token = "<pad>"         token_id = 0          self.assertEqual(self.get_tokenizer(...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ..., 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]], 'token_type_ids': [[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, ...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...pretrained_id = "microsoft/deberta-v2-xlarge"     tokenizer_class = DebertaV2Tokenizer     rust_tokenizer_class = D...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `tokenizer_integration_test_util`

Occurrences: 1

Context: ...0, 0, 0, 0, 0, 0, 0]]}  # fmt: skip          self.tokenizer_integration_test_util(             expected_encoding=expected_encoding,...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `tokens_target`

Occurrences: 24

Context: ... sequence = " \tHeLLo!how  \n Are yoU?  "         tokens_target = ["▁hello", "!", "how", "▁are", "▁you", "?"]    ...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...tations under the License.  import unittest  from transformers import DebertaV2Tokenizer, DebertaV2TokenizerFast...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...t DebertaV2Tokenizer, DebertaV2TokenizerFast from transformers.testing_utils import get_tests_dir, require_sentencepiece, requ...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...ions and # limitations under the License.  import unittest  from transformers import DebertaV2Tokenizer, Deb...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `unk_token`

Occurrences: 15

Context: ...     tokenizer = DebertaV2Tokenizer(SAMPLE_VOCAB, unk_token="<unk>")         tokenizer.save_pretrained(cls.tm...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `vocab_keys`

Occurrences: 5

Context: ...d), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())  ...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...f):         self.assertEqual(self.get_tokenizer().vocab_size, 30_000)      def test_do_lower_case(self):      ...

[View in documentation](test_tokenization_deberta_v2.py_docs.md)

