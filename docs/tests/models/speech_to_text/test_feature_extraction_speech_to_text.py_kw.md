# Keywords: test_feature_extraction_speech_to_text.py

**File**: `tests/models/speech_to_text/test_feature_extraction_speech_to_text.py`
**Keywords extracted**: 107

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `SequenceFeatureExtractionTestMixin`

Occurrences: 2

Context: ......test_sequence_feature_extraction_common import SequenceFeatureExtractionTestMixin   global_rng = random.Random()   # Copied from te...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `Speech2TextFeatureExtractionTest`

Occurrences: 2

Context: ...inputs   @require_torch @require_torchaudio class Speech2TextFeatureExtractionTest(SequenceFeatureExtractionTestMixin, unittest.Test...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `Speech2TextFeatureExtractionTester`

Occurrences: 2

Context: ...values   @require_torch @require_torchaudio class Speech2TextFeatureExtractionTester:     def __init__(         self,         parent, ...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `Speech2TextFeatureExtractionWithoutTorchaudioTest`

Occurrences: 1

Context: ..._text.is_speech_available", lambda: False ) class Speech2TextFeatureExtractionWithoutTorchaudioTest(Speech2TextFeatureExtractionTest):     def test_u...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `Speech2TextFeatureExtractor`

Occurrences: 2

Context: ...est  import numpy as np  from transformers import Speech2TextFeatureExtractor from transformers.testing_utils import check_json...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...(**self.feat_extract_dict)          with tempfile.TemporaryDirectory() as tmpdirname:             saved_file = feat_ex...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...Test(SequenceFeatureExtractionTestMixin, unittest.TestCase):     feature_extraction_class = Speech2TextFeatu...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...class Speech2TextFeatureExtractionTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `_check_zero_mean_unit_variance`

Occurrences: 16

Context: ...Speech2TextFeatureExtractionTester(self)      def _check_zero_mean_unit_variance(self, input_vector):         self.assertTrue(np.a...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `_flatten`

Occurrences: 1

Context: ..., equal_length=False, numpify=False):         def _flatten(list_of_lists):             return list(itertools...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `_load_datasamples`

Occurrences: 2

Context: ...d.input_features.dtype == torch.float32)      def _load_datasamples(self, num_samples):         from datasets import ...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `attention_mask`

Occurrences: 15

Context: ...nput_features = inputs.input_features             attention_mask = inputs.attention_mask             fbank_feat_le...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `audio_utils`

Occurrences: 1

Context: ...g_audio_utils(self):         # Tests that it uses audio_utils instead of torchaudio         feat_extract = self...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `batch_encode_plus`

Occurrences: 1

Context: ...    # Tests that all call wrap to encode_plus and batch_encode_plus         feature_extractor = self.feature_extracti...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `batch_idx`

Occurrences: 1

Context: ...        rng = global_rng      values = []     for batch_idx in range(shape[0]):         values.append([])    ...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=7,         min_seq_length=400,         max_seq_le...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `check_json_file_has_correct_format`

Occurrences: 2

Context: ...eExtractor from transformers.testing_utils import check_json_file_has_correct_format, require_torch, require_torchaudio  from ...test_...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...load_datasamples(self, num_samples):         from datasets import load_dataset          ds = load_dataset("h...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `dict_dither`

Occurrences: 4

Context: ...)         dict_no_dither["dither"] = 0.0          dict_dither = self.feat_extract_tester.prepare_feat_extract_d...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `dict_first`

Occurrences: 4

Context: ...action_class.from_pretrained(tmpdirname)          dict_first = feat_extract_first.to_dict()         dict_secon...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `dict_no_dither`

Occurrences: 4

Context: ...e dithering are similar, but not the same         dict_no_dither = self.feat_extract_tester.prepare_feat_extract_d...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `dict_second`

Occurrences: 4

Context: ...dict_first = feat_extract_first.to_dict()         dict_second = feat_extract_second.to_dict()         self.asse...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `do_normalize`

Occurrences: 5

Context: ..._000,         return_attention_mask=True,         do_normalize=True,     ):         self.parent = parent        ...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `do_not_pad`

Occurrences: 2

Context: ...)]          paddings = ["longest", "max_length", "do_not_pad"]         max_lengths = [None, 16, None]         ...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `encode_plus`

Occurrences: 1

Context: ...call(self):         # Tests that all call wrap to encode_plus and batch_encode_plus         feature_extractor =...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `equal_length`

Occurrences: 2

