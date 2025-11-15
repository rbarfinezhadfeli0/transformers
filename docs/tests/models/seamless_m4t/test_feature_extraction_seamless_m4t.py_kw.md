# Keywords: test_feature_extraction_seamless_m4t.py

**File**: `tests/models/seamless_m4t/test_feature_extraction_seamless_m4t.py`
**Keywords extracted**: 100

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `SeamlessM4TFeatureExtractionTest`

Occurrences: 1

Context: ...      return speech_inputs   @require_torch class SeamlessM4TFeatureExtractionTest(SequenceFeatureExtractionTestMixin, unittest.Test...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `SeamlessM4TFeatureExtractionTester`

Occurrences: 2

Context: ... scale)      return values   @require_torch class SeamlessM4TFeatureExtractionTester:     def __init__(         self,         parent, ...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `SeamlessM4TFeatureExtractor`

Occurrences: 3

Context: ...ets import load_dataset  from transformers import SeamlessM4TFeatureExtractor, is_speech_available from transformers.testing_ut...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `SequenceFeatureExtractionTestMixin`

Occurrences: 2

Context: ......test_sequence_feature_extraction_common import SequenceFeatureExtractionTestMixin   if is_torch_available():     import torch  glob...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...(**self.feat_extract_dict)          with tempfile.TemporaryDirectory() as tmpdirname:             saved_file = feat_ex...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...Test(SequenceFeatureExtractionTestMixin, unittest.TestCase):     feature_extraction_class = SeamlessM4TFeatu...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `WhisperFeatureExtractionTest`

Occurrences: 1

Context: ...ts.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTest.test_double_precision_pad     def test_double_pre...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `WhisperFeatureExtractionTester`

Occurrences: 1

Context: ...ts.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTester.prepare_inputs_for_common     def prepare_inputs_...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...class SeamlessM4TFeatureExtractionTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `_flatten`

Occurrences: 1

Context: ..., equal_length=False, numpify=False):         def _flatten(list_of_lists):             return list(itertools...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `_load_datasample`

Occurrences: 3

Context: ...d.input_features.dtype == torch.float32)      def _load_datasample(self, id):         ds = load_dataset("hf-internal...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `assert_close`

Occurrences: 4

Context: ...ensors="pt").input_features         torch.testing.assert_close(encoded_sequences_1, encoded_sequences_2, rtol=1e...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `attention_mask`

Occurrences: 13

Context: ...de)         # same as test_attention_mask         attention_mask = output.attention_mask         self.assertTrue(a...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `batch_encode_plus`

Occurrences: 2

Context: ...    # Tests that all call wrap to encode_plus and batch_encode_plus         feature_extractor = self.feature_extracti...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `batch_idx`

Occurrences: 1

Context: ...        rng = global_rng      values = []     for batch_idx in range(shape[0]):         values.append([])    ...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=7,         min_seq_length=400,         max_seq_le...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `check_json_file_has_correct_format`

Occurrences: 2

Context: ..._available from transformers.testing_utils import check_json_file_has_correct_format, require_torch from transformers.utils.import_uti...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...tempfile import unittest  import numpy as np from datasets import load_dataset  from transformers import Sea...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `dict_first`

Occurrences: 4

Context: ...action_class.from_pretrained(tmpdirname)          dict_first = feat_extract_first.to_dict()         dict_secon...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `dict_second`

Occurrences: 4

Context: ...dict_first = feat_extract_first.to_dict()         dict_second = feat_extract_second.to_dict()         self.asse...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `do_normalize`

Occurrences: 5

Context: ..._000,         return_attention_mask=True,         do_normalize=True,         stride=2,     ):         self.paren...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `encode_plus`

Occurrences: 2

Context: ...umpy(self):         # Tests that all call wrap to encode_plus and batch_encode_plus         feature_extractor =...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `equal_length`

Occurrences: 2

