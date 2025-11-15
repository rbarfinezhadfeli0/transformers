# Keywords: test_feature_extraction_whisper.py

**File**: `tests/models/whisper/test_feature_extraction_whisper.py`
**Keywords extracted**: 106

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `SequenceFeatureExtractionTestMixin`

Occurrences: 2

Context: ......test_sequence_feature_extraction_common import SequenceFeatureExtractionTestMixin   if is_torch_available():     import torch  glob...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `TemporaryDirectory`

Occurrences: 3

Context: ...(**self.feat_extract_dict)          with tempfile.TemporaryDirectory() as tmpdirname:             saved_file = feat_ex...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...Test(SequenceFeatureExtractionTestMixin, unittest.TestCase):     feature_extraction_class = WhisperFeatureEx...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `WhisperFeatureExtractionTest`

Occurrences: 1

Context: ...eech_inputs]         return speech_inputs   class WhisperFeatureExtractionTest(SequenceFeatureExtractionTestMixin, unittest.Test...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `WhisperFeatureExtractionTester`

Occurrences: 2

Context: ...(rng.random() * scale)      return values   class WhisperFeatureExtractionTester:     def __init__(         self,         parent, ...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `WhisperFeatureExtractor`

Occurrences: 5

Context: ...ets import load_dataset  from transformers import WhisperFeatureExtractor from transformers.testing_utils import (     chec...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...s   class WhisperFeatureExtractionTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `_flatten`

Occurrences: 1

Context: ..., equal_length=False, numpify=False):         def _flatten(list_of_lists):             return list(itertools...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `_load_datasamples`

Occurrences: 5

Context: ...d.input_features.dtype == torch.float32)      def _load_datasamples(self, num_samples):         ds = load_dataset("hf...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...tures.shape, (1, 80, 3000))         torch.testing.assert_close(input_features[0, 0, :30], EXPECTED_INPUT_FEATURE...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `attention_mask`

Occurrences: 4

Context: ...               return_tensors="np",             ).attention_mask.shape[-1]             == 5         )         self...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `batch_encode_plus`

Occurrences: 1

Context: ...    # Tests that all call wrap to encode_plus and batch_encode_plus         feature_extractor = self.feature_extracti...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `batch_idx`

Occurrences: 1

Context: ...        rng = global_rng      values = []     for batch_idx in range(shape[0]):         values.append([])    ...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=7,         min_seq_length=400,         max_seq_le...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `check_json_file_has_correct_format`

Occurrences: 3

Context: ...ctor from transformers.testing_utils import (     check_json_file_has_correct_format,     require_torch,     require_torch_accelerator...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `chunk_length`

Occurrences: 5

Context: ... feature_size=10,         hop_length=160,         chunk_length=8,         padding_value=0.0,         sampling_ra...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...tempfile import unittest  import numpy as np from datasets import load_dataset  from transformers import Whi...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `dict_dither`

Occurrences: 4

Context: ...)         dict_no_dither["dither"] = 0.0          dict_dither = self.feat_extract_tester.prepare_feat_extract_d...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `dict_first`

Occurrences: 4

Context: ...action_class.from_pretrained(tmpdirname)          dict_first = feat_extract_first.to_dict()         dict_secon...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `dict_no_dither`

Occurrences: 4

Context: ...e dithering are similar, but not the same         dict_no_dither = self.feat_extract_tester.prepare_feat_extract_d...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `dict_second`

Occurrences: 4

Context: ...dict_first = feat_extract_first.to_dict()         dict_second = feat_extract_second.to_dict()         mel_1 = f...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `do_normalize`

Occurrences: 5

Context: ...000,         return_attention_mask=False,         do_normalize=True,     ):         self.parent = parent        ...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `encode_plus`

Occurrences: 1

Context: ...call(self):         # Tests that all call wrap to encode_plus and batch_encode_plus         feature_extractor =...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `equal_length`

Occurrences: 2

