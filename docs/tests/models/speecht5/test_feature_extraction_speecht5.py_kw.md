# Keywords: test_feature_extraction_speecht5.py

**File**: `tests/models/speecht5/test_feature_extraction_speecht5.py`
**Keywords extracted**: 102

---

## Keyword Index

### `BatchFeature`

Occurrences: 7

Context: ...est  import numpy as np  from transformers import BatchFeature, SpeechT5FeatureExtractor from transformers.testi...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021-2023 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `SequenceFeatureExtractionTestMixin`

Occurrences: 2

Context: ......test_sequence_feature_extraction_common import SequenceFeatureExtractionTestMixin   if is_torch_available():     import torch   glo...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `SpeechT5FeatureExtractionTest`

Occurrences: 1

Context: ...      return speech_inputs   @require_torch class SpeechT5FeatureExtractionTest(SequenceFeatureExtractionTestMixin, unittest.Test...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `SpeechT5FeatureExtractionTester`

Occurrences: 2

Context: ... scale)      return values   @require_torch class SpeechT5FeatureExtractionTester:     def __init__(         self,         parent, ...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...Test(SequenceFeatureExtractionTestMixin, unittest.TestCase):     feature_extraction_class = SpeechT5FeatureE...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ch class SpeechT5FeatureExtractionTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `_check_zero_mean_unit_variance`

Occurrences: 16

Context: ... = SpeechT5FeatureExtractionTester(self)      def _check_zero_mean_unit_variance(self, input_vector):         self.assertTrue(np.a...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `_flatten`

Occurrences: 2

Context: ..., equal_length=False, numpify=False):         def _flatten(list_of_lists):             return list(itertools...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `_load_datasamples`

Occurrences: 3

Context: ...length for x in speech_inputs]         )      def _load_datasamples(self, num_samples):         from datasets import ...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...t_values.shape, (1, 93680))         torch.testing.assert_close(input_values[0, :30], EXPECTED_INPUT_VALUES, rtol...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ...est", return_tensors="np")         self.assertIn("attention_mask", processed)         self.assertListEqual(list(pr...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `audio_target`

Occurrences: 2

Context: ...ure size         input_values = feature_extractor(audio_target=np_speech_inputs, padding=True, return_tensors="n...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `batch_encode_plus`

Occurrences: 2

Context: ...    # Tests that all call wrap to encode_plus and batch_encode_plus         feat_extract = self.feature_extraction_cl...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `batch_features_input`

Occurrences: 10

Context: ..._name: speech_inputs}, tensor_type="np")          batch_features_input = processed_features[input_name]          if len(...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `batch_idx`

Occurrences: 1

Context: ...        rng = global_rng      values = []     for batch_idx in range(shape[0]):         values.append([])    ...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...f __init__(         self,         parent,         batch_size=7,         min_seq_length=400,         max_seq_le...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...load_datasamples(self, num_samples):         from datasets import load_dataset          ds = load_dataset("h...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `do_normalize`

Occurrences: 5

Context: ...g_value=0.0,         sampling_rate=16000,         do_normalize=True,         num_mel_bins=80,         hop_length...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `do_not_pad`

Occurrences: 2

Context: ...)]          paddings = ["longest", "max_length", "do_not_pad"]         max_lengths = [None, 1600, None]       ...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `encode_plus`

Occurrences: 2

Context: ...call(self):         # Tests that all call wrap to encode_plus and batch_encode_plus         feat_extract = self...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `equal_length`

Occurrences: 6

Context: ...       }      def prepare_inputs_for_common(self, equal_length=False, numpify=False):         def _flatten(list_...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `feat_dict`

Occurrences: 6

Context: ...    def test_attention_mask_target(self):         feat_dict = self.feat_extract_dict         feat_dict["retur...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `feat_extract`

Occurrences: 34

Context: ...wrap to encode_plus and batch_encode_plus         feat_extract = self.feature_extraction_class(**self.feat_extra...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `feat_extract_dict`

Occurrences: 5

Context: ...at_extract = self.feature_extraction_class(**self.feat_extract_dict)         input_name = feat_extract.model_input_na...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `feat_extract_tester`

Occurrences: 18

Context: ...atureExtractor      def setUp(self):         self.feat_extract_tester = SpeechT5FeatureExtractionTester(self)      def ...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `feature_extraction_class`

Occurrences: 13

Context: ...atureExtractionTestMixin, unittest.TestCase):     feature_extraction_class = SpeechT5FeatureExtractor      def setUp(self): ...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `feature_extractor`

Occurrences: 16

Context: ...     def test_double_precision_pad(self):         feature_extractor = self.feature_extraction_class(**self.feat_extra...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `feature_size`

Occurrences: 9

Context: ..._length=400,         max_seq_length=2000,         feature_size=1,         padding_value=0.0,         sampling_ra...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `floats_list`

Occurrences: 14

Context: ...ts.models.whisper.test_feature_extraction_whisper.floats_list def floats_list(shape, scale=1.0, rng=None, name=...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `global_rng`

Occurrences: 2

Context: ...xin   if is_torch_available():     import torch   global_rng = random.Random()   # Copied from tests.models.wh...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `hann_window`

Occurrences: 1

Context: ...=16,         win_length=64,         win_function="hann_window",         fmin=80,         fmax=7600,         mel...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `hop_length`

Occurrences: 5

Context: ..._normalize=True,         num_mel_bins=80,         hop_length=16,         win_length=64,         win_function="...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...tils import require_torch from transformers.utils.import_utils import is_torch_available  from ...test_sequence_...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `input_lengths`

Occurrences: 4

Context: ...xtract_tester.prepare_inputs_for_target()         input_lengths = [len(x) for x in speech_inputs]         input_n...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `input_name`

Occurrences: 18

Context: ...xtraction_class(**self.feat_extract_dict)         input_name = feat_extract.model_input_names[0]          proc...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `input_np`

Occurrences: 2

Context: ...ize = feat_extract.num_mel_bins  # hack!          input_np = feat_extract.pad(processed_features, padding="l...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `input_pt`

Occurrences: 2

Context: ...ongest", return_tensors="np")[input_name]         input_pt = feat_extract.pad(processed_features, padding="l...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `input_speech`

Occurrences: 4

Context: ... 2.1057e-03]         )         # fmt: on          input_speech = self._load_datasamples(1)         feature_extra...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `input_values`

Occurrences: 55

Context: ...at_extract(speech_inputs[0], return_tensors="np").input_values         encoded_sequences_2 = feat_extract(np_spe...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `input_vector`

Occurrences: 3

Context: ...lf)      def _check_zero_mean_unit_variance(self, input_vector):         self.assertTrue(np.all(np.mean(input_ve...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...torch from transformers.utils.import_utils import is_torch_available  from ...test_sequence_feature_extraction_common ...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `itertools`

Occurrences: 2

Context: ...s for the SpeechT5 feature extractors."""  import itertools import random import unittest  import numpy as np...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...t          ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         # automati...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `list_of_lists`

Occurrences: 2

Context: ...ength=False, numpify=False):         def _flatten(list_of_lists):             return list(itertools.chain(*list_o...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...(self, num_samples):         from datasets import load_dataset          ds = load_dataset("hf-internal-testing/l...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `max_length`

Occurrences: 22

Context: ...800, 1400, 200)]          paddings = ["longest", "max_length", "do_not_pad"]         max_lengths = [None, 1600...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `max_lengths`

Occurrences: 4

Context: ...= ["longest", "max_length", "do_not_pad"]         max_lengths = [None, 1600, None]         for max_length, padd...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `max_seq_length`

Occurrences: 8

Context: ...batch_size=7,         min_seq_length=400,         max_seq_length=2000,         feature_size=1,         padding_val...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `mel_floor`

Occurrences: 5

Context: ...dow",         fmin=80,         fmax=7600,         mel_floor=1e-10,         return_attention_mask=True,     ):...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `min_seq_length`

Occurrences: 6

Context: ...lf,         parent,         batch_size=7,         min_seq_length=400,         max_seq_length=2000,         feature...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `model_input_names`

Occurrences: 5

Context: ...t_extract_dict)         input_name = feat_extract.model_input_names[0]          processed_features = BatchFeature({in...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `np_processed`

Occurrences: 2

Context: ...[py_speech_inputs, np_speech_inputs]:             np_processed = feature_extractor.pad([{"input_values": inputs}...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `np_speech_inputs`

Occurrences: 12

Context: ...1, x))[0] for x in range(800, 1400, 200)]         np_speech_inputs = [np.asarray(speech_input) for speech_input in s...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `num_mel_bins`

Occurrences: 13

Context: ...ng_rate=16000,         do_normalize=True,         num_mel_bins=80,         hop_length=16,         win_length=64,...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `num_samples`

Occurrences: 2

Context: ...nputs]         )      def _load_datasamples(self, num_samples):         from datasets import load_dataset      ...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...t itertools import random import unittest  import numpy as np  from transformers import BatchFeature, Spe...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `padding_value`

Occurrences: 5

Context: ..._seq_length=2000,         feature_size=1,         padding_value=0.0,         sampling_rate=16000,         do_norm...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `prepare_feat_extract_dict`

Occurrences: 8

Context: ...n_attention_mask = return_attention_mask      def prepare_feat_extract_dict(self):         return {             "feature_size...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `prepare_inputs_for_common`

Occurrences: 1

Context: ...": self.return_attention_mask,         }      def prepare_inputs_for_common(self, equal_length=False, numpify=False):        ...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `prepare_inputs_for_target`

Occurrences: 7

Context: ...ch_inputs]          return speech_inputs      def prepare_inputs_for_target(self, equal_length=False, numpify=False):        ...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `processed_features`

Occurrences: 9

Context: ...name = feat_extract.model_input_names[0]          processed_features = BatchFeature({input_name: speech_inputs})      ...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `processed_pad`

Occurrences: 5

Context: ...ize = feat_extract.num_mel_bins  # hack!          processed_pad = feat_extract.pad(             processed, paddin...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `pt_processed`

Occurrences: 2

Context: ...sed.input_values.dtype == np.float32)             pt_processed = feature_extractor.pad([{"input_values": inputs}...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `py_speech_inputs`

Occurrences: 2

Context: ... = np.random.rand(100).astype(np.float64)         py_speech_inputs = np_speech_inputs.tolist()          for inputs i...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `random`

Occurrences: 5

Context: ...5 feature extractors."""  import itertools import random import unittest  import numpy as np  from transfo...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `require_torch`

Occurrences: 5

Context: ...eExtractor from transformers.testing_utils import require_torch from transformers.utils.import_utils import is_to...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `return_attention_mask`

Occurrences: 7

Context: ...      fmax=7600,         mel_floor=1e-10,         return_attention_mask=True,     ):         self.parent = parent        ...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `return_tensors`

Occurrences: 23

Context: ...oded_sequences_1 = feat_extract(speech_inputs[0], return_tensors="np").input_values         encoded_sequences_2 = ...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `sampling_rate`

Occurrences: 5

Context: ...eature_size=1,         padding_value=0.0,         sampling_rate=16000,         do_normalize=True,         num_mel...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `seq_length_diff`

Occurrences: 3

Context: ...self.max_seq_length = max_seq_length         self.seq_length_diff = (self.max_seq_length - self.min_seq_length) // ...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...raction_class = SpeechT5FeatureExtractor      def setUp(self):         self.feat_extract_tester = SpeechT...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `speech_input`

Occurrences: 4

Context: ...400, 200)]         np_speech_inputs = [np.asarray(speech_input) for speech_input in speech_inputs]          # Te...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `speech_inputs`

Occurrences: 49

Context: ..._of_lists))          if equal_length:             speech_inputs = floats_list((self.batch_size, self.max_seq_leng...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `speech_samples`

Occurrences: 2

Context: ...    # automatic decoding with librispeech         speech_samples = ds.sort("id")[:num_samples]["audio"]          r...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `tensor_type`

Occurrences: 2

Context: ...tures = BatchFeature({input_name: speech_inputs}, tensor_type="np")          batch_features_input = processed_f...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `test_attention_mask_target`

Occurrences: 1

Context: ...umpy().astype(np.float32).sum()) < 1e-2)      def test_attention_mask_target(self):         feat_dict = self.feat_extract_dict...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `test_attention_mask_with_truncation_target`

