# Keywords: test_tokenization_m2m_100.py

**File**: `tests/models/m2m_100/test_tokenization_m2m_100.py`
**Keywords extracted**: 96

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `M2M100TokenizationTest`

Occurrences: 1

Context: ...2 FR_CODE = 128028   @require_sentencepiece class M2M100TokenizationTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `M2M100Tokenizer`

Occurrences: 7

Context: ... shutil import copyfile  from transformers import M2M100Tokenizer, is_torch_available from transformers.testing_uti...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `M2M100TokenizerIntegrationTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class M2M100TokenizerIntegrationTest(unittest.TestCase):     checkpoint_name = "facebo...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `Path`

Occurrences: 2

Context: ...port tempfile import unittest from pathlib import Path from shutil import copyfile  from transformers im...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...ffacted_by_save_load(self):         with tempfile.TemporaryDirectory() as tmpdirname:             original_special_tok...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...00TokenizationTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "facebook/m2m100_418M"...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...ave_json  from ...test_tokenization_common import TokenizerTesterMixin   if is_sentencepiece_available():     SAMPLE_SP ...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 4

Context: ...ormers.models.m2m_100.tokenization_m2m_100 import VOCAB_FILES_NAMES, save_json  from ...test_tokenization_common impo...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `all_special_ids`

Occurrences: 1

Context: ...f):         self.assertIn(FR_CODE, self.tokenizer.all_special_ids)         generated_ids = [FR_CODE, 5364, 82, 8642...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ..., 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]], 'attention_mask': [[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, ...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `back_tokens`

Occurrences: 2

Context: ...,             [2, 3, 4, 5, 6],         )          back_tokens = tokenizer.convert_ids_to_tokens([2, 3, 4, 5, 6]...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `batch_encode_plus`

Occurrences: 1

Context: ...izer.src_lang = "en"         ids = self.tokenizer.batch_encode_plus(self.src_text).input_ids[0]         self.assertLi...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `check_language_codes`

Occurrences: 1

Context: ... cls.pad_token_id = 1         return cls      def check_language_codes(self):         self.assertEqual(self.tokenizer.ge...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `checkpoint_name`

Occurrences: 2

Context: ...0TokenizerIntegrationTest(unittest.TestCase):     checkpoint_name = "facebook/m2m100_418M"     src_text = [        ...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...5, 6],         )          back_tokens = tokenizer.convert_ids_to_tokens([2, 3, 4, 5, 6])         self.assertListEqual(bac...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ...      self.assertListEqual(             tokenizer.convert_tokens_to_ids(tokens),             [2, 3, 4, 5, 6],         )  ...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 1

Context: ...s", "▁a", "▁t", "est"])          text = tokenizer.convert_tokens_to_string(tokens)         self.assertEqual(text, "This is a...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ...ttest from pathlib import Path from shutil import copyfile  from transformers import M2M100Tokenizer, is_tor...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `decoder_input_ids`

Occurrences: 2

Context: ...adding=True, return_tensors="pt")          batch["decoder_input_ids"] = shift_tokens_right(             batch["labels...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `decoder_inputs_ids`

Occurrences: 1

Context: .../cba08bc2109361a74ac3760a7e30e4f4         # batch.decoder_inputs_ids[0][0] ==         assert batch.input_ids[1][0] == ...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...d_french)         self.assertNotIn(self.tokenizer.eos_token, result)      def test_special_tokens_unaffacted_...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `eos_token_id`

Occurrences: 5

Context: ...ls"], self.tokenizer.pad_token_id, self.tokenizer.eos_token_id         )          for k in batch:             ba...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `expected_encoding`

Occurrences: 3

Context: ...    def test_tokenizer_integration(self):         expected_encoding = {'input_ids': [[128022, 110108, 397, 11, 38272,...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `expected_french`

Occurrences: 2

Context: ...(generated_ids, skip_special_tokens=True)         expected_french = self.tokenizer.decode(generated_ids[1:], skip_s...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `expected_src_tokens`

Occurrences: 2

Context: ...totale de débat sur le renseignement",     ]      expected_src_tokens = [EN_CODE, 593, 1949, 115781, 4, 71586, 4234, 60...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `forced_bos_token_id`

Occurrences: 1

Context: ... 1, 1]],                 # ar_AR                 "forced_bos_token_id": 128006,             },         ) ...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ..."spm_file"])          tokenizer = M2M100Tokenizer.from_pretrained(cls.tmpdirname)         tokenizer.save_pretrained...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "facebook/m2m100_418M"     tokenizer_class = M2...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `generated_ids`

Occurrences: 3

Context: ...(FR_CODE, self.tokenizer.all_special_ids)         generated_ids = [FR_CODE, 5364, 82, 8642, 4, 294, 47, 8, 14028,...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `get_input_output_texts`

Occurrences: 1

Context: ...om_pretrained(pretrained_name, **kwargs)      def get_input_output_texts(self, tokenizer):         return (             "T...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `get_lang_id`

Occurrences: 10

Context: ...es(self):         self.assertEqual(self.tokenizer.get_lang_id("ar"), 128006)         self.assertEqual(self.toke...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `get_lang_token`

Occurrences: 1

Context: ..."<unk>"], 3)         self.assertIn(self.tokenizer.get_lang_token("en"), vocab)      def test_tokenizer_batch_encod...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ...able from transformers.testing_utils import (     get_tests_dir,     nested_simplify,     require_sentencepiece, ...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `get_tokenizer`

Occurrences: 5

Context: ...trained(cls.tmpdirname)      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         pre...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...t_tokenizer()         vocab_keys = list(tokenizer.get_vocab().keys())          self.assertEqual(vocab_keys[0]...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `input_ids`

Occurrences: 5

Context: ..._integration(self):         expected_encoding = {'input_ids': [[128022, 110108, 397, 11, 38272, 2247, 124811,...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `is_sentencepiece_available`

Occurrences: 3

Context: ...torch,     slow, ) from transformers.utils import is_sentencepiece_available   if is_sentencepiece_available():     from trans...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...pyfile  from transformers import M2M100Tokenizer, is_torch_available from transformers.testing_utils import (     get_...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `lang_token_to_id`

Occurrences: 2

Context: ...         original_special_tokens = self.tokenizer.lang_token_to_id             self.tokenizer.save_pretrained(tmpdir...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `model_name`

Occurrences: 1

Context: ... expected_encoding=expected_encoding,             model_name="facebook/m2m100_418M",             revision="c16...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `nested_simplify`

Occurrences: 2

Context: ...ers.testing_utils import (     get_tests_dir,     nested_simplify,     require_sentencepiece,     require_tokenizer...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `new_tok`

Occurrences: 2

Context: ...tokenizer.save_pretrained(tmpdirname)             new_tok = M2M100Tokenizer.from_pretrained(tmpdirname)    ...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `original_special_tokens`

Occurrences: 2

Context: ...e.TemporaryDirectory() as tmpdirname:             original_special_tokens = self.tokenizer.lang_token_to_id             sel...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...rc_lang="en", tgt_lang="fr"         )         cls.pad_token_id = 1         return cls      def check_language_co...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...he License.  import tempfile import unittest from pathlib import Path from shutil import copyfile  from tra...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `prefix_tokens`

Occurrences: 6

Context: ... "mr"         self.assertListEqual(self.tokenizer.prefix_tokens, [self.tokenizer.get_lang_id("mr")])         self...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `pretrained_name`

Occurrences: 4

Context: ...ame)      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         pretrained_name = pretra...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `require_sentencepiece`

Occurrences: 3

Context: ...ort (     get_tests_dir,     nested_simplify,     require_sentencepiece,     require_tokenizers,     require_torch,     s...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...  nested_simplify,     require_sentencepiece,     require_tokenizers,     require_torch,     slow, ) from transformers...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `require_torch`

Occurrences: 6

Context: ...equire_sentencepiece,     require_tokenizers,     require_torch,     slow, ) from transformers.utils import is_se...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...rc_text, text_target=self.tgt_text, padding=True, return_tensors="pt")          batch["decoder_input_ids"] = shift...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `save_dir`

Occurrences: 4

Context: ...ens = dict(zip(vocab, range(len(vocab))))         save_dir = Path(cls.tmpdirname)         save_json(vocab_to...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `save_json`

Occurrences: 2

Context: ...00.tokenization_m2m_100 import VOCAB_FILES_NAMES, save_json  from ...test_tokenization_common import Tokenize...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...from_pretrained(cls.tmpdirname)         tokenizer.save_pretrained(cls.tmpdirname)      @classmethod     def get_tok...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `setUpClass`

Occurrences: 3

Context: ...st_sentencepiece = True      @classmethod     def setUpClass(cls):         super().setUpClass()          vocab...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `shift_tokens_right`

Occurrences: 2

Context: ...ansformers.models.m2m_100.modeling_m2m_100 import shift_tokens_right  EN_CODE = 128022 FR_CODE = 128028   @require_sen...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `shutil`

Occurrences: 1

Context: ...ile import unittest from pathlib import Path from shutil import copyfile  from transformers import M2M100T...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...    result = self.tokenizer.decode(generated_ids, skip_special_tokens=True)         expected_french = self.tokenizer.de...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `spm_file`

Occurrences: 2

Context: ..."])         if not (save_dir / VOCAB_FILES_NAMES["spm_file"]).exists():             copyfile(SAMPLE_SP, save...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `src_lang`

Occurrences: 8

Context: ...from_pretrained(             cls.checkpoint_name, src_lang="en", tgt_lang="fr"         )         cls.pad_tok...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `src_text`

Occurrences: 3

Context: ...     checkpoint_name = "facebook/m2m100_418M"     src_text = [         "In my opinion, there are two levels ...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `suffix_tokens`

Occurrences: 4

Context: ...r")])         self.assertListEqual(self.tokenizer.suffix_tokens, [self.tokenizer.eos_token_id])          self.tok...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...ions and # limitations under the License.  import tempfile import unittest from pathlib import Path from shu...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `test_batch_fairseq_parity`

Occurrences: 1

Context: ...ginal_special_tokens)      @require_torch     def test_batch_fairseq_parity(self):         self.tokenizer.src_lang = "en"    ...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `test_convert_token_and_id`

Occurrences: 1

Context: ...             "This is a test",         )      def test_convert_token_and_id(self):         """Test ``_convert_token_to_id`` a...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ...l(len(vocab_keys), tokenizer.vocab_size)      def test_full_tokenizer(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `test_get_vocab`

Occurrences: 2

Context: ...)._convert_id_to_token(token_id), token)      def test_get_vocab(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...0_418M"     tokenizer_class = M2M100Tokenizer     test_rust_tokenizer = False     test_seq2seq = False     test_sentenc...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `test_sentencepiece`

Occurrences: 2

Context: ...ilable():     SAMPLE_SP = get_tests_dir("fixtures/test_sentencepiece.model")   if is_torch_available():     from trans...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `test_special_tokens_unaffacted_by_save_load`

Occurrences: 1

Context: ...tNotIn(self.tokenizer.eos_token, result)      def test_special_tokens_unaffacted_by_save_load(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `test_src_lang_setter`

Occurrences: 1

Context: ...][:2] == [2, FR_CODE]      @require_torch     def test_src_lang_setter(self):         self.tokenizer.src_lang = "mr"    ...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ..._100 import VOCAB_FILES_NAMES, save_json  from ...test_tokenization_common import TokenizerTesterMixin   if is_sentencepiece...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `test_tokenizer_batch_encode_plus`

Occurrences: 1

Context: ...f.tokenizer.get_lang_token("en"), vocab)      def test_tokenizer_batch_encode_plus(self):         self.tokenizer.src_lang = "en"    ...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `test_tokenizer_decode_ignores_language_codes`

Occurrences: 1

Context: ...ListEqual(self.expected_src_tokens, ids)      def test_tokenizer_decode_ignores_language_codes(self):         self.assertIn(FR_CODE, self.tokeni...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `test_tokenizer_integration`

Occurrences: 1

Context: ...tEqual(text, "This is a test")      @slow     def test_tokenizer_integration(self):         expected_encoding = {'input_ids': ...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `test_tokenizer_target_mode`

Occurrences: 1

Context: ...enizer.eos_token_id])      @require_torch     def test_tokenizer_target_mode(self):         self.tokenizer.tgt_lang = "mr"    ...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `test_tokenizer_translation`

Occurrences: 1

Context: ...tokenizer.src_lang)])      @require_torch     def test_tokenizer_translation(self):         inputs = self.tokenizer._build_tra...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...00Tokenizer, is_torch_available from transformers.testing_utils import (     get_tests_dir,     nested_simplify, ...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `text_target`

Occurrences: 1

Context: ...r"          batch = self.tokenizer(self.src_text, text_target=self.tgt_text, padding=True, return_tensors="pt")...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `tgt_lang`

Occurrences: 5

Context: ...(             cls.checkpoint_name, src_lang="en", tgt_lang="fr"         )         cls.pad_token_id = 1      ...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `tgt_text`

Occurrences: 2

Context: ...mplete Lack of Debate on Intelligence",     ]     tgt_text = [         "Selon moi, il y a deux niveaux de ré...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `token_id`

Occurrences: 3

Context: ..._id_to_token``."""         token = "</s>"         token_id = 0          self.assertEqual(self.get_tokenizer(...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...  from_pretrained_id = "facebook/m2m100_418M"     tokenizer_class = M2M100Tokenizer     test_rust_tokenizer = False...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `tokenizer_integration_test_util`

Occurrences: 1

Context: ...0, 0, 0, 0, 0, 0, 0]]}  # fmt: skip          self.tokenizer_integration_test_util(             expected_encoding=expected_encoding,...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...lib import Path from shutil import copyfile  from transformers import M2M100Tokenizer, is_torch_available from t...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `transformers.models.m2m_100.modeling_m2m_100`

Occurrences: 1

Context: ...piece.model")   if is_torch_available():     from transformers.models.m2m_100.modeling_m2m_100 import shift_tokens_right  EN_CODE = 128022 FR_CO...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `transformers.models.m2m_100.tokenization_m2m_100`

Occurrences: 1

Context: ...lable   if is_sentencepiece_available():     from transformers.models.m2m_100.tokenization_m2m_100 import VOCAB_FILES_NAMES, save_json  from ...test...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...s import M2M100Tokenizer, is_torch_available from transformers.testing_utils import (     get_tests_dir,     nested_simplify, ...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...e_tokenizers,     require_torch,     slow, ) from transformers.utils import is_sentencepiece_available   if is_sentenc...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ations under the License.  import tempfile import unittest from pathlib import Path from shutil import copyf...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `vocab_file`

Occurrences: 1

Context: ..._json(vocab_tokens, save_dir / VOCAB_FILES_NAMES["vocab_file"])         if not (save_dir / VOCAB_FILES_NAMES["...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `vocab_keys`

Occurrences: 5

Context: ...         tokenizer = self.get_tokenizer()         vocab_keys = list(tokenizer.get_vocab().keys())          sel...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...    # self.assertEqual(len(vocab_keys), tokenizer.vocab_size)      def test_full_tokenizer(self):         toke...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: ...s", "▁a", "▁t", "est", "\u0120", "<pad>"]         vocab_tokens = dict(zip(vocab, range(len(vocab))))         sav...

[View in documentation](test_tokenization_m2m_100.py_docs.md)

