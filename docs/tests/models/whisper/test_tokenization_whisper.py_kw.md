# Keywords: test_tokenization_whisper.py

**File**: `tests/models/whisper/test_tokenization_whisper.py`
**Keywords extracted**: 136

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `Spanish`

Occurrences: 1

Context: ...          # change the language prefix token from Spanish to English         multilingual_tokenizer.set_pre...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `SpeechToTextTokenizerMultilinguialTest`

Occurrences: 2

Context: ...self.assertEqual(result, EXPECTED_OUTPUT)   class SpeechToTextTokenizerMultilinguialTest(unittest.TestCase):     checkpoint_name = "openai...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...isperTokenizerTest(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "openai/whisper-tiny" ...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `TokenizerTesterMixin`

Occurrences: 2

Context: ...ch, slow  from ...test_tokenization_common import TokenizerTesterMixin   ES_CODE = 50262 EN_CODE = 50259 END_OF_TRANSCRI...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `WhisperTokenizer`

Occurrences: 17

Context: ...py as np  from transformers.models.whisper import WhisperTokenizer, WhisperTokenizerFast from transformers.models.wh...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `WhisperTokenizerFast`

Occurrences: 5

Context: ...nsformers.models.whisper import WhisperTokenizer, WhisperTokenizerFast from transformers.models.whisper.tokenization_whi...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `WhisperTokenizerTest`

Occurrences: 1

Context: ...8 TRANSCRIBE = 50359 NOTIMESTAMPS = 50363   class WhisperTokenizerTest(TokenizerTesterMixin, unittest.TestCase):     fro...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `_combine_tokens_into_words`

Occurrences: 3

Context: ...ormers.models.whisper.tokenization_whisper import _combine_tokens_into_words, _find_longest_common_sequence from transformers....

[View in documentation](test_tokenization_whisper.py_docs.md)

### `add_special_tokens`

Occurrences: 2

Context: ...ngual_tokens = monolingual_tokenizer.encode(text, add_special_tokens=False)         multilingual_tokens = multilingual...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `all_special_ids`

Occurrences: 1

Context: ...f):         self.assertIn(ES_CODE, self.tokenizer.all_special_ids)         generated_ids = [ES_CODE, 4, 1601, 47, 7...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...1831, 18045, 625, 262, 16931, 3290, 13, 50256]], 'attention_mask': [[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, ...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `back_tokens`

Occurrences: 2

Context: ...743, 11, 293, 341, 307, 16720, 526, 13])          back_tokens = tokenizer.convert_ids_to_tokens(ids)         se...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `basic_normalize`

Occurrences: 6

Context: ...r.decode(encoded_input, skip_special_tokens=True, basic_normalize=False)         self.assertEqual(decoded_output, i...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...ds         transcription = multilingual_tokenizer.batch_decode(batch_encoding, skip_special_tokens=True)        ...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `batch_encode_plus`

Occurrences: 3

Context: ...ó"]         batch_output = multilingual_tokenizer.batch_encode_plus(batch, padding=True).input_ids          # fmt: of...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `batch_encoding`

Occurrences: 2

Context: ...        batch = ["hola güey", "que onda"]         batch_encoding = multilingual_tokenizer.batch_encode_plus(batch,...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `batch_output`

Occurrences: 4

Context: ... batch = ["El gato ", "El gato se sentó"]         batch_output = multilingual_tokenizer.batch_encode_plus(batch,...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `checkpoint_name`

Occurrences: 2

Context: ...okenizerMultilinguialTest(unittest.TestCase):     checkpoint_name = "openai/whisper-small.en"      @classmethod    ...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...16720, 526, 13])          back_tokens = tokenizer.convert_ids_to_tokens(ids)         self.assertListEqual(             ba...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 2

Context: ...      self.assertListEqual(             tokenizer.convert_tokens_to_ids(tokens),             [5723, 307, 257, 1500],     ...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `decode_with_offsets`

Occurrences: 1

Context: ...      },             ],         )         # test `decode_with_offsets`         output = multilingual_tokenizer.decode(I...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `decode_with_timestamps`

Occurrences: 5