Context: ...       }      def prepare_inputs_for_common(self, equal_length=False, numpify=False):         def _flatten(list_...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `fbank_feat_lengths`

Occurrences: 18

Context: ...ttention_mask = inputs.attention_mask             fbank_feat_lengths = [np.sum(x) for x in attention_mask]            ...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `feat_extract`

Occurrences: 4

Context: ...       json_file_path = os.path.join(tmpdirname, "feat_extract.json")             feat_extract_first.to_json_fil...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `feat_extract_dict`

Occurrences: 2

Context: ...ract_first = self.feature_extraction_class(**self.feat_extract_dict)          with tempfile.TemporaryDirectory() as t...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `feat_extract_first`

Occurrences: 6

Context: ...t_extract_from_and_save_pretrained(self):         feat_extract_first = self.feature_extraction_class(**self.feat_extra...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `feat_extract_second`

Occurrences: 4

Context: ...n_file_has_correct_format(saved_file)             feat_extract_second = self.feature_extraction_class.from_pretrained(t...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `feat_extract_tester`

Occurrences: 11

Context: ...atureExtractor      def setUp(self):         self.feat_extract_tester = Speech2TextFeatureExtractionTester(self)      d...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `feature_extraction_class`

Occurrences: 15

Context: ...atureExtractionTestMixin, unittest.TestCase):     feature_extraction_class = Speech2TextFeatureExtractor      def setUp(self...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `feature_extraction_speech_to_text`

Occurrences: 2

Context: ...ck.patch(     "transformers.models.speech_to_text.feature_extraction_speech_to_text.is_speech_available", lambda: False ) class Speec...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `feature_extractor`

Occurrences: 23

Context: ...wrap to encode_plus and batch_encode_plus         feature_extractor = self.feature_extraction_class(**self.feat_extra...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `feature_extractor_dither`

Occurrences: 2

Context: ...eature_extraction_class(**dict_no_dither)         feature_extractor_dither = self.feature_extraction_class(**dict_dither)   ...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `feature_extractor_no_dither`

Occurrences: 2

Context: ...ct()         dict_dither["dither"] = 1.0          feature_extractor_no_dither = self.feature_extraction_class(**dict_no_dither)...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `feature_size`

Occurrences: 8

Context: ..._length=400,         max_seq_length=2000,         feature_size=24,         num_mel_bins=24,         padding_valu...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `floats_list`

Occurrences: 12

Context: ...ts.models.whisper.test_feature_extraction_whisper.floats_list def floats_list(shape, scale=1.0, rng=None, name=...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...at_extract_second = self.feature_extraction_class.from_json_file(json_file_path)          dict_first = feat_extrac...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...at_extract_second = self.feature_extraction_class.from_pretrained(tmpdirname)          dict_first = feat_extract_fi...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `global_rng`

Occurrences: 2

Context: ...ommon import SequenceFeatureExtractionTestMixin   global_rng = random.Random()   # Copied from tests.models.wh...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `input_features`

Occurrences: 49

Context: ...eech_inputs]          # Test feature size         input_features = feature_extractor(np_speech_inputs, padding=Tru...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `input_features_dither`

Occurrences: 2

Context: ..."sampling_rate"]         ).input_features         input_features_dither = feature_extractor_dither(             np_speech...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `input_features_no_dither`

Occurrences: 2

Context: ...peech_inputs]          # compute features         input_features_no_dither = feature_extractor_no_dither(             np_spe...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `input_speech`

Occurrences: 2

Context: ...3, -1.4625,         ])         # fmt: on          input_speech = self._load_datasamples(1)         feature_extra...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `input_vector`

Occurrences: 3

