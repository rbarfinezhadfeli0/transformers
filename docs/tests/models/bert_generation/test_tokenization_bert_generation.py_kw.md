# Keywords: test_tokenization_bert_generation.py

**File**: `tests/models/bert_generation/test_tokenization_bert_generation.py`
**Keywords extracted**: 59

---

## Keyword Index

### `BertGenerationConfig`

Occurrences: 2

Context: ...   import torch          from transformers import BertGenerationConfig, BertGenerationEncoder          # Build sequence ...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `BertGenerationEncoder`

Occurrences: 2

Context: ...   from transformers import BertGenerationConfig, BertGenerationEncoder          # Build sequence         first_ten_token...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `BertGenerationTokenizationTest`

Occurrences: 1

Context: ...tencepiece.model")   @require_sentencepiece class BertGenerationTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `BertGenerationTokenizer`

Occurrences: 5

Context: ... import cached_property  from transformers import BertGenerationTokenizer from transformers.testing_utils import get_tests_...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...onTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "google/bert_for_seq_g...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...ch, slow  from ...test_tokenization_common import TokenizerTesterMixin   SPIECE_UNDERLINE = "▁"  SAMPLE_VOCAB = get_test...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..., 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]], 'attention_mask': [[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, ...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `back_tokens`

Occurrences: 2

Context: ... 12, 66, 46, 72, 80, 6, 0, 4],         )          back_tokens = tokenizer.convert_ids_to_tokens(ids)         se...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `batch_encode_plus`

Occurrences: 1

