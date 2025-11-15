# Keywords: test_feature_extraction_gemma3n.py

**File**: `tests/models/gemma3n/test_feature_extraction_gemma3n.py`
**Keywords extracted**: 109

---

## Keyword Index

### `Gemma3nAudioFeatureExtractionTest`

Occurrences: 1

Context: ...eech_inputs]         return speech_inputs   class Gemma3nAudioFeatureExtractionTest(SequenceFeatureExtractionTestMixin, unittest.Test...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `Gemma3nAudioFeatureExtractionTester`

Occurrences: 2

Context: ...(rng.random() * scale)      return values   class Gemma3nAudioFeatureExtractionTester:     def __init__(         self,         parent, ...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `Gemma3nAudioFeatureExtractor`

Occurrences: 2

Context: ...eterized  from transformers.models.gemma3n import Gemma3nAudioFeatureExtractor from transformers.testing_utils import (     chec...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `Sequence`

Occurrences: 3

Context: ...pfile import unittest from collections.abc import Sequence  import numpy as np from parameterized import par...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `SequenceFeatureExtractionTestMixin`

Occurrences: 2

Context: ......test_sequence_feature_extraction_common import SequenceFeatureExtractionTestMixin   if is_torch_available():     pass  global_rng =...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `TemporaryDirectory`

Occurrences: 3

Context: ...(**self.feat_extract_dict)          with tempfile.TemporaryDirectory() as tmpdirname:             saved_file = feat_ex...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...Test(SequenceFeatureExtractionTestMixin, unittest.TestCase):     feature_extraction_class = Gemma3nAudioFeat...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...lass Gemma3nAudioFeatureExtractionTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `_flatten`

Occurrences: 1

Context: ..., equal_length=False, numpify=False):         def _flatten(list_of_lists):             return list(itertools...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `assert_allclose`

Occurrences: 1

Context: ...n_tensors="np").input_features         np.testing.assert_allclose(input_features, expected_input_features)      def...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `audio_input`

Occurrences: 4

Context: ...act_dict())         np_audio_inputs = [np.asarray(audio_input) for audio_input in audio_inputs]          input_...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `audio_inputs`

Occurrences: 4

Context: ...], True),         ]     )     def test_call(self, audio_inputs, test_truncation=False):         feature_extracto...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `audio_inputs_truncated`

Occurrences: 3

Context: ...l=1e-3))          if test_truncation:             audio_inputs_truncated = [x[:MAX_LENGTH_FOR_TESTING] for x in audio_inpu...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=7,         min_seq_length=400,         max_seq_le...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `check_json_file_has_correct_format`

Occurrences: 3

Context: ...ctor from transformers.testing_utils import (     check_json_file_has_correct_format,     require_torch, ) from transformers.utils.imp...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...mport random import tempfile import unittest from collections.abc import Sequence  import numpy as np from paramete...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `dict_dither`

Occurrences: 4

Context: ...)         dict_no_dither["dither"] = 0.0          dict_dither = self.feat_extract_tester.prepare_feat_extract_d...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `dict_first`

Occurrences: 4

Context: ...action_class.from_pretrained(tmpdirname)          dict_first = feat_extract_first.to_dict()         dict_secon...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `dict_no_dither`

Occurrences: 4

Context: ...e dithering are similar, but not the same         dict_no_dither = self.feat_extract_tester.prepare_feat_extract_d...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `dict_second`

Occurrences: 4

Context: ...dict_first = feat_extract_first.to_dict()         dict_second = feat_extract_second.to_dict()         mel_1 = f...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `equal_length`

Occurrences: 2