Context: ...qual(             tokenizer.decode(encoded_input, decode_with_timestamps=True, skip_special_tokens=False),             exp...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `decoded_output`

Occurrences: 4

Context: ...ed_input = tokenizer(input_str).input_ids         decoded_output = tokenizer.decode(encoded_input, skip_special_to...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `decoded_output_diacritics`

Occurrences: 4

Context: ...ut_normalize, expected_output_normalize)          decoded_output_diacritics = tokenizer.decode(             encoded_input, sk...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `decoded_output_normalize`

Occurrences: 4

Context: ...f.assertEqual(decoded_output, input_str)          decoded_output_normalize = tokenizer.decode(encoded_input, skip_special_to...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `en_timestamped`

Occurrences: 1

Context: ...izer.from_pretrained("onnx-community/whisper-tiny.en_timestamped")         result = tokenizer._decode_asr(        ...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `encoded_input`

Occurrences: 21

Context: ...f.get_rust_tokenizer()         # fmt: off         encoded_input = [             50361, 2221, 13, 2326, 388, 391, ...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ..._spanish)         self.assertNotIn(self.tokenizer.eos_token, result)      def test_batch_encoding(self):     ...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `expected_encoding`

Occurrences: 3

Context: ...    def test_tokenizer_integration(self):         expected_encoding = {'input_ids': [[50257, 50362, 41762, 364, 357, ...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `expected_indices`

Occurrences: 3

Context: ...69, 1], [848], [1580, 11], [13494, 7323]]         expected_indices = [[0, 1], [2, 3, 4, 5], [6], [7, 8], [9, 10]]   ...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `expected_output_diacritics`

Occurrences: 3

Context: ... expected_output_normalize = "hola güey "         expected_output_diacritics = "hola guey "          # tokenizer tests        ...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `expected_output_normalize`

Occurrences: 3

Context: ...nizer()          input_str = "Hola güey!"         expected_output_normalize = "hola güey "         expected_output_diacritics...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `expected_spanish`

Occurrences: 2

Context: ...(generated_ids, skip_special_tokens=True)         expected_spanish = self.tokenizer.decode(generated_ids[1:], skip_s...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `expected_text`

Occurrences: 3

Context: ...  # check correctness for both tokenizers         expected_text = f"<|startofprev|> {prompt_text}<|startoftranscr...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `expected_tokens`

Occurrences: 3

Context: ...ver"', " said", " someone,", " clever!?"]         expected_tokens = [[1363, 7969], [503, 1363, 7969, 1], [848], [15...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `expected_with_special_tokens`

Occurrences: 6

Context: ...1, 13, 50257,         ]         # fmt: on         expected_with_special_tokens = "<|startofprev|> Mr. Quilter<|startoftranscript...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `expected_without_special_tokens`

Occurrences: 6

Context: ...writes with equal lucidity.<|endoftext|>"         expected_without_special_tokens = " On the general principles of art, Mr. Quilter...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `expected_words`

Occurrences: 3

Context: ...363, 7969, 1, 848, 1580, 11, 13494, 7323]         expected_words = ["whatever", ' "whatever"', " said", " someone,...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `fast_tokenizer_prompt_ids`

Occurrences: 2

Context: ...pt_ids = tokenizer.get_prompt_ids(prompt)         fast_tokenizer_prompt_ids = rust_tokenizer.get_prompt_ids(prompt)          ...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `from_pretrained`

Occurrences: 11

Context: ...setUpClass()         tokenizer = WhisperTokenizer.from_pretrained("openai/whisper-tiny")         tokenizer.pad_toke...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `from_pretrained_id`

Occurrences: 1

Context: ...est(TokenizerTesterMixin, unittest.TestCase):     from_pretrained_id = "openai/whisper-tiny"     tokenizer_class = Whi...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `generated_ids`

Occurrences: 3

Context: ...(ES_CODE, self.tokenizer.all_special_ids)         generated_ids = [ES_CODE, 4, 1601, 47, 7647, 2]         result ...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `get_prompt_ids`

Occurrences: 4

Context: ...t text."         tokenizer_prompt_ids = tokenizer.get_prompt_ids(prompt)         fast_tokenizer_prompt_ids = rust_...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `get_rust_tokenizer`

Occurrences: 6

Context: ...elf.get_tokenizer()         rust_tokenizer = self.get_rust_tokenizer()         # fmt: off         encoded_input = [   ...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `get_tokenizer`

Occurrences: 11

Context: ...  token_id = 14436          self.assertEqual(self.get_tokenizer()._convert_token_to_id(token), token_id)         ...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())          self.assertEqual(vocab_keys[0]...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `input_ids`

Occurrences: 14

Context: ..._integration(self):         expected_encoding = {'input_ids': [[50257, 50362, 41762, 364, 357, 36234, 1900, 3...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `input_str`

Occurrences: 5

Context: ...st_tokenizer = self.get_rust_tokenizer()          input_str = "Hola güey!"         expected_output_normalize ...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `input_text`

Occurrences: 6

Context: ...   prompt_text = "What does the fox say?"         input_text = "Hatee hatee hatee ho"          tokenizer = sel...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `model_name`

Occurrences: 1

Context: ...             expected_encoding=expected_encoding, model_name="openai/whisper-tiny.en", padding=False         )...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `model_outputs`

Occurrences: 2

Context: ...evel_timestamps(self):         # fmt: off         model_outputs = [             {                 'stride': [10, ...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `monolingual_tokenizer`

Occurrences: 3

Context: ..."openai/whisper-tiny", language="korean")         monolingual_tokenizer = WhisperTokenizer.from_pretrained("openai/whispe...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `monolingual_tokens`

Occurrences: 4

Context: ...rom_pretrained("openai/whisper-tiny.en")          monolingual_tokens = monolingual_tokenizer.encode(text, add_special_...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `multilingual_tokenizer`

Occurrences: 20

Context: ...ce(self):         text = "다람쥐 헌 쳇바퀴에 타고파"         multilingual_tokenizer = WhisperTokenizer.from_pretrained("openai/whispe...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `multilingual_tokens`

Occurrences: 8

Context: ...er.encode(text, add_special_tokens=False)         multilingual_tokens = multilingual_tokenizer.encode(text, add_special...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `next_sequence`

Occurrences: 10

Context: ...f):         previous_sequence = [1, 2, 3]         next_sequence = [2, 3, 4, 5]         merge = _find_longest_comm...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `np_array`

Occurrences: 3

Context: ..._list)          # Test with a numpy array         np_array = np.array(test_list)         self.assertListEqua...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...tions under the License.  import unittest  import numpy as np  from transformers.models.whisper import Wh...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `output`

Occurrences: 14

Context: ... rust_input_ids])          # check with prompt in output         pred_text = tokenizer.decode(input_ids, s...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `output_offsets`

Occurrences: 5

Context: ...(             tokenizer.decode(previous_sequence, output_offsets=True),             {                 "text": " no...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `output_rust`

Occurrences: 4

Context: ....assertEqual(expected_indices, output[2])         output_rust = _combine_tokens_into_words(rust_tokenizer, enco...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ... tokenizer.pad_token_id = 50256         tokenizer.pad_token = "<|endoftext|>"         tokenizer.save_pretrain...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...etrained("openai/whisper-tiny")         tokenizer.pad_token_id = 50256         tokenizer.pad_token = "<|endoftex...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `pred_text`

Occurrences: 4

Context: ...])          # check with prompt in output         pred_text = tokenizer.decode(input_ids, skip_special_tokens...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `prefix_tokens`

Occurrences: 1

Context: ...slow         # tokenizer, and the conversion uses prefix_tokens, where we reference         # additional special ...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `previous`

Occurrences: 4

Context: ...           },         )          # Merge when the previous sequence is a suffix of the next sequence        ...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `previous_sequence`

Occurrences: 12

Context: ...         tokenizer = self.get_tokenizer()         previous_sequence = [51492, 406, 3163, 1953, 466, 13, 51612, 51612]...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `prompt_ids`

Occurrences: 2

Context: ...ode prompt and input text using tokenizer         prompt_ids = tokenizer.get_prompt_ids(prompt_text, return_te...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `prompt_text`

Occurrences: 4

Context: ...  def test_tokenizer_decode_prompt(self):         prompt_text = "What does the fox say?"         input_text = "...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `remove_diacritics`

Occurrences: 2

Context: ..., skip_special_tokens=True, basic_normalize=True, remove_diacritics=True         )         self.assertEqual(decoded_o...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...n_sequence from transformers.testing_utils import require_torch, slow  from ...test_tokenization_common import To...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `return_language`

Occurrences: 1

Context: ...         model_outputs, return_timestamps="word", return_language=False, time_precision=0.02         )          EXP...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...rompt_ids = tokenizer.get_prompt_ids(prompt_text, return_tensors="np")         input_ids = tokenizer(input_text, r...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `return_timestamps`

Occurrences: 1

Context: ...tokenizer._decode_asr(             model_outputs, return_timestamps="word", return_language=False, time_precision=0.0...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `rust_input_ids`

Occurrences: 4

Context: ...mpt_ids(prompt_text, return_tensors="np")         rust_input_ids = rust_tokenizer(input_text, return_tensors="np")...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `rust_pred_text`

Occurrences: 4

Context: ...ode(input_ids, skip_special_tokens=False)         rust_pred_text = rust_tokenizer.decode(rust_input_ids, skip_spec...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `rust_prompt_ids`

Occurrences: 2

Context: ...])          # encode using fast tokenizer         rust_prompt_ids = rust_tokenizer.get_prompt_ids(prompt_text, retu...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `rust_tokenizer`

Occurrences: 19

Context: ...         tokenizer = self.get_tokenizer()         rust_tokenizer = self.get_rust_tokenizer()         # fmt: off   ...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 1

Context: ...-tiny"     tokenizer_class = WhisperTokenizer     rust_tokenizer_class = WhisperTokenizerFast     test_rust_tokenizer = ...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...zer.pad_token = "<|endoftext|>"         tokenizer.save_pretrained(cls.tmpdirname)      def test_convert_token_and_i...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `setUpClass`

Occurrences: 3

Context: ...   test_seq2seq = False      @classmethod     def setUpClass(cls):         super().setUpClass()         tokeni...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `set_prefix_tokens`

Occurrences: 1

Context: ...Spanish to English         multilingual_tokenizer.set_prefix_tokens(language="english")          batch = ["the cat", ...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `skip_special_tokens`

Occurrences: 23

Context: ... self.assertEqual(tokenizer.decode(encoded_input, skip_special_tokens=False), expected_with_special_tokens)         sel...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `slow`

Occurrences: 3

Context: ... transformers.testing_utils import require_torch, slow  from ...test_tokenization_common import Tokenize...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `special_transcript`

Occurrences: 2

Context: ...ual(multilingual_tokens, EXPECTED_MULTI)          special_transcript = multilingual_tokenizer.decode(multilingual_toke...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `speech_to_text`

Occurrences: 1

Context: ...ocab_size, 50257)      # Copied from tests.models.speech_to_text.test_tokenization_speech_to_text.SpeechToTextToke...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `test_basic_normalizer`

Occurrences: 1

Context: ...tEqual(expected_indices, output_rust[2])      def test_basic_normalizer(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `test_batch_encoding`

Occurrences: 1

Context: ...tNotIn(self.tokenizer.eos_token, result)      def test_batch_encoding(self):         multilingual_tokenizer = WhisperTo...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `test_batch_encoding_decoding`

Occurrences: 1

Context: ...tListEqual(batch_output, EXPECTED_MULTI)      def test_batch_encoding_decoding(self):         multilingual_tokenizer = WhisperTo...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `test_combine_tokens_into_words`

Occurrences: 1

Context: ...qual(rust_pred_text.strip(), input_text)      def test_combine_tokens_into_words(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `test_convert_to_list_np`

Occurrences: 1

Context: ...s"]         self.assertEqual(output, [])      def test_convert_to_list_np(self):         test_list = [[1, 2, 3], [4, 5, 6]]...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `test_convert_to_list_pt`

Occurrences: 1

Context: ...np_array), test_list)      @require_torch     def test_convert_to_list_pt(self):         import torch          test_list = ...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `test_convert_token_and_id`

Occurrences: 1

Context: ...okenizer.save_pretrained(cls.tmpdirname)      def test_convert_token_and_id(self):         """Test ``_convert_token_to_id`` a...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `test_decode_asr_with_word_level_timestamps`

Occurrences: 1

Context: ..._diacritics, expected_output_diacritics)      def test_decode_asr_with_word_level_timestamps(self):         # fmt: off         model_outputs =...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `test_fast_tokenizer_get_prompt_ids`

Occurrences: 1

Context: ...pected_without_special_tokens,         )      def test_fast_tokenizer_get_prompt_ids(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `test_find_longest_common_subsequence`

Occurrences: 1

Context: ...             ],             },         )      def test_find_longest_common_subsequence(self):         previous_sequence = [1, 2, 3]     ...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `test_full_tokenizer`

Occurrences: 1

Context: ...(self.get_tokenizer().vocab_size, 50258)      def test_full_tokenizer(self):         tokenizer = WhisperTokenizer.from_...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `test_get_vocab`

Occurrences: 1

Context: ...)._convert_id_to_token(token_id), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokeniz...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `test_list`

Occurrences: 12

Context: ...)      def test_convert_to_list_np(self):         test_list = [[1, 2, 3], [4, 5, 6]]          # Test with an ...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `test_offset_decoding`

Occurrences: 1

Context: ...lf.assertListEqual(batch, transcription)      def test_offset_decoding(self):         multilingual_tokenizer = WhisperTo...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `test_output_offsets`

Occurrences: 1

Context: ...hisper-tiny.en", padding=False         )      def test_output_offsets(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 1

Context: ...  rust_tokenizer_class = WhisperTokenizerFast     test_rust_tokenizer = True     test_sentencepiece = False     test_se...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `test_sentencepiece`

Occurrences: 1

Context: ...rTokenizerFast     test_rust_tokenizer = True     test_sentencepiece = False     test_seq2seq = False      @classmetho...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `test_set_prefix_tokens`

Occurrences: 1

Context: ...tListEqual(batch_output, EXPECTED_MULTI)      def test_set_prefix_tokens(self):         multilingual_tokenizer = WhisperTo...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `test_skip_special_tokens_skips_prompt_ids`

Occurrences: 1

Context: ...rtEqual(merge, [1, 2, 3, 4, 5, 6, 7, 8])      def test_skip_special_tokens_skips_prompt_ids(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `test_skip_special_tokens_with_timestamps`

Occurrences: 1

Context: ...xpected_without_special_tokens         )      def test_skip_special_tokens_with_timestamps(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `test_special_tokens_initialization`

Occurrences: 1

Context: ...e(self):         pass      @unittest.skip     def test_special_tokens_initialization(self):         # Whisper relies on specific addit...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ...testing_utils import require_torch, slow  from ...test_tokenization_common import TokenizerTesterMixin   ES_CODE = 50262 EN_...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `test_tokenization_speech_to_text`

Occurrences: 1

Context: ...7)      # Copied from tests.models.speech_to_text.test_tokenization_speech_to_text.SpeechToTextTokenizerMultilinguialTest.test_token...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `test_tokenizer_decode_ignores_language_codes`

Occurrences: 2

Context: ...ch_to_text.SpeechToTextTokenizerMultilinguialTest.test_tokenizer_decode_ignores_language_codes     def test_tokenizer_decode_ignores_language_co...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `test_tokenizer_decode_prompt`

Occurrences: 1

Context: ...t(), fast_tokenizer_prompt_ids.tolist())      def test_tokenizer_decode_prompt(self):         prompt_text = "What does the fox s...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `test_tokenizer_equivalence`

Occurrences: 1

Context: ...(cls.checkpoint_name)         return cls      def test_tokenizer_equivalence(self):         text = "다람쥐 헌 쳇바퀴에 타고파"         mu...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `test_tokenizer_fast_store_full_signature`

Occurrences: 1

Context: ...e(self):         pass      @unittest.skip     def test_tokenizer_fast_store_full_signature(self):         pass      @unittest.skip     def t...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `test_tokenizer_integration`

Occurrences: 1

Context: ...ut of index error         pass      @slow     def test_tokenizer_integration(self):         expected_encoding = {'input_ids': ...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `test_tokenizer_slow_store_full_signature`

Occurrences: 1

Context: ...# fmt: skip         )      @unittest.skip     def test_tokenizer_slow_store_full_signature(self):         pass      @unittest.skip     def t...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `test_tokenizer_special`

Occurrences: 1

Context: ...ual(multilingual_tokens, EXPECTED_MULTI)      def test_tokenizer_special(self):         multilingual_tokenizer = WhisperTo...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `test_vocab_size`

Occurrences: 2

Context: ...self.assertEqual(len(vocab_keys), 51865)      def test_vocab_size(self):         self.assertEqual(self.get_tokenize...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ..., _find_longest_common_sequence from transformers.testing_utils import require_torch, slow  from ...test_tokeniza...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `tests.models.speech_to_text.test_tokenization_speech_to_text.SpeechToTextTokenizerMultilinguialTest.test_tokenizer_decode_ignores_language_codes`

Occurrences: 1

Context: ...f.tokenizer.vocab_size, 50257)      # Copied from tests.models.speech_to_text.test_tokenization_speech_to_text.SpeechToTextTokenizerMultilinguialTest.test_tokenizer_decode_ignores_language_codes     def test_tokenizer_decode_ignores_language_co...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `time_precision`

Occurrences: 1

Context: ... return_timestamps="word", return_language=False, time_precision=0.02         )          EXPECTED_OUTPUT = (      ...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `token_id`

Occurrences: 3

Context: ...id_to_token``."""         token = "Where"         token_id = 14436          self.assertEqual(self.get_tokeni...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `token_timestamps`

Occurrences: 1

Context: ...3363, 11, 345, 460, 0, 50423]]),                 'token_timestamps': np.array([[0.0, 0.5, 0.52, 0.78, 1.2, 1.28, 1.2...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `tokenization_whisper`

Occurrences: 1

Context: ...perTokenizerFast from transformers.models.whisper.tokenization_whisper import _combine_tokens_into_words, _find_longest_...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...   from_pretrained_id = "openai/whisper-tiny"     tokenizer_class = WhisperTokenizer     rust_tokenizer_class = Whi...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `tokenizer_integration_test_util`

Occurrences: 1

Context: ...1, 1, 1, 1, 1, 1, 1]]}  # fmt: skip          self.tokenizer_integration_test_util(             expected_encoding=expected_encoding,...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `tokenizer_prompt_ids`

Occurrences: 2

Context: ...     prompt = "This is test prompt text."         tokenizer_prompt_ids = tokenizer.get_prompt_ids(prompt)         fast_t...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `torch`

Occurrences: 2

Context: ...def test_convert_to_list_pt(self):         import torch          test_list = [[1, 2, 3], [4, 5, 6]]      ...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `torch_tensor`

Occurrences: 3

Context: ...       test_list = [[1, 2, 3], [4, 5, 6]]         torch_tensor = torch.tensor(test_list)         self.assertList...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `transformers.models.whisper`

Occurrences: 2

Context: ...cense.  import unittest  import numpy as np  from transformers.models.whisper import WhisperTokenizer, WhisperTokenizerFast fro...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `transformers.models.whisper.tokenization_whisper`

Occurrences: 1

Context: ...mport WhisperTokenizer, WhisperTokenizerFast from transformers.models.whisper.tokenization_whisper import _combine_tokens_into_words, _find_longest_...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ns_into_words, _find_longest_common_sequence from transformers.testing_utils import require_torch, slow  from ...test_tokeniza...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `unittest`

Occurrences: 6

Context: ...ions and # limitations under the License.  import unittest  import numpy as np  from transformers.models.whi...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `vocab_keys`

Occurrences: 5

Context: ...d), token)      def test_get_vocab(self):         vocab_keys = list(self.get_tokenizer().get_vocab().keys())  ...

[View in documentation](test_tokenization_whisper.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...f):         self.assertEqual(self.get_tokenizer().vocab_size, 50258)      def test_full_tokenizer(self):      ...

[View in documentation](test_tokenization_whisper.py_docs.md)

