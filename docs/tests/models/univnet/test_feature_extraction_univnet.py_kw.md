# Keywords: test_feature_extraction_univnet.py

**File**: `tests/models/univnet/test_feature_extraction_univnet.py`
**Keywords extracted**: 126

---

## Keyword Index

### `Audio`

Occurrences: 2

Context: ...unittest  import numpy as np from datasets import Audio, load_dataset  from transformers import UnivNetFe...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `SequenceFeatureExtractionTestMixin`

Occurrences: 2

Context: ......test_sequence_feature_extraction_common import SequenceFeatureExtractionTestMixin   if is_torch_available():     import torch   glo...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...(**self.feat_extract_dict)          with tempfile.TemporaryDirectory() as tmpdirname:             saved_file = feat_ex...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...Test(SequenceFeatureExtractionTestMixin, unittest.TestCase):     feature_extraction_class = UnivNetFeatureEx...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `UnivNetFeatureExtractionTest`

Occurrences: 1

Context: ...ech_inputs]          return speech_inputs   class UnivNetFeatureExtractionTest(SequenceFeatureExtractionTestMixin, unittest.Test...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `UnivNetFeatureExtractionTester`

Occurrences: 2

Context: ...(rng.random() * scale)      return values   class UnivNetFeatureExtractionTester:     def __init__(         self,         parent, ...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `UnivNetFeatureExtractor`

Occurrences: 3

Context: ...ort Audio, load_dataset  from transformers import UnivNetFeatureExtractor from transformers.testing_utils import check_json...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `WhisperFeatureExtractionTest`

Occurrences: 3

Context: ...ts.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTest.test_feat_extract_from_and_save_pretrained     de...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...s   class UnivNetFeatureExtractionTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `_flatten`

Occurrences: 2

Context: ..., equal_length=False, numpify=False):         def _flatten(list_of_lists):             return list(itertools...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `_load_datasamples`

Occurrences: 2

Context: ...d.input_features.dtype == torch.float32)      def _load_datasamples(self, num_samples):         ds = load_dataset("hf...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `assert_close`

Occurrences: 3

Context: ...= torch.tensor(2.80845642)          torch.testing.assert_close(input_features_mean, EXPECTED_MEAN, rtol=5e-5, at...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...,         }         waveforms = feature_extractor.batch_decode(**output_features)          for input_length, wav...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `batch_encode_plus`

Occurrences: 1

Context: ...    # Tests that all call wrap to encode_plus and batch_encode_plus         feature_extractor = self.feature_extracti...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `batch_idx`

Occurrences: 1

Context: ...        rng = global_rng      values = []     for batch_idx in range(shape[0]):         values.append([])    ...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...f __init__(         self,         parent,         batch_size=7,         min_seq_length=400,         max_seq_le...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `cast_column`

Occurrences: 1

Context: ...my", "clean", split="validation")         ds = ds.cast_column("audio", Audio(sampling_rate=self.feat_extract_te...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `check_json_file_has_correct_format`

Occurrences: 2

Context: ...eExtractor from transformers.testing_utils import check_json_file_has_correct_format, require_torch, slow from transformers.utils.impo...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `compression_clip_val`

Occurrences: 5

Context: ...er=False,         compression_factor=1.0,         compression_clip_val=1e-5,         normalize_min=-11.512925148010254, ...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `compression_factor`

Occurrences: 5

Context: ...    mel_floor=1e-9,         center=False,         compression_factor=1.0,         compression_clip_val=1e-5,         n...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...tempfile import unittest  import numpy as np from datasets import Audio, load_dataset  from transformers imp...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `dict_first`

Occurrences: 4

Context: ...action_class.from_pretrained(tmpdirname)          dict_first = feat_extract_first.to_dict()         dict_secon...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `dict_second`

Occurrences: 4

Context: ...dict_first = feat_extract_first.to_dict()         dict_second = feat_extract_second.to_dict()         mel_1 = f...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `do_normalize`

Occurrences: 5

Context: ...ng_rate=24000,         padding_value=0.0,         do_normalize=True,         num_mel_bins=100,         hop_lengt...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `encode_plus`

Occurrences: 1

Context: ...call(self):         # Tests that all call wrap to encode_plus and batch_encode_plus         feature_extractor =...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `equal_length`

Occurrences: 2

Context: ...       }      def prepare_inputs_for_common(self, equal_length=False, numpify=False):         def _flatten(list_...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `expand_dims`

Occurrences: 1

Context: ...d_sequences_2 = feature_extractor(             np.expand_dims(np_speech_inputs, axis=0), return_tensors="np"   ...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `feat_extract`

Occurrences: 1

Context: ...       json_file_path = os.path.join(tmpdirname, "feat_extract.json")             feat_extract_first.to_json_fil...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `feat_extract_dict`

Occurrences: 7

Context: ...ract_first = self.feature_extraction_class(**self.feat_extract_dict)          with tempfile.TemporaryDirectory() as t...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `feat_extract_first`

Occurrences: 8

Context: ...t_extract_from_and_save_pretrained(self):         feat_extract_first = self.feature_extraction_class(**self.feat_extra...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `feat_extract_second`

Occurrences: 6

Context: ...n_file_has_correct_format(saved_file)             feat_extract_second = self.feature_extraction_class.from_pretrained(t...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `feat_extract_tester`

Occurrences: 5

Context: ...atureExtractor      def setUp(self):         self.feat_extract_tester = UnivNetFeatureExtractionTester(self)      # Cop...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `feature_extraction_class`

Occurrences: 12

Context: ...atureExtractionTestMixin, unittest.TestCase):     feature_extraction_class = UnivNetFeatureExtractor      def setUp(self):  ...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `feature_extractor`

Occurrences: 38

Context: ...wrap to encode_plus and batch_encode_plus         feature_extractor = self.feature_extraction_class(**self.feat_extra...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `feature_size`

Occurrences: 8

Context: ..._length=400,         max_seq_length=2000,         feature_size=1,         sampling_rate=24000,         padding_v...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `filter_length`

Occurrences: 5

Context: ...1024,         win_function="hann_window",         filter_length=1024,         max_length_s=10,         fmin=0.0, ...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `floats_list`

Occurrences: 12

Context: ...ts.models.whisper.test_feature_extraction_whisper.floats_list def floats_list(shape, scale=1.0, rng=None, name=...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...at_extract_second = self.feature_extraction_class.from_json_file(json_file_path)          dict_first = feat_extrac...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...at_extract_second = self.feature_extraction_class.from_pretrained(tmpdirname)          dict_first = feat_extract_fi...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `global_rng`

Occurrences: 2

Context: ...xin   if is_torch_available():     import torch   global_rng = random.Random()   # Copied from tests.models.wh...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `hann_window`

Occurrences: 1

Context: ...6,         win_length=1024,         win_function="hann_window",         filter_length=1024,         max_length_...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `hop_length`

Occurrences: 6

Context: ...normalize=True,         num_mel_bins=100,         hop_length=256,         win_length=1024,         win_functio...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...rmat, require_torch, slow from transformers.utils.import_utils import is_torch_available  from ...test_sequence_...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `input_features`

Occurrences: 37

Context: ...eech_inputs]          # Test feature size         input_features = feature_extractor(             np_speech_inputs...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `input_features_mean`

Occurrences: 2

Context: ...ual(input_features.shape, (1, 548, 100))          input_features_mean = torch.mean(input_features)         input_featur...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `input_features_stddev`

Occurrences: 2

Context: ...eatures_mean = torch.mean(input_features)         input_features_stddev = torch.std(input_features)          EXPECTED_MEA...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `input_length`

Occurrences: 2

Context: ...ctor.batch_decode(**output_features)          for input_length, waveform in zip(input_lengths, waveforms):      ...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `input_lengths`

Occurrences: 4

Context: ...xtraction_class(**self.feat_extract_dict)         input_lengths = list(range(800, 1400, 200))         pad_samples...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `input_speech`

Occurrences: 2

Context: ...          ],         )         # fmt: on          input_speech, sr = self._load_datasamples(1)          feature_...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ... slow from transformers.utils.import_utils import is_torch_available  from ...test_sequence_feature_extraction_common ...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `itertools`

Occurrences: 2

Context: ...ions and # limitations under the License.  import itertools import os import random import tempfile import un...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `json_file_path`

Occurrences: 3

Context: ...e.TemporaryDirectory() as tmpdirname:             json_file_path = os.path.join(tmpdirname, "feat_extract.json")  ...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...):         ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         ds = ds.ca...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `list_of_lists`

Occurrences: 2

Context: ...ength=False, numpify=False):         def _flatten(list_of_lists):             return list(itertools.chain(*list_o...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...t  import numpy as np from datasets import Audio, load_dataset  from transformers import UnivNetFeatureExtractor...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...extractor(             np_speech_inputs, padding="max_length", max_length=1600, return_tensors="np"         )....

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `max_length_s`

Occurrences: 5

Context: ...hann_window",         filter_length=1024,         max_length_s=10,         fmin=0.0,         fmax=12000,        ...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `max_seq_length`

Occurrences: 6

Context: ...batch_size=7,         min_seq_length=400,         max_seq_length=2000,         feature_size=1,         sampling_ra...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `mel_filters`

Occurrences: 4

Context: ...cond.to_dict()         mel_1 = feat_extract_first.mel_filters         mel_2 = feat_extract_second.mel_filters  ...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `mel_floor`

Occurrences: 5

Context: ...10,         fmin=0.0,         fmax=12000,         mel_floor=1e-9,         center=False,         compression_f...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `min_seq_length`

Occurrences: 5

Context: ...lf,         parent,         batch_size=7,         min_seq_length=400,         max_seq_length=2000,         feature...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `model_in_channels`

Occurrences: 5

Context: ...        normalize_max=2.3143386840820312,         model_in_channels=64,         pad_end_length=10,     ):         sel...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `noise_features`

Occurrences: 4

Context: ... input_features = features.input_features         noise_features = features.noise_sequence          for spectrogra...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `noise_sequence`

Occurrences: 2

Context: ....input_features         noise_features = features.noise_sequence          for spectrogram, noise in zip(input_feat...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `normalize_max`

Occurrences: 5

Context: ...       normalize_min=-11.512925148010254,         normalize_max=2.3143386840820312,         model_in_channels=64,...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `normalize_min`

Occurrences: 5

Context: ...r=1.0,         compression_clip_val=1e-5,         normalize_min=-11.512925148010254,         normalize_max=2.3143...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `np_processed`

Occurrences: 2

Context: ...[py_speech_inputs, np_speech_inputs]:             np_processed = feature_extractor.pad([{"input_features": input...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `np_speech_inputs`

Occurrences: 16

Context: ...1, x))[0] for x in range(800, 1400, 200)]         np_speech_inputs = [np.asarray(speech_input) for speech_input in s...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `np_speech_inputs_truncated`

Occurrences: 2

Context: ....num_max_samples] for x in speech_inputs]         np_speech_inputs_truncated = [np.asarray(speech_input) for speech_input in s...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `num_max_samples`

Occurrences: 3

Context: ...[0]             for x in range((feature_extractor.num_max_samples - 100), (feature_extractor.num_max_samples + 500)...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `num_mel_bins`

Occurrences: 7

Context: ...ing_value=0.0,         do_normalize=True,         num_mel_bins=100,         hop_length=256,         win_length=1...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `num_samples`

Occurrences: 2

Context: ...= torch.float32)      def _load_datasamples(self, num_samples):         ds = load_dataset("hf-internal-testing/...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...rt random import tempfile import unittest  import numpy as np from datasets import Audio, load_dataset  f...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `output_features`

Occurrences: 2

Context: ...end_length * feature_extractor.hop_length         output_features = {             "waveforms": torch.tensor(floats_...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `pad_end`

Occurrences: 3

Context: ...= feature_extractor(speech_inputs, padding=False, pad_end=False).input_features         input_features2 = f...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `pad_end_length`

Occurrences: 7

Context: ...6840820312,         model_in_channels=64,         pad_end_length=10,     ):         self.parent = parent         s...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `pad_samples`

Occurrences: 2

Context: ...put_lengths = list(range(800, 1400, 200))         pad_samples = feature_extractor.pad_end_length * feature_extr...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `padding_value`

Occurrences: 5

Context: ...ture_size=1,         sampling_rate=24000,         padding_value=0.0,         do_normalize=True,         num_mel_b...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `prepare_feat_extract_dict`

Occurrences: 3

Context: ...    self.pad_end_length = pad_end_length      def prepare_feat_extract_dict(self):         return {             "feature_size...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `prepare_inputs_for_common`

Occurrences: 1

Context: ..._length": self.pad_end_length,         }      def prepare_inputs_for_common(self, equal_length=False, numpify=False):        ...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `pt_processed`

Occurrences: 2

Context: ...d.input_features.dtype == np.float32)             pt_processed = feature_extractor.pad([{"input_features": input...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `py_speech_inputs`

Occurrences: 2

Context: ...p.random.rand(100, 32).astype(np.float64)         py_speech_inputs = np_speech_inputs.tolist()          for inputs i...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `random`

Occurrences: 5

Context: ...r the License.  import itertools import os import random import tempfile import unittest  import numpy as ...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ..._utils import check_json_file_has_correct_format, require_torch, slow from transformers.utils.import_utils import...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `return_noise`

Occurrences: 2

Context: ...      features = feature_extractor(speech_inputs, return_noise=True)         input_features = features.input_fea...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `return_tensors`

Occurrences: 18

Context: ...ch_inputs, padding="max_length", max_length=1600, return_tensors="np"         ).input_features         self.assert...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `sampling_rate`

Occurrences: 9

Context: ..._seq_length=2000,         feature_size=1,         sampling_rate=24000,         padding_value=0.0,         do_norm...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...name:             saved_file = feat_extract_first.save_pretrained(tmpdirname)[0]             check_json_file_has_co...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `saved_file`

Occurrences: 2

Context: ...e.TemporaryDirectory() as tmpdirname:             saved_file = feat_extract_first.save_pretrained(tmpdirname)[...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ... # Note: we use the shape convention (batch_size, seq_len, num_mel_bins)         self.assertTrue(input_feat...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `seq_length_diff`

Occurrences: 2

Context: ...self.max_seq_length = max_seq_length         self.seq_length_diff = (self.max_seq_length - self.min_seq_length) // ...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...traction_class = UnivNetFeatureExtractor      def setUp(self):         self.feat_extract_tester = UnivNet...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `speech_input`

Occurrences: 6

Context: ...400, 200)]         np_speech_inputs = [np.asarray(speech_input) for speech_input in speech_inputs]          # Te...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `speech_inputs`

Occurrences: 26

Context: ..._of_lists))          if equal_length:             speech_inputs = floats_list((self.batch_size, self.max_seq_leng...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `speech_inputs_truncated`

Occurrences: 2

Context: ...nput) for speech_input in speech_inputs]          speech_inputs_truncated = [x[: feature_extractor.num_max_samples] for x i...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `speech_samples`

Occurrences: 3

Context: ...    # automatic decoding with librispeech         speech_samples = ds.sort("id")[:num_samples]["audio"]          r...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...  import itertools import os import random import tempfile import unittest  import numpy as np from datasets...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `test_batch_decode`

Occurrences: 1

Context: ...e[0], noise.shape[0])      @require_torch     def test_batch_decode(self):         import torch          feature_extr...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `test_batched_unbatched_consistency`

Occurrences: 1

Context: ...lclose(enc_seq_1, enc_seq_2, atol=1e-3))      def test_batched_unbatched_consistency(self):         feature_extractor = self.feature_e...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `test_call`

Occurrences: 1

Context: ...elf.assertEqual(dict_first, dict_second)      def test_call(self):         # Tests that all call wrap to enco...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `test_double_precision_pad`

Occurrences: 2

Context: ...e_extraction_whisper.WhisperFeatureExtractionTest.test_double_precision_pad     def test_double_precision_pad(self):         ...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `test_feat_extract_from_and_save_pretrained`

Occurrences: 2

Context: ...e_extraction_whisper.WhisperFeatureExtractionTest.test_feat_extract_from_and_save_pretrained     def test_feat_extract_from_and_save_pretraine...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `test_feat_extract_to_json_file`

Occurrences: 2

Context: ...e_extraction_whisper.WhisperFeatureExtractionTest.test_feat_extract_to_json_file     def test_feat_extract_to_json_file(self):    ...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `test_feature_extraction_whisper`

Occurrences: 4

Context: ...dom.Random()   # Copied from tests.models.whisper.test_feature_extraction_whisper.floats_list def floats_list(shape, scale=1.0, rng...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `test_generate_noise`

Occurrences: 1

Context: ...lclose(enc_seq_1, enc_seq_2, atol=1e-3))      def test_generate_noise(self):         feature_extractor = self.feature_e...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `test_generate_noise_and_pad_end`

Occurrences: 1

Context: ...r.pad_end_length, spectrogram2.shape[0])      def test_generate_noise_and_pad_end(self):         feature_extractor = self.feature_e...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `test_integration`

Occurrences: 1

Context: ...ch_samples]      @slow     @require_torch     def test_integration(self):         # fmt: off         EXPECTED_INPUT_...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `test_pad_end`

Occurrences: 1

Context: ...al(spectrogram.shape[0], noise.shape[0])      def test_pad_end(self):         feature_extractor = self.feature_e...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `test_sequence_feature_extraction_common`

Occurrences: 1

Context: ...s.import_utils import is_torch_available  from ...test_sequence_feature_extraction_common import SequenceFeatureExtractionTestMixin   if is...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ... import UnivNetFeatureExtractor from transformers.testing_utils import check_json_file_has_correct_format, requir...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `tests.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTest.test_double_precision_pad`

Occurrences: 1

Context: ...put_length)      @require_torch     # Copied from tests.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTest.test_double_precision_pad     def test_double_precision_pad(self):         ...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `tests.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTest.test_feat_extract_from_and_save_pretrained`

