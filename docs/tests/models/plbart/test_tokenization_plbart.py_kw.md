# Keywords: test_tokenization_plbart.py

**File**: `tests/models/plbart/test_tokenization_plbart.py`
**Keywords extracted**: 81

---

## Keyword Index

### `BatchEncoding`

Occurrences: 2

Context: ...ttest  from transformers import SPIECE_UNDERLINE, BatchEncoding, PLBartTokenizer, is_torch_available from transfo...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `PLBartPythonEnIntegrationTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class PLBartPythonEnIntegrationTest(unittest.TestCase):     checkpoint_name = "uclanl...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `PLBartTokenizationTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class PLBartTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `SPIECE_UNDERLINE`

Occurrences: 37

Context: ...empfile import unittest  from transformers import SPIECE_UNDERLINE, BatchEncoding, PLBartTokenizer, is_torch_availab...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `SentencePiece`

Occurrences: 1

Context: ...        super().setUpClass()          # We have a SentencePiece fixture for testing         tokenizer = PLBartTok...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...rtTokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "uclanlp/plbart-base" ...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...torch, )  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sen...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `all_special_ids`

Occurrences: 1

Context: ...        self.assertIn(PYTHON_CODE, self.tokenizer.all_special_ids)         generated_ids = [EN_CODE, 9037, 33442, 5...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...ds.shape)         self.assertEqual((2, 26), batch.attention_mask.shape)         result = batch.input_ids.tolist()[...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `back_tokens`

Occurrences: 4

Context: ...2, 80, 6, 2, 4]             ],         )          back_tokens = tokenizer.convert_ids_to_tokens(ids)         se...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `batch_encode_plus`

Occurrences: 1

Context: ...h_encode_plus(self):         ids = self.tokenizer.batch_encode_plus(self.src_text).input_ids[0]         self.assertLi...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `check_language_codes`

Occurrences: 1

