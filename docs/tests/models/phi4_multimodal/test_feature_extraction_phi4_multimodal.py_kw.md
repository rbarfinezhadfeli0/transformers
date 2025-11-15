# Keywords: test_feature_extraction_phi4_multimodal.py

**File**: `tests/models/phi4_multimodal/test_feature_extraction_phi4_multimodal.py`
**Keywords extracted**: 90

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `Phi4MultimodalFeatureExtractionTest`

Occurrences: 1

Context: ...eech_inputs]         return speech_inputs   class Phi4MultimodalFeatureExtractionTest(SequenceFeatureExtractionTestMixin, unittest.Test...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `Phi4MultimodalFeatureExtractionTester`

Occurrences: 2

Context: ...(rng.random() * scale)      return values   class Phi4MultimodalFeatureExtractionTester:     def __init__(         self,         parent, ...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `Phi4MultimodalFeatureExtractor`

Occurrences: 5

Context: ...ets import load_dataset  from transformers import Phi4MultimodalFeatureExtractor from transformers.testing_utils import check_json...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `SequenceFeatureExtractionTestMixin`

Occurrences: 2

Context: ......test_sequence_feature_extraction_common import SequenceFeatureExtractionTestMixin   if is_torch_available():     import torch  glob...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `TemporaryDirectory`

Occurrences: 3

Context: ...(**self.feat_extract_dict)          with tempfile.TemporaryDirectory() as tmpdirname:             saved_file = feat_ex...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...Test(SequenceFeatureExtractionTestMixin, unittest.TestCase):     feature_extraction_class = Phi4MultimodalFe...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ss Phi4MultimodalFeatureExtractionTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `_flatten`

Occurrences: 1

Context: ..., equal_length=False, numpify=False):         def _flatten(list_of_lists):             return list(itertools...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `_load_datasamples`

Occurrences: 4

Context: ...o_input_features.dtype == torch.float32)      def _load_datasamples(self, num_samples):         ds = load_dataset("hf...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...atures.shape, (1, 584, 80))         torch.testing.assert_close(input_features[0, 0, :30], EXPECTED_INPUT_FEATURE...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `audio_input_features`

Occurrences: 14

Context: ..._extractor(np_speech_inputs, return_tensors="np").audio_input_features         max_audio_len = (1200 - feature_extractor...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `batch_encode_plus`

Occurrences: 1

Context: ...    # Tests that all call wrap to encode_plus and batch_encode_plus         feature_extractor = self.feature_extracti...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `batch_idx`

Occurrences: 1

Context: ...        rng = global_rng      values = []     for batch_idx in range(shape[0]):         values.append([])    ...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=7,         min_seq_length=400,         max_seq_le...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `check_json_file_has_correct_format`

Occurrences: 3

Context: ...eExtractor from transformers.testing_utils import check_json_file_has_correct_format, require_torch from transformers.utils.import_uti...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...tempfile import unittest  import numpy as np from datasets import load_dataset  from transformers import Phi...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `dict_first`

Occurrences: 4

Context: ...action_class.from_pretrained(tmpdirname)          dict_first = feat_extract_first.to_dict()         dict_secon...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `dict_second`

Occurrences: 4

Context: ...dict_first = feat_extract_first.to_dict()         dict_second = feat_extract_second.to_dict()         mel_1 = f...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `do_normalize`

Occurrences: 5

Context: ...000,         return_attention_mask=False,         do_normalize=True,     ):         self.parent = parent        ...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `encode_plus`

Occurrences: 1

Context: ...call(self):         # Tests that all call wrap to encode_plus and batch_encode_plus         feature_extractor =...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `equal_length`

Occurrences: 2

Context: ...       }      def prepare_inputs_for_common(self, equal_length=False, numpify=False):         def _flatten(list_...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `feat_extract`

Occurrences: 1

Context: ...       json_file_path = os.path.join(tmpdirname, "feat_extract.json")             feat_extract_first.to_json_fil...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `feat_extract_dict`

Occurrences: 4

Context: ...ract_first = self.feature_extraction_class(**self.feat_extract_dict)          with tempfile.TemporaryDirectory() as t...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `feat_extract_first`

Occurrences: 11

Context: ...t_extract_from_and_save_pretrained(self):         feat_extract_first = self.feature_extraction_class(**self.feat_extra...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `feat_extract_second`

Occurrences: 8

Context: ...n_file_has_correct_format(saved_file)             feat_extract_second = self.feature_extraction_class.from_pretrained(t...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `feat_extract_tester`

Occurrences: 3

Context: ...atureExtractor      def setUp(self):         self.feat_extract_tester = Phi4MultimodalFeatureExtractionTester(self)    ...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `feature_extraction_class`

Occurrences: 9

Context: ...atureExtractionTestMixin, unittest.TestCase):     feature_extraction_class = Phi4MultimodalFeatureExtractor      def setUp(s...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `feature_extractor`

Occurrences: 20

Context: ...wrap to encode_plus and batch_encode_plus         feature_extractor = self.feature_extraction_class(**self.feat_extra...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `feature_size`

Occurrences: 10

Context: ..._length=400,         max_seq_length=2000,         feature_size=80,         hop_length=160,         win_length=40...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `floats_list`

Occurrences: 5

Context: ... import torch  global_rng = random.Random()   def floats_list(shape, scale=1.0, rng=None, name=None):     """Cr...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...at_extract_second = self.feature_extraction_class.from_json_file(json_file_path)          dict_first = feat_extrac...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...at_extract_second = self.feature_extraction_class.from_pretrained(tmpdirname)          dict_first = feat_extract_fi...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `global_rng`

Occurrences: 2

Context: ...ixin   if is_torch_available():     import torch  global_rng = random.Random()   def floats_list(shape, scale=...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `hop_length`

Occurrences: 6

Context: ...seq_length=2000,         feature_size=80,         hop_length=160,         win_length=400,         padding_valu...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...ect_format, require_torch from transformers.utils.import_utils import is_torch_available  from ...test_sequence_...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `input_features`

Occurrences: 14

Context: ...eech_inputs]          # Test feature size         input_features = feature_extractor(np_speech_inputs, return_tens...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `input_speech`

Occurrences: 6

Context: ...           ]         )         # fmt: on          input_speech = self._load_datasamples(1)         feature_extra...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...torch from transformers.utils.import_utils import is_torch_available  from ...test_sequence_feature_extraction_common ...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `itertools`

Occurrences: 2

Context: ...ons and # limitations under the License.   import itertools import os import random import tempfile import un...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `json_file_path`

Occurrences: 3

Context: ...e.TemporaryDirectory() as tmpdirname:             json_file_path = os.path.join(tmpdirname, "feat_extract.json")  ...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...):         ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         # automati...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `list_of_lists`

Occurrences: 2

Context: ...ength=False, numpify=False):         def _flatten(list_of_lists):             return list(itertools.chain(*list_o...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...unittest  import numpy as np from datasets import load_dataset  from transformers import Phi4MultimodalFeatureEx...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `max_audio_len`

Occurrences: 2

Context: ...return_tensors="np").audio_input_features         max_audio_len = (1200 - feature_extractor.win_length) // featur...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `max_seq_length`

Occurrences: 6

Context: ...batch_size=7,         min_seq_length=400,         max_seq_length=2000,         feature_size=80,         hop_length...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `mel_filters`

Occurrences: 6

Context: ...cond.to_dict()         mel_1 = feat_extract_first.mel_filters         mel_2 = feat_extract_second.mel_filters  ...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `min_seq_length`

Occurrences: 5

Context: ...lf,         parent,         batch_size=7,         min_seq_length=400,         max_seq_length=2000,         feature...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `np_processed`

Occurrences: 2

Context: ...[py_speech_inputs, np_speech_inputs]:             np_processed = feature_extractor.pad([{"audio_input_features":...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `np_speech_inputs`

Occurrences: 9

Context: ...1, x))[0] for x in range(800, 1400, 200)]         np_speech_inputs = [np.asarray(speech_input) for speech_input in s...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `num_samples`

Occurrences: 2

Context: ...= torch.float32)      def _load_datasamples(self, num_samples):         ds = load_dataset("hf-internal-testing/...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...rt random import tempfile import unittest  import numpy as np from datasets import load_dataset  from tra...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `padding_value`

Occurrences: 5

Context: ...  hop_length=160,         win_length=400,         padding_value=0.0,         sampling_rate=16_000,         return...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `prepare_feat_extract_dict`

Occurrences: 3

Context: ...gth         self.hop_length = hop_length      def prepare_feat_extract_dict(self):         return {             "feature_size...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `prepare_inputs_for_common`

Occurrences: 1

Context: ...normalize": self.do_normalize,         }      def prepare_inputs_for_common(self, equal_length=False, numpify=False):        ...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `pt_processed`

Occurrences: 2

Context: ...o_input_features.dtype == np.float32)             pt_processed = feature_extractor.pad([{"audio_input_features":...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `pt_speech_inputs`

Occurrences: 5

Context: ...input) for speech_input in speech_inputs]         pt_speech_inputs = [torch.tensor(speech_input) for speech_input in...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `py_speech_inputs`

Occurrences: 2

Context: ...p.random.rand(100, 32).astype(np.float64)         py_speech_inputs = np_speech_inputs.tolist()          for inputs i...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `random`

Occurrences: 5

Context: ... the License.   import itertools import os import random import tempfile import unittest  import numpy as ...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ..._utils import check_json_file_has_correct_format, require_torch from transformers.utils.import_utils import is_to...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `return_attention_mask`

Occurrences: 5

Context: ..._value=0.0,         sampling_rate=16_000,         return_attention_mask=False,         do_normalize=True,     ):         ...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `return_tensors`

Occurrences: 12

Context: ...ut_features = feature_extractor(np_speech_inputs, return_tensors="np").audio_input_features         max_audio_len ...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `sampling_rate`

Occurrences: 5

Context: ...in_length=400,         padding_value=0.0,         sampling_rate=16_000,         return_attention_mask=False,     ...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...name:             saved_file = feat_extract_first.save_pretrained(tmpdirname)[0]             check_json_file_has_co...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `saved_file`

Occurrences: 4

Context: ...e.TemporaryDirectory() as tmpdirname:             saved_file = feat_extract_first.save_pretrained(tmpdirname)[...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `seq_length_diff`

Occurrences: 2

Context: ...self.max_seq_length = max_seq_length         self.seq_length_diff = (self.max_seq_length - self.min_seq_length) // ...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...n_class = Phi4MultimodalFeatureExtractor      def setUp(self):         self.feat_extract_tester = Phi4Mul...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `speech_input`

Occurrences: 4

Context: ...400, 200)]         np_speech_inputs = [np.asarray(speech_input) for speech_input in speech_inputs]         pt_sp...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `speech_inputs`

Occurrences: 11

Context: ..._of_lists))          if equal_length:             speech_inputs = [floats_list((self.max_seq_length, self.feature...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `speech_samples`

Occurrences: 2

Context: ...    # automatic decoding with librispeech         speech_samples = ds.sort("id")[:num_samples]["audio"]          r...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...  import itertools import os import random import tempfile import unittest  import numpy as np from datasets...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `test_call`

Occurrences: 1

Context: ...ue(2 * mel_1.shape[1] == mel_2.shape[1])      def test_call(self):         # Tests that all call wrap to enco...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `test_double_precision_pad`

Occurrences: 1

Context: ...nc_seq_2, atol=1e-3))      @require_torch     def test_double_precision_pad(self):         import torch          feature_extr...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `test_feat_extract_from_and_save_pretrained`

Occurrences: 1

Context: ...4MultimodalFeatureExtractionTester(self)      def test_feat_extract_from_and_save_pretrained(self):         feat_extract_first = self.feature_...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `test_feat_extract_from_pretrained_kwargs`

Occurrences: 1

Context: ...elf.assertEqual(dict_first, dict_second)      def test_feat_extract_from_pretrained_kwargs(self):         feat_extract_first = self.feature_...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `test_feat_extract_to_json_file`

Occurrences: 1

Context: ...elf.assertEqual(dict_first, dict_second)      def test_feat_extract_to_json_file(self):         feat_extract_first = self.feature_...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `test_numpy_integration`

Occurrences: 1

Context: ....is_torch_available", lambda: False     )     def test_numpy_integration(self):         # fmt: off         EXPECTED_INPUT_...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `test_sequence_feature_extraction_common`

Occurrences: 1

Context: ...s.import_utils import is_torch_available  from ...test_sequence_feature_extraction_common import SequenceFeatureExtractionTestMixin   if is...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `test_torch_integration`

Occurrences: 1

Context: ... x in speech_samples]      @require_torch     def test_torch_integration(self):         # fmt: off         EXPECTED_INPUT_...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `test_torch_integration_batch`

Occurrences: 1

Context: ...FEATURES, atol=1e-4))      @require_torch     def test_torch_integration_batch(self):         # fmt: off         EXPECTED_INPUT_...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ... Phi4MultimodalFeatureExtractor from transformers.testing_utils import check_json_file_has_correct_format, requir...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `to_dict`

Occurrences: 4

Context: ...dirname)          dict_first = feat_extract_first.to_dict()         dict_second = feat_extract_second.to_di...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `to_json_file`

Occurrences: 1

Context: ...eat_extract.json")             feat_extract_first.to_json_file(json_file_path)             feat_extract_second =...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `torch`

Occurrences: 9

Context: ...onTestMixin   if is_torch_available():     import torch  global_rng = random.Random()   def floats_list(s...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...mpy as np from datasets import load_dataset  from transformers import Phi4MultimodalFeatureExtractor from transf...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ormers import Phi4MultimodalFeatureExtractor from transformers.testing_utils import check_json_file_has_correct_format, requir...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ..._json_file_has_correct_format, require_torch from transformers.utils.import_utils import is_torch_available  from ...test_sequence_...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ls import os import random import tempfile import unittest  import numpy as np from datasets import load_dat...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

### `win_length`

Occurrences: 6

Context: ... feature_size=80,         hop_length=160,         win_length=400,         padding_value=0.0,         sampling_...

[View in documentation](test_feature_extraction_phi4_multimodal.py_docs.md)

