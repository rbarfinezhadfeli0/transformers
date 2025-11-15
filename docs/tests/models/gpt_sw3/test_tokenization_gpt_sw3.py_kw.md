# Keywords: test_tokenization_gpt_sw3.py

**File**: `tests/models/gpt_sw3/test_tokenization_gpt_sw3.py`
**Keywords extracted**: 53

---

## Keyword Index

### `GPTSw3TokenizationTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class GPTSw3TokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `GPTSw3Tokenizer`

Occurrences: 5

Context: ...cense.  import unittest  from transformers import GPTSw3Tokenizer from transformers.testing_utils import get_tests_...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `SentencePiece`

Occurrences: 1

Context: ...        super().setUpClass()          # We have a SentencePiece fixture for testing         tokenizer = GPTSw3Tok...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...w3TokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "AI-Sweden-Models/gpt-...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...rs, slow  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sen...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..., 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]], "attention_mask": [[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, ...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `back_tokens`

Occurrences: 2

Context: ...384, 367, 263, 198, 172, 260],         )          back_tokens = tokenizer.convert_ids_to_tokens(ids)         # ...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ... GPTSw3Tokenizer(SAMPLE_VOCAB, eos_token="<unk>", bos_token="<unk>", pad_token="<unk>")          tokenizer.sa...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ... 260],         )          back_tokens = tokenizer.convert_ids_to_tokens(ids)         # fmt: off         self.assertListEq...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 3

Context: ..., "est"])          self.assertListEqual(tokenizer.convert_tokens_to_ids(tokens), [465, 287, 265, 631, 842])          toke...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `decode_fast`

Occurrences: 2

Context: ...de_fast(text), expected_ids)          # Test that decode_fast returns the input text         for text, token_id...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `encode_fast`

Occurrences: 2

Context: ...3, 198, 172, 260],         ]          # Test that encode_fast returns the same as tokenize + convert_tokens_to_...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...        tokenizer = GPTSw3Tokenizer(SAMPLE_VOCAB, eos_token="<unk>", bos_token="<unk>", pad_token="<unk>")   ...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `expected_encoding`

Occurrences: 3

Context: ...Det är inget fel på Mr. Cool",         ]          expected_encoding = {"input_ids": [[63423, 5, 6811, 14954, 282, 816...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `expected_ids`

Occurrences: 2

Context: ...okenize + convert_tokens_to_ids         for text, expected_ids in zip(texts, expected_ids_list):             sel...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `expected_ids_list`

Occurrences: 3

Context: ...I was born in 92000, and this is falsé."]         expected_ids_list = [             [465, 287, 265, 631, 842],       ...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `fibonacci`

Occurrences: 1