Occurrences: 1

Context: ...on_mask.sum(-1).tolist(), input_lengths)      def test_attention_mask_with_truncation_target(self):         feat_dict = self.feat_extract_dict...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `test_batch_feature_target`

Occurrences: 1

Context: ...lclose(enc_seq_1, enc_seq_2, atol=1e-3))      def test_batch_feature_target(self):         speech_inputs = self.feat_extract_...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `test_batch_feature_target_pt`

Occurrences: 1

Context: ...m_mel_bins)         )      @require_torch     def test_batch_feature_target_pt(self):         speech_inputs = self.feat_extract_...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `test_call`

Occurrences: 1

Context: ....var(input_vector, axis=0) - 1) < 1e-3))      def test_call(self):         # Tests that all call wrap to enco...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `test_call_target`

Occurrences: 1

Context: ...sed.input_values.dtype == torch.float32)      def test_call_target(self):         # Tests that all call wrap to enco...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `test_double_precision_pad`

Occurrences: 1

Context: ...ertTrue(input_values.shape == (3, 1200))      def test_double_precision_pad(self):         feature_extractor = self.feature_e...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `test_feature_extraction_whisper`

Occurrences: 1

Context: ...dom.Random()   # Copied from tests.models.whisper.test_feature_extraction_whisper.floats_list def floats_list(shape, scale=1.0, rng...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `test_integration`

