# Keywords: test_tokenization_pegasus.py

**File**: `tests/models/pegasus/test_tokenization_pegasus.py`
**Keywords extracted**: 75

---

## Keyword Index

### `BigBirdPegasusTokenizationTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class BigBirdPegasusTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `PegasusTokenizationTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class PegasusTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `PegasusTokenizer`

Occurrences: 11

Context: ... import cached_property  from transformers import PegasusTokenizer, PegasusTokenizerFast from transformers.testing_u...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `PegasusTokenizerFast`

Occurrences: 3

Context: ...perty  from transformers import PegasusTokenizer, PegasusTokenizerFast from transformers.testing_utils import get_tests_...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `SentencePiece`

Occurrences: 2

Context: ...        super().setUpClass()          # We have a SentencePiece fixture for testing         tokenizer = PegasusTo...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...usTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "google/pegasus-xsum" ...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 3

Context: ...ch, slow  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sen...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `_large_tokenizer`

Occurrences: 9

Context: ...ned(cls.tmpdirname)      @cached_property     def _large_tokenizer(self):         return PegasusTokenizer.from_pretr...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `add_special_tokens`

Occurrences: 4

Context: ...t_tokenizer([raw_input_str], return_tensors=None, add_special_tokens=False).input_ids[0]         py_ids = py_tokenizer...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ...input_ids.shape == (2, 1024)         assert batch.attention_mask.shape == (2, 1024)         assert targets["input_...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `cached_property`

Occurrences: 3

Context: ...e License.  import unittest from functools import cached_property  from transformers import PegasusTokenizer, Pegas...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 2

Context: ...id)         self.assertEqual(self.get_tokenizer().convert_ids_to_tokens(token_id), token)      def test_get_vocab(self): ...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ... 1          self.assertEqual(self.get_tokenizer().convert_tokens_to_ids(token), token_id)         self.assertEqual(self.g...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `desired_result`

Occurrences: 4

Context: ...ure a <mask_2> flow of bank resolutions."         desired_result = [2, 413, 615, 114, 3, 1971, 113, 1679, 10710, 1...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...enizer.pad_token_id == 0         assert tokenizer.eos_token_id == 1         assert tokenizer.offset == 103      ...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `expected_encoding`

Occurrences: 3

Context: ...    def test_tokenizer_integration(self):         expected_encoding = {'input_ids': [[38979, 143, 18485, 606, 130, 26...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ..._tokenizer(self):         return PegasusTokenizer.from_pretrained("google/pegasus-large")      @classmethod     def...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `from_pretrained_id`

Occurrences: 2

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "google/pegasus-xsum"     tokenizer_class = Peg...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `functools`

Occurrences: 1

Context: ...itations under the License.  import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `get_input_output_texts`

Occurrences: 2

Context: ...om_pretrained(pretrained_name, **kwargs)      def get_input_output_texts(self, tokenizer):         return ("This is a test...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 2

Context: ...rust_pegasus(self):         rust_tokenizer = self.get_rust_tokenizer(self.tmpdirname)         py_tokenizer = self.get_...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ...enizerFast from transformers.testing_utils import get_tests_dir, require_sentencepiece, require_tokenizers, requi...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `get_tokenizer`

Occurrences: 8

Context: ..."google/pegasus-large")      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs) -> PegasusTo...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())          self.assertEqual(vocab_keys[0]...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `input_ids`

Occurrences: 14

Context: ...], return_tensors=None, add_special_tokens=False).input_ids[0]         py_ids = py_tokenizer([raw_input_str],...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `mask_token`

Occurrences: 1

Context: ...zer(SAMPLE_VOCAB, offset=0, mask_token_sent=None, mask_token="[MASK]")         tokenizer.save_pretrained(cls.t...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `mask_token_sent`

Occurrences: 1

Context: ...enizer = PegasusTokenizer(SAMPLE_VOCAB, offset=0, mask_token_sent=None, mask_token="[MASK]")         tokenizer.save...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...rge_tokenizer(             text_target=tgt_texts, max_length=5, padding=True, truncation=True, return_tensors=...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `model_max_length`

Occurrences: 1

Context: ...zer.unk_token == "<unk>"         assert tokenizer.model_max_length == 1024         raw_input_str = "To ensure a smoo...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `model_name`

Occurrences: 1

Context: ... expected_encoding=expected_encoding,             model_name="google/bigbird-pegasus-large-arxiv",            ...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...izer.vocab_size == 96103         assert tokenizer.pad_token_id == 0         assert tokenizer.eos_token_id == 1  ...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `pretrained_name`

Occurrences: 8

Context: ...ge")      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs) -> PegasusTokenizer:         pret...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `py_ids`

Occurrences: 4

Context: ...e, add_special_tokens=False).input_ids[0]         py_ids = py_tokenizer([raw_input_str], return_tensors=No...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `py_tokenizer`

Occurrences: 4

Context: ... self.get_rust_tokenizer(self.tmpdirname)         py_tokenizer = self.get_tokenizer(self.tmpdirname)         raw...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `raw_input_str`

Occurrences: 10

Context: ...zer = self.get_tokenizer(self.tmpdirname)         raw_input_str = (             "Let's see which <unk> is the bet...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `require_sentencepiece`

Occurrences: 3

Context: ... transformers.testing_utils import get_tests_dir, require_sentencepiece, require_tokenizers, require_torch, slow  from .....

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `require_tokenizers`

Occurrences: 3

Context: ...tils import get_tests_dir, require_sentencepiece, require_tokenizers, require_torch, slow  from ...test_tokenization_c...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...s_dir, require_sentencepiece, require_tokenizers, require_torch, slow  from ...test_tokenization_common import To...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `return_tensors`

Occurrences: 10

Context: ...       rust_ids = rust_tokenizer([raw_input_str], return_tensors=None, add_special_tokens=False).input_ids[0]     ...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `rust_ids`

Occurrences: 4

Context: ...      " </s> <pad> <pad> <pad>"         )         rust_ids = rust_tokenizer([raw_input_str], return_tensors=...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `rust_tokenizer`

Occurrences: 4

Context: ... def test_mask_tokens_rust_pegasus(self):         rust_tokenizer = self.get_rust_tokenizer(self.tmpdirname)       ...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 2

Context: ...-xsum"     tokenizer_class = PegasusTokenizer     rust_tokenizer_class = PegasusTokenizerFast     test_rust_tokenizer = ...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ... PegasusTokenizer(SAMPLE_VOCAB)         tokenizer.save_pretrained(cls.tmpdirname)      @cached_property     def _la...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `setUpClass`

Occurrences: 4

Context: ...st_sentencepiece = True      @classmethod     def setUpClass(cls):         super().setUpClass()          # We ...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `src_texts`

Occurrences: 4

Context: ... def test_large_seq2seq_truncation(self):         src_texts = ["This is going to be way too long." * 150, "sh...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `test_convert_token_and_id`

Occurrences: 1

Context: ...urn ("This is a test", "This is a test")      def test_convert_token_and_id(self):         """Test ``_convert_token_to_id`` a...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `test_equivalence_to_orig_tokenizer`

Occurrences: 1

Context: ...atch) == 2  # input_ids, attention_mask.      def test_equivalence_to_orig_tokenizer(self):         test_str = (             "This is ...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `test_get_vocab`

Occurrences: 1

Context: ....convert_ids_to_tokens(token_id), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokeniz...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `test_large_mask_tokens`

Occurrences: 1

Context: ...  self.assertListEqual(py_ids, rust_ids)      def test_large_mask_tokens(self):         tokenizer = self._large_tokenizer ...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `test_large_seq2seq_truncation`

Occurrences: 2

Context: ...mask_1>", "<mask_2>"]      @require_torch     def test_large_seq2seq_truncation(self):         src_texts = ["This is going to be ...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `test_large_tokenizer_settings`

Occurrences: 1

Context: ...elf.assertListEqual(desired_result, ids)      def test_large_tokenizer_settings(self):         tokenizer = self._large_tokenizer ...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `test_mask_tokens_rust_pegasus`

Occurrences: 2

Context: ...(self.get_tokenizer().vocab_size, 1_103)      def test_mask_tokens_rust_pegasus(self):         rust_tokenizer = self.get_rust_tok...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 2

Context: ...  rust_tokenizer_class = PegasusTokenizerFast     test_rust_tokenizer = True     test_sentencepiece = True      @classm...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `test_sentencepiece`

Occurrences: 2

Context: ...sTokenizerFast     test_rust_tokenizer = True     test_sentencepiece = True      @classmethod     def setUpClass(cls):...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `test_sentencepiece_no_bos`

Occurrences: 1

Context: ...terMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sentencepiece_no_bos.model")   @require_sentencepiece @require_tokeniz...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `test_str`

Occurrences: 2

Context: ...test_equivalence_to_orig_tokenizer(self):         test_str = (             "This is an example string that i...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ... require_tokenizers, require_torch, slow  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `test_tokenizer_integration`

Occurrences: 1

Context: ...  # input_ids, attention_mask.      @slow     def test_tokenizer_integration(self):         expected_encoding = {'input_ids': ...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `test_vocab_size`

Occurrences: 1

Context: ...self.assertEqual(len(vocab_keys), 1_103)      def test_vocab_size(self):         self.assertEqual(self.get_tokenize...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...Tokenizer, PegasusTokenizerFast from transformers.testing_utils import get_tests_dir, require_sentencepiece, requ...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `text_target`

Occurrences: 2

Context: ...     targets = self._large_tokenizer(             text_target=tgt_texts, max_length=5, padding=True, truncation...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `tgt_texts`

Occurrences: 4

Context: ...be way too long." * 150, "short example"]         tgt_texts = ["not super long but more than 5 tokens", "tiny...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `token_id`

Occurrences: 3

Context: ..._id_to_token``."""         token = "</s>"         token_id = 1          self.assertEqual(self.get_tokenizer(...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `token_ids`

Occurrences: 2

Context: ...             " implementation"         )          token_ids = self._large_tokenizer(test_str).input_ids      ...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `tokenizer_class`

Occurrences: 2

Context: ...   from_pretrained_id = "google/pegasus-xsum"     tokenizer_class = PegasusTokenizer     rust_tokenizer_class = Peg...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `tokenizer_integration_test_util`

Occurrences: 1

Context: ...0, 0, 0, 0, 0, 0, 0]]}  # fmt: skip          self.tokenizer_integration_test_util(             expected_encoding=expected_encoding,...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...ttest from functools import cached_property  from transformers import PegasusTokenizer, PegasusTokenizerFast fro...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...mport PegasusTokenizer, PegasusTokenizerFast from transformers.testing_utils import get_tests_dir, require_sentencepiece, requ...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ions and # limitations under the License.  import unittest from functools import cached_property  from trans...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `unk_token`

Occurrences: 2

Context: ...enizer.offset + 2 == 105         assert tokenizer.unk_token == "<unk>"         assert tokenizer.model_max_len...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `unk_token_id`

Occurrences: 1

Context: ... tokenizer.offset == 103         assert tokenizer.unk_token_id == tokenizer.offset + 2 == 105         assert tok...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `vocab_keys`

Occurrences: 5

Context: ...d), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())  ...

[View in documentation](test_tokenization_pegasus.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...f):         self.assertEqual(self.get_tokenizer().vocab_size, 1_103)      def test_mask_tokens_rust_pegasus(se...

[View in documentation](test_tokenization_pegasus.py_docs.md)