Context: ...or_common     def prepare_inputs_for_common(self, equal_length=False, numpify=False):         def _flatten(list_...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `feat_extract`

Occurrences: 3

Context: ...       json_file_path = os.path.join(tmpdirname, "feat_extract.json")             feat_extract_first.to_json_fil...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `feat_extract_dict`

Occurrences: 2

Context: ...ract_first = self.feature_extraction_class(**self.feat_extract_dict)          with tempfile.TemporaryDirectory() as t...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `feat_extract_first`

Occurrences: 6

Context: ...t_extract_from_and_save_pretrained(self):         feat_extract_first = self.feature_extraction_class(**self.feat_extra...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `feat_extract_second`

Occurrences: 4

Context: ...n_file_has_correct_format(saved_file)             feat_extract_second = self.feature_extraction_class.from_pretrained(t...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `feat_extract_tester`

Occurrences: 8

Context: ...le() else None      def setUp(self):         self.feat_extract_tester = SeamlessM4TFeatureExtractionTester(self)      d...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `feature_extraction_class`

Occurrences: 13

Context: ...atureExtractionTestMixin, unittest.TestCase):     feature_extraction_class = SeamlessM4TFeatureExtractor if is_speech_availa...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `feature_extractor`

Occurrences: 42

Context: ...wrap to encode_plus and batch_encode_plus         feature_extractor = self.feature_extraction_class(**self.feat_extra...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `feature_extractor_args`

Occurrences: 9

Context: ...tride = 6         pad_to_multiple_of = 8          feature_extractor_args = self.feat_extract_tester.prepare_feat_extract_d...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `feature_size`

Occurrences: 11

Context: ..._length=400,         max_seq_length=2000,         feature_size=10,         padding_value=0.0,         sampling_r...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `floats_list`

Occurrences: 12

Context: ...ts.models.whisper.test_feature_extraction_whisper.floats_list def floats_list(shape, scale=1.0, rng=None, name=...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...at_extract_second = self.feature_extraction_class.from_json_file(json_file_path)          dict_first = feat_extrac...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ..."id")[id]["audio"]["array"]          return torch.from_numpy(speech_sample).unsqueeze(0)      def test_integra...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...at_extract_second = self.feature_extraction_class.from_pretrained(tmpdirname)          dict_first = feat_extract_fi...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `global_rng`

Occurrences: 2

Context: ...ixin   if is_torch_available():     import torch  global_rng = random.Random()   # Copied from tests.models.wh...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...ect_format, require_torch from transformers.utils.import_utils import is_torch_available  from ...test_sequence_...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `input_features`

Occurrences: 46

Context: ...eech_inputs]          # Test feature size         input_features = feature_extractor(np_speech_inputs, padding=Tru...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `input_speech`

Occurrences: 3

Context: ...           ]         )         # fmt: on          input_speech = self._load_datasample(10)         feature_extra...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `is_speech_available`

Occurrences: 2

Context: ... transformers import SeamlessM4TFeatureExtractor, is_speech_available from transformers.testing_utils import check_json...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...torch from transformers.utils.import_utils import is_torch_available  from ...test_sequence_feature_extraction_common ...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `itertools`

Occurrences: 2

Context: ...ons and # limitations under the License.   import itertools import os import random import tempfile import un...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `json_file_path`

Occurrences: 3

Context: ...e.TemporaryDirectory() as tmpdirname:             json_file_path = os.path.join(tmpdirname, "feat_extract.json")  ...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...):         ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         # automati...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `list_of_lists`

Occurrences: 2

