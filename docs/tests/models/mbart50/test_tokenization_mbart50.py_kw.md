# Keywords: test_tokenization_mbart50.py

**File**: `tests/models/mbart50/test_tokenization_mbart50.py`
**Keywords extracted**: 102

---

## Keyword Index

### `BatchEncoding`

Occurrences: 2

Context: ...ttest  from transformers import SPIECE_UNDERLINE, BatchEncoding, MBart50Tokenizer, MBart50TokenizerFast, is_torch...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `MBart50OneToManyIntegrationTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class MBart50OneToManyIntegrationTest(unittest.TestCase):     checkpoint_name = "facebo...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `MBart50TokenizationTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class MBart50TokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `SPIECE_UNDERLINE`

Occurrences: 19

Context: ...empfile import unittest  from transformers import SPIECE_UNDERLINE, BatchEncoding, MBart50Tokenizer, MBart50Tokenize...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `SentencePiece`

Occurrences: 1

Context: ...        super().setUpClass()          # We have a SentencePiece fixture for testing         tokenizer = MBart50To...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...50TokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "facebook/mbart-large-...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ... slow, )  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sen...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `all_special_ids`

Occurrences: 1

Context: ...f):         self.assertIn(RO_CODE, self.tokenizer.all_special_ids)         generated_ids = [RO_CODE, 884, 9019, 96,...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ..., 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]], 'attention_mask': [[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, ...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `back_tokens`

Occurrences: 2

Context: ...2, 80, 6, 2, 4]             ],         )          back_tokens = tokenizer.convert_ids_to_tokens(ids)         se...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `batch_encode_plus`

Occurrences: 1

Context: ...h_encode_plus(self):         ids = self.tokenizer.batch_encode_plus(self.src_text).input_ids[0]         self.assertLi...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `check_language_codes`

Occurrences: 1

