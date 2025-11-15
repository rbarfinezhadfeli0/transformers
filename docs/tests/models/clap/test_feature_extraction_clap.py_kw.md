# Keywords: test_feature_extraction_clap.py

**File**: `tests/models/clap/test_feature_extraction_clap.py`
**Keywords extracted**: 84

---

## Keyword Index

### `ClapFeatureExtractionTest`

Occurrences: 1

Context: ...inputs   @require_torch @require_torchaudio class ClapFeatureExtractionTest(SequenceFeatureExtractionTestMixin, unittest.Test...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `ClapFeatureExtractionTester`

Occurrences: 2

Context: ...rFeatureExtractionTester with Whisper->Clap class ClapFeatureExtractionTester:     def __init__(         self,         parent, ...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `ClapFeatureExtractor`

Occurrences: 6

Context: ...ets import load_dataset  from transformers import ClapFeatureExtractor from transformers.testing_utils import require_to...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `SequenceFeatureExtractionTestMixin`

Occurrences: 2

Context: ......test_sequence_feature_extraction_common import SequenceFeatureExtractionTestMixin   if is_torch_available():     import torch  glob...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...Test(SequenceFeatureExtractionTestMixin, unittest.TestCase):     feature_extraction_class = ClapFeatureExtra...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `WhisperFeatureExtractionTest`

Occurrences: 3

Context: ...ts.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTest.setUp with Whisper->Clap     def setUp(self):    ...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `WhisperFeatureExtractionTester`

Occurrences: 1

Context: ...ts.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTester with Whisper->Clap class ClapFeatureExtractionTes...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...->Clap class ClapFeatureExtractionTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `_flatten`

Occurrences: 1

Context: ..., equal_length=False, numpify=False):         def _flatten(list_of_lists):             return list(itertools...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `_load_datasamples`

Occurrences: 6

Context: ...e_extraction_whisper.WhisperFeatureExtractionTest._load_datasamples     def _load_datasamples(self, num_samples):    ...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `assert_close`

Occurrences: 6

Context: ...ape, (1, 4, 1001, 64))              torch.testing.assert_close(input_features[0, 0, idx_in_mel[0]], EXPECTED_VAL...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `batch_encode_plus`

Occurrences: 1

Context: ...    # Tests that all call wrap to encode_plus and batch_encode_plus         feature_extractor = self.feature_extracti...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `batch_idx`

Occurrences: 1

Context: ...        rng = global_rng      values = []     for batch_idx in range(shape[0]):         values.append([])    ...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=7,         min_seq_length=400,         max_seq_le...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `block_idx`

Occurrences: 2

Context: ...Extractor()         for padding, EXPECTED_VALUES, block_idx in zip(             ["repeat", "repeatpad", None,...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `chunk_length`

Occurrences: 5

Context: ... feature_size=10,         hop_length=160,         chunk_length=8,         padding_value=0.0,         sampling_ra...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...t random import unittest  import numpy as np from datasets import load_dataset  from transformers import Cla...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `do_normalize`

Occurrences: 5

Context: ...000,         return_attention_mask=False,         do_normalize=True,     ):         self.parent = parent        ...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `encode_plus`

Occurrences: 1

Context: ...call(self):         # Tests that all call wrap to encode_plus and batch_encode_plus         feature_extractor =...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `equal_length`

Occurrences: 2

Context: ...       }      def prepare_inputs_for_common(self, equal_length=False, numpify=False):         def _flatten(list_...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `feat_extract_tester`

Occurrences: 3

Context: ...h Whisper->Clap     def setUp(self):         self.feat_extract_tester = ClapFeatureExtractionTester(self)      def test...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `feature_extraction_class`

Occurrences: 3

Context: ...atureExtractionTestMixin, unittest.TestCase):     feature_extraction_class = ClapFeatureExtractor      # Copied from tests.m...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `feature_extractor`

Occurrences: 19

Context: ...wrap to encode_plus and batch_encode_plus         feature_extractor = self.feature_extraction_class(**self.feat_extra...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `feature_size`

Occurrences: 7

Context: ..._length=400,         max_seq_length=2000,         feature_size=10,         hop_length=160,         chunk_length=...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `floats_list`

Occurrences: 6

Context: ...ts.models.whisper.test_feature_extraction_whisper.floats_list def floats_list(shape, scale=1.0, rng=None, name=...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `global_rng`

Occurrences: 2

Context: ...ixin   if is_torch_available():     import torch  global_rng = random.Random()   # Copied from tests.models.wh...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `hop_length`

Occurrences: 5

Context: ...seq_length=2000,         feature_size=10,         hop_length=160,         chunk_length=8,         padding_valu...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `idx_in_mel`

Occurrences: 6

Context: ...Extractor()         for padding, EXPECTED_VALUES, idx_in_mel in zip(             ["repeat", "repeatpad", None,...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...ner_utils import set_seed from transformers.utils.import_utils import is_torch_available  from ...test_sequence_...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `input_features`

Occurrences: 37

Context: ...eech_inputs]          # Test feature size         input_features = feature_extractor(np_speech_inputs, padding="ma...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `input_speech`

Occurrences: 8

Context: ...977], [976, 977], [976, 977], [196, 197]]         input_speech = self._load_datasamples(1)         feature_extra...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ..._seed from transformers.utils.import_utils import is_torch_available  from ...test_sequence_feature_extraction_common ...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `itertools`

Occurrences: 2

Context: ...ons and # limitations under the License.   import itertools import random import unittest  import numpy as np...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...):         ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         # automati...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `list_of_lists`

Occurrences: 2

Context: ...ength=False, numpify=False):         def _flatten(list_of_lists):             return list(itertools.chain(*list_o...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...unittest  import numpy as np from datasets import load_dataset  from transformers import ClapFeatureExtractor fr...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...es = feature_extractor(np_speech_inputs, padding="max_length", return_tensors="np").input_features         sel...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `max_seq_length`

Occurrences: 6

Context: ...batch_size=7,         min_seq_length=400,         max_seq_length=2000,         feature_size=10,         hop_length...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `min_seq_length`

Occurrences: 5

Context: ...lf,         parent,         batch_size=7,         min_seq_length=400,         max_seq_length=2000,         feature...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `np_processed`

Occurrences: 2

Context: ...[py_speech_inputs, np_speech_inputs]:             np_processed = feature_extractor.pad([{"input_features": input...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `np_speech_inputs`

Occurrences: 9

Context: ...1, x))[0] for x in range(800, 1400, 200)]         np_speech_inputs = [np.asarray(speech_input) for speech_input in s...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `num_samples`

Occurrences: 2

Context: ..._load_datasamples     def _load_datasamples(self, num_samples):         ds = load_dataset("hf-internal-testing/...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...t itertools import random import unittest  import numpy as np from datasets import load_dataset  from tra...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `padding_value`

Occurrences: 5

Context: ...  hop_length=160,         chunk_length=8,         padding_value=0.0,         sampling_rate=4_000,         return_...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `prepare_feat_extract_dict`

Occurrences: 3

Context: ...gth         self.hop_length = hop_length      def prepare_feat_extract_dict(self):         return {             "feature_size...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `prepare_inputs_for_common`

Occurrences: 1

Context: ...normalize": self.do_normalize,         }      def prepare_inputs_for_common(self, equal_length=False, numpify=False):        ...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `pt_processed`

Occurrences: 2

Context: ...d.input_features.dtype == np.float32)             pt_processed = feature_extractor.pad([{"input_features": input...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `py_speech_inputs`

Occurrences: 2

Context: ...p.random.rand(100, 32).astype(np.float64)         py_speech_inputs = np_speech_inputs.tolist()          for inputs i...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `rand_trunc`

Occurrences: 2

Context: ...   input_speech, return_tensors="pt", truncation="rand_trunc", padding=padding             ).input_features   ...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `random`

Occurrences: 5

Context: ...ions under the License.   import itertools import random import unittest  import numpy as np from datasets...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...eExtractor from transformers.testing_utils import require_torch, require_torchaudio from transformers.trainer_uti...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `require_torchaudio`

Occurrences: 3

Context: ... transformers.testing_utils import require_torch, require_torchaudio from transformers.trainer_utils import set_seed f...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `return_attention_mask`

Occurrences: 5

Context: ...g_value=0.0,         sampling_rate=4_000,         return_attention_mask=False,         do_normalize=True,     ):         ...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `return_tensors`

Occurrences: 13

Context: ...extractor(np_speech_inputs, padding="max_length", return_tensors="np").input_features         self.assertTrue(inpu...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `sampling_rate`

Occurrences: 5

Context: ...hunk_length=8,         padding_value=0.0,         sampling_rate=4_000,         return_attention_mask=False,      ...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `seq_length_diff`

Occurrences: 2

Context: ...self.max_seq_length = max_seq_length         self.seq_length_diff = (self.max_seq_length - self.min_seq_length) // ...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...e_extraction_whisper.WhisperFeatureExtractionTest.setUp with Whisper->Clap     def setUp(self):         s...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `set_seed`

Occurrences: 3

Context: ...torchaudio from transformers.trainer_utils import set_seed from transformers.utils.import_utils import is_to...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `speech_input`

Occurrences: 2

Context: ...400, 200)]         np_speech_inputs = [np.asarray(speech_input) for speech_input in speech_inputs]          # Te...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `speech_inputs`

Occurrences: 12

Context: ..._of_lists))          if equal_length:             speech_inputs = [floats_list((self.max_seq_length, self.feature...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `speech_samples`

Occurrences: 2

Context: ...    # automatic decoding with librispeech         speech_samples = ds.sort("id")[:num_samples]["audio"]          r...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `test_call`

Occurrences: 1

Context: ...ster = ClapFeatureExtractionTester(self)      def test_call(self):         # Tests that all call wrap to enco...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `test_double_precision_pad`

Occurrences: 2

Context: ...e_extraction_whisper.WhisperFeatureExtractionTest.test_double_precision_pad     def test_double_precision_pad(self):         ...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `test_feature_extraction_whisper`

Occurrences: 5

Context: ...dom.Random()   # Copied from tests.models.whisper.test_feature_extraction_whisper.floats_list def floats_list(shape, scale=1.0, rng...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `test_integration_fusion_long_input`

Occurrences: 1

Context: ...XPECTED_VALUES[1], rtol=1e-4, atol=1e-4)      def test_integration_fusion_long_input(self):         # fmt: off         EXPECTED_INPUT_...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `test_integration_fusion_short_input`

Occurrences: 1

Context: ...urn [x["array"] for x in speech_samples]      def test_integration_fusion_short_input(self):         # fmt: off         EXPECTED_INPUT_...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `test_integration_rand_trunc_long_input`

Occurrences: 1

Context: ..., EXPECTED_VALUES, rtol=1e-3, atol=1e-3)      def test_integration_rand_trunc_long_input(self):         # fmt: off         EXPECTED_INPUT_...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `test_integration_rand_trunc_short_input`

Occurrences: 1

Context: ...features[0, 0] == input_features[0, 3]))      def test_integration_rand_trunc_short_input(self):         # fmt: off         EXPECTED_INPUT_...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `test_sequence_feature_extraction_common`

Occurrences: 1

Context: ...s.import_utils import is_torch_available  from ...test_sequence_feature_extraction_common import SequenceFeatureExtractionTestMixin   if is...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ers import ClapFeatureExtractor from transformers.testing_utils import require_torch, require_torchaudio from tra...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `tests.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTest._load_datasamples`

Occurrences: 1

Context: ...atures.dtype == torch.float32)      # Copied from tests.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTest._load_datasamples     def _load_datasamples(self, num_samples):    ...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `tests.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTest.setUp`

Occurrences: 1

Context: ...n_class = ClapFeatureExtractor      # Copied from tests.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTest.setUp with Whisper->Clap     def setUp(self):         s...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `tests.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTest.test_double_precision_pad`

Occurrences: 1

Context: ..._seq_1, enc_seq_2, atol=1e-3))      # Copied from tests.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTest.test_double_precision_pad     def test_double_precision_pad(self):         ...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `tests.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTester`