Occurrences: 1

Context: ...tFeatureExtractionTester(self)      # Copied from tests.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTest.test_feat_extract_from_and_save_pretrained     def test_feat_extract_from_and_save_pretraine...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `tests.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTest.test_feat_extract_to_json_file`

Occurrences: 1

Context: ...Equal(dict_first, dict_second)      # Copied from tests.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTest.test_feat_extract_to_json_file     def test_feat_extract_to_json_file(self):    ...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `tests.models.whisper.test_feature_extraction_whisper.floats_list`

Occurrences: 1

Context: ...ch   global_rng = random.Random()   # Copied from tests.models.whisper.test_feature_extraction_whisper.floats_list def floats_list(shape, scale=1.0, rng=None, name=...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `to_dict`

Occurrences: 4

Context: ...dirname)          dict_first = feat_extract_first.to_dict()         dict_second = feat_extract_second.to_di...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `to_json_file`

Occurrences: 1

Context: ...eat_extract.json")             feat_extract_first.to_json_file(json_file_path)             feat_extract_second =...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `torch`

Occurrences: 14

Context: ...onTestMixin   if is_torch_available():     import torch   global_rng = random.Random()   # Copied from te...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...np from datasets import Audio, load_dataset  from transformers import UnivNetFeatureExtractor from transformers....

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... transformers import UnivNetFeatureExtractor from transformers.testing_utils import check_json_file_has_correct_format, requir...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...file_has_correct_format, require_torch, slow from transformers.utils.import_utils import is_torch_available  from ...test_sequence_...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ls import os import random import tempfile import unittest  import numpy as np from datasets import Audio, l...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `waveform_lengths`

Occurrences: 1

Context: ...max(input_lengths) + pad_samples))),             "waveform_lengths": torch.tensor(input_lengths),         }         ...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `win_function`

Occurrences: 5

Context: ... hop_length=256,         win_length=1024,         win_function="hann_window",         filter_length=1024,       ...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

### `win_length`

Occurrences: 5

Context: ...num_mel_bins=100,         hop_length=256,         win_length=1024,         win_function="hann_window",        ...

[View in documentation](test_feature_extraction_univnet.py_docs.md)

