# Keywords: test_tokenization_nllb.py

**File**: `tests/models/nllb/test_tokenization_nllb.py`
**Keywords extracted**: 115

---

## Keyword Index

### `AddedToken`

Occurrences: 2

Context: ...m transformers import (     SPIECE_UNDERLINE,     AddedToken,     BatchEncoding,     NllbTokenizer,     NllbTo...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `BatchEncoding`

Occurrences: 2

Context: ...mport (     SPIECE_UNDERLINE,     AddedToken,     BatchEncoding,     NllbTokenizer,     NllbTokenizerFast,     is...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `FAIRSEQ_LANGUAGE_CODES`

Occurrences: 2

Context: ...transformers.models.nllb.tokenization_nllb import FAIRSEQ_LANGUAGE_CODES from transformers.testing_utils import (     get_...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `NllbDistilledIntegrationTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class NllbDistilledIntegrationTest(unittest.TestCase):     checkpoint_name = "facebo...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `NllbTokenizationTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class NllbTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `NllbTokenizer`

Occurrences: 12

Context: ...UNDERLINE,     AddedToken,     BatchEncoding,     NllbTokenizer,     NllbTokenizerFast,     is_torch_available, )...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `NllbTokenizerFast`

Occurrences: 2

Context: ...dToken,     BatchEncoding,     NllbTokenizer,     NllbTokenizerFast,     is_torch_available, ) from transformers.mode...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `NotImplementedError`

Occurrences: 2

Context: ...tn",                     )                 except NotImplementedError:                     self.skipTest(reason="Encoun...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `SentencePiece`

Occurrences: 2

Context: ...        super().setUpClass()          # We have a SentencePiece fixture for testing         tokenizer = NllbToken...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...nvert_tokens_to_ids(code2))         with tempfile.TemporaryDirectory() as tempdir:             # testing that saving a...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...lbTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "facebook/nllb-200-dis...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...torch, )  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sen...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...pecial_token_id = tokenizer_r.encode("<special>", add_special_tokens=False)[0]                  self.assertTrue(specia...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `added_tokens`

Occurrences: 4

Context: ....__name__} ({pretrained_name})"):                 added_tokens = [AddedToken("<special>", lstrip=True)]         ...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `additional_special_tokens`

Occurrences: 7

Context: ...t_tokenizer(                     pretrained_name, additional_special_tokens=added_tokens, **kwargs                 )         ...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `all_special_ids`

Occurrences: 1

Context: ...f):         self.assertIn(RO_CODE, self.tokenizer.all_special_ids)         generated_ids = [RO_CODE, 4254, 98068, 1...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...              self.assertEqual(batch_encoder_only.attention_mask.shape[1], 3)                 self.assertNotIn("de...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `back_tokens`

Occurrences: 2

Context: ...2, 80, 6, 2, 4]             ],         )          back_tokens = tokenizer.convert_ids_to_tokens(ids)         se...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `batch_encode_plus`

Occurrences: 1

Context: ...h_encode_plus(self):         ids = self.tokenizer.batch_encode_plus(self.src_text).input_ids[0]         self.assertLi...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `batch_encoder_only`

Occurrences: 4

