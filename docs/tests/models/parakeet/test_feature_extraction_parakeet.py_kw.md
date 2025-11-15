# Keywords: test_feature_extraction_parakeet.py

**File**: `tests/models/parakeet/test_feature_extraction_parakeet.py`
**Keywords extracted**: 60

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `ParakeetFeatureExtractionTest`

Occurrences: 1

Context: ...eech_inputs]         return speech_inputs   class ParakeetFeatureExtractionTest(SequenceFeatureExtractionTestMixin, unittest.Test...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `ParakeetFeatureExtractionTester`

Occurrences: 2

Context: ...(rng.random() * scale)      return values   class ParakeetFeatureExtractionTester:     def __init__(         self,         parent, ...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `ParakeetFeatureExtractor`

Occurrences: 4

Context: ...est  import numpy as np  from transformers import ParakeetFeatureExtractor from transformers.testing_utils import require_to...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `SequenceFeatureExtractionTestMixin`

Occurrences: 2

Context: ......test_sequence_feature_extraction_common import SequenceFeatureExtractionTestMixin   if is_torch_available():     import torch  if i...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...Test(SequenceFeatureExtractionTestMixin, unittest.TestCase):     feature_extraction_class = ParakeetFeatureE...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `WhisperFeatureExtractionTester`

Occurrences: 1

Context: ...ts.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTester.prepare_inputs_for_common     def prepare_inputs_...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...   class ParakeetFeatureExtractionTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `_flatten`

Occurrences: 1

Context: ..., equal_length=False, numpify=False):         def _flatten(list_of_lists):             return list(itertools...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `_load_datasamples`

Occurrences: 3

Context: ... = ParakeetFeatureExtractionTester(self)      def _load_datasamples(self, num_samples):         ds = load_dataset("hf...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...atures.shape, (1, 586, 80))         torch.testing.assert_close(inputs.input_features[0, 100, :30], EXPECTED_INPU...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `attention_mask`

Occurrences: 4

Context: ...1e-4, rtol=1e-4)          self.assertEqual(inputs.attention_mask.shape, (1, 586))         # last frame should be m...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `batch_idx`

Occurrences: 1

Context: ...        rng = global_rng      values = []     for batch_idx in range(shape[0]):         values.append([])    ...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=7,         min_seq_length=400,         max_seq_le...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...mport torch  if is_datasets_available():     from datasets import load_dataset  global_rng = random.Random()...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `equal_length`

Occurrences: 2

Context: ...or_common     def prepare_inputs_for_common(self, equal_length=False, numpify=False):         def _flatten(list_...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `feat_extract_tester`

Occurrences: 1

Context: ...atureExtractor      def setUp(self):         self.feat_extract_tester = ParakeetFeatureExtractionTester(self)      def ...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `feature_extraction_class`

Occurrences: 1

Context: ...atureExtractionTestMixin, unittest.TestCase):     feature_extraction_class = ParakeetFeatureExtractor      def setUp(self): ...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `feature_extractor`

Occurrences: 4

Context: ... input_speech = self._load_datasamples(1)         feature_extractor = ParakeetFeatureExtractor()         inputs = fea...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `feature_size`

Occurrences: 7

Context: ..._length=400,         max_seq_length=2000,         feature_size=80,         hop_length=160,         win_length=40...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `floats_list`

Occurrences: 3

Context: ... load_dataset  global_rng = random.Random()   def floats_list(shape, scale=1.0, rng=None, name=None):     """Cr...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `global_rng`

Occurrences: 2

Context: ...ailable():     from datasets import load_dataset  global_rng = random.Random()   def floats_list(shape, scale=...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `hop_length`

Occurrences: 5

Context: ...seq_length=2000,         feature_size=80,         hop_length=160,         win_length=400,         n_fft=512,  ...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `input_features`

Occurrences: 4

Context: ...rn_tensors="pt")          self.assertEqual(inputs.input_features.shape, (1, 586, 80))         torch.testing.assert...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `input_speech`

Occurrences: 4

Context: ...           ]         )         # fmt: on          input_speech = self._load_datasamples(1)         feature_extra...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `is_datasets_available`

Occurrences: 2

Context: ...port require_torch from transformers.utils import is_datasets_available, is_torch_available  from ...test_sequence_featur...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ... transformers.utils import is_datasets_available, is_torch_available  from ...test_sequence_feature_extraction_common ...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `itertools`

Occurrences: 2

Context: ...e for the Parakeet feature extraction."""  import itertools import random import unittest  import numpy as np...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...):         ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         # automati...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `list_of_lists`

Occurrences: 2

Context: ...ength=False, numpify=False):         def _flatten(list_of_lists):             return list(itertools.chain(*list_o...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...is_datasets_available():     from datasets import load_dataset  global_rng = random.Random()   def floats_list(s...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `max_seq_length`

Occurrences: 6

Context: ...batch_size=7,         min_seq_length=400,         max_seq_length=2000,         feature_size=80,         hop_length...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `min_seq_length`

Occurrences: 5

Context: ...lf,         parent,         batch_size=7,         min_seq_length=400,         max_seq_length=2000,         feature...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `n_fft`

Occurrences: 5

Context: ...  hop_length=160,         win_length=400,         n_fft=512,         sampling_rate=16000,         padding...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `num_samples`

Occurrences: 2

Context: ...tionTester(self)      def _load_datasamples(self, num_samples):         ds = load_dataset("hf-internal-testing/...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...t itertools import random import unittest  import numpy as np  from transformers import ParakeetFeatureEx...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `padding_value`

Occurrences: 5

Context: ...  n_fft=512,         sampling_rate=16000,         padding_value=0.0,     ):         self.parent = parent         ...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `prepare_feat_extract_dict`

Occurrences: 1

Context: ...      self.padding_value = padding_value      def prepare_feat_extract_dict(self):         return {             "feature_size...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `prepare_inputs_for_common`

Occurrences: 2

Context: ...extraction_whisper.WhisperFeatureExtractionTester.prepare_inputs_for_common     def prepare_inputs_for_common(self, equal_len...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `random`

Occurrences: 4

Context: ...t feature extraction."""  import itertools import random import unittest  import numpy as np  from transfo...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...eExtractor from transformers.testing_utils import require_torch from transformers.utils import is_datasets_availa...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...         inputs = feature_extractor(input_speech, return_tensors="pt")          self.assertEqual(inputs.input_feat...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `sampling_rate`

Occurrences: 5

Context: ...       win_length=400,         n_fft=512,         sampling_rate=16000,         padding_value=0.0,     ):         ...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `seq_length_diff`

Occurrences: 2

Context: ...self.max_seq_length = max_seq_length         self.seq_length_diff = (self.max_seq_length - self.min_seq_length) // ...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...raction_class = ParakeetFeatureExtractor      def setUp(self):         self.feat_extract_tester = Parakee...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `speech_inputs`

Occurrences: 5

Context: ..._of_lists))          if equal_length:             speech_inputs = [floats_list((self.max_seq_length, self.feature...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `speech_samples`

Occurrences: 2

Context: ...    # automatic decoding with librispeech         speech_samples = ds.sort("id")[:num_samples]["audio"]          r...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `test_feature_extraction_whisper`

Occurrences: 1

Context: ...        }      # Copied from tests.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTester.prepare_inputs_for...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `test_sequence_feature_extraction_common`

Occurrences: 1

Context: ...s_datasets_available, is_torch_available  from ...test_sequence_feature_extraction_common import SequenceFeatureExtractionTestMixin   if is...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `test_torch_integration`

Occurrences: 1

Context: ... x in speech_samples]      @require_torch     def test_torch_integration(self):         """         reproducer: https://gi...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `test_torch_integration_batch`

Occurrences: 1

Context: ...tion_mask.sum(), 585)      @require_torch     def test_torch_integration_batch(self):         """         reproducer: https://gi...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...import ParakeetFeatureExtractor from transformers.testing_utils import require_torch from transformers.utils impo...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `tests.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTester.prepare_inputs_for_common`

Occurrences: 1

Context: ... self.padding_value,         }      # Copied from tests.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTester.prepare_inputs_for_common     def prepare_inputs_for_common(self, equal_len...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `torch`

Occurrences: 5

Context: ...onTestMixin   if is_torch_available():     import torch  if is_datasets_available():     from datasets im...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `transformers`

Occurrences: 3

Context: ... random import unittest  import numpy as np  from transformers import ParakeetFeatureExtractor from transformers...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...transformers import ParakeetFeatureExtractor from transformers.testing_utils import require_torch from transformers.utils impo...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...nsformers.testing_utils import require_torch from transformers.utils import is_datasets_available, is_torch_available ...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...action."""  import itertools import random import unittest  import numpy as np  from transformers import Par...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

### `win_length`

Occurrences: 5

Context: ... feature_size=80,         hop_length=160,         win_length=400,         n_fft=512,         sampling_rate=160...

[View in documentation](test_feature_extraction_parakeet.py_docs.md)

