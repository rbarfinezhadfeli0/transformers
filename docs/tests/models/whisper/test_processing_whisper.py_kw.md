# Keywords: test_processing_whisper.py

**File**: `tests/models/whisper/test_processing_whisper.py`
**Keywords extracted**: 107

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_whisper.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...sentencepiece class WhisperProcessorTest(unittest.TestCase):     def setUp(self):         self.checkpoint = ...

[View in documentation](test_processing_whisper.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...t, special_token):             with pytest.raises(ValueError) as excinfo:                 processor.get_prompt...

[View in documentation](test_processing_whisper.py_docs.md)

### `WhisperFeatureExtractor`

Occurrences: 4

Context: ..._speech_available():     from transformers import WhisperFeatureExtractor, WhisperProcessor   TRANSCRIBE = 50358 NOTIMESTAM...

[View in documentation](test_processing_whisper.py_docs.md)

### `WhisperForConditionalGeneration`

Occurrences: 1

Context: ...h the beginning of the n+1th sequence. Since     `WhisperForConditionalGeneration` produces the timestamps pairwise, we filter the ...

[View in documentation](test_processing_whisper.py_docs.md)

### `WhisperProcessor`

Occurrences: 13

Context: ...from transformers import WhisperFeatureExtractor, WhisperProcessor   TRANSCRIBE = 50358 NOTIMESTAMPS = 50362   @requ...

[View in documentation](test_processing_whisper.py_docs.md)

### `WhisperProcessorTest`

Occurrences: 1

Context: ... @require_torchaudio @require_sentencepiece class WhisperProcessorTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_processing_whisper.py_docs.md)

### `WhisperTokenizer`

Occurrences: 2

Context: ...mpy as np import pytest  from transformers import WhisperTokenizer, WhisperTokenizerFast, is_speech_available from t...

[View in documentation](test_processing_whisper.py_docs.md)

### `WhisperTokenizerFast`

Occurrences: 3

Context: ...ytest  from transformers import WhisperTokenizer, WhisperTokenizerFast, is_speech_available from transformers.testing_ut...

[View in documentation](test_processing_whisper.py_docs.md)

### `_fast_find_longest_common_sequence`

Occurrences: 2

