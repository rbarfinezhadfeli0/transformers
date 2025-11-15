# Keywords: test_tokenization_camembert.py

**File**: `tests/models/camembert/test_tokenization_camembert.py`
**Keywords extracted**: 67

---

## Keyword Index

### `AddedToken`

Occurrences: 2

Context: ...port TemporaryDirectory  from transformers import AddedToken, CamembertTokenizer, CamembertTokenizerFast from ...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `CamembertTokenizationTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class CamembertTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `CamembertTokenizer`

Occurrences: 4

Context: ...ryDirectory  from transformers import AddedToken, CamembertTokenizer, CamembertTokenizerFast from transformers.testing...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `CamembertTokenizerFast`

Occurrences: 3

Context: ...ansformers import AddedToken, CamembertTokenizer, CamembertTokenizerFast from transformers.testing_utils import get_tests_...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `EncodeAsPieces`

Occurrences: 1

Context: ...ause spm gives back raw token instead of `unk` in EncodeAsPieces         # tokens = tokenizer.tokenize(sequence)  ...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2018 HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `SentencePiece`

Occurrences: 1

Context: ...        super().setUpClass()          # We have a SentencePiece fixture for testing         tokenizer = Camembert...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `TemporaryDirectory`

Occurrences: 5

Context: ...ort tempfile import unittest from tempfile import TemporaryDirectory  from transformers import AddedToken, CamembertTo...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...rtTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "almanach/camembert-ba...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...rs, slow  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sen...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `_test_added_vocab_and_eos`

Occurrences: 7

Context: ...    # Utility to test the added vocab         def _test_added_vocab_and_eos(expected, tokenizer_class, expected_eos, temp_dir...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `add_special_tokens`

Occurrences: 4

Context: ...st_ids)          ids = tokenizer.encode(sequence, add_special_tokens=False)         rust_ids = rust_tokenizer.encode(s...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `added_tokens_decoder`

Occurrences: 8

Context: ...ens)             self.assertIn(new_eos, tokenizer.added_tokens_decoder.values())             self.assertEqual(tokenizer....

[View in documentation](test_tokenization_camembert.py_docs.md)

### `additional_special_tokens`

Occurrences: 1

Context: ...elf.assertTrue(str(expected_eos) not in tokenizer.additional_special_tokens)             self.assertIn(new_eos, tokenizer.add...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...399, 27, 13, 3400, 14, 13, 6189, 8, 930, 9, 6]], 'attention_mask': [[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, ...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 2

Context: ...id)         self.assertEqual(self.get_tokenizer().convert_ids_to_tokens(token_id), token)      def test_get_vocab(self): ...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ... 3          self.assertEqual(self.get_tokenizer().convert_tokens_to_ids(token), token_id)         self.assertEqual(self.g...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ...  tokenizer = self.get_tokenizer(pretrained_name, eos_token=new_eos)                 EXPECTED_ADDED_TOKENS_DE...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...ertEqual(tokenizer.added_tokens_decoder[tokenizer.eos_token_id], new_eos)             self.assertTrue(all(item i...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `expected_encoding`

Occurrences: 3

Context: ...    def test_tokenizer_integration(self):         expected_encoding = {'input_ids': [[5, 54, 7196, 297, 30, 23, 776, ...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `expected_eos`

Occurrences: 2

Context: ...st_added_vocab_and_eos(expected, tokenizer_class, expected_eos, temp_dir):             tokenizer = tokenizer_cla...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...          rust_tokenizer = CamembertTokenizerFast.from_pretrained(tmpdirname)          sequence = "I was born in 92...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "almanach/camembert-base"     tokenizer_class =...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `from_slow`

Occurrences: 1

Context: ...ust_tokenizer(pretrained_name, eos_token=new_eos, from_slow=True)                         self.assertEqual(to...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 3

Context: ...elf.get_tokenizer()         rust_tokenizer = self.get_rust_tokenizer()          sequence = "I was born in 92000, and t...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `get_tests_dir`

Occurrences: 3

Context: ...enizerFast from transformers.testing_utils import get_tests_dir, require_sentencepiece, require_tokenizers, slow ...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `get_tokenizer`

Occurrences: 6

Context: ...e spm vocab it's 3          self.assertEqual(self.get_tokenizer().convert_tokens_to_ids(token), token_id)        ...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())          self.assertEqual(vocab_keys[0]...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ..._integration(self):         expected_encoding = {'input_ids': [[5, 54, 7196, 297, 30, 23, 776, 18, 11, 3215, ...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `model_name`

Occurrences: 1

Context: ... expected_encoding=expected_encoding,             model_name="almanach/camembert-base",             revision="...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `new_eos`

Occurrences: 15

Context: ...itional_special_tokens)             self.assertIn(new_eos, tokenizer.added_tokens_decoder.values())        ...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `pretrained_name`

Occurrences: 4

Context: ...lized=False, special=True)         for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ... transformers.testing_utils import get_tests_dir, require_sentencepiece, require_tokenizers, slow  from ...test_tokenizat...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...tils import get_tests_dir, require_sentencepiece, require_tokenizers, slow  from ...test_tokenization_common import To...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `rust_ids`

Occurrences: 8

Context: ...         ids = tokenizer.encode(sequence)         rust_ids = rust_tokenizer.encode(sequence)         self.as...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `rust_tokenizer`

Occurrences: 9

Context: ...tokenizer.save_pretrained(tmpdirname)             rust_tokenizer = CamembertTokenizerFast.from_pretrained(tmpdirna...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 7

Context: ...ase"     tokenizer_class = CamembertTokenizer     rust_tokenizer_class = CamembertTokenizerFast     test_rust_tokenizer ...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `rust_tokens`

Occurrences: 4

Context: ...ns = tokenizer.convert_ids_to_tokens(ids)         rust_tokens = rust_tokenizer.tokenize(sequence)         self....

[View in documentation](test_tokenization_camembert.py_docs.md)

### `save_pretrained`

Occurrences: 5

Context: ...amembertTokenizer(SAMPLE_VOCAB)         tokenizer.save_pretrained(cls.tmpdirname)      @unittest.skip(         "Tok...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...st_sentencepiece = True      @classmethod     def setUpClass(cls):         super().setUpClass()          # We ...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `slow`

Occurrences: 13

Context: ...s_dir, require_sentencepiece, require_tokenizers, slow  from ...test_tokenization_common import Tokenize...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `temp_dir`

Occurrences: 2

Context: ..._and_eos(expected, tokenizer_class, expected_eos, temp_dir):             tokenizer = tokenizer_class.from_pr...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `tempfile`

Occurrences: 5

Context: ...ions and # limitations under the License.  import tempfile import unittest from tempfile import TemporaryDir...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `test_added_tokens_serialization`

Occurrences: 1

Context: ...is wrong, the tokenizer.json has a whole)     def test_added_tokens_serialization(self):         self.maxDiff = None          # Uti...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `test_convert_token_and_id`

Occurrences: 1

Context: ...l_tokens_map_equal(self):         return      def test_convert_token_and_id(self):         """Test ``_convert_token_to_id`` a...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `test_get_vocab`

Occurrences: 1

Context: ....convert_ids_to_tokens(token_id), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokeniz...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `test_rust_and_python_bpe_tokenizers`

Occurrences: 1

Context: ...(self.get_tokenizer().vocab_size, 1_000)      def test_rust_and_python_bpe_tokenizers(self):         tokenizer = CamembertTokenizer(SAM...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `test_rust_and_python_full_tokenizers`

Occurrences: 1

Context: ...elf.assertListEqual(tokens, rust_tokens)      def test_rust_and_python_full_tokenizers(self):         if not self.test_rust_tokenizer:  ...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 3

Context: ...rust_tokenizer_class = CamembertTokenizerFast     test_rust_tokenizer = True     test_sentencepiece = True      @classm...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `test_sentencepiece`

Occurrences: 2

Context: ...terMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sentencepiece.model") SAMPLE_BPE_VOCAB = get_tests_dir("fixture...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `test_sentencepiece_bpe`

Occurrences: 1

Context: ...odel") SAMPLE_BPE_VOCAB = get_tests_dir("fixtures/test_sentencepiece_bpe.model")   @require_sentencepiece @require_tokeniz...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `test_special_tokens_map_equal`

Occurrences: 1

Context: ...0), so it's never encoded for fast"     )     def test_special_tokens_map_equal(self):         return      def test_convert_token...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ..._sentencepiece, require_tokenizers, slow  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `test_tokenizer_integration`

Occurrences: 1

Context: ...assertListEqual(ids, rust_ids)      @slow     def test_tokenizer_integration(self):         expected_encoding = {'input_ids': ...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `test_vocab_size`

Occurrences: 1

Context: ...self.assertEqual(len(vocab_keys), 1_005)      def test_vocab_size(self):         self.assertEqual(self.get_tokenize...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...kenizer, CamembertTokenizerFast from transformers.testing_utils import get_tests_dir, require_sentencepiece, requ...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `token_id`

Occurrences: 3

Context: ...id_to_token``."""         token = "<pad>"         token_id = 1  # 1 is the offset id, but in the spm vocab i...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `tokenizer_class`

Occurrences: 5

Context: ...rom_pretrained_id = "almanach/camembert-base"     tokenizer_class = CamembertTokenizer     rust_tokenizer_class = C...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `tokenizer_fast`

Occurrences: 7

Context: ...                   ):                             tokenizer_fast = _test_added_vocab_and_eos(                     ...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `tokenizer_integration_test_util`

Occurrences: 1

Context: ...t la synthèse de texte.",         ]          self.tokenizer_integration_test_util(             expected_encoding=expected_encoding,...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `tokenizers_list`

Occurrences: 1

Context: ...   for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with self.subTest(f"{tokenizer.__cla...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...est from tempfile import TemporaryDirectory  from transformers import AddedToken, CamembertTokenizer, CamembertT...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ..., CamembertTokenizer, CamembertTokenizerFast from transformers.testing_utils import get_tests_dir, require_sentencepiece, requ...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ations under the License.  import tempfile import unittest from tempfile import TemporaryDirectory  from tra...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `vocab_keys`

Occurrences: 5

Context: ...d), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())  ...

[View in documentation](test_tokenization_camembert.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...f):         self.assertEqual(self.get_tokenizer().vocab_size, 1_000)      def test_rust_and_python_bpe_tokeniz...

[View in documentation](test_tokenization_camembert.py_docs.md)

