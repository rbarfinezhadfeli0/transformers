# Keywords: test_tokenization_speech_to_text.py

**File**: `tests/models/speech_to_text/test_tokenization_speech_to_text.py`
**Keywords extracted**: 76

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `IdToPiece`

Occurrences: 1

Context: ...>", "</s>", "<unk>"]          vocab += [spm_model.IdToPiece(id_) for id_ in range(len(spm_model))]         vo...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `Path`

Occurrences: 2

Context: ...the License.  import unittest from pathlib import Path from shutil import copyfile  from transformers im...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `SPIECE_UNDERLINE`

Occurrences: 19

Context: ... shutil import copyfile  from transformers import SPIECE_UNDERLINE, is_sentencepiece_available from transformers.mod...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `SentencePieceProcessor`

Occurrences: 1

Context: ...     super().setUpClass()          spm_model = sp.SentencePieceProcessor()         spm_model.Load(SAMPLE_VOCAB)         vo...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `Speech2TextTokenizer`

Occurrences: 6

Context: ...le from transformers.models.speech_to_text import Speech2TextTokenizer from transformers.models.speech_to_text.tokenizat...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `SpeechToTextTokenizerMultilinguialTest`

Occurrences: 1

Context: ...ea23ad",         )   @require_sentencepiece class SpeechToTextTokenizerMultilinguialTest(unittest.TestCase):     checkpoint_name = "valhal...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `SpeechToTextTokenizerTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class SpeechToTextTokenizerTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...oTextTokenizerTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "facebook/s2t-small-li...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...rs, slow  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sen...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 4

Context: ...speech_to_text.tokenization_speech_to_text import VOCAB_FILES_NAMES, save_json from transformers.testing_utils import...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `all_special_ids`

Occurrences: 1

Context: ...f):         self.assertIn(ES_CODE, self.tokenizer.all_special_ids)         generated_ids = [ES_CODE, 4, 1601, 47, 7...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..., 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]], 'attention_mask': [[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, ...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `back_tokens`

Occurrences: 2

Context: ..., 351, 7, 16, 70, 50, 76, 84, 10, 4, 8])          back_tokens = tokenizer.convert_ids_to_tokens(ids)         se...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `check_language_codes`

Occurrences: 1

Context: ...(cls.checkpoint_name)         return cls      def check_language_codes(self):         self.assertEqual(self.tokenizer.la...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `checkpoint_name`

Occurrences: 2

Context: ...okenizerMultilinguialTest(unittest.TestCase):     checkpoint_name = "valhalla/s2t_mustc_multilinguial_medium"      ...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ..., 84, 10, 4, 8])          back_tokens = tokenizer.convert_ids_to_tokens(ids)         self.assertListEqual(back_tokens,[SP...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 2

Context: ...      self.assertListEqual(             tokenizer.convert_tokens_to_ids(tokens),             [289, 50, 14, 174, 386],    ...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ...ttest from pathlib import Path from shutil import copyfile  from transformers import SPIECE_UNDERLINE, is_se...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ..._spanish)         self.assertNotIn(self.tokenizer.eos_token, result)      def test_tokenizer_adds_special_tok...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...     self.assertEqual(encoded[-1], self.tokenizer.eos_token_id)      def test_tgt_lang_setter(self):         sel...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `expected_encoding`

Occurrences: 3

Context: ...    def test_tokenizer_integration(self):         expected_encoding = {'input_ids': [[3791, 797, 31, 11, 64, 797, 31,...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `expected_spanish`

Occurrences: 2

Context: ...(generated_ids, skip_special_tokens=True)         expected_spanish = self.tokenizer.decode(generated_ids[1:], skip_s...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `french_text`

Occurrences: 2

Context: ... = "valhalla/s2t_mustc_multilinguial_medium"      french_text = "C'est trop cool"     spanish_text = "Esto es g...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...file"])          tokenizer = Speech2TextTokenizer.from_pretrained(cls.tmpdirname)         tokenizer.save_pretrained...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "facebook/s2t-small-librispeech-asr"     tokeni...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `generated_ids`

Occurrences: 3

Context: ...(ES_CODE, self.tokenizer.all_special_ids)         generated_ids = [ES_CODE, 4, 1601, 47, 7647, 2]         result ...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ... save_json from transformers.testing_utils import get_tests_dir, require_sentencepiece, require_tokenizers, slow ...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `get_tokenizer`

Occurrences: 4

Context: ...      token_id = 1          self.assertEqual(self.get_tokenizer()._convert_token_to_id(token), token_id)         ...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())          self.assertEqual(vocab_keys[0]...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ..._integration(self):         expected_encoding = {'input_ids': [[3791, 797, 31, 11, 64, 797, 31, 2429, 433, 12...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `is_sentencepiece_available`

Occurrences: 2

Context: ...yfile  from transformers import SPIECE_UNDERLINE, is_sentencepiece_available from transformers.models.speech_to_text import Sp...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `lang_code_to_id`

Occurrences: 4

Context: ...es(self):         self.assertEqual(self.tokenizer.lang_code_to_id["pt"], 4)         self.assertEqual(self.tokenizer...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `model_name`

Occurrences: 1

Context: ... expected_encoding=expected_encoding,             model_name="facebook/s2t-small-mustc-en-de-st",             ...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...itations under the License.  import unittest from pathlib import Path from shutil import copyfile  from tra...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `prefix_tokens`

Occurrences: 2

Context: ... "fr"         self.assertListEqual(self.tokenizer.prefix_tokens, [FR_CODE])          self.tokenizer.tgt_lang = "e...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `require_sentencepiece`

Occurrences: 3

Context: ... transformers.testing_utils import get_tests_dir, require_sentencepiece, require_tokenizers, slow  from ...test_tokenizat...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...tils import get_tests_dir, require_sentencepiece, require_tokenizers, slow  from ...test_tokenization_common import To...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `save_dir`

Occurrences: 4

Context: ...ns = dict(zip(vocab, range(len(vocab))))          save_dir = Path(cls.tmpdirname)         save_json(vocab_to...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `save_json`

Occurrences: 2

Context: ...nization_speech_to_text import VOCAB_FILES_NAMES, save_json from transformers.testing_utils import get_tests_...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...from_pretrained(cls.tmpdirname)         tokenizer.save_pretrained(cls.tmpdirname)      def test_convert_token_and_i...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `sentencepiece`

Occurrences: 1

Context: ...el")  if is_sentencepiece_available():     import sentencepiece as sp   FR_CODE = 5 ES_CODE = 10   @require_sente...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `setUpClass`

Occurrences: 3

Context: ...st_sentencepiece = True      @classmethod     def setUpClass(cls):         super().setUpClass()          spm_m...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `shutil`

Occurrences: 1

Context: ...e.  import unittest from pathlib import Path from shutil import copyfile  from transformers import SPIECE_...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...    result = self.tokenizer.decode(generated_ids, skip_special_tokens=True)         expected_spanish = self.tokenizer.d...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `spanish_text`

Occurrences: 1

Context: ..._medium"      french_text = "C'est trop cool"     spanish_text = "Esto es genial"      @classmethod     def setU...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `speech_to_text`

Occurrences: 2

Context: ..._sentencepiece_available from transformers.models.speech_to_text import Speech2TextTokenizer from transformers.mod...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `spm_file`

Occurrences: 2

Context: ..."])         if not (save_dir / VOCAB_FILES_NAMES["spm_file"]).exists():             copyfile(SAMPLE_VOCAB, s...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `spm_model`

Occurrences: 4

Context: ...Class(cls):         super().setUpClass()          spm_model = sp.SentencePieceProcessor()         spm_model.L...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `test_convert_token_and_id`

Occurrences: 1

Context: ...okenizer.save_pretrained(cls.tmpdirname)      def test_convert_token_and_id(self):         """Test ``_convert_token_to_id`` a...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ...(self.get_tokenizer().vocab_size, 1_001)      def test_full_tokenizer(self):         tokenizer = Speech2TextTokenizer.f...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `test_get_vocab`

Occurrences: 1

Context: ...)._convert_id_to_token(token_id), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokeniz...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...r"     tokenizer_class = Speech2TextTokenizer     test_rust_tokenizer = False     test_sentencepiece = True      @class...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `test_sentencepiece`

Occurrences: 2

Context: ...terMixin   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sentencepiece.model")  if is_sentencepiece_available():     imp...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `test_tgt_lang_setter`

Occurrences: 1

Context: ...ncoded[-1], self.tokenizer.eos_token_id)      def test_tgt_lang_setter(self):         self.tokenizer.tgt_lang = "fr"    ...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ..._sentencepiece, require_tokenizers, slow  from ...test_tokenization_common import TokenizerTesterMixin   SAMPLE_VOCAB = get_...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `test_tokenizer_adds_special_tokens`

Occurrences: 1

Context: ...tNotIn(self.tokenizer.eos_token, result)      def test_tokenizer_adds_special_tokens(self):         self.tokenizer.tgt_lang = "fr"    ...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `test_tokenizer_decode_ignores_language_codes`

Occurrences: 1

Context: ...Equal(self.tokenizer.vocab_size, 10_000)      def test_tokenizer_decode_ignores_language_codes(self):         self.assertIn(ES_CODE, self.tokeni...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `test_tokenizer_integration`

Occurrences: 1

Context: ...", "<unk>", "."])  # fmt: skip      @slow     def test_tokenizer_integration(self):         expected_encoding = {'input_ids': ...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `test_vocab_size`

Occurrences: 2

Context: ...self.assertEqual(len(vocab_keys), 1_001)      def test_vocab_size(self):         self.assertEqual(self.get_tokenize...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rt VOCAB_FILES_NAMES, save_json from transformers.testing_utils import get_tests_dir, require_sentencepiece, requ...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `tgt_lang`

Occurrences: 3

Context: ...adds_special_tokens(self):         self.tokenizer.tgt_lang = "fr"         encoded = self.tokenizer(self.fren...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `token_id`

Occurrences: 3

Context: ...id_to_token``."""         token = "<pad>"         token_id = 1          self.assertEqual(self.get_tokenizer(...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `tokenization_speech_to_text`

Occurrences: 1

Context: ...Tokenizer from transformers.models.speech_to_text.tokenization_speech_to_text import VOCAB_FILES_NAMES, save_json from transfor...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...ned_id = "facebook/s2t-small-librispeech-asr"     tokenizer_class = Speech2TextTokenizer     test_rust_tokenizer = ...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `tokenizer_integration_test_util`

Occurrences: 1

Context: ...0, 0, 0, 0, 0, 0, 0]]}  # fmt: skip          self.tokenizer_integration_test_util(             expected_encoding=expected_encoding,...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...lib import Path from shutil import copyfile  from transformers import SPIECE_UNDERLINE, is_sentencepiece_availab...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `transformers.models.speech_to_text`

Occurrences: 2

Context: ...SPIECE_UNDERLINE, is_sentencepiece_available from transformers.models.speech_to_text import Speech2TextTokenizer from transformers.mod...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `transformers.models.speech_to_text.tokenization_speech_to_text`

Occurrences: 1

Context: ...s.speech_to_text import Speech2TextTokenizer from transformers.models.speech_to_text.tokenization_speech_to_text import VOCAB_FILES_NAMES, save_json from transfor...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ..._to_text import VOCAB_FILES_NAMES, save_json from transformers.testing_utils import get_tests_dir, require_sentencepiece, requ...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ions and # limitations under the License.  import unittest from pathlib import Path from shutil import copyf...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `vocab_file`

Occurrences: 1

Context: ..._json(vocab_tokens, save_dir / VOCAB_FILES_NAMES["vocab_file"])         if not (save_dir / VOCAB_FILES_NAMES["...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `vocab_keys`

Occurrences: 5

Context: ...d), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())  ...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...f):         self.assertEqual(self.get_tokenizer().vocab_size, 1_001)      def test_full_tokenizer(self):      ...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: ...ce(id_) for id_ in range(len(spm_model))]         vocab_tokens = dict(zip(vocab, range(len(vocab))))          sa...

[View in documentation](test_tokenization_speech_to_text.py_docs.md)