Context: ...                ],             },         )   def _fast_find_longest_common_sequence(sequence_left, sequence_right):     """Old proces...

[View in documentation](test_processing_whisper.py_docs.md)

### `_find_timestamp_sequence`

Occurrences: 5

Context: ...      ],             },         )         merge = _find_timestamp_sequence(             [[previous_sequence, (480_000, 0, 0)...

[View in documentation](test_processing_whisper.py_docs.md)

### `_test_prompt_error_raised_helper`

Occurrences: 4

Context: ...ractor=self.get_feature_extractor())          def _test_prompt_error_raised_helper(prompt, special_token):             with pytest.r...

[View in documentation](test_processing_whisper.py_docs.md)

### `actual_offset`

Occurrences: 3

Context: ...for current_slice in consecutive:                 actual_offset = items[-1][-1] if seq_idx != 0 or last_slice != ...

[View in documentation](test_processing_whisper.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ... 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.ba...

[View in documentation](test_processing_whisper.py_docs.md)

### `begin_idx`

Occurrences: 2

Context: ...hat are use to parametrize the generation         begin_idx = np.where(sequence == timestamp_begin)[0][0] if ...

[View in documentation](test_processing_whisper.py_docs.md)

### `best_idx`

Occurrences: 3

Context: ..._match = match_length                             best_idx = idx                             end_of_curr_seq...

[View in documentation](test_processing_whisper.py_docs.md)

### `best_match`

Occurrences: 3

Context: ...evious items for the best overlap                 best_match = 0                 sliced_sequence = []         ...

[View in documentation](test_processing_whisper.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ...        tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")         feature_extra...

[View in documentation](test_processing_whisper.py_docs.md)

### `chunk_len`

Occurrences: 2

Context: ...            sequence = np.array(sequence)         chunk_len, stride_left, stride_right = stride         seque...

[View in documentation](test_processing_whisper.py_docs.md)

### `chunk_length`

Occurrences: 1

Context: ...0.2seconds     time_precision = feature_extractor.chunk_length / max_source_positions     time = 0     for seq_i...

[View in documentation](test_processing_whisper.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ...t timestamp token     timestamp_begin = tokenizer.convert_tokens_to_ids("<|notimestamps|>") + 1     items = []     # appr...

[View in documentation](test_processing_whisper.py_docs.md)

### `current_slice`

Occurrences: 3

Context: ...) > 0:             last_slice = 0             for current_slice in consecutive:                 actual_offset = i...

[View in documentation](test_processing_whisper.py_docs.md)

### `decoded_processor`

Occurrences: 2

Context: ..., 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         d...

[View in documentation](test_processing_whisper.py_docs.md)

### `decoded_prompt`

Occurrences: 4

Context: ...= processor.get_prompt_ids("Mr. Quilter")         decoded_prompt = processor.tokenizer.decode(prompt_ids)         ...

[View in documentation](test_processing_whisper.py_docs.md)

### `decoded_tok`

Occurrences: 2

Context: ...r = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.batch_decode(predicted_ids)          ...

[View in documentation](test_processing_whisper.py_docs.md)

### `do_normalize`

Occurrences: 2

Context: ...extractor_add_kwargs = self.get_feature_extractor(do_normalize=False, padding_value=1.0)          processor = Wh...

[View in documentation](test_processing_whisper.py_docs.md)

### `encoded_processor`

Occurrences: 2

Context: ...     input_str = "This is a test string"          encoded_processor = processor(text=input_str)          encoded_tok ...

[View in documentation](test_processing_whisper.py_docs.md)

### `encoded_tok`

Occurrences: 3

Context: ...ed_processor = processor(text=input_str)          encoded_tok = tokenizer(input_str)          for key in encode...

[View in documentation](test_processing_whisper.py_docs.md)

### `end_of_curr_sequence_idx`

Occurrences: 6

Context: ...       best_idx = idx                             end_of_curr_sequence_idx = (                                 np.where(sequ...

[View in documentation](test_processing_whisper.py_docs.md)

### `eos_token`

Occurrences: 2

Context: ...dd_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")         feature_extractor_add_kwargs = s...

[View in documentation](test_processing_whisper.py_docs.md)

### `expected_ids`

Occurrences: 2

Context: ...elf.assertIsInstance(ids, (list, tuple))          expected_ids = [TRANSCRIBE, NOTIMESTAMPS]         self.assertL...

[View in documentation](test_processing_whisper.py_docs.md)

### `feature_extractor`

Occurrences: 33

Context: ...         tokenizer = self.get_tokenizer()         feature_extractor = self.get_feature_extractor()          processor...

[View in documentation](test_processing_whisper.py_docs.md)

### `feature_extractor_add_kwargs`

Occurrences: 2

Context: ...zer(bos_token="(BOS)", eos_token="(EOS)")         feature_extractor_add_kwargs = self.get_feature_extractor(do_normalize=False, ...

[View in documentation](test_processing_whisper.py_docs.md)

### `floats_list`

Occurrences: 2

Context: ...dio  from .test_feature_extraction_whisper import floats_list   if is_speech_available():     from transformers...

[View in documentation](test_processing_whisper.py_docs.md)

### `forced_decoder_ids`

Occurrences: 4

Context: ...zer, feature_extractor=feature_extractor)         forced_decoder_ids = processor.get_decoder_prompt_ids(task="transcri...

[View in documentation](test_processing_whisper.py_docs.md)

### `forced_decoder_idx`

Occurrences: 1

Context: ...e = sequence.squeeze(0)         # get rid of the `forced_decoder_idx` that are use to parametrize the generation      ...

[View in documentation](test_processing_whisper.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...(self, **kwargs):         return WhisperTokenizer.from_pretrained(self.checkpoint, **kwargs)      def get_feature_e...

[View in documentation](test_processing_whisper.py_docs.md)

### `get_decoder_prompt_ids`

Occurrences: 1

Context: ...extractor)         forced_decoder_ids = processor.get_decoder_prompt_ids(task="transcribe", no_timestamps=True)          s...

[View in documentation](test_processing_whisper.py_docs.md)

### `get_feature_extractor`

Occurrences: 11

Context: ...om_pretrained(self.checkpoint, **kwargs)      def get_feature_extractor(self, **kwargs):         return WhisperFeatureExt...

[View in documentation](test_processing_whisper.py_docs.md)

### `get_prompt_ids`

Occurrences: 3

Context: ...ature_extractor())         prompt_ids = processor.get_prompt_ids("Mr. Quilter")         decoded_prompt = processor...

[View in documentation](test_processing_whisper.py_docs.md)

### `get_tokenizer`

Occurrences: 11

Context: ...    self.tmpdirname = tempfile.mkdtemp()      def get_tokenizer(self, **kwargs):         return WhisperTokenizer....

[View in documentation](test_processing_whisper.py_docs.md)

### `get_vocab`

Occurrences: 4

Context: ...me)          self.assertEqual(processor.tokenizer.get_vocab(), tokenizer.get_vocab())         self.assertIsIn...

[View in documentation](test_processing_whisper.py_docs.md)

### `index_left`

Occurrences: 9

Context: ... longest common sequence in the left sequence     index_left = np.argwhere(counter == longest)[-1][0] - longes...

[View in documentation](test_processing_whisper.py_docs.md)

### `index_right`

Occurrences: 5

Context: ...est)[-1][0] - longest if longest != 0 else -1     index_right = np.argwhere(counter == longest)[-1][1] - longes...

[View in documentation](test_processing_whisper.py_docs.md)

### `input_feat_extract`

Occurrences: 3

Context: ...     raw_speech = floats_list((3, 1000))          input_feat_extract = feature_extractor(raw_speech, return_tensors="n...

[View in documentation](test_processing_whisper.py_docs.md)

### `input_processor`

Occurrences: 2

Context: ...xtractor(raw_speech, return_tensors="np")         input_processor = processor(raw_speech, return_tensors="np")     ...

[View in documentation](test_processing_whisper.py_docs.md)

### `input_str`

Occurrences: 3

Context: ...er, feature_extractor=feature_extractor)          input_str = "This is a test string"          encoded_proces...

[View in documentation](test_processing_whisper.py_docs.md)

### `is_speech_available`

Occurrences: 2

Context: ...rs import WhisperTokenizer, WhisperTokenizerFast, is_speech_available from transformers.testing_utils import require_se...

[View in documentation](test_processing_whisper.py_docs.md)

### `last_slice`

Occurrences: 4

Context: ...  )          if len(consecutive) > 0:             last_slice = 0             for current_slice in consecutive:...

[View in documentation](test_processing_whisper.py_docs.md)

### `last_timestamp`

Occurrences: 6

Context: ...s[:-1] & timestamp_tokens[1:])[0] + 1             last_timestamp = np.where(timestamp_tokens)[0][-1]             c...

[View in documentation](test_processing_whisper.py_docs.md)

### `match_length`

Occurrences: 5

Context: ...                         index_left, index_right, match_length = _fast_find_longest_common_sequence(            ...

[View in documentation](test_processing_whisper.py_docs.md)

### `max_source_positions`

Occurrences: 7

Context: ...ne, but that serves as a BC reference."""         max_source_positions = 1500         processor = WhisperProcessor.from_...