Occurrences: 1

Context: ...urn [x["array"] for x in speech_samples]      def test_integration(self):         # fmt: off         EXPECTED_INPUT_...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `test_integration_target`

Occurrences: 1

Context: ...CTED_INPUT_VALUES, rtol=1e-6, atol=1e-6)      def test_integration_target(self):         # fmt: off         EXPECTED_INPUT_...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `test_padding_accepts_tensors_target_pt`

Occurrences: 1

Context: ...m_mel_bins)         )      @require_torch     def test_padding_accepts_tensors_target_pt(self):         feat_extract = self.feature_extrac...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `test_sequence_feature_extraction_common`

Occurrences: 1

Context: ...s.import_utils import is_torch_available  from ...test_sequence_feature_extraction_common import SequenceFeatureExtractionTestMixin   if is...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `test_zero_mean_unit_variance_normalization`

Occurrences: 1

Context: ...an_unit_variance(input_values[2][:1200])      def test_zero_mean_unit_variance_normalization(self):         feat_extract = self.feature_extrac...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `test_zero_mean_unit_variance_normalization_np`

Occurrences: 1

Context: ...lclose(enc_seq_1, enc_seq_2, atol=1e-3))      def test_zero_mean_unit_variance_normalization_np(self):         feat_extract = self.feature_extrac...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `test_zero_mean_unit_variance_normalization_trunc_np_longest`