Context: ...         sequences = [             "<|python|>def fibonacci(n)\n    if n < 0:\n        print('Incorrect input...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "AI-Sweden-Models/gpt-sw3-126m"     tokenizer_c...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `get_input_output_texts`

Occurrences: 1

Context: ...okenizer.save_pretrained(cls.tmpdirname)      def get_input_output_texts(self, tokenizer):         input_text = "This is a...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ...3Tokenizer from transformers.testing_utils import get_tests_dir, require_sentencepiece, require_tokenizers, slow ...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `get_tokenizer`

Occurrences: 4

Context: ...      token_id = 1          self.assertEqual(self.get_tokenizer()._convert_token_to_id(token), token_id)         ...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())          self.assertEqual(vocab_keys[0]...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `input_ids`

Occurrences: 1

Context: .... Cool",         ]          expected_encoding = {"input_ids": [[63423, 5, 6811, 14954, 282, 816, 3821, 63466,...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `input_text`

Occurrences: 2

Context: ... get_input_output_texts(self, tokenizer):         input_text = "This is a test"         output_text = "This is...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `model_name`

Occurrences: 1

Context: ... expected_encoding=expected_encoding,             model_name="AI-Sweden-Models/gpt-sw3-126m",             sequ...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `output_text`

Occurrences: 2

Context: ...r):         input_text = "This is a test"         output_text = "This is a test"         return input_text, out...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...MPLE_VOCAB, eos_token="<unk>", bos_token="<unk>", pad_token="<unk>")          tokenizer.save_pretrained(cls.t...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ... transformers.testing_utils import get_tests_dir, require_sentencepiece, require_tokenizers, slow  from ...test_tokenizat...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...tils import get_tests_dir, require_sentencepiece, require_tokenizers, slow  from ...test_tokenization_common import To...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...en="<unk>", pad_token="<unk>")          tokenizer.save_pretrained(cls.tmpdirname)      def get_input_output_texts(s...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...ece_ignore_case = False      @classmethod     def setUpClass(cls):         super().setUpClass()          # We ...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `test_convert_token_and_id`

Occurrences: 1

Context: ..."         return input_text, output_text      def test_convert_token_and_id(self):         """Test ``_convert_token_to_id`` a...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `test_fast_encode_decode`

Occurrences: 1

Context: ...0xA9>", "."]         )         # fmt: on      def test_fast_encode_decode(self):         tokenizer = GPTSw3Tokenizer(SAMPLE...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ...(self.get_tokenizer().vocab_size, 2_000)      def test_full_tokenizer(self):         tokenizer = GPTSw3Tokenizer(SAMPLE...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `test_get_vocab`

Occurrences: 1

Context: ...)._convert_id_to_token(token_id), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokeniz...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...3-126m"     tokenizer_class = GPTSw3Tokenizer     test_rust_tokenizer = False     test_sentencepiece = True     test_se...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `test_sentencepiece`

Occurrences: 1

Context: ...TSw3Tokenizer     test_rust_tokenizer = False     test_sentencepiece = True     test_sentencepiece_ignore_case = False...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `test_sentencepiece_ignore_case`

Occurrences: 1

Context: ...kenizer = False     test_sentencepiece = True     test_sentencepiece_ignore_case = False      @classmethod     def setUpClass(cls)...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `test_sentencepiece_with_bytefallback`

Occurrences: 1

Context: ...terMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sentencepiece_with_bytefallback.model")   @require_sentencepiece @require_tokeniz...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ..._sentencepiece, require_tokenizers, slow  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `test_tokenizer_integration`

Occurrences: 1

Context: ....decode_fast(token_ids), text)      @slow     def test_tokenizer_integration(self):         sequences = [             "<|pytho...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `test_vocab_size`

Occurrences: 1

Context: ...self.assertEqual(len(vocab_keys), 2_000)      def test_vocab_size(self):         self.assertEqual(self.get_tokenize...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...sformers import GPTSw3Tokenizer from transformers.testing_utils import get_tests_dir, require_sentencepiece, requ...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `token_id`

Occurrences: 3

Context: ...t_id_to_token``."""         token = "<s>"         token_id = 1          self.assertEqual(self.get_tokenizer(...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `token_ids`

Occurrences: 2

Context: ...ode_fast returns the input text         for text, token_ids in zip(texts, expected_ids_list):             sel...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...etrained_id = "AI-Sweden-Models/gpt-sw3-126m"     tokenizer_class = GPTSw3Tokenizer     test_rust_tokenizer = False...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `tokenizer_integration_test_util`

Occurrences: 1

Context: ... 0, 0, 0, 0, 0, 0, 0]]}  # fmt: skip         self.tokenizer_integration_test_util(             expected_encoding=expected_encoding,...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...tations under the License.  import unittest  from transformers import GPTSw3Tokenizer from transformers.testing_...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...st  from transformers import GPTSw3Tokenizer from transformers.testing_utils import get_tests_dir, require_sentencepiece, requ...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  from transformers import GPTSw3Tokenizer from tr...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `vocab_keys`

Occurrences: 5

Context: ...d), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())  ...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...f):         self.assertEqual(self.get_tokenizer().vocab_size, 2_000)      def test_full_tokenizer(self):      ...

[View in documentation](test_tokenization_gpt_sw3.py_docs.md)