Context: ... cls.pad_token_id = 1         return cls      def check_language_codes(self):         self.assertEqual(self.tokenizer.fa...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `checkpoint_name`

Occurrences: 2

Context: ...0OneToManyIntegrationTest(unittest.TestCase):     checkpoint_name = "facebook/mbart-large-50-one-to-many-mmt"     s...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...    ],         )          back_tokens = tokenizer.convert_ids_to_tokens(ids)         self.assertListEqual(back_tokens,[SP...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 3

Context: ...      self.assertListEqual(             tokenizer.convert_tokens_to_ids(tokens),             [value + tokenizer.fairseq_o...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `decoder_input_ids`

Occurrences: 6

Context: ...padding=True, return_tensors="pt")         batch["decoder_input_ids"] = shift_tokens_right(batch["labels"], self.toke...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `decoder_start_token_id`

Occurrences: 1

Context: ....assertEqual(2, batch.decoder_input_ids[0, 0])  # decoder_start_token_id         # Test that special tokens are reset     ...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `desired_max_length`

Occurrences: 3

Context: ...      assert isinstance(src_text[0], str)         desired_max_length = 10         ids = self.tokenizer(src_text, max_l...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...romanian)         self.assertNotIn(self.tokenizer.eos_token, result)      def test_tokenizer_truncation(self)...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...ual(self.tokenizer.suffix_tokens, [self.tokenizer.eos_token_id])      def test_seq2seq_max_target_length(self): ...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `expected_encoding`

Occurrences: 3

Context: ...    def test_tokenizer_integration(self):         expected_encoding = {'input_ids': [[250004, 11062, 82772, 7, 15, 82...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `expected_romanian`

Occurrences: 2

Context: ...(generated_ids, skip_special_tokens=True)         expected_romanian = self.tokenizer.decode(generated_ids[1:], skip_s...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `expected_src_tokens`

Occurrences: 4

Context: ...şi mizeria pentru milioane de oameni.",     ]     expected_src_tokens = [EN_CODE, 8274, 127873, 25916, 7, 8622, 2071, 4...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `fairseq_offset`

Occurrences: 2

Context: ...ns_to_ids(tokens),             [value + tokenizer.fairseq_offset for value in [285, 46, 10, 170, 382]],         ) ...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `fairseq_tokens_to_ids`

Occurrences: 6

Context: ...es(self):         self.assertEqual(self.tokenizer.fairseq_tokens_to_ids["ar_AR"], 250001)         self.assertEqual(self.t...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `forced_bos_token_id`

Occurrences: 1

Context: ... 1, 1]],                 # ar_AR                 "forced_bos_token_id": 250001,             },         ) ...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...me way                 tokenizer_rp = tokenizer_r.from_pretrained(tmpdirname2)                 tokenizer_pp = token...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "facebook/mbart-large-50-one-to-many-mmt"     t...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `generated_ids`

Occurrences: 3

Context: ...(RO_CODE, self.tokenizer.all_special_ids)         generated_ids = [RO_CODE, 884, 9019, 96, 9, 916, 86792, 36, 187...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 1

Context: ...ined_name})"):                 tokenizer_r = self.get_rust_tokenizer(pretrained_name, **kwargs)                 tokeni...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ...able from transformers.testing_utils import (     get_tests_dir,     nested_simplify,     require_sentencepiece, ...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `get_tokenizer`

Occurrences: 5

Context: ...      token_id = 0          self.assertEqual(self.get_tokenizer()._convert_token_to_id(token), token_id)         ...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())          self.assertEqual(vocab_keys[0]...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `input_ids`

Occurrences: 10

Context: ..._integration(self):         expected_encoding = {'input_ids': [[250004, 11062, 82772, 7, 15, 82772, 538, 5152...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...Encoding, MBart50Tokenizer, MBart50TokenizerFast, is_torch_available from transformers.testing_utils import (     get_...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `keep_accents`

Occurrences: 2

Context: ...SAMPLE_VOCAB, src_lang="en_XX", tgt_lang="ro_RO", keep_accents=True)         tokenizer.save_pretrained(cls.tmpdi...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `legacy_format`

Occurrences: 4

Context: ...dirname2)                  # Save tokenizer rust, legacy_format=True                 tmpdirname2 = tempfile.mkdte...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `max_length`

Occurrences: 4

Context: ...ength = 10         ids = self.tokenizer(src_text, max_length=desired_max_length, truncation=True).input_ids[0]...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `model_name`

Occurrences: 1

Context: ... expected_encoding=expected_encoding,             model_name="facebook/mbart-large-50",             revision="...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `modeling_mbart`

Occurrences: 1

Context: ...h_available():     from transformers.models.mbart.modeling_mbart import shift_tokens_right  EN_CODE = 250004 RO_CO...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `nested_simplify`

Occurrences: 2

Context: ...ers.testing_utils import (     get_tests_dir,     nested_simplify,     require_sentencepiece,     require_tokenizer...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `new_tok`

Occurrences: 2

Context: ...elf.tokenizer.save_pretrained(tmpdirname)         new_tok = MBart50Tokenizer.from_pretrained(tmpdirname)   ...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `original_special_tokens`

Occurrences: 2

Context: ...:         tmpdirname = tempfile.mkdtemp()         original_special_tokens = self.tokenizer.fairseq_tokens_to_ids         se...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...g="en_XX", tgt_lang="ro_RO"         )         cls.pad_token_id = 1         return cls      def check_language_co...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `prefix_tokens`

Occurrences: 1

Context: ...are reset         self.assertEqual(self.tokenizer.prefix_tokens, [EN_CODE])         self.assertEqual(self.tokeniz...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `pretrained_name`

Occurrences: 4

Context: .../tiny-random-mbart50", {})         for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `require_sentencepiece`

Occurrences: 3

Context: ...ort (     get_tests_dir,     nested_simplify,     require_sentencepiece,     require_tokenizers,     require_torch,     s...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `require_tokenizers`

Occurrences: 3

Context: ...  nested_simplify,     require_sentencepiece,     require_tokenizers,     require_torch,     slow, )  from ...test_tok...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `require_torch`

Occurrences: 5

Context: ...equire_sentencepiece,     require_tokenizers,     require_torch,     slow, )  from ...test_tokenization_common im...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...rc_text, text_target=self.tgt_text, padding=True, return_tensors="pt")         batch["decoder_input_ids"] = shift_...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 2

Context: ...y-mmt"     tokenizer_class = MBart50Tokenizer     rust_tokenizer_class = MBart50TokenizerFast     test_rust_tokenizer = ...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `save_pretrained`

Occurrences: 8

Context: ...ang="ro_RO", keep_accents=True)         tokenizer.save_pretrained(cls.tmpdirname)      def test_convert_token_and_i...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `setUpClass`

Occurrences: 3

Context: ...st_sentencepiece = True      @classmethod     def setUpClass(cls):         super().setUpClass()          # We ...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `shift_tokens_right`

Occurrences: 4

Context: ...m transformers.models.mbart.modeling_mbart import shift_tokens_right  EN_CODE = 250004 RO_CODE = 250020   @require_sen...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `shutil`

Occurrences: 4

Context: ...ions and # limitations under the License.  import shutil import tempfile import unittest  from transformer...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...    result = self.tokenizer.decode(generated_ids, skip_special_tokens=True)         expected_romanian = self.tokenizer....

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `special_tokens_map`

Occurrences: 3

Context: ...nd Python                 for key in tokenizer_pp.special_tokens_map:                     self.assertTrue(hasattr(toke...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `src_lang`

Occurrences: 4

Context: ...       tokenizer = MBart50Tokenizer(SAMPLE_VOCAB, src_lang="en_XX", tgt_lang="ro_RO", keep_accents=True)    ...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `src_text`

Occurrences: 8

Context: ...e = "facebook/mbart-large-50-one-to-many-mmt"     src_text = [         " UN Chief Says There Is No Military ...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `suffix_tokens`

Occurrences: 1

Context: ...EN_CODE])         self.assertEqual(self.tokenizer.suffix_tokens, [self.tokenizer.eos_token_id])      def test_seq...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `tempfile`

Occurrences: 5

Context: ...itations under the License.  import shutil import tempfile import unittest  from transformers import SPIECE_...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `test_batch_fairseq_parity`

Occurrences: 1

Context: ...ginal_special_tokens)      @require_torch     def test_batch_fairseq_parity(self):         batch = self.tokenizer(self.src_te...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `test_convert_token_and_id`

Occurrences: 1

Context: ...okenizer.save_pretrained(cls.tmpdirname)      def test_convert_token_and_id(self):         """Test ``_convert_token_to_id`` a...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ...(self.get_tokenizer().vocab_size, 1_054)      def test_full_tokenizer(self):         tokenizer = MBart50Tokenizer(SAMPL...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `test_get_vocab`

Occurrences: 1

Context: ...)._convert_id_to_token(token_id), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokeniz...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `test_mask_token`

Occurrences: 1

Context: ...ssertEqual(len(ids), desired_max_length)      def test_mask_token(self):         self.assertListEqual(self.tokenize...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...  rust_tokenizer_class = MBart50TokenizerFast     test_rust_tokenizer = True     test_sentencepiece = True      @classm...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `test_save_pretrained`

Occurrences: 1

Context: ...test_tokenization_common to speed up test     def test_save_pretrained(self):         if not self.test_slow_tokenizer:  ...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `test_sentencepiece`

Occurrences: 2

Context: ...terMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sentencepiece.model")  if is_torch_available():     from transf...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `test_seq2seq_max_target_length`

Occurrences: 1

Context: ...x_tokens, [self.tokenizer.eos_token_id])      def test_seq2seq_max_target_length(self):         batch = self.tokenizer(self.src_te...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `test_slow_tokenizer`

Occurrences: 2

Context: ...f test_save_pretrained(self):         if not self.test_slow_tokenizer:             # as we don't have a slow version, w...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `test_special_tokens_unaffacted_by_save_load`

Occurrences: 1

Context: ...(["<mask>", "ar_AR"]), [250053, 250001])      def test_special_tokens_unaffacted_by_save_load(self):         tmpdirname = tempfile.mkdtemp()   ...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `test_tokenization_common`

Occurrences: 2

Context: ...kenizers,     require_torch,     slow, )  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `test_tokenizer_batch_encode_plus`

Occurrences: 1

Context: ....fairseq_tokens_to_ids["mr_IN"], 250038)      def test_tokenizer_batch_encode_plus(self):         ids = self.tokenizer.batch_encode_...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `test_tokenizer_decode_ignores_language_codes`

Occurrences: 1

Context: ...ListEqual(self.expected_src_tokens, ids)      def test_tokenizer_decode_ignores_language_codes(self):         self.assertIn(RO_CODE, self.tokeni...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `test_tokenizer_integration`

Occurrences: 1

Context: ..., "<unk>", "."],)  # fmt: skip      @slow     def test_tokenizer_integration(self):         expected_encoding = {'input_ids': ...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `test_tokenizer_prepare_batch`

Occurrences: 1

Context: ...ist() == [2, RO_CODE]      @require_torch     def test_tokenizer_prepare_batch(self):         batch = self.tokenizer(           ...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `test_tokenizer_translation`

Occurrences: 1

Context: ...put_ids.shape[1], 10)      @require_torch     def test_tokenizer_translation(self):         inputs = self.tokenizer._build_tra...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `test_tokenizer_truncation`

Occurrences: 1

Context: ...tNotIn(self.tokenizer.eos_token, result)      def test_tokenizer_truncation(self):         src_text = ["this is gunna be a lo...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `test_vocab_size`

Occurrences: 1

Context: ...self.assertEqual(len(vocab_keys), 1_054)      def test_vocab_size(self):         self.assertEqual(self.get_tokenize...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...kenizerFast, is_torch_available from transformers.testing_utils import (     get_tests_dir,     nested_simplify, ...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `text_target`

Occurrences: 3

Context: ...f):         batch = self.tokenizer(self.src_text, text_target=self.tgt_text, padding=True, return_tensors="pt")...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `tgt_lang`

Occurrences: 4

Context: ... MBart50Tokenizer(SAMPLE_VOCAB, src_lang="en_XX", tgt_lang="ro_RO", keep_accents=True)         tokenizer.sav...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `tgt_text`

Occurrences: 4

Context: ... and misery for millions of people.""",     ]     tgt_text = [         "Şeful ONU declară că nu există o sol...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `token_id`

Occurrences: 3

Context: ...t_id_to_token``."""         token = "<s>"         token_id = 0          self.assertEqual(self.get_tokenizer(...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...d = "facebook/mbart-large-50-one-to-many-mmt"     tokenizer_class = MBart50Tokenizer     rust_tokenizer_class = MBa...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `tokenizer_integration_test_util`

Occurrences: 1

Context: ...0, 0, 0, 0, 0, 0, 0]]}  # fmt: skip          self.tokenizer_integration_test_util(             expected_encoding=expected_encoding,...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `tokenizer_p`

Occurrences: 7

Context: ...enizer(pretrained_name, **kwargs)                 tokenizer_p = self.get_tokenizer(pretrained_name, **kwargs)  ...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `tokenizer_p_files`

Occurrences: 5

Context: ...er_r.save_pretrained(tmpdirname2)                 tokenizer_p_files = tokenizer_p.save_pretrained(tmpdirname2)       ...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `tokenizer_pp`

Occurrences: 8

Context: ...er_r.from_pretrained(tmpdirname2)                 tokenizer_pp = tokenizer_p.from_pretrained(tmpdirname2)       ...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `tokenizer_r`

Occurrences: 7

Context: ....__name__} ({pretrained_name})"):                 tokenizer_r = self.get_rust_tokenizer(pretrained_name, **kwar...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `tokenizer_r_files`

Occurrences: 9

Context: ...tmpdirname2 = tempfile.mkdtemp()                  tokenizer_r_files = tokenizer_r.save_pretrained(tmpdirname2)       ...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `tokenizer_rp`

Occurrences: 8

Context: ...g loads correctly in the same way                 tokenizer_rp = tokenizer_r.from_pretrained(tmpdirname2)       ...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `tokenizers_list`

Occurrences: 2

Context: ...st_slow_tokenizer is set to False")          self.tokenizers_list[0] = (self.rust_tokenizer_class, "hf-internal-tes...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...port shutil import tempfile import unittest  from transformers import SPIECE_UNDERLINE, BatchEncoding, MBart50To...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `transformers.models.mbart.modeling_mbart`

Occurrences: 1

Context: ...epiece.model")  if is_torch_available():     from transformers.models.mbart.modeling_mbart import shift_tokens_right  EN_CODE = 250004 RO_CO...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...er, MBart50TokenizerFast, is_torch_available from transformers.testing_utils import (     get_tests_dir,     nested_simplify, ...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...he License.  import shutil import tempfile import unittest  from transformers import SPIECE_UNDERLINE, Batch...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `vocab_keys`

Occurrences: 5

Context: ...d), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())  ...

[View in documentation](test_tokenization_mbart50.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...f):         self.assertEqual(self.get_tokenizer().vocab_size, 1_054)      def test_full_tokenizer(self):      ...

[View in documentation](test_tokenization_mbart50.py_docs.md)