Occurrences: 1

Context: ... @require_torch @require_torchaudio # Copied from tests.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTester with Whisper->Clap class ClapFeatureExtractionTes...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `tests.models.whisper.test_feature_extraction_whisper.floats_list`

Occurrences: 1

Context: ...rch  global_rng = random.Random()   # Copied from tests.models.whisper.test_feature_extraction_whisper.floats_list def floats_list(shape, scale=1.0, rng=None, name=...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `torch`

Occurrences: 20

Context: ...onTestMixin   if is_torch_available():     import torch  global_rng = random.Random()   # Copied from tes...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `trainer_utils`

Occurrences: 1

Context: ...quire_torch, require_torchaudio from transformers.trainer_utils import set_seed from transformers.utils.import_ut...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...mpy as np from datasets import load_dataset  from transformers import ClapFeatureExtractor from transformers.tes...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...rom transformers import ClapFeatureExtractor from transformers.testing_utils import require_torch, require_torchaudio from tra...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `transformers.trainer_utils`

Occurrences: 1

Context: ...ils import require_torch, require_torchaudio from transformers.trainer_utils import set_seed from transformers.utils.import_ut...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...m transformers.trainer_utils import set_seed from transformers.utils.import_utils import is_torch_available  from ...test_sequence_...

[View in documentation](test_feature_extraction_clap.py_docs.md)

### `unittest`

Occurrences: 2

Context: ... License.   import itertools import random import unittest  import numpy as np from datasets import load_dat...

[View in documentation](test_feature_extraction_clap.py_docs.md)

