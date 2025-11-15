# Keywords: test_tokenization_dia.py

**File**: `tests/models/dia/test_tokenization_dia.py`
**Keywords extracted**: 45

---

## Keyword Index

### `DiaTokenizer`

Occurrences: 4

Context: ...ort unittest  from transformers.models.dia import DiaTokenizer from transformers.testing_utils import slow  from...

[View in documentation](test_tokenization_dia.py_docs.md)

### `DiaTokenizerTest`

Occurrences: 1

Context: ...   # Special tokens PAD = 0 S1 = 1 S2 = 2   class DiaTokenizerTest(TokenizerTesterMixin, unittest.TestCase):     tok...

[View in documentation](test_tokenization_dia.py_docs.md)

### `DistilBert`

Occurrences: 1

Context: ...purpose architectures (BERT, GPT-2, RoBERTa, XLM, DistilBert, XLNet...) for Natural "             "Language Un...

[View in documentation](test_tokenization_dia.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_dia.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... languages and deep interoperability between Jax, PyTorch and TensorFlow.",             "BERT is designed t...

[View in documentation](test_tokenization_dia.py_docs.md)

### `TensorFlow`

Occurrences: 1

Context: ...nd deep interoperability between Jax, PyTorch and TensorFlow.",             "BERT is designed to pre-train dee...

[View in documentation](test_tokenization_dia.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...s DiaTokenizerTest(TokenizerTesterMixin, unittest.TestCase):     tokenizer_class = DiaTokenizer     test_rus...

[View in documentation](test_tokenization_dia.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...ort slow  from ...test_tokenization_common import TokenizerTesterMixin   # Special tokens PAD = 0 S1 = 1 S2 = 2   class ...

[View in documentation](test_tokenization_dia.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ... 32, 108, 97, 122, 121, 32, 100, 111, 103, 46]], 'attention_mask': [[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, ...

[View in documentation](test_tokenization_dia.py_docs.md)

### `back_tokens`

Occurrences: 4

Context: ...11, 44, 32, 119, 111, 114, 108, 100, 33])         back_tokens = tokenizer.convert_ids_to_tokens(ids)         se...

[View in documentation](test_tokenization_dia.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 2

Context: ...4, 108, 100, 33])         back_tokens = tokenizer.convert_ids_to_tokens(ids)         self.assertListEqual(back_tokens, ["...

[View in documentation](test_tokenization_dia.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 2

Context: ..."o", "r", "l", "d", "!"])         ids = tokenizer.convert_tokens_to_ids(tokens)         self.assertListEqual(ids, [72, 10...

[View in documentation](test_tokenization_dia.py_docs.md)

### `decoded_sequences`

Occurrences: 2

Context: ...to characters so we need to join them             decoded_sequences = [                 "".join(tokenizer.decode(seq,...

[View in documentation](test_tokenization_dia.py_docs.md)

### `encoding_data`

Occurrences: 2

Context: ...      encoding = tokenizer(sequences)             encoding_data = encoding.data             self.assertDictEqual(...

[View in documentation](test_tokenization_dia.py_docs.md)

### `expected_encoding`

Occurrences: 2

Context: ...ile usually the string format is expected         expected_encoding = {'input_ids': [[84, 114, 97, 110, 115, 102, 111...

[View in documentation](test_tokenization_dia.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...tokenizer(self):         tokenizer = DiaTokenizer.from_pretrained(self.tmpdirname)          tokens = tokenizer.toke...

[View in documentation](test_tokenization_dia.py_docs.md)

### `get_tokenizer`

Occurrences: 4

Context: ...    token_id = 105          self.assertEqual(self.get_tokenizer()._convert_token_to_id(token), token_id)         ...

[View in documentation](test_tokenization_dia.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())          self.assertEqual(vocab_keys[PA...

[View in documentation](test_tokenization_dia.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ... format is expected         expected_encoding = {'input_ids': [[84, 114, 97, 110, 115, 102, 111, 114, 109, 10...

[View in documentation](test_tokenization_dia.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 1

Context: ...enizer:             tokenizer_classes.append(self.rust_tokenizer_class)          for tokenizer_class in tokenizer_classe...

[View in documentation](test_tokenization_dia.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...     tokenizer = DiaTokenizer()         tokenizer.save_pretrained(cls.tmpdirname)      def test_convert_token_and_i...

[View in documentation](test_tokenization_dia.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ..._rust_tokenizer = False      @classmethod     def setUpClass(cls):         super().setUpClass()         tokeni...

[View in documentation](test_tokenization_dia.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...= [                 "".join(tokenizer.decode(seq, skip_special_tokens=True)) for seq in encoding["input_ids"]          ...

[View in documentation](test_tokenization_dia.py_docs.md)

### `slow`

Occurrences: 2

Context: ...aTokenizer from transformers.testing_utils import slow  from ...test_tokenization_common import Tokenize...

[View in documentation](test_tokenization_dia.py_docs.md)

### `test_convert_token_and_id`

Occurrences: 1

Context: ...okenizer.save_pretrained(cls.tmpdirname)      def test_convert_token_and_id(self):         """Test ``_convert_token_to_id`` a...

[View in documentation](test_tokenization_dia.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ...al(self.get_tokenizer().vocab_size, 256)      def test_full_tokenizer(self):         tokenizer = DiaTokenizer.from_pret...

[View in documentation](test_tokenization_dia.py_docs.md)

### `test_get_vocab`

Occurrences: 1

Context: ...)._convert_id_to_token(token_id), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokeniz...

[View in documentation](test_tokenization_dia.py_docs.md)

### `test_pretokenized_inputs`

Occurrences: 1

Context: ...ut string due to the byte-level nature.")     def test_pretokenized_inputs(self):         pass      @unittest.skip     def t...

[View in documentation](test_tokenization_dia.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 2

Context: ...TestCase):     tokenizer_class = DiaTokenizer     test_rust_tokenizer = False      @classmethod     def setUpClass(cls)...

[View in documentation](test_tokenization_dia.py_docs.md)

### `test_sentencepiece_ignore_case`

Occurrences: 1

Context: ...nces, decoded_sequences):                 if self.test_sentencepiece_ignore_case:                     expected = expected.lower() ...

[View in documentation](test_tokenization_dia.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...m transformers.testing_utils import slow  from ...test_tokenization_common import TokenizerTesterMixin   # Special tokens PA...

[View in documentation](test_tokenization_dia.py_docs.md)

### `test_tokenizer_integration`

Occurrences: 1

Context: ..., "l", "o", "<pad>"]         )      @slow     def test_tokenizer_integration(self):         # Overwritten as decoding will lea...

[View in documentation](test_tokenization_dia.py_docs.md)

### `test_tokenizer_slow_store_full_signature`

Occurrences: 1

Context: ...s(self):         pass      @unittest.skip     def test_tokenizer_slow_store_full_signature(self):         pass ...

[View in documentation](test_tokenization_dia.py_docs.md)

### `test_vocab_size`

Occurrences: 1

Context: ...  self.assertEqual(len(vocab_keys), 256)      def test_vocab_size(self):         # utf-8 == 2**8 == 256         sel...

[View in documentation](test_tokenization_dia.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ....models.dia import DiaTokenizer from transformers.testing_utils import slow  from ...test_tokenization_common imp...

[View in documentation](test_tokenization_dia.py_docs.md)

### `token_id`

Occurrences: 3

Context: ...ert_id_to_token``."""         token = "i"         token_id = 105          self.assertEqual(self.get_tokenize...

[View in documentation](test_tokenization_dia.py_docs.md)

### `tokenizer_class`

Occurrences: 4

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     tokenizer_class = DiaTokenizer     test_rust_tokenizer = False   ...

[View in documentation](test_tokenization_dia.py_docs.md)

### `tokenizer_classes`

Occurrences: 3

Context: ...fox jumps over the lazy dog.",         ]          tokenizer_classes = [self.tokenizer_class]         if self.test_rus...

[View in documentation](test_tokenization_dia.py_docs.md)

### `transformers.models.dia`

Occurrences: 1

Context: ...tations under the License.  import unittest  from transformers.models.dia import DiaTokenizer from transformers.testing_uti...

[View in documentation](test_tokenization_dia.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... transformers.models.dia import DiaTokenizer from transformers.testing_utils import slow  from ...test_tokenization_common imp...

[View in documentation](test_tokenization_dia.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...ions and # limitations under the License.  import unittest  from transformers.models.dia import DiaTokenizer...

[View in documentation](test_tokenization_dia.py_docs.md)

### `unlabeled`

Occurrences: 1

Context: ...pre-train deep bidirectional representations from unlabeled text by jointly "             "conditioning on bo...

[View in documentation](test_tokenization_dia.py_docs.md)

### `vocab_keys`

Occurrences: 5

Context: ...d), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())  ...

[View in documentation](test_tokenization_dia.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...256         self.assertEqual(self.get_tokenizer().vocab_size, 256)      def test_full_tokenizer(self):        ...

[View in documentation](test_tokenization_dia.py_docs.md)