Context: ...ength=False, numpify=False):         def _flatten(list_of_lists):             return list(itertools.chain(*list_o...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...unittest  import numpy as np from datasets import load_dataset  from transformers import SeamlessM4TFeatureExtra...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `max_seq_length`

Occurrences: 6

Context: ...batch_size=7,         min_seq_length=400,         max_seq_length=2000,         feature_size=10,         padding_va...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `min_seq_length`

Occurrences: 5

Context: ...lf,         parent,         batch_size=7,         min_seq_length=400,         max_seq_length=2000,         feature...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `np_processed`

Occurrences: 2

Context: ...[py_speech_inputs, np_speech_inputs]:             np_processed = feature_extractor.pad([{"input_features": input...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `np_speech_inputs`

Occurrences: 20

Context: ...1, x))[0] for x in range(800, 1400, 200)]         np_speech_inputs = [np.asarray(speech_input) for speech_input in s...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `num_frames`

Occurrences: 2

Context: ...ultiple of stride         # therefore remainder = num_frames % self.stride will not be zero and must be subtra...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `num_mel_bins`

Occurrences: 3

Context: ...re_size         self.stride = stride         self.num_mel_bins = feature_size      def prepare_feat_extract_dict...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `numpy`

Occurrences: 4

Context: ...rt random import tempfile import unittest  import numpy as np from datasets import load_dataset  from tra...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 17

Context: ...  # same as test_call_numpy but with stride=6 and pad_to_multiple_of=8         # the input sizes 800, 1400 and 200 are...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `padding_value`

Occurrences: 5

Context: ...seq_length=2000,         feature_size=10,         padding_value=0.0,         sampling_rate=4_000,         return_...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `prepare_feat_extract_dict`

Occurrences: 8

Context: ...        self.num_mel_bins = feature_size      def prepare_feat_extract_dict(self):         return {             "feature_size...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `prepare_inputs_for_common`

Occurrences: 2

Context: ...extraction_whisper.WhisperFeatureExtractionTester.prepare_inputs_for_common     def prepare_inputs_for_common(self, equal_len...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `pt_processed`

Occurrences: 2

Context: ...d.input_features.dtype == np.float32)             pt_processed = feature_extractor.pad([{"input_features": input...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `pt_speech_inputs`

Occurrences: 6

Context: ...1, x))[0] for x in range(800, 1400, 200)]         pt_speech_inputs = [torch.tensor(speech_input) for speech_input in...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `py_speech_inputs`

Occurrences: 2

Context: ...p.random.rand(100, 32).astype(np.float64)         py_speech_inputs = np_speech_inputs.tolist()          for inputs i...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `random`

Occurrences: 5

Context: ... the License.   import itertools import os import random import tempfile import unittest  import numpy as ...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `require_torch`

Occurrences: 5

Context: ..._utils import check_json_file_has_correct_format, require_torch from transformers.utils.import_utils import is_to...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `return_attention_mask`

Occurrences: 8

Context: ...g_value=0.0,         sampling_rate=4_000,         return_attention_mask=True,         do_normalize=True,         stride=2...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `return_tensors`

Occurrences: 28

Context: ...feature_extractor(np_speech_inputs, padding=True, return_tensors="np").input_features         self.assertTrue(inpu...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `sampling_rate`

Occurrences: 5

Context: ...ature_size=10,         padding_value=0.0,         sampling_rate=4_000,         return_attention_mask=True,       ...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...name:             saved_file = feat_extract_first.save_pretrained(tmpdirname)[0]             check_json_file_has_co...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `saved_file`

Occurrences: 2

Context: ...e.TemporaryDirectory() as tmpdirname:             saved_file = feat_extract_first.save_pretrained(tmpdirname)[...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `seq_length_diff`

Occurrences: 2

Context: ...self.max_seq_length = max_seq_length         self.seq_length_diff = (self.max_seq_length - self.min_seq_length) // ...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...actor if is_speech_available() else None      def setUp(self):         self.feat_extract_tester = Seamles...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `speech_input`

Occurrences: 10

Context: ...400, 200)]         np_speech_inputs = [np.asarray(speech_input) for speech_input in speech_inputs]          # Te...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `speech_inputs`

Occurrences: 30

Context: ..._of_lists))          if equal_length:             speech_inputs = [floats_list((self.max_seq_length, self.feature...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `speech_sample`

Occurrences: 2

Context: ...    # automatic decoding with librispeech         speech_sample = ds.sort("id")[id]["audio"]["array"]          re...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...  import itertools import os import random import tempfile import unittest  import numpy as np from datasets...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `test_attention_mask`

Occurrences: 2

Context: ...ize * feature_extractor.stride)         # same as test_attention_mask         attention_mask = output.attention_mask   ...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `test_call_numpy`

Occurrences: 2

Context: ...elf.assertEqual(dict_first, dict_second)      def test_call_numpy(self):         # Tests that all call wrap to enco...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `test_call_torch`

Occurrences: 1

Context: ...ut_features.shape[1])      @require_torch     def test_call_torch(self):         import torch          # Tests that...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `test_call_with_padded_input_not_multiple_of_stride`

Occurrences: 1

Context: ...lclose(enc_seq_1, enc_seq_2, atol=1e-3))      def test_call_with_padded_input_not_multiple_of_stride(self):         # same as test_call_numpy but with...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `test_call_without_attention_mask`

Occurrences: 1

Context: ...lclose(enc_seq_1, enc_seq_2, atol=1e-3))      def test_call_without_attention_mask(self):         feature_extractor_args = self.feat...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `test_double_precision_pad`

Occurrences: 2

Context: ...e_extraction_whisper.WhisperFeatureExtractionTest.test_double_precision_pad     def test_double_precision_pad(self):         ...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `test_feat_extract_from_and_save_pretrained`

Occurrences: 1

Context: ...SeamlessM4TFeatureExtractionTester(self)      def test_feat_extract_from_and_save_pretrained(self):         feat_extract_first = self.feature_...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `test_feat_extract_to_json_file`

Occurrences: 1

Context: ...assertDictEqual(dict_first, dict_second)      def test_feat_extract_to_json_file(self):         feat_extract_first = self.feature_...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `test_feature_extraction_whisper`

Occurrences: 3

Context: ...dom.Random()   # Copied from tests.models.whisper.test_feature_extraction_whisper.floats_list def floats_list(shape, scale=1.0, rng...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `test_integration`

Occurrences: 1

Context: ...h.from_numpy(speech_sample).unsqueeze(0)      def test_integration(self):         # fmt: off         EXPECTED_INPUT_...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `test_sequence_feature_extraction_common`

Occurrences: 1

Context: ...s.import_utils import is_torch_available  from ...test_sequence_feature_extraction_common import SequenceFeatureExtractionTestMixin   if is...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `test_zero_mean_unit_variance_normalization_trunc_np_longest`

Occurrences: 1

Context: ...ED_INPUT_FEATURES, rtol=1e-4, atol=1e-4)      def test_zero_mean_unit_variance_normalization_trunc_np_longest(self):         feat_extract = self.feature_extrac...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...eExtractor, is_speech_available from transformers.testing_utils import check_json_file_has_correct_format, requir...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `tests.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTest.test_double_precision_pad`

Occurrences: 1

Context: ... atol=1e-3)      @require_torch     # Copied from tests.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTest.test_double_precision_pad     def test_double_precision_pad(self):         ...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `tests.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTester.prepare_inputs_for_common`

