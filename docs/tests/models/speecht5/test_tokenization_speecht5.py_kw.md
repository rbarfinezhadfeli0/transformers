# Keywords: test_tokenization_speecht5.py

**File**: `tests/models/speecht5/test_tokenization_speecht5.py`
**Keywords extracted**: 78

---

## Keyword Index

### `AddedToken`

Occurrences: 2

Context: ... slow from transformers.tokenization_utils import AddedToken  from ...test_tokenization_common import Tokenize...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `DistilBert`

Occurrences: 1

Context: ...l-purpose architectures (BERT, GPT, RoBERTa, XLM, DistilBert, XLNet...) for Natural "             "Language Un...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... languages and deep interoperability between Jax, PyTorch and TensorFlow.",             "BERT is designed t...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `SPIECE_UNDERLINE`

Occurrences: 27

Context: ...rs."""  import unittest  from transformers import SPIECE_UNDERLINE from transformers.models.speecht5 import SpeechT5...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `SentencePiece`

Occurrences: 1

Context: ...        super().setUpClass()          # We have a SentencePiece fixture for testing         tokenizer = SpeechT5T...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `SpeechT5Tokenizer`

Occurrences: 4

Context: ...NDERLINE from transformers.models.speecht5 import SpeechT5Tokenizer from transformers.testing_utils import get_tests_...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `SpeechT5TokenizerTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class SpeechT5TokenizerTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `TensorFlow`

Occurrences: 1

Context: ...nd deep interoperability between Jax, PyTorch and TensorFlow.",             "BERT is designed to pre-train dee...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...echT5TokenizerTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "microsoft/speecht5_as...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...dedToken  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sen...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `add_special_tokens`

Occurrences: 5

Context: ...kenizer.mask_token = mask_token         tokenizer.add_special_tokens({"mask_token": mask_token})         tokenizer.add...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `add_tokens`

Occurrences: 2

Context: ...ens({"mask_token": mask_token})         tokenizer.add_tokens(["<ctc_blank>"])          tokenizer.save_pretrain...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `added_toks`

Occurrences: 2

Context: ...aaa bbbbbb", "cccccccccdddddddd"]                 added_toks = tokenizer.add_tokens(new_toks)                 ...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `all_size`

Occurrences: 3

Context: ...vocab_size = tokenizer.vocab_size                 all_size = len(tokenizer)                  self.assertNotE...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...1, 1, 1, 1, 1, 1, 1],             ],             'attention_mask': [                 [1, 1, 1, 1, 1, 1, 1, 1, 1, 1...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `back_tokens`

Occurrences: 2

Context: ... 4, 19, 7, 15, 12, 73, 26])  # fmt: skip          back_tokens = tokenizer.convert_ids_to_tokens(ids)         se...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...okens=False)         text = tokenizer.decode(ids, clean_up_tokenization_spaces=False)         return text, ids      def test_tok...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...6])  # fmt: skip          back_tokens = tokenizer.convert_ids_to_tokens(ids)         self.assertListEqual(back_tokens,[SP...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 3

Context: ...      self.assertListEqual(             tokenizer.convert_tokens_to_ids(tokens),             [4, 32, 11, 10, 12, 4, 10, 1...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `ctc_blank`

Occurrences: 2

Context: ...en": mask_token})         tokenizer.add_tokens(["<ctc_blank>"])          tokenizer.save_pretrained(cls.tmpdir...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `do_lower_case`

Occurrences: 1

Context: ...r(self):         tokenizers = self.get_tokenizers(do_lower_case=False)         for tokenizer in tokenizers:      ...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...r.vocab_size - 1)                  new_toks_2 = {"eos_token": ">>>>|||<||<<|<<", "pad_token": "<<<<<|||>|>>>>...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...            self.assertEqual(tokens[0], tokenizer.eos_token_id)                 self.assertEqual(tokens[-3], tok...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `expected_encoding`

Occurrences: 3

Context: ...lazy dog.",         ]          # fmt: off         expected_encoding = {             'input_ids': [                 [4...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `expected_text`

Occurrences: 2

Context: ...get_tokenizer(normalize=True)         input_text, expected_text = self.get_numeric_input_output_texts()         i...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...code(self):         tokenizer = SpeechT5Tokenizer.from_pretrained("microsoft/speecht5_tts")          tokens = token...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "microsoft/speecht5_asr"     tokenizer_class = ...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `get_clean_sequence`

Occurrences: 1

Context: ..."         return input_text, output_text      def get_clean_sequence(self, tokenizer, with_prefix_space=False, max_len...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `get_input_output_texts`

Occurrences: 2

Context: ...okenizer.save_pretrained(cls.tmpdirname)      def get_input_output_texts(self, tokenizer):         input_text = "this is a...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `get_numeric_input_output_texts`

Occurrences: 2

Context: ..."         return input_text, output_text      def get_numeric_input_output_texts(self):         input_text = "I have $123.45 and o...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ...5Tokenizer from transformers.testing_utils import get_tests_dir, require_sentencepiece, require_tokenizers, slow ...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `get_tokenizer`

Occurrences: 6

Context: ...zer_normalization(self):         tokenizer = self.get_tokenizer(normalize=True)         input_text, expected_text...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `get_tokenizers`

Occurrences: 1

Context: ...tokens_tokenizer(self):         tokenizers = self.get_tokenizers(do_lower_case=False)         for tokenizer in tok...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())          self.assertEqual(vocab_keys[0]...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...t = self.get_numeric_input_output_texts()         input_ids = tokenizer.encode(input_text)         output_tex...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `input_text`

Occurrences: 7

Context: ... get_input_output_texts(self, tokenizer):         input_text = "this is a test"         output_text = "this is...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `mask_token`

Occurrences: 5

Context: ...enizer = SpeechT5Tokenizer(SAMPLE_VOCAB)          mask_token = AddedToken("<mask>", lstrip=True, rstrip=False)...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...equence(self, tokenizer, with_prefix_space=False, max_length=20, min_length=5):         input_text, output_tex...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `min_length`

Occurrences: 1

Context: ...okenizer, with_prefix_space=False, max_length=20, min_length=5):         input_text, output_text = self.get_in...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `model_name`

Occurrences: 1

Context: ... expected_encoding=expected_encoding,             model_name="microsoft/speecht5_asr",             revision="c...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `new_toks`

Occurrences: 4

Context: ...ssertEqual(vocab_size, all_size)                  new_toks = ["aaaaa bbbbbb", "cccccccccdddddddd"]          ...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `output_text`

Occurrences: 8

Context: ...r):         input_text = "this is a test"         output_text = "this is a test"         return input_text, out...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...   new_toks_2 = {"eos_token": ">>>>|||<||<<|<<", "pad_token": "<<<<<|||>|>>>>|>"}                 added_toks_...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...           self.assertEqual(tokens[-3], tokenizer.pad_token_id)      @unittest.skip     def test_subword_regular...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ... transformers.testing_utils import get_tests_dir, require_sentencepiece, require_tokenizers, slow from transformers.token...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...tils import get_tests_dir, require_sentencepiece, require_tokenizers, slow from transformers.tokenization_utils import...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...er.add_tokens(["<ctc_blank>"])          tokenizer.save_pretrained(cls.tmpdirname)      def get_input_output_texts(s...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ...st_sentencepiece = True      @classmethod     def setUpClass(cls):         super().setUpClass()          # We ...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...        output_text = tokenizer.decode(input_ids, skip_special_tokens=True)         self.assertEqual(output_text, expec...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `test_add_tokens_tokenizer`

Occurrences: 1

Context: ...ual(self.get_tokenizer().vocab_size, 79)      def test_add_tokens_tokenizer(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `test_convert_token_and_id`

Occurrences: 1

Context: ....assertEqual(output_text, expected_text)      def test_convert_token_and_id(self):         """Test ``_convert_token_to_id`` a...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `test_encode_decode`

