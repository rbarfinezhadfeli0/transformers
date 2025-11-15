# Keywords: test_tokenization_reformer.py

**File**: `tests/models/reformer/test_tokenization_reformer.py`
**Keywords extracted**: 76

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `ReformerConfig`

Occurrences: 2

Context: ...   import torch          from transformers import ReformerConfig, ReformerModel          # Build sequence         ...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `ReformerModel`

Occurrences: 2

Context: ...         from transformers import ReformerConfig, ReformerModel          # Build sequence         first_ten_token...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `ReformerTokenizationTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class ReformerTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `ReformerTokenizer`

Occurrences: 5

Context: ...perty  from transformers import SPIECE_UNDERLINE, ReformerTokenizer, ReformerTokenizerFast from transformers.testing_...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `ReformerTokenizerFast`

Occurrences: 2

Context: ...rmers import SPIECE_UNDERLINE, ReformerTokenizer, ReformerTokenizerFast from transformers.testing_utils import get_tests_...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `SPIECE_UNDERLINE`

Occurrences: 19

Context: ... import cached_property  from transformers import SPIECE_UNDERLINE, ReformerTokenizer, ReformerTokenizerFast from tr...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...erTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "google/reformer-crime...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...ch, slow  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sen...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...ple input tests                 self.assertRaises(ValueError, tokenizer_r.encode, s, max_length=max_length, pa...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `add_special_tokens`

Occurrences: 2

Context: ...tokens)          ids = tokenizer.encode(sequence, add_special_tokens=False)         rust_ids = rust_tokenizer.encode(s...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ... 14, 89, 13, 35, 261, 299, 272, 137, 275, 278]], 'attention_mask': [[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, ...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `axial_pos_shape`

Occurrences: 1

Context: ...trained model value of (512, 1024)         config.axial_pos_shape = encoded_sequence["input_ids"].shape         mod...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `back_tokens`

Occurrences: 2

Context: ... 12, 66, 46, 72, 80, 6, 0, 4],         )          back_tokens = tokenizer.convert_ids_to_tokens(ids)         se...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `batch_encode_plus`

Occurrences: 3

Context: ...      ValueError,                     tokenizer_r.batch_encode_plus,                     s2,                     max_...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `batch_encoded_sequence`

Occurrences: 2