Context: ...tEqual(batch.labels.shape[1], 3)                  batch_encoder_only = tokenizer.prepare_seq2seq_batch(               ...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `checkpoint_name`

Occurrences: 2

Context: ...bDistilledIntegrationTest(unittest.TestCase):     checkpoint_name = "facebook/nllb-200-distilled-600M"     src_text...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...    ],         )          back_tokens = tokenizer.convert_ids_to_tokens(ids)         self.assertListEqual(             ba...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 7

Context: ...      self.assertListEqual(             tokenizer.convert_tokens_to_ids(tokens),             [value + tokenizer.fairseq_o...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `cr_output`

Occurrences: 3

Context: ... this is a <special> token")                      cr_output = tokenizer_cr.encode("Hey this is a <special> to...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `decoder_input_ids`

Occurrences: 5

Context: ...sk.shape[1], 3)                 self.assertNotIn("decoder_input_ids", batch_encoder_only)      @unittest.skip(reason=...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `decoder_start_token_id`

Occurrences: 1

Context: ...         self.tokenizer.pad_token_id,             decoder_start_token_id=self.tokenizer.convert_tokens_to_ids(self.tokeniz...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `desired_max_length`

Occurrences: 3

Context: ...      assert isinstance(src_text[0], str)         desired_max_length = 10         ids = self.tokenizer(src_text, max_l...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...romanian)         self.assertNotIn(self.tokenizer.eos_token, result)      def test_enro_tokenizer_truncation(...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...ual(self.tokenizer.suffix_tokens, [self.tokenizer.eos_token_id])      def test_seq2seq_max_length(self):        ...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `expected_romanian`

Occurrences: 2

Context: ...(generated_ids, skip_special_tokens=True)         expected_romanian = self.tokenizer.decode(generated_ids[1:], skip_s...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `expected_src_tokens`

Occurrences: 4

Context: ...şi mizeria pentru milioane de oameni.",     ]     expected_src_tokens = [         256047,         16297,         134408...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `fairseq_offset`

Occurrences: 2

Context: ...ns_to_ids(tokens),             [value + tokenizer.fairseq_offset for value in [285, 46, 10, 170, 382]],         ) ...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `forced_bos_token_id`

Occurrences: 1

Context: ... 1, 1]],                 # ar_AR                 "forced_bos_token_id": 256057,             },         )      @require_...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `from_pretrained`

Occurrences: 11

Context: ...me way                 tokenizer_rp = tokenizer_r.from_pretrained(tmpdirname2)                 tokenizer_pp = token...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "facebook/nllb-200-distilled-600M"     tokenize...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `from_pretrained_kwargs`

Occurrences: 1

Context: ...okenizer = True     test_sentencepiece = True     from_pretrained_kwargs = {}      @classmethod     def setUpClass(cls):  ...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `from_slow`

Occurrences: 1

Context: ...ed_tokens,                         **kwargs,  # , from_slow=True <- unfortunately too slow to convert        ...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `generated_ids`

Occurrences: 3

Context: ...(RO_CODE, self.tokenizer.all_special_ids)         generated_ids = [RO_CODE, 4254, 98068, 112923, 39072, 3909, 713...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 3

Context: ...ined_name})"):                 tokenizer_r = self.get_rust_tokenizer(pretrained_name, **kwargs)                 tokeni...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ...ODES from transformers.testing_utils import (     get_tests_dir,     nested_simplify,     require_sentencepiece, ...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `get_tokenizer`

Occurrences: 1

Context: ...ame, **kwargs)                 tokenizer_p = self.get_tokenizer(pretrained_name, **kwargs)                  tmpdi...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `get_tokenizers`

Occurrences: 1

Context: ...2seq is set to False")          tokenizers = self.get_tokenizers()         for tokenizer in tokenizers:           ...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...rained(tempdir)             self.assertEqual(tok2.get_vocab(), tok3.get_vocab())             tok3.src_lang = ...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `input_ids`

Occurrences: 14

Context: ...eq_batch")                 self.assertEqual(batch.input_ids.shape[1], 3)                 self.assertEqual(bat...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ng,     NllbTokenizer,     NllbTokenizerFast,     is_torch_available, ) from transformers.models.nllb.tokenization_nll...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `keep_accents`

Occurrences: 2

Context: ...g         tokenizer = NllbTokenizer(SAMPLE_VOCAB, keep_accents=True)         tokenizer.save_pretrained(cls.tmpdi...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `legacy_behaviour`

Occurrences: 2

Context: ...st_legacy_behaviour(self):         self.tokenizer.legacy_behaviour = True         inputs = self.tokenizer(          ...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `legacy_format`

Occurrences: 4

Context: ...dirname2)                  # Save tokenizer rust, legacy_format=True                 tmpdirname2 = tempfile.mkdte...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `max_length`

Occurrences: 8

Context: ...      tgt_texts=tgt_text,                         max_length=3,                         max_target_length=10, ...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `max_target_length`

Occurrences: 3

Context: ...            max_length=3,                         max_target_length=10,                         return_tensors="pt", ...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `nested_simplify`

Occurrences: 2

Context: ...ers.testing_utils import (     get_tests_dir,     nested_simplify,     require_sentencepiece,     require_tokenizer...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `new_codes`

Occurrences: 2

Context: ...    code1, code2 = "myv_Cyrl", "myv_Latn"         new_codes = FAIRSEQ_LANGUAGE_CODES + [code1, code2]        ...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `p_output`

Occurrences: 3

Context: ...kwargs                     )                      p_output = tokenizer_p.encode("Hey this is a <special> tok...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ..._Latn", tgt_lang="ron_Latn"         )         cls.pad_token_id = 1         return cls      def test_enro_tokeniz...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `prefix_tokens`

Occurrences: 1

Context: ...are reset         self.assertEqual(self.tokenizer.prefix_tokens, [EN_CODE])         self.assertEqual(self.tokeniz...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `pretrained_name`

Occurrences: 9

Context: ...ing/tiny-random-nllb", {})         for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `r_output`

Occurrences: 4

Context: ...okens, **kwargs                 )                 r_output = tokenizer_r.encode("Hey this is a <special> tok...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `require_sentencepiece`

Occurrences: 3

Context: ...ort (     get_tests_dir,     nested_simplify,     require_sentencepiece,     require_tokenizers,     require_torch, )  fr...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `require_tokenizers`

Occurrences: 3

Context: ...  nested_simplify,     require_sentencepiece,     require_tokenizers,     require_torch, )  from ...test_tokenization_...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `require_torch`

Occurrences: 6

Context: ...equire_sentencepiece,     require_tokenizers,     require_torch, )  from ...test_tokenization_common import Token...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `return_tensors`

Occurrences: 7

Context: ...    max_target_length=10,                         return_tensors="pt",                         src_lang="eng_Latn"...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 2

Context: ...led-600M"     tokenizer_class = NllbTokenizer     rust_tokenizer_class = NllbTokenizerFast     test_rust_tokenizer = Tru...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `save_pretrained`

Occurrences: 9

Context: ...AMPLE_VOCAB, keep_accents=True)         tokenizer.save_pretrained(cls.tmpdirname)      def test_full_tokenizer(self...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `setUpClass`

Occurrences: 3

Context: ..._pretrained_kwargs = {}      @classmethod     def setUpClass(cls):         super().setUpClass()          # We ...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `shift_tokens_right`

Occurrences: 3

Context: ...ansformers.models.m2m_100.modeling_m2m_100 import shift_tokens_right  EN_CODE = 256047 RO_CODE = 256145   @require_sen...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `shutil`

Occurrences: 4

Context: ...ions and # limitations under the License.  import shutil import tempfile import unittest  from transformer...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...    result = self.tokenizer.decode(generated_ids, skip_special_tokens=True)         expected_romanian = self.tokenizer....

[View in documentation](test_tokenization_nllb.py_docs.md)

### `special_token_id`

Occurrences: 4

Context: ..."Hey this is a <special> token")                  special_token_id = tokenizer_r.encode("<special>", add_special_tok...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `special_tokens_map`

Occurrences: 3

Context: ...nd Python                 for key in tokenizer_pp.special_tokens_map:                     self.assertTrue(hasattr(toke...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `src_lang`

Occurrences: 7

Context: ...     return_tensors="pt",                         src_lang="eng_Latn",                         tgt_lang="ron...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `src_text`

Occurrences: 11

Context: ...ll definitely require truncation.                 src_text = [                     " UN Chief Says There Is ...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `src_texts`

Occurrences: 2

Context: ...er.prepare_seq2seq_batch(                         src_texts=src_text,                         tgt_texts=tgt_t...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `suffix_tokens`

Occurrences: 1

Context: ...EN_CODE])         self.assertEqual(self.tokenizer.suffix_tokens, [self.tokenizer.eos_token_id])      def test_seq...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `tempfile`

Occurrences: 5

Context: ...itations under the License.  import shutil import tempfile import unittest  from transformers import (     S...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `test_enro_tokenizer_batch_encode_plus`

Occurrences: 1

Context: ... cls.pad_token_id = 1         return cls      def test_enro_tokenizer_batch_encode_plus(self):         ids = self.tokenizer.batch_encode_...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `test_enro_tokenizer_decode_ignores_language_codes`

Occurrences: 1

Context: ...ListEqual(self.expected_src_tokens, ids)      def test_enro_tokenizer_decode_ignores_language_codes(self):         self.assertIn(RO_CODE, self.tokeni...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `test_enro_tokenizer_prepare_batch`

Occurrences: 1

Context: ...r_AR"]), [256203, 3])      @require_torch     def test_enro_tokenizer_prepare_batch(self):         batch = self.tokenizer(           ...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `test_enro_tokenizer_truncation`

Occurrences: 1

Context: ...tNotIn(self.tokenizer.eos_token, result)      def test_enro_tokenizer_truncation(self):         src_text = ["this is gunna be a lo...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ...okenizer.save_pretrained(cls.tmpdirname)      def test_full_tokenizer(self):         tokenizer = NllbTokenizer(SAMPLE_V...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `test_legacy_behaviour`

Occurrences: 1

Context: ...         },         )      @require_torch     def test_legacy_behaviour(self):         self.tokenizer.legacy_behaviour = ...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `test_mask_token`

Occurrences: 1

Context: ...ssertEqual(len(ids), desired_max_length)      def test_mask_token(self):         self.assertListEqual(self.tokenize...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `test_new_language_codes`

Occurrences: 1

Context: ...aining_new_tokenizer(self):         pass      def test_new_language_codes(self):         code1, code2 = "myv_Cyrl", "myv_La...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `test_prepare_seq2seq_batch`

Occurrences: 1

Context: ...l.rmtree(tmpdirname2)      @require_torch     def test_prepare_seq2seq_batch(self):         if not self.test_seq2seq:         ...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...     rust_tokenizer_class = NllbTokenizerFast     test_rust_tokenizer = True     test_sentencepiece = True     from_pre...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `test_save_pretrained`

Occurrences: 1

Context: ...test_tokenization_common to speed up test     def test_save_pretrained(self):         self.tokenizers_list[0] = (self.ru...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `test_save_slow_from_fast_and_reload_fast`

Occurrences: 1

Context: ...slow to build a BPE with SentencePiece.")     def test_save_slow_from_fast_and_reload_fast(self):         pass      def test_special_tokens_...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `test_sentencepiece`

Occurrences: 2

Context: ...terMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sentencepiece.model")   if is_torch_available():     from trans...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `test_seq2seq_max_length`

Occurrences: 1

Context: ...x_tokens, [self.tokenizer.eos_token_id])      def test_seq2seq_max_length(self):         batch = self.tokenizer(self.src_te...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `test_slow_tokenizer`

Occurrences: 1

Context: ...al_token_id in r_output)                  if self.test_slow_tokenizer:                     tokenizer_cr = self.get_rust...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `test_special_tokens_initialization`

Occurrences: 1

Context: ...fast_and_reload_fast(self):         pass      def test_special_tokens_initialization(self):         for tokenizer, pretrained_name, kw...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `test_tokenization_common`

Occurrences: 2

Context: ...require_tokenizers,     require_torch, )  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `test_tokenizer_translation`

Occurrences: 1

Context: ...put_ids.shape[1], 10)      @require_torch     def test_tokenizer_translation(self):         inputs = self.tokenizer._build_tra...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `test_training_new_tokenizer`

Occurrences: 1

Context: ...p(reason="Need to fix this after #26538")     def test_training_new_tokenizer(self):         pass      def test_new_language_co...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...b import FAIRSEQ_LANGUAGE_CODES from transformers.testing_utils import (     get_tests_dir,     nested_simplify, ...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `text_target`

Occurrences: 2

Context: ...tokenizer(             self.src_text,             text_target=self.tgt_text,             padding=True,         ...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `tgt_lang`

Occurrences: 7

Context: ...     src_lang="eng_Latn",                         tgt_lang="ron_Latn",                     )                ...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `tgt_text`

Occurrences: 6

Context: ...ns of people.",                 ]                 tgt_text = [                     "Şeful ONU declară că nu ...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `tgt_texts`

Occurrences: 2

Context: ...      src_texts=src_text,                         tgt_texts=tgt_text,                         max_length=3,  ...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `tokenization_nllb`

Occurrences: 1

Context: ..._torch_available, ) from transformers.models.nllb.tokenization_nllb import FAIRSEQ_LANGUAGE_CODES from transformers.t...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `tokenizer_class`

Occurrences: 2

Context: ...ained_id = "facebook/nllb-200-distilled-600M"     tokenizer_class = NllbTokenizer     rust_tokenizer_class = NllbTo...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `tokenizer_cr`

Occurrences: 2

Context: ... if self.test_slow_tokenizer:                     tokenizer_cr = self.get_rust_tokenizer(                       ...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `tokenizer_p`

Occurrences: 9

Context: ...enizer(pretrained_name, **kwargs)                 tokenizer_p = self.get_tokenizer(pretrained_name, **kwargs)  ...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `tokenizer_p_files`

Occurrences: 5

Context: ...er_r.save_pretrained(tmpdirname2)                 tokenizer_p_files = tokenizer_p.save_pretrained(tmpdirname2)       ...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `tokenizer_pp`

Occurrences: 6

Context: ...er_r.from_pretrained(tmpdirname2)                 tokenizer_pp = tokenizer_p.from_pretrained(tmpdirname2)       ...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `tokenizer_r`

Occurrences: 10

Context: ....__name__} ({pretrained_name})"):                 tokenizer_r = self.get_rust_tokenizer(pretrained_name, **kwar...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `tokenizer_r_files`

Occurrences: 9

Context: ...tmpdirname2 = tempfile.mkdtemp()                  tokenizer_r_files = tokenizer_r.save_pretrained(tmpdirname2)       ...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `tokenizer_rp`

Occurrences: 6

Context: ...g loads correctly in the same way                 tokenizer_rp = tokenizer_r.from_pretrained(tmpdirname2)       ...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `tokenizers_list`

Occurrences: 3

Context: ...     def test_save_pretrained(self):         self.tokenizers_list[0] = (self.rust_tokenizer_class, "hf-internal-tes...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...port shutil import tempfile import unittest  from transformers import (     SPIECE_UNDERLINE,     AddedToken,   ...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `transformers.models.m2m_100.modeling_m2m_100`

Occurrences: 1

Context: ...piece.model")   if is_torch_available():     from transformers.models.m2m_100.modeling_m2m_100 import shift_tokens_right  EN_CODE = 256047 RO_CO...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `transformers.models.nllb.tokenization_nllb`

Occurrences: 1

Context: ...NllbTokenizerFast,     is_torch_available, ) from transformers.models.nllb.tokenization_nllb import FAIRSEQ_LANGUAGE_CODES from transformers.t...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...enization_nllb import FAIRSEQ_LANGUAGE_CODES from transformers.testing_utils import (     get_tests_dir,     nested_simplify, ...

[View in documentation](test_tokenization_nllb.py_docs.md)

### `unittest`

Occurrences: 5

Context: ...he License.  import shutil import tempfile import unittest  from transformers import (     SPIECE_UNDERLINE,...

[View in documentation](test_tokenization_nllb.py_docs.md)