Occurrences: 1

Context: ...          sequences=sequences,         )      def test_encode_decode(self):         tokenizer = SpeechT5Tokenizer.from...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ...larization_tokenizer(self):         pass      def test_full_tokenizer(self):         tokenizer = self.get_tokenizer(nor...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `test_get_vocab`

Occurrences: 1

Context: ...)._convert_id_to_token(token_id), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokeniz...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ..._asr"     tokenizer_class = SpeechT5Tokenizer     test_rust_tokenizer = False     test_sentencepiece = True      @class...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `test_sentencepiece`

Occurrences: 1

Context: ...chT5Tokenizer     test_rust_tokenizer = False     test_sentencepiece = True      @classmethod     def setUpClass(cls):...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `test_sentencepiece_bpe_char`

Occurrences: 1

Context: ...terMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sentencepiece_bpe_char.model")   @require_sentencepiece @require_tokeniz...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `test_subword_regularization_tokenizer`

Occurrences: 1

Context: ...kenizer.pad_token_id)      @unittest.skip     def test_subword_regularization_tokenizer(self):         pass      def test_full_tokenizer(...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...ers.tokenization_utils import AddedToken  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `test_tokenizer_integration`

Occurrences: 1

Context: ..., 's', 'é', '.'])  # fmt: skip      @slow     def test_tokenizer_integration(self):         # Use custom sequence because this...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `test_tokenizer_normalization`

