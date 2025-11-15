# Keywords: test_tokenization_rembert.py

**File**: `tests/models/rembert/test_tokenization_rembert.py`
**Keywords extracted**: 69

---

## Keyword Index

### `AddedToken`

Occurrences: 3

Context: ...ttest  from tests.test_tokenization_common import AddedToken, TokenizerTesterMixin from transformers import Re...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `HuggingFace`

Occurrences: 3

Context: ...# Copyright 2022 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `ReformerTokenizationTest`

Occurrences: 1

Context: ...ave_pretrained(cls.tmpdirname)      # Copied from ReformerTokenizationTest.get_input_output_texts     def get_input_output_t...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `ReformerTokenizationTest.get_input_output_texts`

Occurrences: 1

Context: ...ave_pretrained(cls.tmpdirname)      # Copied from ReformerTokenizationTest.get_input_output_texts     def get_input_output_texts(self, tokenizer): ...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `RemBert`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the RemBert tokenizer."""  import tempfile import unittest  f...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `RemBertTokenizationTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class RemBertTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `RemBertTokenizer`

Occurrences: 6

Context: ...en, TokenizerTesterMixin from transformers import RemBertTokenizer, RemBertTokenizerFast from transformers.testing_u...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `RemBertTokenizerFast`

Occurrences: 2

Context: ...rMixin from transformers import RemBertTokenizer, RemBertTokenizerFast from transformers.testing_utils import get_tests_...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `TemporaryDirectory`

Occurrences: 3

Context: ...decoder.values()))                  with tempfile.TemporaryDirectory() as tmp_dir_2:                     tokenizer.sav...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...rtTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "google/rembert"     t...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...tests.test_tokenization_common import AddedToken, TokenizerTesterMixin from transformers import RemBertTokenizer, RemBer...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `_test_added_vocab_and_eos`

Occurrences: 7

Context: ...    # Utility to test the added vocab         def _test_added_vocab_and_eos(expected, tokenizer_class, expected_eos, temp_dir...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `added_tokens_decoder`

Occurrences: 8