Context: ...lf)      def _check_zero_mean_unit_variance(self, input_vector):         self.assertTrue(np.all(np.mean(input_ve...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `is_speech_available`

Occurrences: 3

Context: ....speech_to_text.feature_extraction_speech_to_text.is_speech_available", lambda: False ) class Speech2TextFeatureExtract...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `itertools`

Occurrences: 2

Context: ...ons and # limitations under the License.   import itertools import os import random import tempfile import un...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `json_file_path`

Occurrences: 3

Context: ...e.TemporaryDirectory() as tmpdirname:             json_file_path = os.path.join(tmpdirname, "feat_extract.json")  ...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...t          ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         # automati...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `list_of_lists`

Occurrences: 2

Context: ...ength=False, numpify=False):         def _flatten(list_of_lists):             return list(itertools.chain(*list_o...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...(self, num_samples):         from datasets import load_dataset          ds = load_dataset("hf-internal-testing/l...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `max_length`

Occurrences: 16

Context: ...800, 1400, 200)]          paddings = ["longest", "max_length", "do_not_pad"]         max_lengths = [None, 16, ...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `max_lengths`

Occurrences: 4

Context: ...= ["longest", "max_length", "do_not_pad"]         max_lengths = [None, 16, None]         for max_length, paddin...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `max_seq_length`

Occurrences: 6

Context: ...batch_size=7,         min_seq_length=400,         max_seq_length=2000,         feature_size=24,         num_mel_bi...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `mel_filters`

Occurrences: 1

Context: ...))         self.assertTrue(hasattr(feat_extract, "mel_filters"))          from transformers.models.speech_to_te...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `min_seq_length`

Occurrences: 5

Context: ...lf,         parent,         batch_size=7,         min_seq_length=400,         max_seq_length=2000,         feature...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `np_processed`

Occurrences: 2

Context: ...[py_speech_inputs, np_speech_inputs]:             np_processed = feature_extractor.pad([{"input_features": input...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `np_speech_inputs`

Occurrences: 12

Context: ...1, x))[0] for x in range(800, 1400, 200)]         np_speech_inputs = [np.asarray(speech_input) for speech_input in s...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `num_mel_bins`

Occurrences: 5

Context: ...seq_length=2000,         feature_size=24,         num_mel_bins=24,         padding_value=0.0,         sampling_r...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `num_samples`

Occurrences: 2

Context: ...= torch.float32)      def _load_datasamples(self, num_samples):         from datasets import load_dataset      ...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...rt random import tempfile import unittest  import numpy as np  from transformers import Speech2TextFeatur...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `padding_value`

Occurrences: 5

Context: ...feature_size=24,         num_mel_bins=24,         padding_value=0.0,         sampling_rate=16_000,         return...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `prepare_feat_extract_dict`

Occurrences: 11

Context: ...        self.do_normalize = do_normalize      def prepare_feat_extract_dict(self):         return {             "feature_size...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `prepare_inputs_for_common`

Occurrences: 1

Context: ...normalize": self.do_normalize,         }      def prepare_inputs_for_common(self, equal_length=False, numpify=False):        ...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `pt_processed`

Occurrences: 2

Context: ...d.input_features.dtype == np.float32)             pt_processed = feature_extractor.pad([{"input_features": input...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `py_speech_inputs`

Occurrences: 2

Context: ...p.random.rand(100, 32).astype(np.float64)         py_speech_inputs = np_speech_inputs.tolist()          for inputs i...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `random`

Occurrences: 6

Context: ... the License.   import itertools import os import random import tempfile import unittest  import numpy as ...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ..._utils import check_json_file_has_correct_format, require_torch, require_torchaudio  from ...test_sequence_featur...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `require_torchaudio`

Occurrences: 3

Context: ...heck_json_file_has_correct_format, require_torch, require_torchaudio  from ...test_sequence_feature_extraction_common ...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `return_attention_mask`

Occurrences: 10

Context: ..._value=0.0,         sampling_rate=16_000,         return_attention_mask=True,         do_normalize=True,     ):         s...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `return_tensors`

Occurrences: 16

Context: ...feature_extractor(np_speech_inputs, padding=True, return_tensors="np").input_features         self.assertTrue(inpu...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `sampling_rate`

Occurrences: 9

Context: ...m_mel_bins=24,         padding_value=0.0,         sampling_rate=16_000,         return_attention_mask=True,      ...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...name:             saved_file = feat_extract_first.save_pretrained(tmpdirname)[0]             check_json_file_has_co...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `saved_file`

Occurrences: 2

Context: ...e.TemporaryDirectory() as tmpdirname:             saved_file = feat_extract_first.save_pretrained(tmpdirname)[...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `seq_length_diff`

Occurrences: 2

Context: ...self.max_seq_length = max_seq_length         self.seq_length_diff = (self.max_seq_length - self.min_seq_length) // ...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...tion_class = Speech2TextFeatureExtractor      def setUp(self):         self.feat_extract_tester = Speech2...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `speech_input`

Occurrences: 4

Context: ...400, 200)]         np_speech_inputs = [np.asarray(speech_input) for speech_input in speech_inputs]          # Te...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `speech_inputs`

Occurrences: 24

Context: ..._of_lists))          if equal_length:             speech_inputs = [floats_list((self.max_seq_length, self.feature...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `speech_samples`

Occurrences: 2

Context: ...    # automatic decoding with librispeech         speech_samples = ds.sort("id")[:num_samples]["audio"]          r...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `speech_to_text`

Occurrences: 2

Context: ...ch @unittest.mock.patch(     "transformers.models.speech_to_text.feature_extraction_speech_to_text.is_speech_avail...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...  import itertools import os import random import tempfile import unittest  import numpy as np  from transfo...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `test_call`

Occurrences: 1

Context: ....var(input_vector, axis=0) - 1) < 1e-3))      def test_call(self):         # Tests that all call wrap to enco...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `test_cepstral_mean_and_variance_normalization`

Occurrences: 1

Context: ...f.assertTrue(np.abs(diff).max() <= 5e-2)      def test_cepstral_mean_and_variance_normalization(self):         feature_extractor = self.feature_e...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `test_cepstral_mean_and_variance_normalization_np`

Occurrences: 1

Context: ...ut_features[2][: fbank_feat_lengths[2]])      def test_cepstral_mean_and_variance_normalization_np(self):         feature_extractor = self.feature_e...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `test_cepstral_mean_and_variance_normalization_trunc_longest`

Occurrences: 1

Context: ...ro_mean_unit_variance(input_features[2])      def test_cepstral_mean_and_variance_normalization_trunc_longest(self):         feature_extractor = self.feature_e...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `test_cepstral_mean_and_variance_normalization_trunc_max_length`

Occurrences: 1

Context: ...ut_features[2][: fbank_feat_lengths[2]])      def test_cepstral_mean_and_variance_normalization_trunc_max_length(self):         feature_extractor = self.feature_e...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `test_dither`

Occurrences: 1

Context: ...lclose(enc_seq_1, enc_seq_2, atol=1e-3))      def test_dither(self):         np.random.seed(42)  # seed the dit...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `test_double_precision_pad`