Occurrences: 1

Context: ...n_spaces=False)         return text, ids      def test_tokenizer_normalization(self):         tokenizer = self.get_tokenizer(nor...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `test_vocab_size`

Occurrences: 1

Context: ...   self.assertEqual(len(vocab_keys), 81)      def test_vocab_size(self):         self.assertEqual(self.get_tokenize...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...eecht5 import SpeechT5Tokenizer from transformers.testing_utils import get_tests_dir, require_sentencepiece, requ...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `token_id`

Occurrences: 3

Context: ...id_to_token``."""         token = "<pad>"         token_id = 1          self.assertEqual(self.get_tokenizer(...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...piece, require_tokenizers, slow from transformers.tokenization_utils import AddedToken  from ...test_tokenization_comm...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...from_pretrained_id = "microsoft/speecht5_asr"     tokenizer_class = SpeechT5Tokenizer     test_rust_tokenizer = Fal...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `tokenizer_integration_test_util`

Occurrences: 1

Context: ...      ]         }         # fmt: on          self.tokenizer_integration_test_util(             expected_encoding=expected_encoding,...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...he SpeechT5 tokenizers."""  import unittest  from transformers import SPIECE_UNDERLINE from transformers.models....

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `transformers.models.speecht5`

Occurrences: 1

Context: ...t  from transformers import SPIECE_UNDERLINE from transformers.models.speecht5 import SpeechT5Tokenizer from transformers.testin...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ers.models.speecht5 import SpeechT5Tokenizer from transformers.testing_utils import get_tests_dir, require_sentencepiece, requ...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `transformers.tokenization_utils`

Occurrences: 1

Context: ...uire_sentencepiece, require_tokenizers, slow from transformers.tokenization_utils import AddedToken  from ...test_tokenization_comm...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `unittest`

Occurrences: 3

Context: ... """Tests for the SpeechT5 tokenizers."""  import unittest  from transformers import SPIECE_UNDERLINE from t...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `unlabeled`

Occurrences: 1

Context: ...pre-train deep bidirectional representations from unlabeled text by jointly "             "conditioning on bo...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `vocab_keys`

Occurrences: 7

Context: ...d), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())  ...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `vocab_size`

Occurrences: 13

Context: ...f):         self.assertEqual(self.get_tokenizer().vocab_size, 79)      def test_add_tokens_tokenizer(self):   ...

[View in documentation](test_tokenization_speecht5.py_docs.md)

### `with_prefix_space`

Occurrences: 1

Context: ...text      def get_clean_sequence(self, tokenizer, with_prefix_space=False, max_length=20, min_length=5):         inpu...

[View in documentation](test_tokenization_speecht5.py_docs.md)