Occurrences: 1

Context: ...: self.do_normalize,         }      # Copied from tests.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTester.prepare_inputs_for_common     def prepare_inputs_for_common(self, equal_len...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `tests.models.whisper.test_feature_extraction_whisper.floats_list`

Occurrences: 1

Context: ...rch  global_rng = random.Random()   # Copied from tests.models.whisper.test_feature_extraction_whisper.floats_list def floats_list(shape, scale=1.0, rng=None, name=...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `to_dict`

Occurrences: 4

Context: ...dirname)          dict_first = feat_extract_first.to_dict()         dict_second = feat_extract_second.to_di...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `to_json_file`

Occurrences: 1

Context: ...eat_extract.json")             feat_extract_first.to_json_file(json_file_path)             feat_extract_second =...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `torch`

Occurrences: 12

Context: ...onTestMixin   if is_torch_available():     import torch  global_rng = random.Random()   # Copied from tes...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...mpy as np from datasets import load_dataset  from transformers import SeamlessM4TFeatureExtractor, is_speech_ava...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...lessM4TFeatureExtractor, is_speech_available from transformers.testing_utils import check_json_file_has_correct_format, requir...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ..._json_file_has_correct_format, require_torch from transformers.utils.import_utils import is_torch_available  from ...test_sequence_...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ls import os import random import tempfile import unittest  import numpy as np from datasets import load_dat...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

### `zero_mean_unit_var_norm`

Occurrences: 1

Context: ...65535] to show issue         audio = feat_extract.zero_mean_unit_var_norm([audio], attention_mask=None)[0]          self.as...

[View in documentation](test_feature_extraction_seamless_m4t.py_docs.md)