Context: ... cls.pad_token_id = 1         return cls      def check_language_codes(self):         self.assertEqual(self.tokenizer.fa...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `checkpoint_name`

Occurrences: 2

Context: ...rtPythonEnIntegrationTest(unittest.TestCase):     checkpoint_name = "uclanlp/plbart-python-en_XX"     src_text = [ ...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 2

Context: ...nizer.decode(input_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False),             code,         )      def test...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 4

Context: ...    ],         )          back_tokens = tokenizer.convert_ids_to_tokens(ids)         self.assertListEqual(             ba...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 5

Context: ...      self.assertListEqual(             tokenizer.convert_tokens_to_ids(tokens),             [value + tokenizer.fairseq_o...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `decoder_input_ids`

Occurrences: 7

Context: ...padding=True, return_tensors="pt")         batch["decoder_input_ids"] = shift_tokens_right(batch["labels"], self.toke...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `desired_max_length`

Occurrences: 3

Context: ...  self.assertIsInstance(src_text[0], str)         desired_max_length = 10         ids = self.tokenizer(src_text, max_l...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ..._english)         self.assertNotIn(self.tokenizer.eos_token, result)      def test_python_en_tokenizer_trunca...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...ual(self.tokenizer.suffix_tokens, [self.tokenizer.eos_token_id, PYTHON_CODE])      def test_seq2seq_max_length(s...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `expected_english`

Occurrences: 2

Context: ...(generated_ids, skip_special_tokens=True)         expected_english = self.tokenizer.decode(generated_ids[1:], skip_s...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `expected_src_tokens`

Occurrences: 4

Context: ...",         "Sums the values of a b c.",     ]     expected_src_tokens = [         134,         5452,         33460,    ...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `fairseq_offset`

Occurrences: 4

Context: ...ns_to_ids(tokens),             [value + tokenizer.fairseq_offset for value in [285, 46, 10, 170, 382]],         ) ...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `fairseq_tokens_to_ids`

Occurrences: 5

Context: ...es(self):         self.assertEqual(self.tokenizer.fairseq_tokens_to_ids["__java__"], 50001)         self.assertEqual(self...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `forced_bos_token_id`

Occurrences: 1

Context: ..., 1, 1]],                 # java                 "forced_bos_token_id": 50001,             },         ) ...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ... cls.tokenizer: PLBartTokenizer = PLBartTokenizer.from_pretrained(             cls.checkpoint_name, language_codes=...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "uclanlp/plbart-base"     tokenizer_class = PLB...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `generated_ids`

Occurrences: 3

Context: ...HON_CODE, self.tokenizer.all_special_ids)         generated_ids = [EN_CODE, 9037, 33442, 57, 752, 153, 14, 56, 18...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ...able from transformers.testing_utils import (     get_tests_dir,     nested_simplify,     require_sentencepiece, ...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `input_ids`

Occurrences: 14

Context: ...ang.Exception, javascript, php, ruby, go"         input_ids = tokenizer(code).input_ids         self.assertEq...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...SPIECE_UNDERLINE, BatchEncoding, PLBartTokenizer, is_torch_available from transformers.testing_utils import (     get_...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `keep_accents`

Occurrences: 3

Context: ...artTokenizer(SAMPLE_VOCAB, language_codes="base", keep_accents=True)         tokenizer.save_pretrained(cls.tmpdi...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `language_codes`

Occurrences: 4

Context: ...        tokenizer = PLBartTokenizer(SAMPLE_VOCAB, language_codes="base", keep_accents=True)         tokenizer.save...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `language_tokens`

Occurrences: 4

Context: ...    )          end = tokenizer.vocab_size         language_tokens = [tokenizer.convert_ids_to_tokens(x) for x in ra...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `max_length`

Occurrences: 4

Context: ...ength = 10         ids = self.tokenizer(src_text, max_length=desired_max_length, truncation=True).input_ids[0]...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `maximum`

Occurrences: 2

Context: ...lbart-python-en_XX"     src_text = [         "def maximum(a,b,c):NEW_LINE_INDENTreturn max([a,b,c])",      ...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `modeling_plbart`

Occurrences: 1

Context: ..._available():     from transformers.models.plbart.modeling_plbart import shift_tokens_right  EN_CODE = 50003 PYTHON...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `nested_simplify`

Occurrences: 2

Context: ...ers.testing_utils import (     get_tests_dir,     nested_simplify,     require_sentencepiece,     require_tokenizer...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `new_tok`

Occurrences: 2

Context: ...elf.tokenizer.save_pretrained(tmpdirname)         new_tok = PLBartTokenizer.from_pretrained(tmpdirname)    ...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `original_special_tokens`

Occurrences: 2

Context: ...:         tmpdirname = tempfile.mkdtemp()         original_special_tokens = self.tokenizer.fairseq_tokens_to_ids         se...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...="python", tgt_lang="en_XX"         )         cls.pad_token_id = 1         return cls      def check_language_co...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `prefix_tokens`

Occurrences: 1

Context: ...are reset         self.assertEqual(self.tokenizer.prefix_tokens, [])         self.assertEqual(self.tokenizer.suff...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `require_sentencepiece`

Occurrences: 3

Context: ...ort (     get_tests_dir,     nested_simplify,     require_sentencepiece,     require_tokenizers,     require_torch, )  fr...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `require_tokenizers`

Occurrences: 3

Context: ...  nested_simplify,     require_sentencepiece,     require_tokenizers,     require_torch, )  from ...test_tokenization_...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `require_torch`

Occurrences: 5

Context: ...equire_sentencepiece,     require_tokenizers,     require_torch, )  from ...test_tokenization_common import Token...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...rc_text, text_target=self.tgt_text, padding=True, return_tensors="pt")         batch["decoder_input_ids"] = shift_...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 1

Context: ...t-base"     tokenizer_class = PLBartTokenizer     rust_tokenizer_class = None     test_rust_tokenizer = False      @clas...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...odes="base", keep_accents=True)         tokenizer.save_pretrained(cls.tmpdirname)      def test_full_base_tokenizer...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `setUpClass`

Occurrences: 3

Context: ..._rust_tokenizer = False      @classmethod     def setUpClass(cls):         super().setUpClass()          # We ...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `shift_tokens_right`

Occurrences: 4

Context: ...transformers.models.plbart.modeling_plbart import shift_tokens_right  EN_CODE = 50003 PYTHON_CODE = 50002   @require_s...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `skip_special_tokens`

Occurrences: 4

Context: ...ertEqual(             tokenizer.decode(input_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False),       ...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `src_lang`

Occurrences: 2

Context: ...      cls.checkpoint_name, language_codes="base", src_lang="python", tgt_lang="en_XX"         )         cls....

[View in documentation](test_tokenization_plbart.py_docs.md)

### `src_text`

Occurrences: 8

Context: ...eckpoint_name = "uclanlp/plbart-python-en_XX"     src_text = [         "def maximum(a,b,c):NEW_LINE_INDENTre...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `suffix_tokens`

Occurrences: 1

Context: ...kens, [])         self.assertEqual(self.tokenizer.suffix_tokens, [self.tokenizer.eos_token_id, PYTHON_CODE])     ...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...ions and # limitations under the License.  import tempfile import unittest  from transformers import SPIECE_...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `test_batch_fairseq_parity`

Occurrences: 1

Context: ...ginal_special_tokens)      @require_torch     def test_batch_fairseq_parity(self):         batch = self.tokenizer(self.src_te...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `test_full_base_tokenizer`

Occurrences: 1

Context: ...okenizer.save_pretrained(cls.tmpdirname)      def test_full_base_tokenizer(self):         tokenizer = PLBartTokenizer(SAMPLE...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `test_full_multi_tokenizer`

Occurrences: 1

Context: ...aces=False),             code,         )      def test_full_multi_tokenizer(self):         tokenizer = PLBartTokenizer(SAMPLE...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `test_mask_token`

Occurrences: 1

Context: ...ssertEqual(len(ids), desired_max_length)      def test_mask_token(self):         self.assertListEqual(self.tokenize...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `test_python_en_tokenizer_batch_encode_plus`

Occurrences: 1

Context: ...irseq_tokens_to_ids["__en_XX__"], 50003)      def test_python_en_tokenizer_batch_encode_plus(self):         ids = self.tokenizer.batch_encode_...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `test_python_en_tokenizer_decode_ignores_language_codes`

Occurrences: 1

Context: ...ListEqual(self.expected_src_tokens, ids)      def test_python_en_tokenizer_decode_ignores_language_codes(self):         self.assertIn(PYTHON_CODE, self.to...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `test_python_en_tokenizer_prepare_batch`

Occurrences: 1

Context: ...list(), [2, EN_CODE])      @require_torch     def test_python_en_tokenizer_prepare_batch(self):         batch = self.tokenizer(           ...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `test_python_en_tokenizer_truncation`

Occurrences: 1

Context: ...tNotIn(self.tokenizer.eos_token, result)      def test_python_en_tokenizer_truncation(self):         src_text = ["def sum(a,b,c):NEW_LI...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...BartTokenizer     rust_tokenizer_class = None     test_rust_tokenizer = False      @classmethod     def setUpClass(cls)...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `test_sentencepiece`

Occurrences: 1

Context: ...terMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sentencepiece.model")   if is_torch_available():     from trans...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `test_seq2seq_max_length`

Occurrences: 1

Context: ...lf.tokenizer.eos_token_id, PYTHON_CODE])      def test_seq2seq_max_length(self):         batch = self.tokenizer(self.src_te...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `test_special_tokens_unaffacted_by_save_load`

Occurrences: 1

Context: ...["<mask>", "__java__"]), [50004, 50001])      def test_special_tokens_unaffacted_by_save_load(self):         tmpdirname = tempfile.mkdtemp()   ...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...require_tokenizers,     require_torch, )  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `test_tokenizer_translation`

Occurrences: 1

Context: ...put_ids.shape[1], 10)      @require_torch     def test_tokenizer_translation(self):         inputs = self.tokenizer._build_tra...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rtTokenizer, is_torch_available from transformers.testing_utils import (     get_tests_dir,     nested_simplify, ...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `text_target`

Occurrences: 3

Context: ...f):         batch = self.tokenizer(self.src_text, text_target=self.tgt_text, padding=True, return_tensors="pt")...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `tgt_lang`