Occurrences: 1

Context: ...tEqual(input_features.shape, (3, 6, 24))      def test_double_precision_pad(self):         import torch          feature_extr...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `test_feat_extract_from_and_save_pretrained`

Occurrences: 1

Context: ...atures[0, 0, :30], expected, atol=1e-4))      def test_feat_extract_from_and_save_pretrained(self):         feat_extract_first = self.feature_...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `test_feat_extract_to_json_file`

Occurrences: 1

Context: ...assertDictEqual(dict_first, dict_second)      def test_feat_extract_to_json_file(self):         feat_extract_first = self.feature_...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `test_feature_extraction_whisper`

Occurrences: 1

Context: ...dom.Random()   # Copied from tests.models.whisper.test_feature_extraction_whisper.floats_list def floats_list(shape, scale=1.0, rng...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `test_integration`

Occurrences: 1

Context: ...urn [x["array"] for x in speech_samples]      def test_integration(self):         # fmt: off         expected = np.a...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `test_sequence_feature_extraction_common`

Occurrences: 1

Context: ...ormat, require_torch, require_torchaudio  from ...test_sequence_feature_extraction_common import SequenceFeatureExtractionTestMixin   globa...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `test_using_audio_utils`

Occurrences: 1

Context: ...ioTest(Speech2TextFeatureExtractionTest):     def test_using_audio_utils(self):         # Tests that it uses audio_utils i...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ort Speech2TextFeatureExtractor from transformers.testing_utils import check_json_file_has_correct_format, requir...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `tests.models.whisper.test_feature_extraction_whisper.floats_list`

Occurrences: 1

Context: ...in   global_rng = random.Random()   # Copied from tests.models.whisper.test_feature_extraction_whisper.floats_list def floats_list(shape, scale=1.0, rng=None, name=...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `to_dict`

Occurrences: 4

Context: ...dirname)          dict_first = feat_extract_first.to_dict()         dict_second = feat_extract_second.to_di...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `to_json_file`

Occurrences: 1

Context: ...eat_extract.json")             feat_extract_first.to_json_file(json_file_path)             feat_extract_second =...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `torch`

Occurrences: 2

Context: ...f test_double_precision_pad(self):         import torch          feature_extractor = self.feature_extract...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...empfile import unittest  import numpy as np  from transformers import Speech2TextFeatureExtractor from transform...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `transformers.models.speech_to_text.feature_extraction_speech_to_text`

Occurrences: 2

Context: ...ailable @require_torch @unittest.mock.patch(     "transformers.models.speech_to_text.feature_extraction_speech_to_text.is_speech_available", lambda: False ) class Speec...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...nsformers import Speech2TextFeatureExtractor from transformers.testing_utils import check_json_file_has_correct_format, requir...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ls import os import random import tempfile import unittest  import numpy as np  from transformers import Spe...

[View in documentation](test_feature_extraction_speech_to_text.py_docs.md)