Context: ...ens)             self.assertIn(new_eos, tokenizer.added_tokens_decoder.values())             self.assertEqual(tokenizer....

[View in documentation](test_tokenization_rembert.py_docs.md)

### `additional_special_tokens`

Occurrences: 1

Context: ...elf.assertTrue(str(expected_eos) not in tokenizer.additional_special_tokens)             self.assertIn(new_eos, tokenizer.add...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `build_inputs_with_special_tokens`

Occurrences: 2

Context: ...nce build")          encoded_sentence = tokenizer.build_inputs_with_special_tokens(text)         encoded_pair = tokenizer.build_inpu...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `cls_token_id`

Occurrences: 2

Context: ...2)          assert encoded_sentence == [tokenizer.cls_token_id] + text + [tokenizer.sep_token_id]         assert...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 2

Context: ...      self.assertListEqual(             tokenizer.convert_tokens_to_ids(tokens),             [285, 46, 10, 170, 382],    ...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 8

Context: ...000, 7, 0, 1001])         decode_text = tokenizer.convert_tokens_to_string(tokens)         self.assertEqual(decode_text, tex...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `decode_text`

Occurrences: 16

Context: ...Equal(encoded_string, [1000, 7, 0, 1001])         decode_text = tokenizer.convert_tokens_to_string(tokens)     ...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `encoded_pair`

Occurrences: 2

Context: ...er.build_inputs_with_special_tokens(text)         encoded_pair = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `encoded_sentence`

Occurrences: 2

Context: ...tokenizer.encode("multi-sequence build")          encoded_sentence = tokenizer.build_inputs_with_special_tokens(text...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `encoded_string`

Occurrences: 14

Context: ...ertListEqual(tokens, ["▁", "清水寺は京都にある。"])         encoded_string = tokenizer.encode(text)         self.assertListE...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `eos_token`

Occurrences: 4

Context: ..._pretrained(                     pretrained_name, eos_token=new_eos, mask_token=new_masked_token             ...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...ertEqual(tokenizer.added_tokens_decoder[tokenizer.eos_token_id], new_eos)             self.assertTrue(all(item i...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `expected_eos`

Occurrences: 2

Context: ...st_added_vocab_and_eos(expected, tokenizer_class, expected_eos, temp_dir):             tokenizer = tokenizer_cla...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...emp_dir):             tokenizer = tokenizer_class.from_pretrained(temp_dir)             self.assertTrue(str(expecte...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "google/rembert"     tokenizer_class = RemBertT...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `get_input_output_texts`

Occurrences: 2

Context: ...name)      # Copied from ReformerTokenizationTest.get_input_output_texts     def get_input_output_texts(self, tokenizer): ...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 1

Context: ...ne:                         tokenizer_fast = self.get_rust_tokenizer(pretrained_name, eos_token=new_eos)              ...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ...enizerFast from transformers.testing_utils import get_tests_dir, require_sentencepiece, require_tokenizers   SENT...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `get_tokenizer`

Occurrences: 2

Context: ...t_get_vocab(self):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())         self.assertEqual(vo...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())         self.assertEqual(vocab_keys[0],...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `input_text`

Occurrences: 2

Context: ... get_input_output_texts(self, tokenizer):         input_text = "this is a test"         output_text = "this is...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `keep_accents`

Occurrences: 2

Context: ...       tokenizer = RemBertTokenizer(SAMPLE_VOCAB, keep_accents=True)          tokens = tokenizer.tokenize("This ...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `mask_token`

Occurrences: 1

Context: ...              pretrained_name, eos_token=new_eos, mask_token=new_masked_token                 )               ...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `new_eos`

Occurrences: 15

Context: ...itional_special_tokens)             self.assertIn(new_eos, tokenizer.added_tokens_decoder.values())        ...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `new_masked_token`

Occurrences: 2

Context: ...rip=True, normalized=False, special=True)         new_masked_token = AddedToken("[MASK]", lstrip=True, rstrip=False,...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `output_text`

Occurrences: 2

Context: ...r):         input_text = "this is a test"         output_text = "this is a test"         return input_text, out...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `pre_trained_model_path`

Occurrences: 1

Context: ...rue     test_sentencepiece_ignore_case = True     pre_trained_model_path = "google/rembert"      @classmethod     def setU...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `pretrained_name`

Occurrences: 4

Context: ...p=False, normalized=False)         for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ... transformers.testing_utils import get_tests_dir, require_sentencepiece, require_tokenizers   SENTENCEPIECE_UNDERLINE = "...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...tils import get_tests_dir, require_sentencepiece, require_tokenizers   SENTENCEPIECE_UNDERLINE = "▁" SPIECE_UNDERLINE ...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 7

Context: ...mbert"     tokenizer_class = RemBertTokenizer     rust_tokenizer_class = RemBertTokenizerFast     space_between_special_...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `save_pretrained`

Occurrences: 4

Context: ... RemBertTokenizer(SAMPLE_VOCAB)         tokenizer.save_pretrained(cls.tmpdirname)      # Copied from ReformerTokeni...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `sep_token_id`

Occurrences: 3

Context: ...e == [tokenizer.cls_token_id] + text + [tokenizer.sep_token_id]         assert encoded_pair == [tokenizer.cls_to...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...path = "google/rembert"      @classmethod     def setUpClass(cls):         super().setUpClass()          token...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `space_between_special_tokens`

Occurrences: 1

Context: ...  rust_tokenizer_class = RemBertTokenizerFast     space_between_special_tokens = True     test_rust_tokenizer = True     test_se...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `temp_dir`

Occurrences: 2

Context: ..._and_eos(expected, tokenizer_class, expected_eos, temp_dir):             tokenizer = tokenizer_class.from_pr...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...sting suite for the RemBert tokenizer."""  import tempfile import unittest  from tests.test_tokenization_com...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `test_added_tokens_serialization`

Occurrences: 1

Context: ...        tokenizer.sep_token_id         ]      def test_added_tokens_serialization(self):         # Utility to test the added vocab ...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `test_encode_decode_round_trip`

Occurrences: 1

Context: ...7, 347, 3, 12, 66, 46, 72, 80, 6, 0, 4])      def test_encode_decode_round_trip(self):         tokenizer = RemBertTokenizer(SAMPL...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ...(self.get_tokenizer().vocab_size, 1_000)      def test_full_tokenizer(self):         tokenizer = RemBertTokenizer(SAMPL...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `test_get_vocab`

Occurrences: 1

Context: ..."         return input_text, output_text      def test_get_vocab(self):         vocab_keys = list(self.get_tokeniz...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...rFast     space_between_special_tokens = True     test_rust_tokenizer = True     test_sentencepiece_ignore_case = True ...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `test_sentencepiece`

Occurrences: 1

Context: ...atibility  SAMPLE_VOCAB = get_tests_dir("fixtures/test_sentencepiece.model")   @require_sentencepiece @require_tokeniz...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `test_sentencepiece_ignore_case`

Occurrences: 1

Context: ..._tokens = True     test_rust_tokenizer = True     test_sentencepiece_ignore_case = True     pre_trained_model_path = "google/rembe...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `test_sequence_builders`

Occurrences: 1

Context: ...breaks should be handled.", decode_text)      def test_sequence_builders(self):         tokenizer = RemBertTokenizer(SAMPL...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...."""  import tempfile import unittest  from tests.test_tokenization_common import AddedToken, TokenizerTesterMixin from tran...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `test_vocab_size`

Occurrences: 1

Context: ... self.assertEqual(vocab_keys[2], "</s>")      def test_vocab_size(self):         self.assertEqual(self.get_tokenize...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...Tokenizer, RemBertTokenizerFast from transformers.testing_utils import get_tests_dir, require_sentencepiece, requ...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `tests.test_tokenization_common`

Occurrences: 1

Context: ...enizer."""  import tempfile import unittest  from tests.test_tokenization_common import AddedToken, TokenizerTesterMixin from tran...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `tokenizer_class`

Occurrences: 6

Context: ...e):     from_pretrained_id = "google/rembert"     tokenizer_class = RemBertTokenizer     rust_tokenizer_class = Rem...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `tokenizer_fast`

Occurrences: 7

Context: ...                   ):                             tokenizer_fast = _test_added_vocab_and_eos(                     ...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `tokenizers_list`

Occurrences: 1

Context: ...   for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with self.subTest(f"{tokenizer.__cla...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...mmon import AddedToken, TokenizerTesterMixin from transformers import RemBertTokenizer, RemBertTokenizerFast fro...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...mport RemBertTokenizer, RemBertTokenizerFast from transformers.testing_utils import get_tests_dir, require_sentencepiece, requ...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...the RemBert tokenizer."""  import tempfile import unittest  from tests.test_tokenization_common import Added...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `vocab_keys`

Occurrences: 5

Context: ...utput_text      def test_get_vocab(self):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())  ...

[View in documentation](test_tokenization_rembert.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...f):         self.assertEqual(self.get_tokenizer().vocab_size, 1_000)      def test_full_tokenizer(self):      ...

[View in documentation](test_tokenization_rembert.py_docs.md)