Occurrences: 1

Context: ...zero_mean_unit_variance(input_values[2])      def test_zero_mean_unit_variance_normalization_trunc_np_longest(self):         feat_extract = self.feature_extrac...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `test_zero_mean_unit_variance_normalization_trunc_np_max_length`

Occurrences: 1

Context: ...an_unit_variance(input_values[2][:1200])      def test_zero_mean_unit_variance_normalization_trunc_np_max_length(self):         feat_extract = self.feature_extrac...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ature, SpeechT5FeatureExtractor from transformers.testing_utils import require_torch from transformers.utils.impo...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `tests.models.whisper.test_feature_extraction_whisper.floats_list`

Occurrences: 1

Context: ...ch   global_rng = random.Random()   # Copied from tests.models.whisper.test_feature_extraction_whisper.floats_list def floats_list(shape, scale=1.0, rng=None, name=...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `torch`

Occurrences: 6

Context: ...onTestMixin   if is_torch_available():     import torch   global_rng = random.Random()   # Copied from te...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `transformers`

Occurrences: 3

Context: ... random import unittest  import numpy as np  from transformers import BatchFeature, SpeechT5FeatureExtractor fro...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...mport BatchFeature, SpeechT5FeatureExtractor from transformers.testing_utils import require_torch from transformers.utils.impo...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...nsformers.testing_utils import require_torch from transformers.utils.import_utils import is_torch_available  from ...test_sequence_...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...actors."""  import itertools import random import unittest  import numpy as np  from transformers import Bat...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `win_function`

Occurrences: 5

Context: ...    hop_length=16,         win_length=64,         win_function="hann_window",         fmin=80,         fmax=7600...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

### `win_length`

Occurrences: 5

Context: ...  num_mel_bins=80,         hop_length=16,         win_length=64,         win_function="hann_window",         f...

[View in documentation](test_feature_extraction_speecht5.py_docs.md)

