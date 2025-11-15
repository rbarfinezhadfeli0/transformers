# Keywords: test_tokenization_big_bird.py

**File**: `tests/models/big_bird/test_tokenization_big_bird.py`
**Keywords extracted**: 72

---

## Keyword Index

### `BigBirdConfig`

Occurrences: 2

Context: ...   import torch          from transformers import BigBirdConfig, BigBirdModel          # Build sequence         f...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `BigBirdModel`

Occurrences: 2

Context: ...          from transformers import BigBirdConfig, BigBirdModel          # Build sequence         first_ten_token...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `BigBirdTokenizationTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class BigBirdTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `BigBirdTokenizer`

Occurrences: 5

Context: ... import cached_property  from transformers import BigBirdTokenizer, BigBirdTokenizerFast from transformers.testing_u...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `BigBirdTokenizerFast`

Occurrences: 2

Context: ...perty  from transformers import BigBirdTokenizer, BigBirdTokenizerFast from transformers.testing_utils import get_tests_...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...rdTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "google/bigbird-robert...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...ch, slow  from ...test_tokenization_common import TokenizerTesterMixin   SPIECE_UNDERLINE = "▁"  SAMPLE_VOCAB = get_test...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `add_special_tokens`

Occurrences: 2

Context: ...tokens)          ids = tokenizer.encode(sequence, add_special_tokens=False)         rust_ids = rust_tokenizer.encode(s...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..., 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]], 'attention_mask': [[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, ...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `attention_type`

Occurrences: 1

Context: ...s=False         )          config = BigBirdConfig(attention_type="original_full")         model = BigBirdModel(con...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `back_tokens`

Occurrences: 2

Context: ... 12, 66, 46, 72, 80, 6, 0, 4],         )          back_tokens = tokenizer.convert_ids_to_tokens(ids)         se...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `batch_encode_plus`

Occurrences: 1

