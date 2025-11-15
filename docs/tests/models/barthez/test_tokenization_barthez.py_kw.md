# Keywords: test_tokenization_barthez.py

**File**: `tests/models/barthez/test_tokenization_barthez.py`
**Keywords extracted**: 50

---

## Keyword Index

### `BarthezTokenizationTest`

Occurrences: 1

Context: ...b.com/huggingface/transformers/issues/11457 class BarthezTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `BarthezTokenizer`

Occurrences: 2

Context: ...cense.  import unittest  from transformers import BarthezTokenizer, BarthezTokenizerFast, BatchEncoding from transfo...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `BarthezTokenizerFast`

Occurrences: 3

Context: ...ttest  from transformers import BarthezTokenizer, BarthezTokenizerFast, BatchEncoding from transformers.testing_utils im...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `BatchEncoding`

Occurrences: 2

Context: ...rs import BarthezTokenizer, BarthezTokenizerFast, BatchEncoding from transformers.testing_utils import require_se...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 Ecole Polytechnique and HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ezTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "moussaKam/mbarthez"  ...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...ch, slow  from ...test_tokenization_common import TokenizerTesterMixin   @require_tokenizers @require_sentencepiece @slo...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `add_special_tokens`

Occurrences: 2

Context: ...tokens)          ids = tokenizer.encode(sequence, add_special_tokens=False)         rust_ids = rust_tokenizer.encode(s...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...ids.shape)         self.assertEqual((2, 6), batch.attention_mask.shape)         result = batch.input_ids.tolist()[...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `expected_encoding`

Occurrences: 3

Context: ...    def test_tokenizer_integration(self):         expected_encoding = {'input_ids': [[0, 490, 14328, 4507, 354, 47, 4...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `expected_src_tokens`

Occurrences: 3

Context: ..., "Another paragraph for summarization."]         expected_src_tokens = [0, 57, 3018, 70307, 91, 2]          batch = se...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...Class()          tokenizer = BarthezTokenizerFast.from_pretrained("moussaKam/mbarthez")         tokenizer.save_pret...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "moussaKam/mbarthez"     tokenizer_class = Bart...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 2

Context: ...elf.get_tokenizer()         rust_tokenizer = self.get_rust_tokenizer()          sequence = "I was born in 92000, and t...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `get_tokenizer`

Occurrences: 5

Context: ...      token_id = 1          self.assertEqual(self.get_tokenizer()._convert_token_to_id(token), token_id)         ...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())          self.assertEqual(vocab_keys[0]...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...Encoding)          self.assertEqual((2, 6), batch.input_ids.shape)         self.assertEqual((2, 6), batch.att...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `legacy_format`

Occurrences: 1

Context: ...        tokenizer.save_pretrained(cls.tmpdirname, legacy_format=False)         cls.tokenizer = tokenizer      def...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...    batch = self.tokenizer(             src_text, max_length=len(expected_src_tokens), padding=True, truncatio...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `model_name`

Occurrences: 1

Context: ... expected_encoding=expected_encoding,             model_name="moussaKam/mbarthez",             revision="c2e4e...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ...chEncoding from transformers.testing_utils import require_sentencepiece, require_tokenizers, require_torch, slow  from .....

[View in documentation](test_tokenization_barthez.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...rmers.testing_utils import require_sentencepiece, require_tokenizers, require_torch, slow  from ...test_tokenization_c...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...import require_sentencepiece, require_tokenizers, require_torch, slow  from ...test_tokenization_common import To...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...ected_src_tokens), padding=True, truncation=True, return_tensors="pt"         )         self.assertIsInstance(batc...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `rust_ids`

Occurrences: 4

Context: ...ncode(sequence, add_special_tokens=False)         rust_ids = rust_tokenizer.encode(sequence, add_special_tok...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `rust_tokenizer`

Occurrences: 5

Context: ...         tokenizer = self.get_tokenizer()         rust_tokenizer = self.get_rust_tokenizer()          sequence = "...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 1

Context: ...rthez"     tokenizer_class = BarthezTokenizer     rust_tokenizer_class = BarthezTokenizerFast     test_rust_tokenizer = ...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `rust_tokens`

Occurrences: 2

Context: ...    tokens = tokenizer.tokenize(sequence)         rust_tokens = rust_tokenizer.tokenize(sequence)         self....

[View in documentation](test_tokenization_barthez.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...retrained("moussaKam/mbarthez")         tokenizer.save_pretrained(cls.tmpdirname)         tokenizer.save_pretrained...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...st_sentencepiece = True      @classmethod     def setUpClass(cls):         super().setUpClass()          token...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `src_text`

Occurrences: 2

Context: ...e_torch     def test_prepare_batch(self):         src_text = ["A long paragraph for summarization.", "Anothe...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `test_convert_token_and_id`

Occurrences: 1

Context: ...False)         cls.tokenizer = tokenizer      def test_convert_token_and_id(self):         """Test ``_convert_token_to_id`` a...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `test_get_vocab`

Occurrences: 1

Context: ...)._convert_id_to_token(token_id), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokeniz...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `test_prepare_batch`

Occurrences: 1

Context: ....vocab_size, 101_122)      @require_torch     def test_prepare_batch(self):         src_text = ["A long paragraph for ...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `test_rust_and_python_full_tokenizers`

Occurrences: 1

Context: ...rtListEqual(expected_src_tokens, result)      def test_rust_and_python_full_tokenizers(self):         if not self.test_rust_tokenizer:  ...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 3

Context: ...  rust_tokenizer_class = BarthezTokenizerFast     test_rust_tokenizer = True     test_sentencepiece = True      @classm...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `test_sentencepiece`

Occurrences: 1

Context: ...zTokenizerFast     test_rust_tokenizer = True     test_sentencepiece = True      @classmethod     def setUpClass(cls):...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ... require_tokenizers, require_torch, slow  from ...test_tokenization_common import TokenizerTesterMixin   @require_tokenizers...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `test_tokenizer_integration`

Occurrences: 1

Context: ...assertListEqual(ids, rust_ids)      @slow     def test_tokenizer_integration(self):         expected_encoding = {'input_ids': ...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `test_vocab_size`

Occurrences: 1

Context: ...lf.assertEqual(len(vocab_keys), 101_122)      def test_vocab_size(self):         self.assertEqual(self.get_tokenize...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...hezTokenizerFast, BatchEncoding from transformers.testing_utils import require_sentencepiece, require_tokenizers,...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `token_id`

Occurrences: 3

Context: ...id_to_token``."""         token = "<pad>"         token_id = 1          self.assertEqual(self.get_tokenizer(...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...    from_pretrained_id = "moussaKam/mbarthez"     tokenizer_class = BarthezTokenizer     rust_tokenizer_class = Bar...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `tokenizer_integration_test_util`

Occurrences: 1

Context: ...t la synthèse de texte.",         ]          self.tokenizer_integration_test_util(             expected_encoding=expected_encoding,...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...tations under the License.  import unittest  from transformers import BarthezTokenizer, BarthezTokenizerFast, Ba...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...kenizer, BarthezTokenizerFast, BatchEncoding from transformers.testing_utils import require_sentencepiece, require_tokenizers,...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  from transformers import BarthezTokenizer, Barth...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `vocab_keys`

Occurrences: 5

Context: ...d), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())  ...

[View in documentation](test_tokenization_barthez.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...f):         self.assertEqual(self.get_tokenizer().vocab_size, 101_122)      @require_torch     def test_prepar...

[View in documentation](test_tokenization_barthez.py_docs.md)