Context: ...       }      def prepare_inputs_for_common(self, equal_length=False, numpify=False):         def _flatten(list_...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `expected_input_features`

Occurrences: 2

Context: ...udio, return_tensors="np").input_features         expected_input_features = feature_extractor([np_audio], return_tensors="n...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `expected_num_frames`

Occurrences: 3

Context: ...d to. we use that to calculate num_frames         expected_num_frames = (480_000 - feature_extractor.frame_length) // (...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `feat_extract`

Occurrences: 1

Context: ...       json_file_path = os.path.join(tmpdirname, "feat_extract.json")             feat_extract_first.to_json_fil...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `feat_extract_dict`

Occurrences: 5

Context: ...ract_first = self.feature_extraction_class(**self.feat_extract_dict)          with tempfile.TemporaryDirectory() as t...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `feat_extract_first`

Occurrences: 11

Context: ...t_extract_from_and_save_pretrained(self):         feat_extract_first = self.feature_extraction_class(**self.feat_extra...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `feat_extract_second`

Occurrences: 8

Context: ...n_file_has_correct_format(saved_file)             feat_extract_second = self.feature_extraction_class.from_pretrained(t...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `feat_extract_tester`

Occurrences: 6

Context: ...atureExtractor      def setUp(self):         self.feat_extract_tester = Gemma3nAudioFeatureExtractionTester(self)      ...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `feature_extraction_class`

Occurrences: 13

Context: ...atureExtractionTestMixin, unittest.TestCase):     feature_extraction_class = Gemma3nAudioFeatureExtractor      def setUp(sel...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `feature_extractor`

Occurrences: 17

Context: ...lf, audio_inputs, test_truncation=False):         feature_extractor = self.feature_extraction_class(**self.feat_extra...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `feature_extractor_dither`

Occurrences: 2

Context: ...eature_extraction_class(**dict_no_dither)         feature_extractor_dither = self.feature_extraction_class(**dict_dither)   ...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `feature_extractor_no_dither`

Occurrences: 2

Context: ...her["dither"] = 0.00003  # approx. 1/32k          feature_extractor_no_dither = self.feature_extraction_class(**dict_no_dither)...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `feature_size`

Occurrences: 11

Context: ..._length=400,         max_seq_length=2000,         feature_size: int = 128,         sampling_rate: int = 16_000, ...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `fft_overdrive`

Occurrences: 5

Context: ...     preemphasis_htk_flavor: bool = True,         fft_overdrive: bool = True,         dither: float = 0.0,       ...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `floats_list`

Occurrences: 8

Context: ...ndom.Random()  MAX_LENGTH_FOR_TESTING = 512   def floats_list(shape, scale=1.0, rng=None):     """Creates a ran...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `frame_length`

Occurrences: 3

Context: ...mask: bool = False,         # ignore hop_length / frame_length for now, as ms -> length conversion causes issues...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `frame_length_ms`

Occurrences: 3

Context: ... causes issues with serialization tests         # frame_length_ms: float = 32.0,         # hop_length: float = 10.0...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...at_extract_second = self.feature_extraction_class.from_json_file(json_file_path)          dict_first = feat_extrac...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...at_extract_second = self.feature_extraction_class.from_pretrained(tmpdirname)          dict_first = feat_extract_fi...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `global_rng`

Occurrences: 2

Context: ...ionTestMixin   if is_torch_available():     pass  global_rng = random.Random()  MAX_LENGTH_FOR_TESTING = 512  ...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `hop_length`

Occurrences: 6

Context: ...rn_attention_mask: bool = False,         # ignore hop_length / frame_length for now, as ms -> length conversio...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...mat,     require_torch, ) from transformers.utils.import_utils import is_torch_available  from ...test_sequence_...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `input_features`

Occurrences: 23

Context: ..._input) for audio_input in audio_inputs]          input_features = feature_extractor(np_audio_inputs, padding="max...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `input_features_dither`

Occurrences: 2

Context: ..."sampling_rate"]         ).input_features         input_features_dither = feature_extractor_dither(             np_speech...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `input_features_mask`

Occurrences: 2

Context: ...rs/issues/39911         # Test input_features and input_features_mask have consistent shape         np.random.seed(42) ...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `input_features_no_dither`

Occurrences: 2

Context: ...peech_inputs]          # compute features         input_features_no_dither = feature_extractor_no_dither(             np_spe...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `input_scale_factor`

Occurrences: 5

Context: ...bool = True,         dither: float = 0.0,         input_scale_factor: float = 1.0,         mel_floor: float = 1e-5,   ...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ch, ) from transformers.utils.import_utils import is_torch_available  from ...test_sequence_feature_extraction_common ...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `itertools`

Occurrences: 2

Context: ...ons and # limitations under the License.   import itertools import os import random import tempfile import un...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `json_file_path`

Occurrences: 3

Context: ...e.TemporaryDirectory() as tmpdirname:             json_file_path = os.path.join(tmpdirname, "feat_extract.json")  ...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `list_of_lists`

Occurrences: 2

Context: ...ength=False, numpify=False):         def _flatten(list_of_lists):             return list(itertools.chain(*list_o...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `max_frequency`

Occurrences: 5

Context: ....0,         min_frequency: float = 125.0,         max_frequency: float = 7600.0,         preemphasis: float = 0.9...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `max_length`

Occurrences: 4

Context: ...res = feature_extractor(np_audio_inputs, padding="max_length", return_tensors="np").input_features         sel...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `max_seq_length`

Occurrences: 6

Context: ...batch_size=7,         min_seq_length=400,         max_seq_length=2000,         feature_size: int = 128,         sa...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `mel_filters`

Occurrences: 6

Context: ...cond.to_dict()         mel_1 = feat_extract_first.mel_filters         mel_2 = feat_extract_second.mel_filters  ...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `mel_floor`

Occurrences: 5

Context: ...         input_scale_factor: float = 1.0,         mel_floor: float = 1e-5,         per_bin_mean: Sequence[flo...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `min_frequency`

Occurrences: 5

Context: ...32.0,         # hop_length: float = 10.0,         min_frequency: float = 125.0,         max_frequency: float = 76...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `min_seq_length`

Occurrences: 5

Context: ...lf,         parent,         batch_size=7,         min_seq_length=400,         max_seq_length=2000,         feature...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `mm_data`

Occurrences: 2

Context: ...           audio = np.random.randn(i)             mm_data = {                 "raw_speech": [audio],       ...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `n_mels`

Occurrences: 1

Context: ...nput_features.shape should be (batch, num_frames, n_mels) ~= (batch, num_frames, feature_size)         # 4...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `np_audio`

Occurrences: 3

Context: ...tract_tester.prepare_feat_extract_dict())         np_audio = floats_list((1, 800))[0]         input_features...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `np_audio_inputs`

Occurrences: 3

Context: ...tract_tester.prepare_feat_extract_dict())         np_audio_inputs = [np.asarray(audio_input) for audio_input in aud...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `np_audio_inputs_truncated`

Occurrences: 2

Context: ...H_FOR_TESTING] for x in audio_inputs]             np_audio_inputs_truncated = [np.asarray(audio_input) for audio_input in aud...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `np_processed`

Occurrences: 2

Context: ...[py_speech_inputs, np_speech_inputs]:             np_processed = feature_extractor.pad([{"input_features": input...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `np_speech_inputs`

Occurrences: 6

Context: ...1, x))[0] for x in range(800, 1400, 200)]         np_speech_inputs = [np.asarray(speech_input) for speech_input in s...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `num_frames`

Occurrences: 3

Context: ...         # input_features.shape should be (batch, num_frames, n_mels) ~= (batch, num_frames, feature_size)    ...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...test from collections.abc import Sequence  import numpy as np from parameterized import parameterized  fr...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `padding_value`

Occurrences: 5

Context: ...128,         sampling_rate: int = 16_000,         padding_value: float = 0.0,         return_attention_mask: bool...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ...ions.abc import Sequence  import numpy as np from parameterized import parameterized  from transformers.models.ge...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `per_bin_mean`

Occurrences: 5

Context: ...t = 1.0,         mel_floor: float = 1e-5,         per_bin_mean: Sequence[float] | None = None,         per_bin_s...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `per_bin_stddev`

Occurrences: 5

Context: ..._bin_mean: Sequence[float] | None = None,         per_bin_stddev: Sequence[float] | None = None,     ):         se...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `preemphasis_htk_flavor`

Occurrences: 5

Context: ...600.0,         preemphasis: float = 0.97,         preemphasis_htk_flavor: bool = True,         fft_overdrive: bool = True,...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `prepare_feat_extract_dict`

Occurrences: 6

Context: ...    self.per_bin_stddev = per_bin_stddev      def prepare_feat_extract_dict(self):         return {             "feature_size...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `prepare_inputs_for_common`

Occurrences: 1

Context: ..._stddev": self.per_bin_stddev,         }      def prepare_inputs_for_common(self, equal_length=False, numpify=False):        ...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `pt_processed`

Occurrences: 2

Context: ...d.input_features.dtype == np.float32)             pt_processed = feature_extractor.pad([{"input_features": input...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `py_speech_inputs`

Occurrences: 2

Context: ...p.random.rand(100, 32).astype(np.float64)         py_speech_inputs = np_speech_inputs.tolist()          for inputs i...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `random`

Occurrences: 8

Context: ... the License.   import itertools import os import random import tempfile import unittest from collections....

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `raw_speech`

Occurrences: 1

Context: ...randn(i)             mm_data = {                 "raw_speech": [audio],                 "sampling_rate": 16000...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...ort (     check_json_file_has_correct_format,     require_torch, ) from transformers.utils.import_utils import is...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `return_attention_mask`

Occurrences: 5

Context: ..._000,         padding_value: float = 0.0,         return_attention_mask: bool = False,         # ignore hop_length / fram...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `return_tensors`

Occurrences: 12

Context: ..._extractor(np_audio_inputs, padding="max_length", return_tensors="np").input_features         self.assertTrue(inpu...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `sampling_rate`

Occurrences: 10

Context: ...th=2000,         feature_size: int = 128,         sampling_rate: int = 16_000,         padding_value: float = 0.0...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...name:             saved_file = feat_extract_first.save_pretrained(tmpdirname)[0]             check_json_file_has_co...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `saved_file`

Occurrences: 4

Context: ...e.TemporaryDirectory() as tmpdirname:             saved_file = feat_extract_first.save_pretrained(tmpdirname)[...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `seq_length_diff`

Occurrences: 2

Context: ...self.max_seq_length = max_seq_length         self.seq_length_diff = (self.max_seq_length - self.min_seq_length) // ...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...ion_class = Gemma3nAudioFeatureExtractor      def setUp(self):         self.feat_extract_tester = Gemma3n...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `speech_input`

Occurrences: 2

Context: ...400, 200)]         np_speech_inputs = [np.asarray(speech_input) for speech_input in speech_inputs]          # co...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `speech_inputs`

Occurrences: 7

Context: ..._of_lists))          if equal_length:             speech_inputs = [floats_list((self.max_seq_length, self.feature...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...  import itertools import os import random import tempfile import unittest from collections.abc import Seque...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `test_audio_features_attn_mask_consistent`

Occurrences: 1

Context: ...input_features, expected_input_features)      def test_audio_features_attn_mask_consistent(self):         # regression test for https://gith...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `test_call`

Occurrences: 1

Context: ...ING + 500), 200)], True),         ]     )     def test_call(self, audio_inputs, test_truncation=False):      ...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `test_call_unbatched`

Occurrences: 1

Context: ...lclose(enc_seq_1, enc_seq_2, atol=1e-3))      def test_call_unbatched(self):         feature_extractor = self.feature_e...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `test_dither`

Occurrences: 1

Context: ...  assert out.shape[:2] == mask.shape[:2]      def test_dither(self):         np.random.seed(42)  # seed the dit...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `test_double_precision_pad`

Occurrences: 1

Context: ...bs(diff).max() < 8e-1      @require_torch     def test_double_precision_pad(self):         import torch          feature_extr...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `test_feat_extract_from_and_save_pretrained`

Occurrences: 1

Context: ...emma3nAudioFeatureExtractionTester(self)      def test_feat_extract_from_and_save_pretrained(self):         feat_extract_first = self.feature_...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `test_feat_extract_from_pretrained_kwargs`

Occurrences: 1

Context: ...elf.assertEqual(dict_first, dict_second)      def test_feat_extract_from_pretrained_kwargs(self):         feat_extract_first = self.feature_...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `test_feat_extract_to_json_file`

Occurrences: 1

Context: ...elf.assertEqual(dict_first, dict_second)      def test_feat_extract_to_json_file(self):         feat_extract_first = self.feature_...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `test_sequence_feature_extraction_common`

Occurrences: 1

Context: ...s.import_utils import is_torch_available  from ...test_sequence_feature_extraction_common import SequenceFeatureExtractionTestMixin   if is...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `test_truncation`

Occurrences: 2

Context: ...    ]     )     def test_call(self, audio_inputs, test_truncation=False):         feature_extractor = self.feature_...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rt Gemma3nAudioFeatureExtractor from transformers.testing_utils import (     check_json_file_has_correct_format, ...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `to_dict`

Occurrences: 4

Context: ...dirname)          dict_first = feat_extract_first.to_dict()         dict_second = feat_extract_second.to_di...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `to_json_file`

Occurrences: 1

Context: ...eat_extract.json")             feat_extract_first.to_json_file(json_file_path)             feat_extract_second =...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `torch`

Occurrences: 2

Context: ...f test_double_precision_pad(self):         import torch          feature_extractor = self.feature_extract...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `transformers.models.gemma3n`

Occurrences: 1

Context: ... np from parameterized import parameterized  from transformers.models.gemma3n import Gemma3nAudioFeatureExtractor from transfor...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ....gemma3n import Gemma3nAudioFeatureExtractor from transformers.testing_utils import (     check_json_file_has_correct_format, ...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...ile_has_correct_format,     require_torch, ) from transformers.utils.import_utils import is_torch_available  from ...test_sequence_...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ls import os import random import tempfile import unittest from collections.abc import Sequence  import nump...

[View in documentation](test_feature_extraction_gemma3n.py_docs.md)

