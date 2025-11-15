# Keywords: test_tokenization_seamless_m4t.py

**File**: `tests/models/seamless_m4t/test_tokenization_seamless_m4t.py`
**Keywords extracted**: 155

---

## Keyword Index

### `AddedToken`

Occurrences: 3

Context: ...m transformers import (     SPIECE_UNDERLINE,     AddedToken,     BatchEncoding,     PreTrainedTokenizerFast, ...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `BatchEncoding`

Occurrences: 6

Context: ...mport (     SPIECE_UNDERLINE,     AddedToken,     BatchEncoding,     PreTrainedTokenizerFast,     SeamlessM4TToke...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `CommonSpmIntegrationTests`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class CommonSpmIntegrationTests(unittest.TestCase):     """     A class that regr...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `NllbDistilledIntegrationTest`

Occurrences: 1

Context: ...ied from tests.models.nllb.test_tokenization_nllb.NllbDistilledIntegrationTest.test_enro_tokenizer_decode_ignores_language_codes...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `NllbTokenizationTest`

Occurrences: 1

Context: ...ied from tests.models.nllb.test_tokenization_nllb.NllbTokenizationTest.test_special_tokens_initialization     def test_s...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `NormalizerSpec`

Occurrences: 2

Context: ...outputs match sp_model's         # `sentencepiece.NormalizerSpec.add_dummy_prefix` attribute         input_ids = s...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `NotImplementedError`

Occurrences: 2

Context: ...one,                     )                 except NotImplementedError:                     self.skipTest(reason="Encoun...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 2

Context: ...UNDERLINE,     AddedToken,     BatchEncoding,     PreTrainedTokenizerFast,     SeamlessM4TTokenizer,     SeamlessM4TTokeniz...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `SeamlessM4TDistilledIntegrationTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class SeamlessM4TDistilledIntegrationTest(unittest.TestCase):     checkpoint_name = "facebo...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `SeamlessM4TTokenizationTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class SeamlessM4TTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `SentencePiece`

Occurrences: 2

Context: ...        super().setUpClass()          # We have a SentencePiece fixture for testing         tokenizer = SeamlessM...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...4TTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "facebook/hf-seamless-...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...torch, )  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sen...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...       self.assertRaises(                         ValueError,                         tokenizer.__call__,     ...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `add_bos_token`

Occurrences: 1

Context: ...= SeamlessM4TTokenizer(SAMPLE_VOCAB, extra_ids=0, add_bos_token=False, legacy=False)         tokenizer.add_specia...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `add_dummy_prefix`

Occurrences: 1

Context: ...p_model's         # `sentencepiece.NormalizerSpec.add_dummy_prefix` attribute         input_ids = self.tokenizer.enc...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `add_prefix_space`

Occurrences: 1

Context: ...             padding=False,                     # add_prefix_space=False,                 )                  # Overf...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `add_special_tokens`

Occurrences: 5

Context: ...               sequence = tokenizer.encode(seq_0, add_special_tokens=False)                 total_length = len(sequenc...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `added_tokens`

Occurrences: 5

Context: ....__name__} ({pretrained_name})"):                 added_tokens = [AddedToken("<special>", lstrip=True)]         ...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `additional_special_tokens`

Occurrences: 4

Context: ...t_tokenizer(                     pretrained_name, additional_special_tokens=added_tokens, **kwargs                 )         ...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `all_special_ids`

Occurrences: 1

Context: ...f):         self.assertIn(RO_CODE, self.tokenizer.all_special_ids)         generated_ids = [RO_CODE, 4254, 98068, 1...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `all_special_tokens_extended`

Occurrences: 2

Context: ...  self.assertSequenceEqual(             tokenizer.all_special_tokens_extended,             new_tokenizer.all_special_tokens_ext...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...              self.assertEqual(batch_encoder_only.attention_mask.shape[1], 4)                 self.assertNotIn("de...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `back_tokens`

Occurrences: 2

Context: ...2, 80, 6, 0, 4]             ],         )          back_tokens = tokenizer.convert_ids_to_tokens(ids)         se...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `backend_tokenizer`

Occurrences: 2

Context: ...This is the first sentence"          if tokenizer.backend_tokenizer.normalizer is not None:             expected_resu...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `batch_encode_plus`

Occurrences: 1

Context: ...ut)      @unittest.skip(         "encode_plus and batch_encode_plus are deprecated and __call__ do some processing, s...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `batch_encoder_only`

Occurrences: 4

Context: ...tEqual(batch.labels.shape[1], 4)                  batch_encoder_only = tokenizer.prepare_seq2seq_batch(               ...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `checkpoint_name`

Occurrences: 2

Context: ...TDistilledIntegrationTest(unittest.TestCase):     checkpoint_name = "facebook/hf-seamless-m4t-medium"     src_text ...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...    ],         )          back_tokens = tokenizer.convert_ids_to_tokens(ids)         self.assertListEqual(             ba...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 9

Context: ...      self.assertListEqual(             tokenizer.convert_tokens_to_ids(tokens),             [value + tokenizer.fairseq_o...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `cr_output`

Occurrences: 3

Context: ... this is a <special> token")                      cr_output = tokenizer_cr.encode("Hey this is a <special> to...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `decoded_input`

Occurrences: 2

Context: ....assertEqual(len(inputs["input_ids"]), 2)         decoded_input = new_tokenizer.decode(inputs["input_ids"][0], sk...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `decoder_input_ids`

Occurrences: 5

Context: ...sk.shape[1], 4)                 self.assertNotIn("decoder_input_ids", batch_encoder_only)      @unittest.skip(reason=...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `decoder_start_token_id`

Occurrences: 1

Context: ...         self.tokenizer.pad_token_id,             decoder_start_token_id=self.tokenizer.convert_tokens_to_ids(self.tokeniz...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `deprecation_warnings`

Occurrences: 2

Context: ... Reset warnings                         tokenizer.deprecation_warnings = {}                         with self.assertLogs...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `desired_max_length`

Occurrences: 3

Context: ...      assert isinstance(src_text[0], str)         desired_max_length = 10         ids = self.tokenizer(src_text, max_l...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `do_lower_case`

Occurrences: 1

Context: ...t(self):         tokenizers = self.get_tokenizers(do_lower_case=False, model_max_length=100)         for tokenize...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `empty_tokens`

Occurrences: 2

Context: ...oken.")                 else:                     empty_tokens = tokenizer("", padding=True, pad_to_multiple_of=...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `encode_plus`

Occurrences: 1

Context: ...en_id in cr_output)      @unittest.skip(         "encode_plus and batch_encode_plus are deprecated and __call__...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...romanian)         self.assertNotIn(self.tokenizer.eos_token, result)      def test_enro_tokenizer_truncation(...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...ual(self.tokenizer.suffix_tokens, [self.tokenizer.eos_token_id])      def test_seq2seq_max_length(self):        ...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `expected_result`

Occurrences: 4

Context: ...input_ids"][0], skip_special_tokens=True)         expected_result = "This is the first sentence"          if tokeni...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `expected_romanian`

Occurrences: 2

Context: ...(generated_ids, skip_special_tokens=True)         expected_romanian = self.tokenizer.decode(generated_ids[1:], skip_s...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `expected_src_tokens`

Occurrences: 8

Context: ...i mizeria pentru milioane de oameni.",     ]      expected_src_tokens = [256047, 16297, 134408, 8165, 248066, 14734, 95...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `extra_id`

Occurrences: 1

Context: ...ut after the extra id is the same as if         # extra_id was not there         input_ids = self.tokenizer....

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `extra_ids`

Occurrences: 1

Context: ...   tokenizer = SeamlessM4TTokenizer(SAMPLE_VOCAB, extra_ids=0, add_bos_token=False, legacy=False)         tok...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `fairseq_offset`

Occurrences: 6

Context: ...ns_to_ids(tokens),             [value + tokenizer.fairseq_offset for value in [285, 46, 10, 170, 382]],         ) ...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `forced_bos_token_id`

Occurrences: 1

Context: ... 1, 1]],                 # ar_AR                 "forced_bos_token_id": 256057,             },         )   @require_sen...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...               tokenizer_p = self.tokenizer_class.from_pretrained(                         pretrained_name, additio...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "facebook/hf-seamless-m4t-medium"     tokenizer...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `from_pretrained_kwargs`

Occurrences: 1

Context: ...okenizer = True     test_sentencepiece = True     from_pretrained_kwargs = {}      @classmethod     def setUpClass(cls):  ...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `from_slow`

Occurrences: 1

Context: ...ed_tokens,                         **kwargs,  # , from_slow=True <- unfortunately too slow to convert        ...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `generated_ids`

Occurrences: 3

Context: ...(RO_CODE, self.tokenizer.all_special_ids)         generated_ids = [RO_CODE, 4254, 98068, 112923, 39072, 3909, 713...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `get_clean_sequence`

Occurrences: 1

Context: ...__.__name__}"):                 seq_0, ids = self.get_clean_sequence(tokenizer, max_length=20)                  sequen...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 3

Context: ...lstrip=True)]                  tokenizer_r = self.get_rust_tokenizer(                     pretrained_name, additional_...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ...e, ) from transformers.testing_utils import (     get_tests_dir,     nested_simplify,     require_sentencepiece, ...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `get_tokenizers`

Occurrences: 3

Context: ...gth_single_input(self):         tokenizers = self.get_tokenizers(do_lower_case=False, model_max_length=100)       ...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `input_ids`

Occurrences: 44

Context: ...e)                 total_length1 = len(sequence1["input_ids"])                 self.assertGreater(           ...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ssM4TTokenizer,     SeamlessM4TTokenizerFast,     is_torch_available, ) from transformers.testing_utils import (     g...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `keep_accents`

Occurrences: 2

Context: ...   tokenizer = SeamlessM4TTokenizer(SAMPLE_VOCAB, keep_accents=True)         tokenizer.save_pretrained(cls.tmpdi...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `lang_id`

Occurrences: 1

Context: ...nizer.sp_model.encode(". Hello")          # [bos, lang_id, _] + offset_sp_encode         self.assertEqual(i...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `longest_first`

Occurrences: 2

Context: ...                  for truncation_state in [True, "longest_first", "only_first"]:                             with...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `max_len_sentences_pair`

Occurrences: 2

Context: ...ngle_sentence)         self.assertEqual(tokenizer.max_len_sentences_pair, new_tokenizer.max_len_sentences_pair)          #...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `max_len_single_sentence`

Occurrences: 2

Context: ...n-pair inputs.         self.assertEqual(tokenizer.max_len_single_sentence, new_tokenizer.max_len_single_sentence)         s...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `max_length`

Occurrences: 12

Context: ...  seq_0, ids = self.get_clean_sequence(tokenizer, max_length=20)                  sequence = tokenizer.encode(...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `max_target_length`

Occurrences: 3

Context: ...            max_length=3,                         max_target_length=10,                         return_tensors="pt", ...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `model_max_length`

Occurrences: 10

Context: ...nizers = self.get_tokenizers(do_lower_case=False, model_max_length=100)         for tokenizer in tokenizers:        ...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `nested_simplify`

Occurrences: 2

Context: ...ers.testing_utils import (     get_tests_dir,     nested_simplify,     require_sentencepiece,     require_tokenizer...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `new_tokenizer`

Occurrences: 10

Context: ...    tokenizer = self.get_rust_tokenizer()         new_tokenizer = tokenizer.train_new_from_iterator(SMALL_TRAININ...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `normal_tokens`

Occurrences: 6

Context: ...g=True, pad_to_multiple_of=8)                     normal_tokens = tokenizer("This is a sample input", padding=Tru...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `normalize_str`

Occurrences: 1

Context: ...d_result = tokenizer.backend_tokenizer.normalizer.normalize_str(expected_result)         self.assertEqual(expecte...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `num_special_tokens_to_add`

Occurrences: 4

Context: ...nizer.tgt_lang         self.assertEqual(tokenizer.num_special_tokens_to_add(False), new_tokenizer.num_special_tokens_to_add(F...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `offset_sp_encode`

Occurrences: 1

Context: ....encode(". Hello")          # [bos, lang_id, _] + offset_sp_encode         self.assertEqual(input_ids[:-1], [3, 1, 8...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `only_first`

Occurrences: 1

Context: ... for truncation_state in [True, "longest_first", "only_first"]:                             with self.subTest(...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `out_type`

Occurrences: 3

Context: ...tEqual(tokens, self.tokenizer.sp_model.encode("", out_type=str))          tokens = self.tokenizer.tokenize("...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `overflowing_tokens`

Occurrences: 7

Context: ...= information["input_ids"][0]                     overflowing_tokens = information["input_ids"][1]                    ...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `p_output`

Occurrences: 3

Context: ...kwargs                     )                      p_output = tokenizer_p.encode("Hey this is a <special> tok...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 12

Context: ...:])      @unittest.skip(reason="By defaults, uses pad_to_multiple_of which breaks the test")     def test_maximum_enco...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `pad_token`

Occurrences: 2

Context: ...            [False, True, "longest"] if tokenizer.pad_token and tokenizer.pad_token_id >= 0 else [False]     ...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ..., "longest"] if tokenizer.pad_token and tokenizer.pad_token_id >= 0 else [False]                 )              ...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `padding_state`

Occurrences: 6

Context: ...lse [False]                 )                 for padding_state in padding_strategies:                     with s...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `padding_strategies`

Occurrences: 2

Context: ...      )                  # Simple                 padding_strategies = (                     [False, True, "longest"] ...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `piece_to_id`

Occurrences: 3

Context: ...sp_encode = [             self.tokenizer.sp_model.piece_to_id("▁He"),             self.tokenizer.sp_model.piece...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `prefix_tokens`

Occurrences: 1

Context: ...are reset         self.assertEqual(self.tokenizer.prefix_tokens, [EN_CODE])         self.assertEqual(self.tokeniz...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `pretrained_name`

Occurrences: 5

Context: ...kens_initialization(self):         for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `r_output`

Occurrences: 4

Context: ...okens, **kwargs                 )                 r_output = tokenizer_r.encode("Hey this is a <special> tok...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `remove_extra_whitespaces`

Occurrences: 1

Context: ...         # `______`. sentencepiece.NormalizerSpec.remove_extra_whitespaces attribute is set to False          input_ids = se...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `require_sentencepiece`

Occurrences: 4

Context: ...ort (     get_tests_dir,     nested_simplify,     require_sentencepiece,     require_tokenizers,     require_torch, )  fr...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `require_tokenizers`

Occurrences: 4

Context: ...  nested_simplify,     require_sentencepiece,     require_tokenizers,     require_torch, )  from ...test_tokenization_...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `require_torch`

Occurrences: 5

Context: ...equire_sentencepiece,     require_tokenizers,     require_torch, )  from ...test_tokenization_common import Token...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `rest_ids`

Occurrences: 3

Context: ...        self.assertEqual(256057, ids[0])          rest_ids = ids[len(self.expected_src_tokens) :]         se...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 1

Context: ...  truncation="longest_first",                     return_overflowing_tokens=True,                     padding=False,         ...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `return_tensors`

Occurrences: 7

Context: ...    max_target_length=10,                         return_tensors="pt",                         src_lang="eng",    ...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 1

Context: ...m"     tokenizer_class = SeamlessM4TTokenizer     rust_tokenizer_class = SeamlessM4TTokenizerFast     test_rust_tokenize...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...AMPLE_VOCAB, keep_accents=True)         tokenizer.save_pretrained(cls.tmpdirname)      def test_full_tokenizer(self...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `setUpClass`

Occurrences: 4

Context: ..._pretrained_kwargs = {}      @classmethod     def setUpClass(cls):         super().setUpClass()          # We ...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `shift_tokens_right`

Occurrences: 3

Context: ...ansformers.models.m2m_100.modeling_m2m_100 import shift_tokens_right  EN_CODE = 256047 RO_CODE = 256145  SMALL_TRAININ...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...ut = new_tokenizer.decode(inputs["input_ids"][0], skip_special_tokens=True)         expected_result = "This is the firs...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `sp_encode`

Occurrences: 8

Context: ...(input_ids, [3, 1, 8, 5, 157, 87, 21, 3])         sp_encode = self.tokenizer.sp_model.encode(". Hello")      ...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `sp_model`

Occurrences: 11

Context: ...# make sure `'▁'` is prepended, and outputs match sp_model's         # `sentencepiece.NormalizerSpec.add_dum...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `special_token_id`

Occurrences: 4

Context: ..."Hey this is a <special> token")                  special_token_id = tokenizer_r.encode("<special>", add_special_tok...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `special_tokens_map`

Occurrences: 2

Context: ...        )          self.assertDictEqual(tokenizer.special_tokens_map, new_tokenizer.special_tokens_map)      @unittest...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `src_lang`

Occurrences: 5

Context: ...     return_tensors="pt",                         src_lang="eng",                         tgt_lang="ron",   ...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `src_text`

Occurrences: 12

Context: ...ll definitely require truncation.                 src_text = [                     " UN Chief Says There Is ...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `src_texts`

Occurrences: 3

Context: ...er.prepare_seq2seq_batch(                         src_texts=src_text,                         tgt_texts=tgt_t...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `suffix_tokens`

Occurrences: 1

Context: ...EN_CODE])         self.assertEqual(self.tokenizer.suffix_tokens, [self.tokenizer.eos_token_id])      def test_seq...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `test_add_dummy_prefix`

Occurrences: 1

Context: ...tokenizer = tokenizer         return cls      def test_add_dummy_prefix(self):         # make sure `'▁'` is prepended, an...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `test_call`

Occurrences: 1

Context: ...g, so we expect different results."     )     def test_call(self):         pass      def test_training_new_to...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `test_character_after_special_token`

Occurrences: 1

Context: ...paces are eaten by spm even if not start      def test_character_after_special_token(self):         # Make sure that `tokenizer.tokeni...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `test_enro_tokenizer_decode_ignores_language_codes`

Occurrences: 2

Context: ...st_tokenization_nllb.NllbDistilledIntegrationTest.test_enro_tokenizer_decode_ignores_language_codes     def test_enro_tokenizer_decode_ignores_langua...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `test_enro_tokenizer_prepare_batch`

Occurrences: 1

Context: ..., desired_max_length)      @require_torch     def test_enro_tokenizer_prepare_batch(self):         batch = self.tokenizer(           ...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `test_enro_tokenizer_truncation`

Occurrences: 1

Context: ...tNotIn(self.tokenizer.eos_token, result)      def test_enro_tokenizer_truncation(self):         src_text = ["this is gunna be a lo...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ...okenizer.save_pretrained(cls.tmpdirname)      def test_full_tokenizer(self):         tokenizer = SeamlessM4TTokenizer(S...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `test_language_codes`

Occurrences: 1

Context: ... cls.pad_token_id = 1         return cls      def test_language_codes(self):         self.assertEqual(self.tokenizer.co...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `test_maximum_encoding_length_pair_input`

Occurrences: 1

Context: ...ad_to_multiple_of which breaks the test")     def test_maximum_encoding_length_pair_input(self):         pass      def test_padding_to_mult...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `test_maximum_encoding_length_single_input`

Occurrences: 1

Context: ...s a blocker. No idea why TODO @ylacombe")     def test_maximum_encoding_length_single_input(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `test_padding_to_multiple_of`

Occurrences: 1

Context: ...ng_length_pair_input(self):         pass      def test_padding_to_multiple_of(self):         tokenizers = self.get_tokenizers()...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `test_prepare_seq2seq_batch`

Occurrences: 1

Context: ...                    )      @require_torch     def test_prepare_seq2seq_batch(self):         if not self.test_seq2seq:         ...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `test_remove_extra_whitespaces`

Occurrences: 1

Context: ...izer.sp_model.encode("▁", out_type=str))      def test_remove_extra_whitespaces(self):         # make sure the extra spaces are e...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 3

Context: ...st_tokenizer_class = SeamlessM4TTokenizerFast     test_rust_tokenizer = True     test_sentencepiece = True     from_pre...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `test_save_slow_from_fast_and_reload_fast`

Occurrences: 1

Context: ...slow to build a BPE with SentencePiece.")     def test_save_slow_from_fast_and_reload_fast(self):         pass      # Copied from tests.mode...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `test_sentencepiece`

Occurrences: 2

Context: ...terMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sentencepiece.model")   if is_torch_available():     from trans...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `test_seq2seq_max_length`

Occurrences: 1

Context: ...x_tokens, [self.tokenizer.eos_token_id])      def test_seq2seq_max_length(self):         batch = self.tokenizer(           ...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `test_slow_tokenizer`

Occurrences: 1

Context: ...al_token_id in r_output)                  if self.test_slow_tokenizer:                     tokenizer_cr = self.get_rust...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `test_special_tokens_initialization`

Occurrences: 2

Context: ....nllb.test_tokenization_nllb.NllbTokenizationTest.test_special_tokens_initialization     def test_special_tokens_initialization(self):...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `test_special_tokens_strip`

Occurrences: 1

Context: ...ns, ["▁He", "ll", "o", ",", "<s>", ","])      def test_special_tokens_strip(self):         input_ids = self.tokenizer.encode(...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `test_subword_regularization_tokenizer`

Occurrences: 1

Context: ...f the hack of adding <unk> in _tokenize")     def test_subword_regularization_tokenizer(self):         pass   @require_torch @require_sen...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...require_tokenizers,     require_torch, )  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `test_tokenization_nllb`

Occurrences: 2

Context: ...        pass      # Copied from tests.models.nllb.test_tokenization_nllb.NllbTokenizationTest.test_special_tokens_initiali...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `test_tokenizer_tgt_lang`

Occurrences: 1

Context: ...onvert_tokens_to_ids("__quy__"), 256144)      def test_tokenizer_tgt_lang(self):         ids = self.tokenizer(self.src_text...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `test_tokenizer_translation`

Occurrences: 1

Context: ...put_ids.shape[1], 10)      @require_torch     def test_tokenizer_translation(self):         inputs = self.tokenizer._build_tra...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `test_training_new_tokenizer`

Occurrences: 1

Context: ... )     def test_call(self):         pass      def test_training_new_tokenizer(self):         # This feature only exists for fas...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...Fast,     is_torch_available, ) from transformers.testing_utils import (     get_tests_dir,     nested_simplify, ...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `tests.models.nllb.test_tokenization_nllb.NllbDistilledIntegrationTest.test_enro_tokenizer_decode_ignores_language_codes`

Occurrences: 1

Context: ...lf.assertEqual(256152, ids[0])      # Copied from tests.models.nllb.test_tokenization_nllb.NllbDistilledIntegrationTest.test_enro_tokenizer_decode_ignores_language_codes     def test_enro_tokenizer_decode_ignores_langua...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `tests.models.nllb.test_tokenization_nllb.NllbTokenizationTest.test_special_tokens_initialization`

Occurrences: 1

Context: ...eload_fast(self):         pass      # Copied from tests.models.nllb.test_tokenization_nllb.NllbTokenizationTest.test_special_tokens_initialization     def test_special_tokens_initialization(self):...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `text_target`

Occurrences: 2

Context: ...tokenizer(             self.src_text,             text_target=self.tgt_text,             padding=True,         ...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `tgt_lang`

Occurrences: 8

Context: ...          src_lang="eng",                         tgt_lang="ron",                         pad_to_multiple_of...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `tgt_text`

Occurrences: 7

Context: ...ns of people.",                 ]                 tgt_text = [                     "Şeful ONU declară că nu ...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `tgt_texts`

Occurrences: 2

Context: ...      src_texts=src_text,                         tgt_texts=tgt_text,                         max_length=3,  ...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `that`

Occurrences: 9

Context: ...lass__.__name__}"):                 # Longer text that will definitely require truncation.              ...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `tokenizer_class`

Occurrences: 2

Context: ...rained_id = "facebook/hf-seamless-m4t-medium"     tokenizer_class = SeamlessM4TTokenizer     rust_tokenizer_class =...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `tokenizer_cr`

Occurrences: 2

Context: ... if self.test_slow_tokenizer:                     tokenizer_cr = self.get_rust_tokenizer(                       ...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `tokenizer_p`

Occurrences: 2

Context: ...convert                     )                     tokenizer_p = self.tokenizer_class.from_pretrained(          ...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `tokenizer_r`

Occurrences: 3

Context: ...Token("<special>", lstrip=True)]                  tokenizer_r = self.get_rust_tokenizer(                     pr...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `tokenizers_list`

Occurrences: 1

Context: ...   for tokenizer, pretrained_name, kwargs in self.tokenizers_list:             with self.subTest(f"{tokenizer.__cla...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `total_length`

Occurrences: 5

Context: ...(seq_0, add_special_tokens=False)                 total_length = len(sequence)                  self.assertGreat...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `train_new_from_iterator`

Occurrences: 1

Context: ...ust_tokenizer()         new_tokenizer = tokenizer.train_new_from_iterator(SMALL_TRAINING_CORPUS, 100)          # Test we ca...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...tations under the License.  import unittest  from transformers import (     SPIECE_UNDERLINE,     AddedToken,   ...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `transformers.models.m2m_100.modeling_m2m_100`

Occurrences: 1

Context: ...piece.model")   if is_torch_available():     from transformers.models.m2m_100.modeling_m2m_100 import shift_tokens_right  EN_CODE = 256047 RO_CO...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...sM4TTokenizerFast,     is_torch_available, ) from transformers.testing_utils import (     get_tests_dir,     nested_simplify, ...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `truncated_sequence`

Occurrences: 6

Context: ...er, PreTrainedTokenizerFast):                     truncated_sequence = information["input_ids"][0]                    ...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `truncation_state`

Occurrences: 4

Context: ...g: {padding_state}"):                         for truncation_state in [True, "longest_first", "only_first"]:        ...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

### `unittest`

Occurrences: 9

Context: ...ions and # limitations under the License.  import unittest  from transformers import (     SPIECE_UNDERLINE,...

[View in documentation](test_tokenization_seamless_m4t.py_docs.md)