[View in documentation](test_processing_whisper.py_docs.md)

### `no_timestamps`

Occurrences: 1

Context: ...ocessor.get_decoder_prompt_ids(task="transcribe", no_timestamps=True)          self.assertIsInstance(forced_decod...

[View in documentation](test_processing_whisper.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...rt shutil import tempfile import unittest  import numpy as np import pytest  from transformers import Whi...

[View in documentation](test_processing_whisper.py_docs.md)

### `output_offsets`

Occurrences: 6

Context: ...           processor.decode(previous_sequence[0], output_offsets=True),             {                 "text": " no...

[View in documentation](test_processing_whisper.py_docs.md)

### `overlap_time`

Occurrences: 3

Context: ...ctor.sampling_rate) / time_precision)             overlap_time = int((stride_left / feature_extractor.sampling_r...

[View in documentation](test_processing_whisper.py_docs.md)

### `padding_value`

Occurrences: 2

Context: ... = self.get_feature_extractor(do_normalize=False, padding_value=1.0)          processor = WhisperProcessor.from_p...

[View in documentation](test_processing_whisper.py_docs.md)

### `predicted_ids`

Occurrences: 3

Context: ...er, feature_extractor=feature_extractor)          predicted_ids = [[1, 4, 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]] ...

[View in documentation](test_processing_whisper.py_docs.md)

### `previous_counter`

Occurrences: 4

Context: ...nce_left[i] == sequence_right[j]:                 previous_counter = counter[i][j] + 1                 counter[i + 1...

[View in documentation](test_processing_whisper.py_docs.md)

### `previous_sequence`

Occurrences: 13

Context: ...r.from_pretrained("openai/whisper-tiny")          previous_sequence = [[51492, 406, 3163, 1953, 466, 13, 51612, 51612...

[View in documentation](test_processing_whisper.py_docs.md)

### `previous_slice`

Occurrences: 2

Context: ...previous sequence                                 previous_slice = (                                     previous_...

[View in documentation](test_processing_whisper.py_docs.md)

### `previous_tokens`

Occurrences: 4

Context: ...n enumerate(reversed(items)):                     previous_tokens = previous_sequence[1:-1]                     if ...

[View in documentation](test_processing_whisper.py_docs.md)

### `prompt_ids`

Occurrences: 6

Context: ...e_extractor=self.get_feature_extractor())         prompt_ids = processor.get_prompt_ids("Mr. Quilter")        ...

[View in documentation](test_processing_whisper.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...mpfile import unittest  import numpy as np import pytest  from transformers import WhisperTokenizer, Whisp...

[View in documentation](test_processing_whisper.py_docs.md)

### `raw_speech`

Occurrences: 3

Context: ...er, feature_extractor=feature_extractor)          raw_speech = floats_list((3, 1000))          input_feat_extr...

[View in documentation](test_processing_whisper.py_docs.md)

### `relevant_timestamp`

Occurrences: 6

Context: ...imestamps are in the overlapping part             relevant_timestamp = np.where(sequence[consecutive] >= timestamp_beg...

[View in documentation](test_processing_whisper.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ..._available from transformers.testing_utils import require_sentencepiece, require_torch, require_torchaudio  from .test_fe...

[View in documentation](test_processing_whisper.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...rmers.testing_utils import require_sentencepiece, require_torch, require_torchaudio  from .test_feature_extractio...

[View in documentation](test_processing_whisper.py_docs.md)

### `require_torchaudio`

Occurrences: 2

Context: ...tils import require_sentencepiece, require_torch, require_torchaudio  from .test_feature_extraction_whisper import flo...

[View in documentation](test_processing_whisper.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...nput_feat_extract = feature_extractor(raw_speech, return_tensors="np")         input_processor = processor(raw_spe...

[View in documentation](test_processing_whisper.py_docs.md)

### `sampling_rate`

Occurrences: 2

Context: ...           offset = int((time / feature_extractor.sampling_rate) / time_precision)             overlap_time = int...

[View in documentation](test_processing_whisper.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...e_extractor=feature_extractor)          processor.save_pretrained(self.tmpdirname)         processor = WhisperProce...

[View in documentation](test_processing_whisper.py_docs.md)

### `seq_idx`

Occurrences: 3

Context: ...ength / max_source_positions     time = 0     for seq_idx, item in enumerate(sequences):         sequence, ...

[View in documentation](test_processing_whisper.py_docs.md)

### `seq_len_left`

Occurrences: 3

Context: ...cessing function used in the ASR pipeline."""     seq_len_left = len(sequence_left)     seq_len_right = len(sequ...

[View in documentation](test_processing_whisper.py_docs.md)

### `seq_len_right`

Occurrences: 3

Context: ...ine."""     seq_len_left = len(sequence_left)     seq_len_right = len(sequence_right)     counter = [[0] * (seq_l...

[View in documentation](test_processing_whisper.py_docs.md)

### `sequence_left`

Occurrences: 3

Context: ...       )   def _fast_find_longest_common_sequence(sequence_left, sequence_right):     """Old processing function ...

[View in documentation](test_processing_whisper.py_docs.md)

### `sequence_right`

Occurrences: 3

Context: ..._fast_find_longest_common_sequence(sequence_left, sequence_right):     """Old processing function used in the ASR ...

[View in documentation](test_processing_whisper.py_docs.md)

### `setUp`

Occurrences: 1

Context: ... WhisperProcessorTest(unittest.TestCase):     def setUp(self):         self.checkpoint = "openai/whisper-...

[View in documentation](test_processing_whisper.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...ions and # limitations under the License.  import shutil import tempfile import unittest  import numpy as ...

[View in documentation](test_processing_whisper.py_docs.md)

### `sliced_sequence`

Occurrences: 9

Context: ...ap                 best_match = 0                 sliced_sequence = []                 for idx, previous_sequence i...

[View in documentation](test_processing_whisper.py_docs.md)

### `sliced_tokens`

Occurrences: 6

Context: ... last_slice != 0 else sequence[0]                 sliced_tokens = sequence[last_slice:current_slice]             ...

[View in documentation](test_processing_whisper.py_docs.md)

### `special_token`

Occurrences: 2

Context: ...     def _test_prompt_error_raised_helper(prompt, special_token):             with pytest.raises(ValueError) as e...

[View in documentation](test_processing_whisper.py_docs.md)

### `stride_left`

Occurrences: 3

Context: ... sequence = np.array(sequence)         chunk_len, stride_left, stride_right = stride         sequence = sequenc...

[View in documentation](test_processing_whisper.py_docs.md)

### `stride_right`

Occurrences: 2

Context: ...p.array(sequence)         chunk_len, stride_left, stride_right = stride         sequence = sequence.squeeze(0)  ...

[View in documentation](test_processing_whisper.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...om_pretrained(self.checkpoint, **kwargs)      def tearDown(self):         shutil.rmtree(self.tmpdirname)    ...

[View in documentation](test_processing_whisper.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...itations under the License.  import shutil import tempfile import unittest  import numpy as np import pytest...

[View in documentation](test_processing_whisper.py_docs.md)

### `test_empty_get_prompt_ids`

Occurrences: 1

Context: ...d_prompt, "<|startofprev|> Mr. Quilter")      def test_empty_get_prompt_ids(self):         processor = WhisperProcessor(token...

[View in documentation](test_processing_whisper.py_docs.md)

### `test_feature_extraction_whisper`

Occurrences: 1

Context: ...cepiece, require_torch, require_torchaudio  from .test_feature_extraction_whisper import floats_list   if is_speech_available():   ...

[View in documentation](test_processing_whisper.py_docs.md)

### `test_feature_extractor`

Occurrences: 1

Context: ...ture_extractor, WhisperFeatureExtractor)      def test_feature_extractor(self):         feature_extractor = self.get_featu...

[View in documentation](test_processing_whisper.py_docs.md)

### `test_find_longest_common_subsequence_old`

Occurrences: 1

Context: ...t <|zh|> test <|transcribe|>", "<|zh|>")      def test_find_longest_common_subsequence_old(self):         """Test using the old processing f...

[View in documentation](test_processing_whisper.py_docs.md)

### `test_get_decoder_prompt_ids`

Occurrences: 1

Context: ...istEqual(decoded_tok, decoded_processor)      def test_get_decoder_prompt_ids(self):         feature_extractor = self.get_featu...

[View in documentation](test_processing_whisper.py_docs.md)

### `test_get_prompt_ids`

Occurrences: 1

Context: ...ds in forced_decoder_ids], expected_ids)      def test_get_prompt_ids(self):         processor = WhisperProcessor(token...

[View in documentation](test_processing_whisper.py_docs.md)

### `test_get_prompt_ids_with_special_tokens`

Occurrences: 1

Context: ...qual(decoded_prompt, "<|startofprev|> ")      def test_get_prompt_ids_with_special_tokens(self):         processor = WhisperProcessor(token...

[View in documentation](test_processing_whisper.py_docs.md)

### `test_save_load_pretrained_additional_features`

Occurrences: 1

Context: ...ture_extractor, WhisperFeatureExtractor)      def test_save_load_pretrained_additional_features(self):         processor = WhisperProcessor(token...

[View in documentation](test_processing_whisper.py_docs.md)

### `test_save_load_pretrained_default`

Occurrences: 1

Context: ...:         shutil.rmtree(self.tmpdirname)      def test_save_load_pretrained_default(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_processing_whisper.py_docs.md)

### `test_tokenizer`

Occurrences: 1

Context: ... input_processor[key].sum(), delta=1e-2)      def test_tokenizer(self):         feature_extractor = self.get_featu...

[View in documentation](test_processing_whisper.py_docs.md)

### `test_tokenizer_decode`

Occurrences: 1

Context: ...ncoded_tok[key], encoded_processor[key])      def test_tokenizer_decode(self):         feature_extractor = self.get_featu...

[View in documentation](test_processing_whisper.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...enizerFast, is_speech_available from transformers.testing_utils import require_sentencepiece, require_torch, requ...

[View in documentation](test_processing_whisper.py_docs.md)

### `time_precision`

Occurrences: 3

Context: ...tion of the token to time ratio : ~0.2seconds     time_precision = feature_extractor.chunk_length / max_source_pos...

[View in documentation](test_processing_whisper.py_docs.md)

### `timestamp_begin`

Occurrences: 8

Context: ... """     # index of the first timestamp token     timestamp_begin = tokenizer.convert_tokens_to_ids("<|notimestamps...

[View in documentation](test_processing_whisper.py_docs.md)

### `timestamp_tokens`

Occurrences: 10

Context: ...         sequence = sequence[begin_idx:]          timestamp_tokens = sequence >= timestamp_begin         if seq_idx ...

[View in documentation](test_processing_whisper.py_docs.md)

### `to_json_string`

Occurrences: 4

Context: ...     self.assertEqual(processor.feature_extractor.to_json_string(), feature_extractor.to_json_string())         se...

[View in documentation](test_processing_whisper.py_docs.md)

### `tokenizer_add_kwargs`

Occurrences: 2

Context: ...ocessor.save_pretrained(self.tmpdirname)          tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token...

[View in documentation](test_processing_whisper.py_docs.md)

### `transformers`

Occurrences: 3

Context: ... unittest  import numpy as np import pytest  from transformers import WhisperTokenizer, WhisperTokenizerFast, is...

[View in documentation](test_processing_whisper.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...r, WhisperTokenizerFast, is_speech_available from transformers.testing_utils import require_sentencepiece, require_torch, requ...

[View in documentation](test_processing_whisper.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...he License.  import shutil import tempfile import unittest  import numpy as np import pytest  from transform...

[View in documentation](test_processing_whisper.py_docs.md)

