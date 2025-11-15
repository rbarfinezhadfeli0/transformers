# Keywords: test_tokenization_albert.py

**File**: `tests/models/albert/test_tokenization_albert.py`
**Keywords extracted**: 58

---

## Keyword Index

### `AlbertTokenizationTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class AlbertTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_albert.py_docs.md)

### `AlbertTokenizer`

Occurrences: 5

Context: ...cense.  import unittest  from transformers import AlbertTokenizer, AlbertTokenizerFast from transformers.testing_ut...

[View in documentation](test_tokenization_albert.py_docs.md)

### `AlbertTokenizerFast`

Occurrences: 2

Context: ...ittest  from transformers import AlbertTokenizer, AlbertTokenizerFast from transformers.testing_utils import get_tests_...

[View in documentation](test_tokenization_albert.py_docs.md)

### `SentencePiece`

Occurrences: 1

Context: ...        super().setUpClass()          # We have a SentencePiece fixture for testing         tokenizer = AlbertTok...

[View in documentation](test_tokenization_albert.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...rtTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "albert/albert-base-v1...

[View in documentation](test_tokenization_albert.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...rs, slow  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/spiece.m...

[View in documentation](test_tokenization_albert.py_docs.md)

### `add_special_tokens`

Occurrences: 2

Context: ...tokens)          ids = tokenizer.encode(sequence, add_special_tokens=False)         rust_ids = rust_tokenizer.encode(s...

[View in documentation](test_tokenization_albert.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..._integration(self):         expected_encoding = {'attention_mask': [[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, ...

[View in documentation](test_tokenization_albert.py_docs.md)

### `back_tokens`

Occurrences: 2

Context: ..., 3050, 15, 17, 48, 25, 8256, 18, 1, 9])          back_tokens = tokenizer.convert_ids_to_tokens(ids)         se...

[View in documentation](test_tokenization_albert.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ...nce build")          encoded_sentence = tokenizer.build_inputs_with_special_tokens(text)         encoded_pair = tokenizer.build_inpu...

[View in documentation](test_tokenization_albert.py_docs.md)

### `cls_token_id`

Occurrences: 2

Context: ...2)          assert encoded_sentence == [tokenizer.cls_token_id] + text + [tokenizer.sep_token_id]         assert...

[View in documentation](test_tokenization_albert.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...8256, 18, 1, 9])          back_tokens = tokenizer.convert_ids_to_tokens(ids)         self.assertListEqual(             ba...

[View in documentation](test_tokenization_albert.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 2

Context: ..."▁test"])          self.assertListEqual(tokenizer.convert_tokens_to_ids(tokens), [48, 25, 21, 1289])          tokens = to...

[View in documentation](test_tokenization_albert.py_docs.md)

### `encoded_pair`

Occurrences: 2

Context: ...er.build_inputs_with_special_tokens(text)         encoded_pair = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_albert.py_docs.md)

### `encoded_sentence`

Occurrences: 2

Context: ...tokenizer.encode("multi-sequence build")          encoded_sentence = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_albert.py_docs.md)

### `expected_encoding`

Occurrences: 3

Context: ...    def test_tokenizer_integration(self):         expected_encoding = {'attention_mask': [[1, 1, 1, 1, 1, 1, 1, 1, 1,...

[View in documentation](test_tokenization_albert.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "albert/albert-base-v1"     tokenizer_class = A...

[View in documentation](test_tokenization_albert.py_docs.md)

### `get_input_output_texts`

Occurrences: 1

Context: ...okenizer.save_pretrained(cls.tmpdirname)      def get_input_output_texts(self, tokenizer):         input_text = "this is a...

[View in documentation](test_tokenization_albert.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 2

Context: ...elf.get_tokenizer()         rust_tokenizer = self.get_rust_tokenizer()          sequence = "I was born in 92000, and t...

[View in documentation](test_tokenization_albert.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ...enizerFast from transformers.testing_utils import get_tests_dir, require_sentencepiece, require_tokenizers, slow ...

[View in documentation](test_tokenization_albert.py_docs.md)

### `get_tokenizer`

Occurrences: 5

Context: ...      token_id = 0          self.assertEqual(self.get_tokenizer()._convert_token_to_id(token), token_id)         ...

[View in documentation](test_tokenization_albert.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())          self.assertEqual(vocab_keys[0]...

[View in documentation](test_tokenization_albert.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ..., 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]], 'input_ids': [[2, 21970, 13, 5, 6092, 167, 28, 7103, 2153, 6...

[View in documentation](test_tokenization_albert.py_docs.md)

### `input_text`

Occurrences: 2

Context: ... get_input_output_texts(self, tokenizer):         input_text = "this is a test"         output_text = "this is...

[View in documentation](test_tokenization_albert.py_docs.md)

### `keep_accents`

Occurrences: 1

Context: ...        tokenizer = AlbertTokenizer(SAMPLE_VOCAB, keep_accents=True)          tokens = tokenizer.tokenize("This ...

[View in documentation](test_tokenization_albert.py_docs.md)

### `model_name`

Occurrences: 1

Context: ... expected_encoding=expected_encoding,             model_name="albert/albert-base-v2",             revision="6b...

[View in documentation](test_tokenization_albert.py_docs.md)

### `output_text`

Occurrences: 2

Context: ...r):         input_text = "this is a test"         output_text = "this is a test"         return input_text, out...

[View in documentation](test_tokenization_albert.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ... transformers.testing_utils import get_tests_dir, require_sentencepiece, require_tokenizers, slow  from ...test_tokenizat...

[View in documentation](test_tokenization_albert.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...tils import get_tests_dir, require_sentencepiece, require_tokenizers, slow  from ...test_tokenization_common import To...

[View in documentation](test_tokenization_albert.py_docs.md)

### `rust_ids`

Occurrences: 4

Context: ...ncode(sequence, add_special_tokens=False)         rust_ids = rust_tokenizer.encode(sequence, add_special_tok...

[View in documentation](test_tokenization_albert.py_docs.md)

### `rust_tokenizer`

Occurrences: 5

Context: ...         tokenizer = self.get_tokenizer()         rust_tokenizer = self.get_rust_tokenizer()          sequence = "...

[View in documentation](test_tokenization_albert.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 1

Context: ...ase-v1"     tokenizer_class = AlbertTokenizer     rust_tokenizer_class = AlbertTokenizerFast     test_rust_tokenizer = T...

[View in documentation](test_tokenization_albert.py_docs.md)

### `rust_tokens`

Occurrences: 2

Context: ...    tokens = tokenizer.tokenize(sequence)         rust_tokens = rust_tokenizer.tokenize(sequence)         self....

[View in documentation](test_tokenization_albert.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...= AlbertTokenizer(SAMPLE_VOCAB)         tokenizer.save_pretrained(cls.tmpdirname)      def get_input_output_texts(s...

[View in documentation](test_tokenization_albert.py_docs.md)

### `sep_token_id`

Occurrences: 3

Context: ...e == [tokenizer.cls_token_id] + text + [tokenizer.sep_token_id]         assert encoded_pair == [tokenizer.cls_to...

[View in documentation](test_tokenization_albert.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...iece_ignore_case = True      @classmethod     def setUpClass(cls):         super().setUpClass()          # We ...

[View in documentation](test_tokenization_albert.py_docs.md)

### `test_convert_token_and_id`

Occurrences: 1

Context: ..."         return input_text, output_text      def test_convert_token_and_id(self):         """Test ``_convert_token_to_id`` a...

[View in documentation](test_tokenization_albert.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ...     self.assertListEqual(ids, rust_ids)      def test_full_tokenizer(self):         tokenizer = AlbertTokenizer(SAMPLE...

[View in documentation](test_tokenization_albert.py_docs.md)

### `test_get_vocab`

Occurrences: 1

Context: ...)._convert_id_to_token(token_id), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokeniz...

[View in documentation](test_tokenization_albert.py_docs.md)

### `test_rust_and_python_full_tokenizers`

Occurrences: 1

Context: ...self.get_tokenizer().vocab_size, 30_000)      def test_rust_and_python_full_tokenizers(self):         if not self.test_rust_tokenizer:  ...

[View in documentation](test_tokenization_albert.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 3

Context: ...   rust_tokenizer_class = AlbertTokenizerFast     test_rust_tokenizer = True     test_sentencepiece = True     test_sen...

[View in documentation](test_tokenization_albert.py_docs.md)

### `test_sentencepiece`

Occurrences: 1

Context: ...tTokenizerFast     test_rust_tokenizer = True     test_sentencepiece = True     test_sentencepiece_ignore_case = True ...

[View in documentation](test_tokenization_albert.py_docs.md)

### `test_sentencepiece_ignore_case`

Occurrences: 1

Context: ...okenizer = True     test_sentencepiece = True     test_sentencepiece_ignore_case = True      @classmethod     def setUpClass(cls):...

[View in documentation](test_tokenization_albert.py_docs.md)

### `test_sequence_builders`

Occurrences: 1

Context: ...", "▁fal", "s", "<unk>", "."],         )      def test_sequence_builders(self):         tokenizer = AlbertTokenizer(SAMPLE...

[View in documentation](test_tokenization_albert.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ..._sentencepiece, require_tokenizers, slow  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_...

[View in documentation](test_tokenization_albert.py_docs.md)

### `test_tokenizer_integration`

Occurrences: 1

Context: ...kenizer.sep_token_id         ]      @slow     def test_tokenizer_integration(self):         expected_encoding = {'attention_ma...

[View in documentation](test_tokenization_albert.py_docs.md)

### `test_vocab_size`

Occurrences: 1

Context: ...elf.assertEqual(len(vocab_keys), 30_000)      def test_vocab_size(self):         self.assertEqual(self.get_tokenize...

[View in documentation](test_tokenization_albert.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...tTokenizer, AlbertTokenizerFast from transformers.testing_utils import get_tests_dir, require_sentencepiece, requ...

[View in documentation](test_tokenization_albert.py_docs.md)

### `token_id`

Occurrences: 3

Context: ...id_to_token``."""         token = "<pad>"         token_id = 0          self.assertEqual(self.get_tokenizer(...

[View in documentation](test_tokenization_albert.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ..., 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]], 'token_type_ids': [[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, ...

[View in documentation](test_tokenization_albert.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ... from_pretrained_id = "albert/albert-base-v1"     tokenizer_class = AlbertTokenizer     rust_tokenizer_class = Albe...

[View in documentation](test_tokenization_albert.py_docs.md)

### `tokenizer_integration_test_util`

Occurrences: 1

Context: ...0, 0, 0, 0, 0, 0, 0]]}  # fmt: skip          self.tokenizer_integration_test_util(             expected_encoding=expected_encoding,...

[View in documentation](test_tokenization_albert.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...tations under the License.  import unittest  from transformers import AlbertTokenizer, AlbertTokenizerFast from ...

[View in documentation](test_tokenization_albert.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... import AlbertTokenizer, AlbertTokenizerFast from transformers.testing_utils import get_tests_dir, require_sentencepiece, requ...

[View in documentation](test_tokenization_albert.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  from transformers import AlbertTokenizer, Albert...

[View in documentation](test_tokenization_albert.py_docs.md)

### `vocab_keys`

Occurrences: 5

Context: ...d), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())  ...

[View in documentation](test_tokenization_albert.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...f):         self.assertEqual(self.get_tokenizer().vocab_size, 30_000)      def test_rust_and_python_full_token...

[View in documentation](test_tokenization_albert.py_docs.md)