Context: ...      batch_encoded_sequence = self.big_tokenizer.batch_encode_plus(             [sequence + " " + sequence], return_...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `batch_encoded_sequence`

Occurrences: 2

Context: ...ensors="pt", return_token_type_ids=False)         batch_encoded_sequence = self.big_tokenizer.batch_encode_plus(          ...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `big_tokenizer`

Occurrences: 7

Context: ...       ],         )      @cached_property     def big_tokenizer(self):         return BigBirdTokenizer.from_pretr...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ...e License.  import unittest from functools import cached_property  from transformers import BigBirdTokenizer, BigBi...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...0, 4],         )          back_tokens = tokenizer.convert_ids_to_tokens(ids)         self.assertListEqual(             ba...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 2

Context: ...      self.assertListEqual(             tokenizer.convert_tokens_to_ids(tokens),             [285, 46, 10, 170, 382],    ...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `decoded_text`

Occurrences: 2

Context: ...pretrained("google/bigbird-roberta-base")         decoded_text = tokenizer.decode(tokenizer("Paris is the [MASK]...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `encode_plus`

Occurrences: 1

Context: ...ns)         encoded_sequence = self.big_tokenizer.encode_plus(sequence, return_tensors="pt", return_token_type_...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `encoded_sequence`

Occurrences: 2

Context: ...    sequence = " ".join(first_ten_tokens)         encoded_sequence = self.big_tokenizer.encode_plus(sequence, return...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `expected_encoding`

Occurrences: 3

Context: ...    def test_tokenizer_integration(self):         expected_encoding = {'input_ids': [[65, 39286, 458, 36335, 2001, 45...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `first_ten_tokens`

Occurrences: 2

Context: ...g, BigBirdModel          # Build sequence         first_ten_tokens = list(self.big_tokenizer.get_vocab().keys())[:10...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ..._tokenizer(self):         return BigBirdTokenizer.from_pretrained("google/bigbird-roberta-base")      @slow     def...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "google/bigbird-roberta-base"     tokenizer_cla...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `functools`

Occurrences: 1

Context: ...itations under the License.  import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...odel = BigBirdModel(config)          assert model.get_input_embeddings().weight.shape[0] >= self.big_tokenizer.vocab_siz...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 2

Context: ...elf.get_tokenizer()         rust_tokenizer = self.get_rust_tokenizer()          sequence = "I was born in 92000, and t...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ...enizerFast from transformers.testing_utils import get_tests_dir, require_sentencepiece, require_tokenizers, requi...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `get_tokenizer`

Occurrences: 5

Context: ...      token_id = 1          self.assertEqual(self.get_tokenizer()._convert_token_to_id(token), token_id)         ...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())          self.assertEqual(vocab_keys[0]...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...okenizer.decode(tokenizer("Paris is the [MASK].").input_ids)          self.assertTrue(decoded_text == "[CLS] ...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `keep_accents`

Occurrences: 2

Context: ...    tokenizer = cls.tokenizer_class(SAMPLE_VOCAB, keep_accents=True)         tokenizer.save_pretrained(cls.tmpdi...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `model_name`

Occurrences: 1

Context: ... expected_encoding=expected_encoding,             model_name="google/bigbird-roberta-base",             revisi...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...self.big_tokenizer.vocab_size          with torch.no_grad():             model(**encoded_sequence)         ...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `original_full`

Occurrences: 1

Context: ...)          config = BigBirdConfig(attention_type="original_full")         model = BigBirdModel(config)          a...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `original_tokenizer_encodings`

Occurrences: 4

Context: ...s(self):         symbols = "Hello World!"         original_tokenizer_encodings = [65, 18536, 2260, 101, 66]          self.assert...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ... transformers.testing_utils import get_tests_dir, require_sentencepiece, require_tokenizers, require_torch, slow  from .....

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...tils import get_tests_dir, require_sentencepiece, require_tokenizers, require_torch, slow  from ...test_tokenization_c...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...s_dir, require_sentencepiece, require_tokenizers, require_torch, slow  from ...test_tokenization_common import To...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...quence = self.big_tokenizer.encode_plus(sequence, return_tensors="pt", return_token_type_ids=False)         batch_...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `return_token_type_ids`

Occurrences: 2

Context: ...enizer.encode_plus(sequence, return_tensors="pt", return_token_type_ids=False)         batch_encoded_sequence = self.big_...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `rust_ids`

Occurrences: 4

Context: ...ncode(sequence, add_special_tokens=False)         rust_ids = rust_tokenizer.encode(sequence, add_special_tok...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `rust_tokenizer`

Occurrences: 5

Context: ...         tokenizer = self.get_tokenizer()         rust_tokenizer = self.get_rust_tokenizer()          sequence = "...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 1

Context: ...-base"     tokenizer_class = BigBirdTokenizer     rust_tokenizer_class = BigBirdTokenizerFast     test_rust_tokenizer = ...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `rust_tokens`

Occurrences: 2

Context: ...    tokens = tokenizer.tokenize(sequence)         rust_tokens = rust_tokenizer.tokenize(sequence)         self....

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...AMPLE_VOCAB, keep_accents=True)         tokenizer.save_pretrained(cls.tmpdirname)      def test_convert_token_and_i...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...st_sentencepiece = True      @classmethod     def setUpClass(cls):         super().setUpClass()          token...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `test_convert_token_and_id`

Occurrences: 1

Context: ...okenizer.save_pretrained(cls.tmpdirname)      def test_convert_token_and_id(self):         """Test ``_convert_token_to_id`` a...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ...     self.assertListEqual(ids, rust_ids)      def test_full_tokenizer(self):         tokenizer = BigBirdTokenizer(SAMPL...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `test_get_vocab`

Occurrences: 1

Context: ...)._convert_id_to_token(token_id), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokeniz...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `test_rust_and_python_full_tokenizers`

Occurrences: 1

Context: ...(self.get_tokenizer().vocab_size, 1_000)      def test_rust_and_python_full_tokenizers(self):         if not self.test_rust_tokenizer:  ...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 3

Context: ...  rust_tokenizer_class = BigBirdTokenizerFast     test_rust_tokenizer = True     test_sentencepiece = True      @classm...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `test_sentencepiece`

Occurrences: 2

Context: ...INE = "▁"  SAMPLE_VOCAB = get_tests_dir("fixtures/test_sentencepiece.model")   @require_sentencepiece @require_tokeniz...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `test_special_tokens`

Occurrences: 1

Context: ...odel(**batch_encoded_sequence)      @slow     def test_special_tokens(self):         tokenizer = BigBirdTokenizer.from_...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `test_tokenization_base_easy_symbols`

Occurrences: 1

Context: ..."google/bigbird-roberta-base")      @slow     def test_tokenization_base_easy_symbols(self):         symbols = "Hello World!"         o...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `test_tokenization_base_hard_symbols`

Occurrences: 1

Context: ...big_tokenizer.encode(symbols))      @slow     def test_tokenization_base_hard_symbols(self):         symbols = (             'This is a...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ... require_tokenizers, require_torch, slow  from ...test_tokenization_common import TokenizerTesterMixin   SPIECE_UNDERLINE = ...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `test_tokenizer_integration`

Occurrences: 1

Context: ...LS] Paris is the[MASK].[SEP]")      @slow     def test_tokenizer_integration(self):         expected_encoding = {'input_ids': ...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `test_torch_encode_plus_sent_to_model`

Occurrences: 1

Context: ...e(symbols))      @require_torch     @slow     def test_torch_encode_plus_sent_to_model(self):         import torch          from transfo...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `test_vocab_size`

Occurrences: 1

Context: ...self.assertEqual(len(vocab_keys), 1_004)      def test_vocab_size(self):         self.assertEqual(self.get_tokenize...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...Tokenizer, BigBirdTokenizerFast from transformers.testing_utils import get_tests_dir, require_sentencepiece, requ...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `token_id`

Occurrences: 3

Context: ...t_id_to_token``."""         token = "<s>"         token_id = 1          self.assertEqual(self.get_tokenizer(...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `tokenizer_class`

Occurrences: 2

Context: ...pretrained_id = "google/bigbird-roberta-base"     tokenizer_class = BigBirdTokenizer     rust_tokenizer_class = Big...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `tokenizer_integration_test_util`

Occurrences: 1

Context: ...0, 0, 0, 0, 0, 0, 0]]}  # fmt: skip          self.tokenizer_integration_test_util(             expected_encoding=expected_encoding,...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `torch`

Occurrences: 2

Context: ...h_encode_plus_sent_to_model(self):         import torch          from transformers import BigBirdConfig, ...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...ttest from functools import cached_property  from transformers import BigBirdTokenizer, BigBirdTokenizerFast fro...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...mport BigBirdTokenizer, BigBirdTokenizerFast from transformers.testing_utils import get_tests_dir, require_sentencepiece, requ...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest from functools import cached_property  from trans...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `vocab_keys`

Occurrences: 5

Context: ...d), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())  ...

[View in documentation](test_tokenization_big_bird.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...f):         self.assertEqual(self.get_tokenizer().vocab_size, 1_000)      def test_rust_and_python_full_tokeni...

[View in documentation](test_tokenization_big_bird.py_docs.md)