Context: ...      batch_encoded_sequence = self.big_tokenizer.batch_encode_plus(             [sequence + " " + sequence], return_...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `batch_encoded_sequence`

Occurrences: 2

Context: ...ensors="pt", return_token_type_ids=False)         batch_encoded_sequence = self.big_tokenizer.batch_encode_plus(          ...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `big_tokenizer`

Occurrences: 7

Context: ...       ],         )      @cached_property     def big_tokenizer(self):         return BertGenerationTokenizer.fro...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ...e License.  import unittest from functools import cached_property  from transformers import BertGenerationTokenizer...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...0, 4],         )          back_tokens = tokenizer.convert_ids_to_tokens(ids)         self.assertListEqual(             ba...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 2

Context: ...      self.assertListEqual(             tokenizer.convert_tokens_to_ids(tokens),             [285, 46, 10, 170, 382],    ...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `encode_plus`

Occurrences: 1

Context: ...ns)         encoded_sequence = self.big_tokenizer.encode_plus(sequence, return_tensors="pt", return_token_type_...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `encoded_sequence`

Occurrences: 2

Context: ...    sequence = " ".join(first_ten_tokens)         encoded_sequence = self.big_tokenizer.encode_plus(sequence, return...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `expected_encoding`

Occurrences: 3

Context: ...    def test_tokenizer_integration(self):         expected_encoding = {'input_ids': [[39286, 458, 36335, 2001, 456, 1...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `first_ten_tokens`

Occurrences: 2

Context: ...nerationEncoder          # Build sequence         first_ten_tokens = list(self.big_tokenizer.get_vocab().keys())[:10...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...zer(self):         return BertGenerationTokenizer.from_pretrained("google/bert_for_seq_generation_L-24_bbc_encoder"...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "google/bert_for_seq_generation_L-24_bbc_encode...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `functools`

Occurrences: 1

Context: ...itations under the License.  import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...rtGenerationEncoder(config)          assert model.get_input_embeddings().weight.shape[0] >= self.big_tokenizer.vocab_siz...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ...nTokenizer from transformers.testing_utils import get_tests_dir, require_sentencepiece, require_torch, slow  from...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `get_tokenizer`

Occurrences: 4

Context: ...      token_id = 1          self.assertEqual(self.get_tokenizer()._convert_token_to_id(token), token_id)         ...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())          self.assertEqual(vocab_keys[0]...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ..._integration(self):         expected_encoding = {'input_ids': [[39286, 458, 36335, 2001, 456, 13073, 13266, 4...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `keep_accents`

Occurrences: 2

Context: ...tokenizer = BertGenerationTokenizer(SAMPLE_VOCAB, keep_accents=True)         tokenizer.save_pretrained(cls.tmpdi...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `model_name`

Occurrences: 1

Context: ... expected_encoding=expected_encoding,             model_name="google/bert_for_seq_generation_L-24_bbc_encoder"...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...self.big_tokenizer.vocab_size          with torch.no_grad():             model(**encoded_sequence)         ...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `original_tokenizer_encodings`

Occurrences: 4

Context: ...s(self):         symbols = "Hello World!"         original_tokenizer_encodings = [18536, 2260, 101]          self.assertListEqua...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ... transformers.testing_utils import get_tests_dir, require_sentencepiece, require_torch, slow  from ...test_tokenization_c...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...tils import get_tests_dir, require_sentencepiece, require_torch, slow  from ...test_tokenization_common import To...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...quence = self.big_tokenizer.encode_plus(sequence, return_tensors="pt", return_token_type_ids=False)         batch_...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `return_token_type_ids`

Occurrences: 2

Context: ...enizer.encode_plus(sequence, return_tensors="pt", return_token_type_ids=False)         batch_encoded_sequence = self.big_...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...AMPLE_VOCAB, keep_accents=True)         tokenizer.save_pretrained(cls.tmpdirname)      def test_convert_token_and_i...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...st_sentencepiece = True      @classmethod     def setUpClass(cls):         super().setUpClass()          token...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `test_convert_token_and_id`

Occurrences: 1

Context: ...okenizer.save_pretrained(cls.tmpdirname)      def test_convert_token_and_id(self):         """Test ``_convert_token_to_id`` a...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ...(self.get_tokenizer().vocab_size, 1_000)      def test_full_tokenizer(self):         tokenizer = BertGenerationTokenize...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `test_get_vocab`

Occurrences: 1

Context: ...)._convert_id_to_token(token_id), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokeniz...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...    tokenizer_class = BertGenerationTokenizer     test_rust_tokenizer = False     test_sentencepiece = True      @class...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `test_sentencepiece`

Occurrences: 2

Context: ...INE = "▁"  SAMPLE_VOCAB = get_tests_dir("fixtures/test_sentencepiece.model")   @require_sentencepiece class BertGenera...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `test_tokenization_base_easy_symbols`

Occurrences: 1

Context: ..._generation_L-24_bbc_encoder")      @slow     def test_tokenization_base_easy_symbols(self):         symbols = "Hello World!"         o...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `test_tokenization_base_hard_symbols`

Occurrences: 1

Context: ...big_tokenizer.encode(symbols))      @slow     def test_tokenization_base_hard_symbols(self):         symbols = (             'This is a...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...quire_sentencepiece, require_torch, slow  from ...test_tokenization_common import TokenizerTesterMixin   SPIECE_UNDERLINE = ...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `test_tokenizer_integration`

Occurrences: 1

Context: ...odel(**batch_encoded_sequence)      @slow     def test_tokenizer_integration(self):         expected_encoding = {'input_ids': ...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `test_torch_encode_plus_sent_to_model`

Occurrences: 1

Context: ...e(symbols))      @require_torch     @slow     def test_torch_encode_plus_sent_to_model(self):         import torch          from transfo...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `test_vocab_size`

Occurrences: 1

Context: ...self.assertEqual(len(vocab_keys), 1_002)      def test_vocab_size(self):         self.assertEqual(self.get_tokenize...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ... import BertGenerationTokenizer from transformers.testing_utils import get_tests_dir, require_sentencepiece, requ...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `token_id`

Occurrences: 3

Context: ...t_id_to_token``."""         token = "<s>"         token_id = 1          self.assertEqual(self.get_tokenizer(...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...gle/bert_for_seq_generation_L-24_bbc_encoder"     tokenizer_class = BertGenerationTokenizer     test_rust_tokenizer...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `tokenizer_integration_test_util`

Occurrences: 1

Context: ...0, 0, 0, 0, 0, 0, 0]]}  # fmt: skip          self.tokenizer_integration_test_util(             expected_encoding=expected_encoding,...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `torch`

Occurrences: 2

Context: ...h_encode_plus_sent_to_model(self):         import torch          from transformers import BertGenerationC...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...ttest from functools import cached_property  from transformers import BertGenerationTokenizer from transformers....

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... transformers import BertGenerationTokenizer from transformers.testing_utils import get_tests_dir, require_sentencepiece, requ...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest from functools import cached_property  from trans...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `vocab_keys`

Occurrences: 5

Context: ...d), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())  ...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...f):         self.assertEqual(self.get_tokenizer().vocab_size, 1_000)      def test_full_tokenizer(self):      ...

[View in documentation](test_tokenization_bert_generation.py_docs.md)