Context: ...       }      def prepare_inputs_for_common(self, equal_length=False, numpify=False):         def _flatten(list_...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `feat_extract`

Occurrences: 3

Context: ...       json_file_path = os.path.join(tmpdirname, "feat_extract.json")             feat_extract_first.to_json_fil...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `feat_extract_dict`

Occurrences: 4

Context: ...ract_first = self.feature_extraction_class(**self.feat_extract_dict)          with tempfile.TemporaryDirectory() as t...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `feat_extract_first`

Occurrences: 11

Context: ...t_extract_from_and_save_pretrained(self):         feat_extract_first = self.feature_extraction_class(**self.feat_extra...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `feat_extract_second`

Occurrences: 8

Context: ...n_file_has_correct_format(saved_file)             feat_extract_second = self.feature_extraction_class.from_pretrained(t...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `feat_extract_tester`

Occurrences: 7

Context: ...atureExtractor      def setUp(self):         self.feat_extract_tester = WhisperFeatureExtractionTester(self)      def t...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `feature_extraction_class`

Occurrences: 13

Context: ...atureExtractionTestMixin, unittest.TestCase):     feature_extraction_class = WhisperFeatureExtractor      def setUp(self):  ...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `feature_extraction_whisper`

Occurrences: 1

Context: ...@unittest.mock.patch("transformers.models.whisper.feature_extraction_whisper.is_torch_available", lambda: False)     def test_...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `feature_extractor`

Occurrences: 28

Context: ...wrap to encode_plus and batch_encode_plus         feature_extractor = self.feature_extraction_class(**self.feat_extra...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `feature_extractor_dither`

Occurrences: 2

Context: ...eature_extraction_class(**dict_no_dither)         feature_extractor_dither = self.feature_extraction_class(**dict_dither)   ...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `feature_extractor_no_dither`

Occurrences: 2

Context: ...her["dither"] = 0.00003  # approx. 1/32k          feature_extractor_no_dither = self.feature_extraction_class(**dict_no_dither)...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `feature_size`

Occurrences: 10

Context: ..._length=400,         max_seq_length=2000,         feature_size=10,         hop_length=160,         chunk_length=...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `floats_list`

Occurrences: 7

Context: ... import torch  global_rng = random.Random()   def floats_list(shape, scale=1.0, rng=None, name=None):     """Cr...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...at_extract_second = self.feature_extraction_class.from_json_file(json_file_path)          dict_first = feat_extrac...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...at_extract_second = self.feature_extraction_class.from_pretrained(tmpdirname)          dict_first = feat_extract_fi...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `global_rng`

Occurrences: 2

Context: ...ixin   if is_torch_available():     import torch  global_rng = random.Random()   def floats_list(shape, scale=...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `hop_length`

Occurrences: 10

Context: ...seq_length=2000,         feature_size=10,         hop_length=160,         chunk_length=8,         padding_valu...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...uire_torch_accelerator, ) from transformers.utils.import_utils import is_torch_available  from ...test_sequence_...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `input_features`

Occurrences: 31

Context: ...eech_inputs]          # Test feature size         input_features = feature_extractor(np_speech_inputs, padding="ma...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `input_features_dither`

Occurrences: 2

Context: ..."sampling_rate"]         ).input_features         input_features_dither = feature_extractor_dither(             np_speech...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `input_features_no_dither`

Occurrences: 2

Context: ...peech_inputs]          # compute features         input_features_no_dither = feature_extractor_no_dither(             np_spe...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `input_speech`

Occurrences: 6

Context: ...           ]         )         # fmt: on          input_speech = self._load_datasamples(1)         feature_extra...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...or, ) from transformers.utils.import_utils import is_torch_available  from ...test_sequence_feature_extraction_common ...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `itertools`

Occurrences: 2

Context: ...ons and # limitations under the License.   import itertools import os import random import tempfile import un...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `json_file_path`

Occurrences: 3

Context: ...e.TemporaryDirectory() as tmpdirname:             json_file_path = os.path.join(tmpdirname, "feat_extract.json")  ...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...):         ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         # automati...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `list_of_lists`

Occurrences: 2

Context: ...ength=False, numpify=False):         def _flatten(list_of_lists):             return list(itertools.chain(*list_o...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...unittest  import numpy as np from datasets import load_dataset  from transformers import WhisperFeatureExtractor...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...es = feature_extractor(np_speech_inputs, padding="max_length", return_tensors="np").input_features         sel...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `max_seq_length`

Occurrences: 6

Context: ...batch_size=7,         min_seq_length=400,         max_seq_length=2000,         feature_size=10,         hop_length...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `mel_filters`

Occurrences: 6

Context: ...cond.to_dict()         mel_1 = feat_extract_first.mel_filters         mel_2 = feat_extract_second.mel_filters  ...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `min_seq_length`

Occurrences: 5

Context: ...lf,         parent,         batch_size=7,         min_seq_length=400,         max_seq_length=2000,         feature...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `n_samples`

Occurrences: 2

Context: ...(1, x))[0] for x in range(200, (feature_extractor.n_samples + 500), 200)]         np_speech_inputs = [np.asar...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `nb_max_frames`

Occurrences: 1

Context: ...rue(input_features.shape[-1] == feature_extractor.nb_max_frames)         self.assertTrue(input_features.shape[-2]...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `np_processed`

Occurrences: 2

Context: ...[py_speech_inputs, np_speech_inputs]:             np_processed = feature_extractor.pad([{"input_features": input...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `np_speech_inputs`

Occurrences: 14

Context: ...1, x))[0] for x in range(800, 1400, 200)]         np_speech_inputs = [np.asarray(speech_input) for speech_input in s...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `np_speech_inputs_truncated`

Occurrences: 2

Context: ...ractor.n_samples] for x in speech_inputs]         np_speech_inputs_truncated = [np.asarray(speech_input) for speech_input in s...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `num_samples`

Occurrences: 2

Context: ...= torch.float32)      def _load_datasamples(self, num_samples):         ds = load_dataset("hf-internal-testing/...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...rt random import tempfile import unittest  import numpy as np from datasets import load_dataset  from tra...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `padding_value`

Occurrences: 5

Context: ...  hop_length=160,         chunk_length=8,         padding_value=0.0,         sampling_rate=4_000,         return_...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `prepare_feat_extract_dict`

Occurrences: 7

Context: ...gth         self.hop_length = hop_length      def prepare_feat_extract_dict(self):         return {             "feature_size...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `prepare_inputs_for_common`

Occurrences: 1

Context: ...normalize": self.do_normalize,         }      def prepare_inputs_for_common(self, equal_length=False, numpify=False):        ...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `pt_processed`

Occurrences: 2

Context: ...d.input_features.dtype == np.float32)             pt_processed = feature_extractor.pad([{"input_features": input...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `py_speech_inputs`

Occurrences: 2

Context: ...p.random.rand(100, 32).astype(np.float64)         py_speech_inputs = np_speech_inputs.tolist()          for inputs i...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `random`

Occurrences: 7

Context: ... the License.   import itertools import os import random import tempfile import unittest  import numpy as ...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...ort (     check_json_file_has_correct_format,     require_torch,     require_torch_accelerator, ) from transforme...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `require_torch_accelerator`

Occurrences: 3

Context: ...n_file_has_correct_format,     require_torch,     require_torch_accelerator, ) from transformers.utils.import_utils import is...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `return_attention_mask`

Occurrences: 8

Context: ...g_value=0.0,         sampling_rate=4_000,         return_attention_mask=False,         do_normalize=True,     ):         ...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `return_tensors`

Occurrences: 19

Context: ...extractor(np_speech_inputs, padding="max_length", return_tensors="np").input_features         self.assertTrue(inpu...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `sampling_rate`

Occurrences: 9

Context: ...hunk_length=8,         padding_value=0.0,         sampling_rate=4_000,         return_attention_mask=False,      ...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...name:             saved_file = feat_extract_first.save_pretrained(tmpdirname)[0]             check_json_file_has_co...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `saved_file`

Occurrences: 4

Context: ...e.TemporaryDirectory() as tmpdirname:             saved_file = feat_extract_first.save_pretrained(tmpdirname)[...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `seq_length_diff`

Occurrences: 2

Context: ...self.max_seq_length = max_seq_length         self.seq_length_diff = (self.max_seq_length - self.min_seq_length) // ...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...traction_class = WhisperFeatureExtractor      def setUp(self):         self.feat_extract_tester = Whisper...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `speech_input`

Occurrences: 8

Context: ...400, 200)]         np_speech_inputs = [np.asarray(speech_input) for speech_input in speech_inputs]          # Te...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `speech_inputs`

Occurrences: 17

Context: ..._of_lists))          if equal_length:             speech_inputs = [floats_list((self.max_seq_length, self.feature...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `speech_inputs_truncated`

Occurrences: 2

Context: ...nput) for speech_input in speech_inputs]          speech_inputs_truncated = [x[: feature_extractor.n_samples] for x in spee...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `speech_samples`

Occurrences: 2

Context: ...    # automatic decoding with librispeech         speech_samples = ds.sort("id")[:num_samples]["audio"]          r...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...  import itertools import os import random import tempfile import unittest  import numpy as np from datasets...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `test_call`

Occurrences: 1

Context: ...ue(2 * mel_1.shape[1] == mel_2.shape[1])      def test_call(self):         # Tests that all call wrap to enco...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `test_dither`

Occurrences: 1

Context: ...lclose(enc_seq_1, enc_seq_2, atol=1e-3))      def test_dither(self):         np.random.seed(42)  # seed the dit...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `test_double_precision_pad`

Occurrences: 1

Context: ...       == 4         )      @require_torch     def test_double_precision_pad(self):         import torch          feature_extr...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `test_feat_extract_from_and_save_pretrained`

Occurrences: 1

Context: ...r = WhisperFeatureExtractionTester(self)      def test_feat_extract_from_and_save_pretrained(self):         feat_extract_first = self.feature_...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `test_feat_extract_from_pretrained_kwargs`

Occurrences: 1

Context: ...elf.assertEqual(dict_first, dict_second)      def test_feat_extract_from_pretrained_kwargs(self):         feat_extract_first = self.feature_...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `test_feat_extract_to_json_file`

Occurrences: 1

Context: ...elf.assertEqual(dict_first, dict_second)      def test_feat_extract_to_json_file(self):         feat_extract_first = self.feature_...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `test_feature_shape`

Occurrences: 1

Context: ...f.assertTrue(np.abs(diff).max() <= 5e-3)      def test_feature_shape(self):         feature_extractor = self.feature_e...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `test_inputs`

Occurrences: 4

Context: ...hop_length = feature_extractor.hop_length         test_inputs = np.random.randn(16000)          self.assertTrue...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `test_numpy_integration`

Occurrences: 1

Context: ...isper.is_torch_available", lambda: False)     def test_numpy_integration(self):         # fmt: off         EXPECTED_INPUT_...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `test_sequence_feature_extraction_common`

Occurrences: 1

Context: ...s.import_utils import is_torch_available  from ...test_sequence_feature_extraction_common import SequenceFeatureExtractionTestMixin   if is...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `test_torch_integration`

Occurrences: 1

Context: ...uire_torch_accelerator     @require_torch     def test_torch_integration(self):         # fmt: off         EXPECTED_INPUT_...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `test_torch_integration_batch`

Occurrences: 1

Context: ...uire_torch_accelerator     @require_torch     def test_torch_integration_batch(self):         # fmt: off         EXPECTED_INPUT_...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `test_zero_mean_unit_variance_normalization_trunc_np_longest`

Occurrences: 1

Context: ...0], EXPECTED_INPUT_FEATURES, atol=1e-4))      def test_zero_mean_unit_variance_normalization_trunc_np_longest(self):         feat_extract = self.feature_extrac...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ... import WhisperFeatureExtractor from transformers.testing_utils import (     check_json_file_has_correct_format, ...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `to_dict`

Occurrences: 4

Context: ...dirname)          dict_first = feat_extract_first.to_dict()         dict_second = feat_extract_second.to_di...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `to_json_file`

Occurrences: 1

Context: ...eat_extract.json")             feat_extract_first.to_json_file(json_file_path)             feat_extract_second =...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `torch`

Occurrences: 8

Context: ...onTestMixin   if is_torch_available():     import torch  global_rng = random.Random()   def floats_list(s...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...mpy as np from datasets import load_dataset  from transformers import WhisperFeatureExtractor from transformers....

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... transformers import WhisperFeatureExtractor from transformers.testing_utils import (     check_json_file_has_correct_format, ...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...uire_torch,     require_torch_accelerator, ) from transformers.utils.import_utils import is_torch_available  from ...test_sequence_...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ls import os import random import tempfile import unittest  import numpy as np from datasets import load_dat...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

### `zero_mean_unit_var_norm`

Occurrences: 1

Context: ...65535] to show issue         audio = feat_extract.zero_mean_unit_var_norm([audio], attention_mask=None)[0]          self.as...

[View in documentation](test_feature_extraction_whisper.py_docs.md)