Context: ...ncode_plus(sequence, return_tensors="pt")         batch_encoded_sequence = self.big_tokenizer.batch_encode_plus([sequence,...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `big_tokenizer`

Occurrences: 7

Context: ...       ],         )      @cached_property     def big_tokenizer(self):         return ReformerTokenizer.from_pret...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ...e License.  import unittest from functools import cached_property  from transformers import SPIECE_UNDERLINE, Refor...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...0, 4],         )          back_tokens = tokenizer.convert_ids_to_tokens(ids)         self.assertListEqual(             ba...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 2

Context: ...      self.assertListEqual(             tokenizer.convert_tokens_to_ids(tokens),             [285, 46, 10, 170, 382],    ...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `encode_plus`

Occurrences: 3

Context: ...        self.assertRaises(ValueError, tokenizer_r.encode_plus, s, max_length=max_length, padding="max_length") ...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `encoded_sequence`

Occurrences: 3

Context: ...    sequence = " ".join(first_ten_tokens)         encoded_sequence = self.big_tokenizer.encode_plus(sequence, return...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `expected_encoding`

Occurrences: 3

Context: ...    def test_tokenizer_integration(self):         expected_encoding = {'input_ids': [[108, 265, 24, 111, 4, 258, 156,...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `first_ten_tokens`

Occurrences: 2

Context: ..., ReformerModel          # Build sequence         first_ten_tokens = list(self.big_tokenizer.get_vocab().keys())[:10...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...tokenizer(self):         return ReformerTokenizer.from_pretrained("google/reformer-crime-and-punishment")      @slo...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "google/reformer-crime-and-punishment"     toke...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `functools`

Occurrences: 1

Context: ...itations under the License.  import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...ing a pad token with id 320)         assert model.get_input_embeddings().weight.shape[0] >= self.big_tokenizer.vocab_siz...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 3

Context: ...elf.get_tokenizer()         rust_tokenizer = self.get_rust_tokenizer()          sequence = "I was born in 92000, and t...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ...enizerFast from transformers.testing_utils import get_tests_dir, require_sentencepiece, require_tokenizers, requi...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `get_tokenizer`

Occurrences: 5

Context: ...      token_id = 1          self.assertEqual(self.get_tokenizer()._convert_token_to_id(token), token_id)         ...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())          self.assertEqual(vocab_keys[0]...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...       config.axial_pos_shape = encoded_sequence["input_ids"].shape         model = ReformerModel(config)    ...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `keep_accents`

Occurrences: 2

Context: ...      tokenizer = ReformerTokenizer(SAMPLE_VOCAB, keep_accents=True)         tokenizer.save_pretrained(cls.tmpdi...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `max_length`

Occurrences: 19

Context: ...tEqual(ids, rust_ids)      def test_padding(self, max_length=15):         for tokenizer, pretrained_name, kwar...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `model_name`

Occurrences: 1

Context: ... expected_encoding=expected_encoding,             model_name="google/reformer-crime-and-punishment",          ...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...self.big_tokenizer.vocab_size          with torch.no_grad():             model(**encoded_sequence)         ...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `original_tokenizer_encodings`

Occurrences: 4

Context: ...s(self):         symbols = "Hello World!"         original_tokenizer_encodings = [126, 32, 262, 152, 38, 72, 287]          self....

[View in documentation](test_tokenization_reformer.py_docs.md)

### `pretrained_name`

Occurrences: 3

Context: ...ding(self, max_length=15):         for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ... transformers.testing_utils import get_tests_dir, require_sentencepiece, require_tokenizers, require_torch, slow  from .....

[View in documentation](test_tokenization_reformer.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...tils import get_tests_dir, require_sentencepiece, require_tokenizers, require_torch, slow  from ...test_tokenization_c...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...s_dir, require_sentencepiece, require_tokenizers, require_torch, slow  from ...test_tokenization_common import To...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...quence = self.big_tokenizer.encode_plus(sequence, return_tensors="pt")         batch_encoded_sequence = self.big_t...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `rust_ids`

Occurrences: 4

Context: ...ncode(sequence, add_special_tokens=False)         rust_ids = rust_tokenizer.encode(sequence, add_special_tok...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `rust_tokenizer`

Occurrences: 5

Context: ...         tokenizer = self.get_tokenizer()         rust_tokenizer = self.get_rust_tokenizer()          sequence = "...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 1

Context: ...ment"     tokenizer_class = ReformerTokenizer     rust_tokenizer_class = ReformerTokenizerFast     test_rust_tokenizer =...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `rust_tokens`

Occurrences: 2

Context: ...    tokens = tokenizer.tokenize(sequence)         rust_tokens = rust_tokenizer.tokenize(sequence)         self....

[View in documentation](test_tokenization_reformer.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...AMPLE_VOCAB, keep_accents=True)         tokenizer.save_pretrained(cls.tmpdirname)      def test_convert_token_and_i...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...st_sentencepiece = True      @classmethod     def setUpClass(cls):         super().setUpClass()          token...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `test_convert_token_and_id`

Occurrences: 1

Context: ...okenizer.save_pretrained(cls.tmpdirname)      def test_convert_token_and_id(self):         """Test ``_convert_token_to_id`` a...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ...ent_model_input_name(self):         pass      def test_full_tokenizer(self):         tokenizer = ReformerTokenizer(SAMP...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `test_get_vocab`

Occurrences: 1

Context: ...)._convert_id_to_token(token_id), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokeniz...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `test_padding`

Occurrences: 1

Context: ...     self.assertListEqual(ids, rust_ids)      def test_padding(self, max_length=15):         for tokenizer, pret...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `test_padding_different_model_input_name`

Occurrences: 1

Context: ...(reason="Tokenizer has no padding token")     def test_padding_different_model_input_name(self):         pass      def test_full_tokenizer(...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `test_rust_and_python_full_tokenizers`

Occurrences: 1

Context: ...(self.get_tokenizer().vocab_size, 1_000)      def test_rust_and_python_full_tokenizers(self):         if not self.test_rust_tokenizer:  ...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 3

Context: ... rust_tokenizer_class = ReformerTokenizerFast     test_rust_tokenizer = True     test_seq2seq = False     test_sentence...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `test_sentencepiece`

Occurrences: 2

Context: ...terMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sentencepiece.model")   @require_sentencepiece @require_tokeniz...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `test_tokenization_base_easy_symbols`

Occurrences: 1

Context: ...eformer-crime-and-punishment")      @slow     def test_tokenization_base_easy_symbols(self):         symbols = "Hello World!"         o...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `test_tokenization_base_hard_symbols`

Occurrences: 1

Context: ...big_tokenizer.encode(symbols))      @slow     def test_tokenization_base_hard_symbols(self):         symbols = (             'This is a...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ... require_tokenizers, require_torch, slow  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `test_tokenizer_integration`

Occurrences: 1

Context: ...odel(**batch_encoded_sequence)      @slow     def test_tokenizer_integration(self):         expected_encoding = {'input_ids': ...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `test_torch_encode_plus_sent_to_model`

Occurrences: 1

Context: ...e(symbols))      @require_torch     @slow     def test_torch_encode_plus_sent_to_model(self):         import torch          from transfo...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `test_vocab_size`

Occurrences: 1

Context: ...self.assertEqual(len(vocab_keys), 1_000)      def test_vocab_size(self):         self.assertEqual(self.get_tokenize...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...okenizer, ReformerTokenizerFast from transformers.testing_utils import get_tests_dir, require_sentencepiece, requ...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `token_id`

Occurrences: 3

Context: ...t_id_to_token``."""         token = "<s>"         token_id = 1          self.assertEqual(self.get_tokenizer(...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...d_id = "google/reformer-crime-and-punishment"     tokenizer_class = ReformerTokenizer     rust_tokenizer_class = Re...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `tokenizer_integration_test_util`

Occurrences: 1

Context: ...umps over the lazy dog.",         ]          self.tokenizer_integration_test_util(             expected_encoding=expected_encoding,...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `tokenizer_r`

Occurrences: 7

Context: ....__name__} ({pretrained_name})"):                 tokenizer_r = self.get_rust_tokenizer(pretrained_name, **kwar...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `tokenizers_list`

Occurrences: 1

Context: ...   for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with self.subTest(f"{tokenizer.__cla...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `torch`

Occurrences: 2

Context: ...h_encode_plus_sent_to_model(self):         import torch          from transformers import ReformerConfig,...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ttest from functools import cached_property  from transformers import SPIECE_UNDERLINE, ReformerTokenizer, Refor...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...NE, ReformerTokenizer, ReformerTokenizerFast from transformers.testing_utils import get_tests_dir, require_sentencepiece, requ...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ions and # limitations under the License.  import unittest from functools import cached_property  from trans...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `vocab_keys`

Occurrences: 5

Context: ...d), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())  ...

[View in documentation](test_tokenization_reformer.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...f):         self.assertEqual(self.get_tokenizer().vocab_size, 1_000)      def test_rust_and_python_full_tokeni...

[View in documentation](test_tokenization_reformer.py_docs.md)