Occurrences: 2

Context: ...t_name, language_codes="base", src_lang="python", tgt_lang="en_XX"         )         cls.pad_token_id = 1   ...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `tgt_text`

Occurrences: 4

Context: ...c):NEW_LINE_INDENTreturn sum([a,b,c])",     ]     tgt_text = [         "Returns the maximum value of a b c."...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...   from_pretrained_id = "uclanlp/plbart-base"     tokenizer_class = PLBartTokenizer     rust_tokenizer_class = None...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...e License.  import tempfile import unittest  from transformers import SPIECE_UNDERLINE, BatchEncoding, PLBartTok...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `transformers.models.plbart.modeling_plbart`

Occurrences: 1

Context: ...piece.model")   if is_torch_available():     from transformers.models.plbart.modeling_plbart import shift_tokens_right  EN_CODE = 50003 PYTHON...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ncoding, PLBartTokenizer, is_torch_available from transformers.testing_utils import (     get_tests_dir,     nested_simplify, ...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ations under the License.  import tempfile import unittest  from transformers import SPIECE_UNDERLINE, Batch...

[View in documentation](test_tokenization_plbart.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...            ],         )          end = tokenizer.vocab_size         language_tokens = [tokenizer.convert_ids_...

[View in documentation](test_tokenization_plbart.py_docs.md)

