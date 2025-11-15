# Keywords: test_tokenization_wav2vec2_phoneme.py

**File**: `tests/models/wav2vec2_phoneme/test_tokenization_wav2vec2_phoneme.py`
**Keywords extracted**: 108

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `ModelOutput`

Occurrences: 1

Context: ...okenizerOutput))              # transform list to ModelOutput             outputs_batch_2 = Wav2Vec2PhonemeCTCT...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...meCTCTokenizerTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "facebook/wav2vec2-lv-...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...onemizer  from ...test_tokenization_common import TokenizerTesterMixin   @require_phonemizer class Wav2Vec2PhonemeCTCTok...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 2

Context: ...mers.models.wav2vec2.tokenization_wav2vec2 import VOCAB_FILES_NAMES from transformers.models.wav2vec2_phoneme.tokeniz...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `Wav2Vec2PhonemeCTCTokenizer`

Occurrences: 4

Context: ...port os import unittest  from transformers import Wav2Vec2PhonemeCTCTokenizer from transformers.models.wav2vec2.tokenization_wa...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `Wav2Vec2PhonemeCTCTokenizerOutput`

Occurrences: 5

Context: ...vec2_phoneme.tokenization_wav2vec2_phoneme import Wav2Vec2PhonemeCTCTokenizerOutput from transformers.testing_utils import require_ph...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `Wav2Vec2PhonemeCTCTokenizerTest`

Occurrences: 1

Context: ... TokenizerTesterMixin   @require_phonemizer class Wav2Vec2PhonemeCTCTokenizerTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `add_special_tokens`

Occurrences: 5

Context: ...        output_ids = tokenizer.encode(output_txt, add_special_tokens=False)         return output_txt, output_ids     ...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `add_tokens`

Occurrences: 10

Context: ...  # check adding a single token         tokenizer.add_tokens("xxx")         token_ids = tokenizer("m xxx ɪ", d...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `added_toks`

Occurrences: 2

Context: ...aaa bbbbbb", "cccccccccdddddddd"]                 added_toks = tokenizer.add_tokens(new_toks)                 ...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `all_size`

Occurrences: 3

Context: ...vocab_size = tokenizer.vocab_size                 all_size = len(tokenizer)                  self.assertNotE...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `batch_decode`

Occurrences: 5

Context: ...e(sample_ids[0])         batch_tokens = tokenizer.batch_decode(sample_ids)         self.assertEqual(tokens, batc...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `batch_tokens`

Occurrences: 11

Context: ... tokens = tokenizer.decode(sample_ids[0])         batch_tokens = tokenizer.batch_decode(sample_ids)         self...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ...p = {"pad_token": "<pad>", "unk_token": "<unk>", "bos_token": "<s>", "eos_token": "</s>"}          cls.vocab_...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `char_offsets`

Occurrences: 8

Context: ...tTrue("text" in outputs)         self.assertTrue("char_offsets" in outputs)         self.assertTrue(isinstance(o...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `check_list_tuples_equal`

Occurrences: 2

Context: ..._tokenizer(word_delimiter_token="|")          def check_list_tuples_equal(outputs_batch, outputs_list):             self.as...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 4

Context: ... list]:         toks = [(i, tokenizer.decode([i], clean_up_tokenization_spaces=False)) for i in range(len(tokenizer))]         t...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `cls_token`

Occurrences: 1

Context: ..."!", "?"])         tokenizer.add_special_tokens({"cls_token": "$$$"})          # fmt: off         sample_ids ...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `convert_tokens_to_string`

Occurrences: 2

Context: ...ommon tokenizer tests assumes that the output of `convert_tokens_to_string` is a string which         # is not the case for ...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `do_lower_case`

Occurrences: 2

Context: ...r(self):         tokenizers = self.get_tokenizers(do_lower_case=False)         for tokenizer in tokenizers:      ...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `do_phonemize`

Occurrences: 6

Context: ...filter(lambda t: [t[0]] == tokenizer.encode(t[1], do_phonemize=False), toks))         if max_length is not None ...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `end_offset`

