# Keywords: test_feature_extraction_clvp.py

**File**: `tests/models/clvp/test_feature_extraction_clvp.py`
**Keywords extracted**: 101

---

## Keyword Index

### `Audio`

Occurrences: 2

Context: ...unittest  import numpy as np from datasets import Audio, load_dataset  from transformers import ClvpFeatu...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `ClvpFeatureExtractionTest`

Occurrences: 1

Context: ...      return speech_inputs   @require_torch class ClvpFeatureExtractionTest(SequenceFeatureExtractionTestMixin, unittest.Test...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `ClvpFeatureExtractionTester`

Occurrences: 2

Context: ... scale)      return values   @require_torch class ClvpFeatureExtractionTester:     def __init__(         self,         parent, ...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `ClvpFeatureExtractor`

Occurrences: 3

Context: ...ort Audio, load_dataset  from transformers import ClvpFeatureExtractor from transformers.testing_utils import (     chec...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ean-up as much as possible GPU memory occupied by PyTorch         cleanup(torch_device)      # Copied from ...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `SequenceFeatureExtractionTestMixin`

Occurrences: 2

Context: ......test_sequence_feature_extraction_common import SequenceFeatureExtractionTestMixin   if is_torch_available():     import torch  glob...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...(**self.feat_extract_dict)          with tempfile.TemporaryDirectory() as tmpdirname:             saved_file = feat_ex...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...Test(SequenceFeatureExtractionTestMixin, unittest.TestCase):     feature_extraction_class = ClvpFeatureExtra...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `WhisperFeatureExtractionTest`

Occurrences: 3

Context: ...ts.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTest.test_feat_extract_from_and_save_pretrained     de...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `WhisperFeatureExtractionTester`

Occurrences: 1

Context: ...ts.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTester.prepare_inputs_for_common     def prepare_inputs_...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `__init__`

Occurrences: 1

Context: ..._torch class ClvpFeatureExtractionTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `_flatten`

Occurrences: 1

Context: ..., equal_length=False, numpify=False):         def _flatten(list_of_lists):             return list(itertools...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `_load_datasamples`

Occurrences: 2

Context: ...d.input_features.dtype == torch.float32)      def _load_datasamples(self, num_samples):         ds = load_dataset("hf...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...atures.shape, (1, 80, 517))         torch.testing.assert_close(input_features[0, 0, :30], EXPECTED_INPUT_FEATURE...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `batch_encode_plus`

Occurrences: 1

Context: ...    # Tests that all call wrap to encode_plus and batch_encode_plus         feature_extractor = self.feature_extracti...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `batch_idx`

Occurrences: 1

Context: ...        rng = global_rng      values = []     for batch_idx in range(shape[0]):         values.append([])    ...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=7,         min_seq_length=400,         max_seq_le...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `cast_column`

Occurrences: 1

Context: ...my", "clean", split="validation")         ds = ds.cast_column("audio", Audio(sampling_rate=22050))         # au...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `check_json_file_has_correct_format`

Occurrences: 2

Context: ...ctor from transformers.testing_utils import (     check_json_file_has_correct_format,     cleanup,     require_torch,     slow,     to...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `chunk_length`

Occurrences: 5

Context: ... feature_size=10,         hop_length=160,         chunk_length=8,         padding_value=0.0,         sampling_ra...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `clvp_dev`

Occurrences: 1

Context: ...r = ClvpFeatureExtractor.from_pretrained("susnato/clvp_dev")         input_features = feature_extractor(inpu...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...tempfile import unittest  import numpy as np from datasets import Audio, load_dataset  from transformers imp...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `dict_first`

Occurrences: 4

Context: ...action_class.from_pretrained(tmpdirname)          dict_first = feat_extract_first.to_dict()         dict_secon...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `dict_second`

Occurrences: 4

Context: ...dict_first = feat_extract_first.to_dict()         dict_second = feat_extract_second.to_dict()         mel_1 = f...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `encode_plus`

Occurrences: 1

Context: ...call(self):         # Tests that all call wrap to encode_plus and batch_encode_plus         feature_extractor =...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `equal_length`

Occurrences: 2

Context: ...or_common     def prepare_inputs_for_common(self, equal_length=False, numpify=False):         def _flatten(list_...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `feat_extract`

Occurrences: 1

Context: ...       json_file_path = os.path.join(tmpdirname, "feat_extract.json")             feat_extract_first.to_json_fil...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `feat_extract_dict`

Occurrences: 2

Context: ...ract_first = self.feature_extraction_class(**self.feat_extract_dict)          with tempfile.TemporaryDirectory() as t...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `feat_extract_first`

Occurrences: 8

Context: ...t_extract_from_and_save_pretrained(self):         feat_extract_first = self.feature_extraction_class(**self.feat_extra...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `feat_extract_second`

Occurrences: 6

Context: ...n_file_has_correct_format(saved_file)             feat_extract_second = self.feature_extraction_class.from_pretrained(t...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `feat_extract_tester`

Occurrences: 3

Context: ...atureExtractor      def setUp(self):         self.feat_extract_tester = ClvpFeatureExtractionTester(self)      def tear...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `feature_extraction_class`

Occurrences: 7

Context: ...atureExtractionTestMixin, unittest.TestCase):     feature_extraction_class = ClvpFeatureExtractor      def setUp(self):     ...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `feature_extractor`

Occurrences: 18

Context: ...wrap to encode_plus and batch_encode_plus         feature_extractor = self.feature_extraction_class(**self.feat_extra...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `feature_size`

Occurrences: 8

Context: ..._length=400,         max_seq_length=2000,         feature_size=10,         hop_length=160,         chunk_length=...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `floats_list`

Occurrences: 7

Context: ...ts.models.whisper.test_feature_extraction_whisper.floats_list def floats_list(shape, scale=1.0, rng=None, name=...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...at_extract_second = self.feature_extraction_class.from_json_file(json_file_path)          dict_first = feat_extrac...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...at_extract_second = self.feature_extraction_class.from_pretrained(tmpdirname)          dict_first = feat_extract_fi...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `global_rng`

Occurrences: 2

Context: ...ixin   if is_torch_available():     import torch  global_rng = random.Random()   # Copied from transformers.te...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `hop_length`

Occurrences: 5

Context: ...seq_length=2000,         feature_size=10,         hop_length=160,         chunk_length=8,         padding_valu...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...slow,     torch_device, ) from transformers.utils.import_utils import is_torch_available  from ...test_sequence_...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `input_features`

Occurrences: 20

Context: ...eech_inputs]          # Test feature size         input_features = feature_extractor(np_speech_inputs, padding="ma...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `input_speech`

Occurrences: 2

Context: ...           ]         )         # fmt: on          input_speech, sr = self._load_datasamples(1)          feature_...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ce, ) from transformers.utils.import_utils import is_torch_available  from ...test_sequence_feature_extraction_common ...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `itertools`

Occurrences: 2

Context: ...ions and # limitations under the License.  import itertools import os import random import tempfile import un...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `json_file_path`

Occurrences: 3

Context: ...e.TemporaryDirectory() as tmpdirname:             json_file_path = os.path.join(tmpdirname, "feat_extract.json")  ...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...):         ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         ds = ds.ca...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `list_of_lists`

Occurrences: 2

Context: ...ength=False, numpify=False):         def _flatten(list_of_lists):             return list(itertools.chain(*list_o...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...t  import numpy as np from datasets import Audio, load_dataset  from transformers import ClvpFeatureExtractor fr...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...es = feature_extractor(np_speech_inputs, padding="max_length", return_tensors="np").input_features         sel...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `max_seq_length`

Occurrences: 6

Context: ...batch_size=7,         min_seq_length=400,         max_seq_length=2000,         feature_size=10,         hop_length...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `mel_filters`

Occurrences: 4

Context: ...cond.to_dict()         mel_1 = feat_extract_first.mel_filters         mel_2 = feat_extract_second.mel_filters  ...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `min_seq_length`

Occurrences: 5

Context: ...lf,         parent,         batch_size=7,         min_seq_length=400,         max_seq_length=2000,         feature...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `n_samples`

Occurrences: 2

Context: ...(1, x))[0] for x in range(200, (feature_extractor.n_samples + 500), 200)]         np_speech_inputs = [np.asar...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `np_processed`

Occurrences: 2

Context: ...[py_speech_inputs, np_speech_inputs]:             np_processed = feature_extractor.pad([{"input_features": input...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `np_speech_inputs`

Occurrences: 11

Context: ...1, x))[0] for x in range(800, 1400, 200)]         np_speech_inputs = [np.asarray(speech_input) for speech_input in s...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `np_speech_inputs_truncated`

Occurrences: 2

Context: ...ractor.n_samples] for x in speech_inputs]         np_speech_inputs_truncated = [np.asarray(speech_input) for speech_input in s...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `num_samples`

Occurrences: 2

Context: ...= torch.float32)      def _load_datasamples(self, num_samples):         ds = load_dataset("hf-internal-testing/...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...rt random import tempfile import unittest  import numpy as np from datasets import Audio, load_dataset  f...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `padding_value`

Occurrences: 5

Context: ...  hop_length=160,         chunk_length=8,         padding_value=0.0,         sampling_rate=4_000,         return_...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `prepare_feat_extract_dict`

Occurrences: 3

Context: ...gth         self.hop_length = hop_length      def prepare_feat_extract_dict(self):         return {             "feature_size...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `prepare_inputs_for_common`

Occurrences: 2

Context: ...extraction_whisper.WhisperFeatureExtractionTester.prepare_inputs_for_common     def prepare_inputs_for_common(self, equal_len...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `pt_processed`

Occurrences: 2

Context: ...d.input_features.dtype == np.float32)             pt_processed = feature_extractor.pad([{"input_features": input...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `py_speech_inputs`

Occurrences: 2

Context: ...p.random.rand(100, 32).astype(np.float64)         py_speech_inputs = np_speech_inputs.tolist()          for inputs i...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `random`

Occurrences: 5

Context: ...r the License.  import itertools import os import random import tempfile import unittest  import numpy as ...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...ck_json_file_has_correct_format,     cleanup,     require_torch,     slow,     torch_device, ) from transformers....

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `return_attention_mask`

Occurrences: 5

Context: ...g_value=0.0,         sampling_rate=4_000,         return_attention_mask=False,     ):         self.parent = parent       ...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `return_tensors`

Occurrences: 12

Context: ...extractor(np_speech_inputs, padding="max_length", return_tensors="np").input_features         self.assertTrue(inpu...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `sampling_rate`

Occurrences: 8

Context: ...hunk_length=8,         padding_value=0.0,         sampling_rate=4_000,         return_attention_mask=False,     )...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...name:             saved_file = feat_extract_first.save_pretrained(tmpdirname)[0]             check_json_file_has_co...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `saved_file`

Occurrences: 2

Context: ...e.TemporaryDirectory() as tmpdirname:             saved_file = feat_extract_first.save_pretrained(tmpdirname)[...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `seq_length_diff`

Occurrences: 2

Context: ...self.max_seq_length = max_seq_length         self.seq_length_diff = (self.max_seq_length - self.min_seq_length) // ...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `setUp`

Occurrences: 1

Context: ..._extraction_class = ClvpFeatureExtractor      def setUp(self):         self.feat_extract_tester = ClvpFea...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `speech_input`

Occurrences: 6

Context: ...400, 200)]         np_speech_inputs = [np.asarray(speech_input) for speech_input in speech_inputs]          # Te...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `speech_inputs`

Occurrences: 15

Context: ..._of_lists))          if equal_length:             speech_inputs = [floats_list((self.max_seq_length, self.feature...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `speech_inputs_truncated`

Occurrences: 2

Context: ...nput) for speech_input in speech_inputs]          speech_inputs_truncated = [x[: feature_extractor.n_samples] for x in spee...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `speech_samples`

Occurrences: 3

Context: ...    # automatic decoding with librispeech         speech_samples = ds.sort("id")[:num_samples]["audio"]          r...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `tearDown`

Occurrences: 2

Context: ...ster = ClvpFeatureExtractionTester(self)      def tearDown(self):         super().tearDown()         # clean...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...  import itertools import os import random import tempfile import unittest  import numpy as np from datasets...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `test_call`

Occurrences: 1

Context: ...elf.assertEqual(dict_first, dict_second)      def test_call(self):         # Tests that all call wrap to enco...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `test_double_precision_pad`

Occurrences: 2

Context: ...e_extraction_whisper.WhisperFeatureExtractionTest.test_double_precision_pad     def test_double_precision_pad(self):         ...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `test_feat_extract_from_and_save_pretrained`

Occurrences: 2

Context: ...e_extraction_whisper.WhisperFeatureExtractionTest.test_feat_extract_from_and_save_pretrained     def test_feat_extract_from_and_save_pretraine...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `test_feat_extract_to_json_file`

Occurrences: 2

Context: ...e_extraction_whisper.WhisperFeatureExtractionTest.test_feat_extract_to_json_file     def test_feat_extract_to_json_file(self):    ...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `test_feature_extraction_whisper`

Occurrences: 5

Context: ...  # Copied from transformers.tests.models.whisper.test_feature_extraction_whisper.floats_list def floats_list(shape, scale=1.0, rng...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `test_integration`

Occurrences: 1

Context: ...ate"] for x in speech_samples]      @slow     def test_integration(self):         # fmt: off         EXPECTED_INPUT_...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `test_sequence_feature_extraction_common`

Occurrences: 1

Context: ...s.import_utils import is_torch_available  from ...test_sequence_feature_extraction_common import SequenceFeatureExtractionTestMixin   if is...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ers import ClvpFeatureExtractor from transformers.testing_utils import (     check_json_file_has_correct_format, ...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `to_dict`

Occurrences: 4

Context: ...dirname)          dict_first = feat_extract_first.to_dict()         dict_second = feat_extract_second.to_di...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `to_json_file`

Occurrences: 1

Context: ...eat_extract.json")             feat_extract_first.to_json_file(json_file_path)             feat_extract_second =...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `torch`

Occurrences: 5

Context: ...onTestMixin   if is_torch_available():     import torch  global_rng = random.Random()   # Copied from tra...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `torch_device`

Occurrences: 2

Context: ...at,     cleanup,     require_torch,     slow,     torch_device, ) from transformers.utils.import_utils import is...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `transformers`

Occurrences: 8

Context: ...np from datasets import Audio, load_dataset  from transformers import ClvpFeatureExtractor from transformers.tes...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...rom transformers import ClvpFeatureExtractor from transformers.testing_utils import (     check_json_file_has_correct_format, ...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `transformers.tests.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTest.test_double_precision_pad`

Occurrences: 1

Context: ..._seq_1, enc_seq_2, atol=1e-3))      # Copied from transformers.tests.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTest.test_double_precision_pad     def test_double_precision_pad(self):         ...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `transformers.tests.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTest.test_feat_extract_from_and_save_pretrained`

Occurrences: 1

Context: ...         cleanup(torch_device)      # Copied from transformers.tests.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTest.test_feat_extract_from_and_save_pretrained     def test_feat_extract_from_and_save_pretraine...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `transformers.tests.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTest.test_feat_extract_to_json_file`

Occurrences: 1

Context: ...Equal(dict_first, dict_second)      # Copied from transformers.tests.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTest.test_feat_extract_to_json_file     def test_feat_extract_to_json_file(self):    ...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `transformers.tests.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTester.prepare_inputs_for_common`

Occurrences: 1

Context: ...turn_attention_mask,         }      # Copied from transformers.tests.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTester.prepare_inputs_for_common     def prepare_inputs_for_common(self, equal_len...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `transformers.tests.models.whisper.test_feature_extraction_whisper.floats_list`

Occurrences: 1

Context: ...rch  global_rng = random.Random()   # Copied from transformers.tests.models.whisper.test_feature_extraction_whisper.floats_list def floats_list(shape, scale=1.0, rng=None, name=...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...require_torch,     slow,     torch_device, ) from transformers.utils.import_utils import is_torch_available  from ...test_sequence_...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ls import os import random import tempfile import unittest  import numpy as np from datasets import Audio, l...

[View in documentation](test_feature_extraction_clvp.py_docs.md)