Occurrences: 1

Context: ...  self.get_from_offsets(outputs["char_offsets"], "end_offset"), [1, 4, 6, 9, 10, 12, 15, 16, 17]         )    ...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `eos_token`

Occurrences: 2

Context: ...pad>", "unk_token": "<unk>", "bos_token": "<s>", "eos_token": "</s>"}          cls.vocab_file = os.path.join(...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...            self.assertEqual(tokens[0], tokenizer.eos_token_id)                 self.assertEqual(tokens[-3], tok...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `filter_word_delimiter_token`

Occurrences: 5

Context: ...         tokens = tokenizer.decode(sample_ids[0], filter_word_delimiter_token=False)         batch_tokens = tokenizer.batch_dec...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `from_pretrained`

Occurrences: 14

Context: ...irname         return Wav2Vec2PhonemeCTCTokenizer.from_pretrained(pretrained_name, **kwargs)      def test_tokenize...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "facebook/wav2vec2-lv-60-espeak-cv-ft"     toke...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `get_clean_sequence`

Occurrences: 1

Context: ... since phonemes require specific creation     def get_clean_sequence(self, tokenizer, with_prefix_space=False, max_len...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `get_from_offsets`

Occurrences: 5

Context: ...j ð s j ð s oːɹ $$$"])      @staticmethod     def get_from_offsets(offsets, key):         retrieved_list = [d[key] f...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `get_tokenizer`

Occurrences: 3

Context: ... output_txt, output_ids      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         kwa...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `get_tokenizers`

Occurrences: 2

Context: ...tokens_tokenizer(self):         tokenizers = self.get_tokenizers(do_lower_case=False)         for tokenizer in tok...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `input_ids`

Occurrences: 14

Context: ...en_ids = tokenizer("m xxx ɪ", do_phonemize=False).input_ids         self.assertEqual(token_ids, [13, 392, 17]...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `input_ids_en`

Occurrences: 3

Context: ...        input_text = "Hello how are you"          input_ids_en = tokenizer(input_text, phonemizer_lang="en-us")....

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `input_ids_fr`

Occurrences: 3

Context: ..._text, phonemizer_lang="en-us").input_ids         input_ids_fr = tokenizer(input_text, phonemizer_lang="fr-fr")....

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `input_ids_low`

Occurrences: 2

Context: ...s_up = tokenizer(input_text_up).input_ids         input_ids_low = tokenizer(input_text_low).input_ids          se...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `input_ids_up`

Occurrences: 2

Context: ...    input_text_low = "hello how are you"          input_ids_up = tokenizer(input_text_up).input_ids         inpu...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `input_text`

Occurrences: 22

Context: ...("facebook/wav2vec2-lv-60-espeak-cv-ft")          input_text = "Hello how are you"         phonemes = tokenize...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `input_text_low`

Occurrences: 2

Context: ...      input_text_up = "Hello how Are you"         input_text_low = "hello how are you"          input_ids_up = tok...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `input_text_up`

Occurrences: 2

Context: ...d("facebook/wav2vec2-lv-60-espeak-cv-ft")         input_text_up = "Hello how Are you"         input_text_low = "h...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `json`

Occurrences: 2

Context: ...sts for the Wav2Vec2Phoneme tokenizer."""  import json import os import unittest  from transformers impo...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `max_length`

Occurrences: 4

Context: ...equence(self, tokenizer, with_prefix_space=False, max_length=20, min_length=5) -> tuple[str, list]:         to...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `min_length`

Occurrences: 4

Context: ...okenizer, with_prefix_space=False, max_length=20, min_length=5) -> tuple[str, list]:         toks = [(i, token...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `new_toks`

Occurrences: 4

Context: ...ssertEqual(vocab_size, all_size)                  new_toks = ["aaaaa bbbbbb", "cccccccccdddddddd"]          ...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `output_char_offsets`

Occurrences: 3

Context: ...n          outputs = tokenizer.decode(sample_ids, output_char_offsets=True, filter_word_delimiter_token=False)         ...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `output_ids`

Occurrences: 2

Context: ...            output_txt = " " + output_txt         output_ids = tokenizer.encode(output_txt, add_special_tokens...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `output_txt`

Occurrences: 7

Context: ... t in toks]          # Ensure consistency         output_txt = tokenizer.decode(toks_ids, clean_up_tokenizatio...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `outputs_batch`

Occurrences: 5

Context: ...r_token="|")          def check_list_tuples_equal(outputs_batch, outputs_list):             self.assertTrue(isins...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `outputs_char`

Occurrences: 2

Context: ...ode(sample_ids, output_char_offsets=True)         outputs_char = [tokenizer.decode(ids, output_char_offsets=True...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `outputs_char_batch`

Occurrences: 2

Context: ... is identical to `decode`          # char         outputs_char_batch = tokenizer.batch_decode(sample_ids, output_char_...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `outputs_list`

Occurrences: 4

Context: ...       def check_list_tuples_equal(outputs_batch, outputs_list):             self.assertTrue(isinstance(outputs_...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `pad_token`

Occurrences: 2

Context: ...len(vocab))))          cls.special_tokens_map = {"pad_token": "<pad>", "unk_token": "<unk>", "bos_token": "<s...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `pad_token_id`

Occurrences: 9

Context: ... sample_ids = [             [11, 5, 15, tokenizer.pad_token_id, 15, 8, 98],             [24, 22, 5, 24, 22, 5, 7...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `phonemes_enc_dec`

Occurrences: 6

Context: ...ize(input_text, phonemizer_lang="en-us")          phonemes_enc_dec = tokenizer.decode(tokenizer(input_text).input_id...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `phonemizer_lang`

Occurrences: 9

Context: ...       phonemes = tokenizer.phonemize(input_text, phonemizer_lang="en-us")         self.assertEqual(phonemes, "h ə ...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `pretrained_name`

Occurrences: 4

Context: ..._ids      @classmethod     def get_tokenizer(cls, pretrained_name=None, **kwargs):         kwargs.update(cls.specia...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `recursive_check`

Occurrences: 3

Context: ...text"], outputs_batch_2["text"])              def recursive_check(list_or_dict_1, list_or_dict_2):                 ...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `require_phonemizer`

Occurrences: 2

Context: ...izerOutput from transformers.testing_utils import require_phonemizer  from ...test_tokenization_common import Tokenize...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `retrieved_list`

Occurrences: 2

Context: ...d     def get_from_offsets(offsets, key):         retrieved_list = [d[key] for d in offsets]         return retrie...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `sample_ids`

Occurrences: 15

Context: ...("facebook/wav2vec2-lv-60-espeak-cv-ft")          sample_ids = [             [11, 5, 15, tokenizer.pad_token_i...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `setUpClass`

Occurrences: 2

Context: ..._rust_tokenizer = False      @classmethod     def setUpClass(cls):         super().setUpClass()          vocab...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `special_tokens_map`

Occurrences: 2

Context: ... dict(zip(vocab, range(len(vocab))))          cls.special_tokens_map = {"pad_token": "<pad>", "unk_token": "<unk>", "b...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `start_offset`

Occurrences: 1

Context: ...  self.get_from_offsets(outputs["char_offsets"], "start_offset"), [0, 1, 4, 7, 9, 11, 12, 15, 16]         )     ...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `test_add_tokens_tokenizer`

Occurrences: 1

Context: ...l has no max model length => no testing")     def test_add_tokens_tokenizer(self):         tokenizers = self.get_tokenizers(d...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `test_added_tokens_do_lower_case`

Occurrences: 1

Context: ...es letters to correctly map to phonemes")     def test_added_tokens_do_lower_case(self):         pass      @unittest.skip(reason="W...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `test_case_insensitive`

Occurrences: 1

Context: ...sertEqual(text_fr, "ɛ l o h aʊ a ʁ j u")      def test_case_insensitive(self):         tokenizer = self.tokenizer_class.f...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `test_change_phonemizer_lang`

Occurrences: 1

Context: ...split(" |")]).strip(), phonemes_enc_dec)      def test_change_phonemizer_lang(self):         tokenizer = self.tokenizer_class.f...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `test_convert_tokens_to_string_format`

Occurrences: 1

Context: ...e_plus_sent_to_model(self):         pass      def test_convert_tokens_to_string_format(self):         # The default common tokenizer tes...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `test_decode`

Occurrences: 1

Context: ....assertEqual(phonemes, phonemes_enc_dec)      def test_decode(self):         tokenizer = self.tokenizer_class.f...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `test_decode_with_del`

Occurrences: 1

Context: ...phonemes, do_phonemize=False).input_ids)      def test_decode_with_del(self):         tokenizer = self.tokenizer_class.f...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `test_encode`

Occurrences: 1

Context: ...qual(phonemes, "h ə l oʊ h aʊ ɑːɹ j uː")      def test_encode(self):         tokenizer = self.tokenizer_class.f...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `test_encode_decode`

Occurrences: 1

Context: ...phonemes, do_phonemize=False).input_ids)      def test_encode_decode(self):         tokenizer = self.tokenizer_class.f...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `test_encode_decode_with_del`

Occurrences: 1

Context: ...s ɾ | ɾ l | ɭʲ", "| j ð | s j ð s oːɹ"])      def test_encode_decode_with_del(self):         tokenizer = self.tokenizer_class.f...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `test_encode_decode_with_del_filter`

Occurrences: 1

Context: ....assertEqual(phonemes, phonemes_enc_dec)      def test_encode_decode_with_del_filter(self):         tokenizer = self.tokenizer_class.f...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `test_encode_decode_with_spaces`

Occurrences: 1

Context: ...zer always puts spaces between phonemes")     def test_encode_decode_with_spaces(self):         pass      @unittest.skip(         ...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `test_encode_with_del`

Occurrences: 1

Context: ...nemes, "h ə l oʊ | h aʊ | ɑːɹ | j uː |")      def test_encode_with_del(self):         tokenizer = self.tokenizer_class.f...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `test_internal_consistency`

Occurrences: 1

Context: ...sible to have internal consistency"     )     def test_internal_consistency(self):         pass      @unittest.skip(reason="W...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `test_offsets`

Occurrences: 1

Context: ...n offsets]         return retrieved_list      def test_offsets(self):         tokenizer = self.get_tokenizer(wor...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `test_offsets_batch`

Occurrences: 1

Context: ..., 4, 6, 9, 10, 12, 15, 16, 17]         )      def test_offsets_batch(self):         tokenizer = self.get_tokenizer(wor...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `test_phonemize`

Occurrences: 1

Context: ...s, [3, 200])  # mai should be <unk> (=3)      def test_phonemize(self):         tokenizer = self.tokenizer_class.f...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `test_phonemize_with_word_del`

Occurrences: 1

Context: ...ns, ["k s ɾ ɾ l ɭʲ", "j ð s j ð s oːɹ"])      def test_phonemize_with_word_del(self):         tokenizer = self.tokenizer_class.f...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...tokenizer_class = Wav2Vec2PhonemeCTCTokenizer     test_rust_tokenizer = False      @classmethod     def setUpClass(cls)...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `test_tf_encode_plus_sent_to_model`

Occurrences: 1

Context: ...Ds (except for labels), only to decode.")     def test_tf_encode_plus_sent_to_model(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ....testing_utils import require_phonemizer  from ...test_tokenization_common import TokenizerTesterMixin   @require_phonemizer...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `test_tokenizer_add_new_tokens`

Occurrences: 1

Context: ...om_pretrained(pretrained_name, **kwargs)      def test_tokenizer_add_new_tokens(self):         tokenizer = self.tokenizer_class.f...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `test_tokenizer_decode_added_tokens`

Occurrences: 1

Context: ...assertEqual(input_ids_up, input_ids_low)      def test_tokenizer_decode_added_tokens(self):         tokenizer = self.tokenizer_class.f...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `test_torch_encode_plus_sent_to_model`

Occurrences: 1

Context: ...Ds (except for labels), only to decode.")     def test_torch_encode_plus_sent_to_model(self):         pass      def test_convert_tokens_...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...v2Vec2PhonemeCTCTokenizerOutput from transformers.testing_utils import require_phonemizer  from ...test_tokenizat...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `text_en`

Occurrences: 2

Context: ...sertNotEqual(input_ids_en, input_ids_fr)          text_en = tokenizer.decode(input_ids_en)         text_fr ...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `text_fr`

Occurrences: 2

Context: ... text_en = tokenizer.decode(input_ids_en)         text_fr = tokenizer.decode(input_ids_fr)          self.as...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `token_ids`

Occurrences: 6

Context: ...token         tokenizer.add_tokens("xxx")         token_ids = tokenizer("m xxx ɪ", do_phonemize=False).input_...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `tokenizer_class`

Occurrences: 14

Context: ...d_id = "facebook/wav2vec2-lv-60-espeak-cv-ft"     tokenizer_class = Wav2Vec2PhonemeCTCTokenizer     test_rust_token...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `toks_ids`

Occurrences: 5

Context: ...        # toks_str = [t[1] for t in toks]         toks_ids = [t[0] for t in toks]          # Ensure consiste...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `toks_str`

Occurrences: 1

Context: ...gth:                 toks = toks + toks         # toks_str = [t[1] for t in toks]         toks_ids = [t[0] f...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...."""  import json import os import unittest  from transformers import Wav2Vec2PhonemeCTCTokenizer from transform...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `transformers.models.wav2vec2.tokenization_wav2vec2`

Occurrences: 1

Context: ...nsformers import Wav2Vec2PhonemeCTCTokenizer from transformers.models.wav2vec2.tokenization_wav2vec2 import VOCAB_FILES_NAMES from transformers.models...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `transformers.models.wav2vec2_phoneme.tokenization_wav2vec2_phoneme`

Occurrences: 1

Context: ...kenization_wav2vec2 import VOCAB_FILES_NAMES from transformers.models.wav2vec2_phoneme.tokenization_wav2vec2_phoneme import Wav2Vec2PhonemeCTCTokenizerOutput from tra...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...eme import Wav2Vec2PhonemeCTCTokenizerOutput from transformers.testing_utils import require_phonemizer  from ...test_tokenizat...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `unittest`

Occurrences: 8

Context: ...oneme tokenizer."""  import json import os import unittest  from transformers import Wav2Vec2PhonemeCTCToken...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `unk_token`

Occurrences: 1

Context: ... cls.special_tokens_map = {"pad_token": "<pad>", "unk_token": "<unk>", "bos_token": "<s>", "eos_token": "</s>...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `vocab_file`

Occurrences: 3

Context: ..._token": "<s>", "eos_token": "</s>"}          cls.vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `vocab_size`

Occurrences: 12

Context: ...{tokenizer.__class__.__name__}"):                 vocab_size = tokenizer.vocab_size                 all_size =...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: ... uo1 i.4 i: yɛ5ʲ a4"         ).split(" ")         vocab_tokens = dict(zip(vocab, range(len(vocab))))          cl...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `with_prefix_space`

Occurrences: 2

Context: ...ation     def get_clean_sequence(self, tokenizer, with_prefix_space=False, max_length=20, min_length=5) -> tuple[str,...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `word_del_token`

Occurrences: 2

Context: ...       ]         # fmt: on          # decode with word_del_token filter         tokens = tokenizer.decode(sample_i...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `word_delimiter_token`

Occurrences: 10

Context: ...          "facebook/wav2vec2-lv-60-espeak-cv-ft", word_delimiter_token="|"         )         tokenizer.add_tokens("|")  ...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

### `word_delimiter_token_id`

Occurrences: 9

Context: ...    [11, 5, 15, tokenizer.pad_token_id, tokenizer.word_delimiter_token_id, 15, 8, tokenizer.word_delimiter_token_id, 98],  ...

[View in documentation](test_tokenization_wav2vec2_phoneme.py_docs.md)

