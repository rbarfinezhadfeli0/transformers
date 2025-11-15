# Keywords: test_feature_extraction_dac.py

**File**: `tests/models/dac/test_feature_extraction_dac.py`
**Keywords extracted**: 77

---

## Keyword Index

### `DacFeatureExtractionTest`

Occurrences: 1

Context: ...odecFeatureExtractionTest with Encodec->Dac class DacFeatureExtractionTest(SequenceFeatureExtractionTestMixin, unittest.Test...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `DacFeatureExtractionTester`

Occurrences: 2

Context: ...ecFeatureExtractionTester with Encodec->Dac class DacFeatureExtractionTester:     # Ignore copy     def __init__(         self...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `DacFeatureExtractor`

Occurrences: 4

Context: ...est  import numpy as np  from transformers import DacFeatureExtractor from transformers.testing_utils import require_to...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `EnCodecFeatureExtractionTest`

Occurrences: 1

Context: ...formers.tests.encodec.test_feature_extraction_dac.EnCodecFeatureExtractionTest with Encodec->Dac class DacFeatureExtractionTest(...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `EncodecFeatureExtractionTester`

Occurrences: 1

Context: ...formers.tests.encodec.test_feature_extraction_dac.EncodecFeatureExtractionTester with Encodec->Dac class DacFeatureExtractionTeste...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `SequenceFeatureExtractionTestMixin`

Occurrences: 2

Context: ......test_sequence_feature_extraction_common import SequenceFeatureExtractionTestMixin   if is_torch_available():     import torch   glo...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...Test(SequenceFeatureExtractionTestMixin, unittest.TestCase):     feature_extraction_class = DacFeatureExtrac...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...         with self.assertRaisesRegex(             ValueError,             "^Both padding and truncation were s...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...eatureExtractionTester:     # Ignore copy     def __init__(         self,         parent,         batch_size...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `_flatten`

Occurrences: 2

Context: ..., equal_length=False, numpify=False):         def _flatten(list_of_lists):             return list(itertools...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `_load_datasamples`

Occurrences: 3

Context: ...sed.input_values.dtype == torch.float32)      def _load_datasamples(self, num_samples):         from datasets import ...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...alues.shape, (1, 1, 93696))         torch.testing.assert_close(input_values[0, 0, :30], EXPECTED_INPUT_VALUES, r...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `audio_input`

Occurrences: 2

Context: ...1400, 200)]         np_audio_inputs = [np.asarray(audio_input) for audio_input in audio_inputs]          # Test...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `audio_input_end`

Occurrences: 2

Context: ...ECTED_INPUT_VALUES, rtol=1e-4, atol=1e-4)         audio_input_end = torch.tensor(input_audio[0][-30:], dtype=torch....

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `audio_inputs`

Occurrences: 9

Context: ..._of_lists))          if equal_length:             audio_inputs = floats_list((self.batch_size, self.max_seq_leng...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `audio_samples`

Occurrences: 2

Context: ...    # automatic decoding with librispeech         audio_samples = ds.sort("id")[:num_samples]["audio"]          r...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `batch_encode_plus`

Occurrences: 1

Context: ...    # Tests that all call wrap to encode_plus and batch_encode_plus         feat_extract = self.feature_extraction_cl...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `batch_idx`

Occurrences: 1

Context: ...        rng = global_rng      values = []     for batch_idx in range(shape[0]):         values.append([])    ...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=7,         min_seq_length=400,         max_seq_le...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...load_datasamples(self, num_samples):         from datasets import load_dataset          ds = load_dataset("h...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `encode_plus`

Occurrences: 1

Context: ...call(self):         # Tests that all call wrap to encode_plus and batch_encode_plus         feat_extract = self...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `equal_length`

Occurrences: 2

Context: ...       }      def prepare_inputs_for_common(self, equal_length=False, numpify=False):         def _flatten(list_...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `feat_extract`

Occurrences: 5

Context: ...wrap to encode_plus and batch_encode_plus         feat_extract = self.feature_extraction_class(**self.feat_extra...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `feat_extract_tester`

Occurrences: 3

Context: ...atureExtractor      def setUp(self):         self.feat_extract_tester = DacFeatureExtractionTester(self)      def test_...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `feature_extraction_class`

Occurrences: 3

Context: ...atureExtractionTestMixin, unittest.TestCase):     feature_extraction_class = DacFeatureExtractor      def setUp(self):      ...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `feature_extractor`

Occurrences: 12

Context: ...     def test_double_precision_pad(self):         feature_extractor = self.feature_extraction_class(**self.feat_extra...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `feature_size`

Occurrences: 6

Context: ..._length=400,         max_seq_length=2000,         feature_size=1,         padding_value=0.0,         sampling_ra...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `floats_list`

Occurrences: 5

Context: ...ts.models.whisper.test_feature_extraction_whisper.floats_list def floats_list(shape, scale=1.0, rng=None, name=...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `global_rng`

Occurrences: 2

Context: ...xin   if is_torch_available():     import torch   global_rng = random.Random()   # Copied from tests.models.wh...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `hop_length`

Occurrences: 5

Context: ...g_value=0.0,         sampling_rate=16000,         hop_length=512,     ):         self.parent = parent         ...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...tils import require_torch from transformers.utils.import_utils import is_torch_available  from ...test_sequence_...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `input_audio`

Occurrences: 10

Context: ....1057129e-03]         )         # fmt: on         input_audio = self._load_datasamples(1)         feature_extra...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `input_values`

Occurrences: 19

Context: ...eat_extract(audio_inputs[0], return_tensors="np").input_values         encoded_sequences_2 = feat_extract(np_aud...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...torch from transformers.utils.import_utils import is_torch_available  from ...test_sequence_feature_extraction_common ...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `itertools`

Occurrences: 2

Context: ...""Tests for the dac feature extractor."""  import itertools import random import unittest  import numpy as np...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...t          ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         # automati...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `list_of_lists`

Occurrences: 2

Context: ...ength=False, numpify=False):         def _flatten(list_of_lists):             return list(itertools.chain(*list_o...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...(self, num_samples):         from datasets import load_dataset          ds = load_dataset("hf-internal-testing/l...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `max_length`

Occurrences: 5

Context: ..._extractor(                 input_audio, padding="max_length", truncation=True, return_tensors="pt"           ...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `max_seq_length`

Occurrences: 6

Context: ...batch_size=7,         min_seq_length=400,         max_seq_length=2000,         feature_size=1,         padding_val...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `min_seq_length`

Occurrences: 5

Context: ...lf,         parent,         batch_size=7,         min_seq_length=400,         max_seq_length=2000,         feature...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `np_audio_inputs`

Occurrences: 6

Context: ...1, x))[0] for x in range(800, 1400, 200)]         np_audio_inputs = [np.asarray(audio_input) for audio_input in aud...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `np_processed`

Occurrences: 2

Context: ...n [py_audio_inputs, np_audio_inputs]:             np_processed = feature_extractor.pad([{"input_values": inputs}...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `num_samples`

Occurrences: 2

Context: ...= torch.float32)      def _load_datasamples(self, num_samples):         from datasets import load_dataset      ...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...t itertools import random import unittest  import numpy as np  from transformers import DacFeatureExtract...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `padded_outputs`

Occurrences: 2

Context: ...uts.shape, (2, 1, 48128))          # pad:         padded_outputs = feature_extractor(input_audio, padding=True, re...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `padding_value`

Occurrences: 5

Context: ..._seq_length=2000,         feature_size=1,         padding_value=0.0,         sampling_rate=16000,         hop_len...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `prepare_feat_extract_dict`

Occurrences: 3

Context: ...g_rate = sampling_rate      # Ignore copy     def prepare_feat_extract_dict(self):         return {             "feature_size...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `prepare_inputs_for_common`

Occurrences: 1

Context: ..."hop_length": self.hop_length,         }      def prepare_inputs_for_common(self, equal_length=False, numpify=False):        ...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `pt_processed`

Occurrences: 2

Context: ...sed.input_values.dtype == np.float32)             pt_processed = feature_extractor.pad([{"input_values": inputs}...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `py_audio_inputs`

Occurrences: 2

Context: ... = np.random.rand(100).astype(np.float64)         py_audio_inputs = np_audio_inputs.tolist()          for inputs in...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `random`

Occurrences: 5

Context: ...ac feature extractor."""  import itertools import random import unittest  import numpy as np  from transfo...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...eExtractor from transformers.testing_utils import require_torch from transformers.utils.import_utils import is_to...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `return_tensors`

Occurrences: 13

Context: ...coded_sequences_1 = feat_extract(audio_inputs[0], return_tensors="np").input_values         encoded_sequences_2 = ...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `sampling_rate`

Occurrences: 5

Context: ...eature_size=1,         padding_value=0.0,         sampling_rate=16000,         hop_length=512,     ):         sel...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `seq_length_diff`

Occurrences: 2

Context: ...        self.hop_length = hop_length         self.seq_length_diff = (self.max_seq_length - self.min_seq_length) // ...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...e_extraction_class = DacFeatureExtractor      def setUp(self):         self.feat_extract_tester = DacFeat...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `test_call`

Occurrences: 1

Context: ...ester = DacFeatureExtractionTester(self)      def test_call(self):         # Tests that all call wrap to enco...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `test_double_precision_pad`

Occurrences: 1

Context: ...lclose(enc_seq_1, enc_seq_2, atol=1e-3))      def test_double_precision_pad(self):         feature_extractor = self.feature_e...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `test_feature_extraction_dac`

Occurrences: 2

Context: ...re_torch # Copied from transformers.tests.encodec.test_feature_extraction_dac.EncodecFeatureExtractionTester with Encodec->Dac ...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `test_feature_extraction_whisper`

Occurrences: 1

Context: ...dom.Random()   # Copied from tests.models.whisper.test_feature_extraction_whisper.floats_list def floats_list(shape, scale=1.0, rng...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `test_integration`

Occurrences: 1

Context: ...turn [x["array"] for x in audio_samples]      def test_integration(self):         # fmt: off         EXPECTED_INPUT_...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `test_integration_stereo`

Occurrences: 1

Context: ... DAC model doesn't support stereo logic")     def test_integration_stereo(self):         pass      # Ignore copy     def te...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `test_sequence_feature_extraction_common`

Occurrences: 1

Context: ...s.import_utils import is_torch_available  from ...test_sequence_feature_extraction_common import SequenceFeatureExtractionTestMixin   if is...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `test_truncation_and_padding`

Occurrences: 1

Context: ...eo(self):         pass      # Ignore copy     def test_truncation_and_padding(self):         input_audio = self._load_datasampl...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...mers import DacFeatureExtractor from transformers.testing_utils import require_torch from transformers.utils.impo...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `tests.models.whisper.test_feature_extraction_whisper.floats_list`

Occurrences: 1

Context: ...ch   global_rng = random.Random()   # Copied from tests.models.whisper.test_feature_extraction_whisper.floats_list def floats_list(shape, scale=1.0, rng=None, name=...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `torch`

Occurrences: 7

Context: ...onTestMixin   if is_torch_available():     import torch   global_rng = random.Random()   # Copied from te...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `transformers`

Occurrences: 5

Context: ... random import unittest  import numpy as np  from transformers import DacFeatureExtractor from transformers.test...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...from transformers import DacFeatureExtractor from transformers.testing_utils import require_torch from transformers.utils.impo...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `transformers.tests.encodec.test_feature_extraction_dac.EnCodecFeatureExtractionTest`

Occurrences: 1

Context: ...eturn audio_inputs   @require_torch # Copied from transformers.tests.encodec.test_feature_extraction_dac.EnCodecFeatureExtractionTest with Encodec->Dac class DacFeatureExtractionTest(...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `transformers.tests.encodec.test_feature_extraction_dac.EncodecFeatureExtractionTester`

Occurrences: 1

Context: ...     return values   @require_torch # Copied from transformers.tests.encodec.test_feature_extraction_dac.EncodecFeatureExtractionTester with Encodec->Dac class DacFeatureExtractionTeste...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...nsformers.testing_utils import require_torch from transformers.utils.import_utils import is_torch_available  from ...test_sequence_...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `truncated_outputs`

Occurrences: 8

Context: ... sure you only set one.$",         ):             truncated_outputs = feature_extractor(                 input_audio,...

[View in documentation](test_feature_extraction_dac.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ractor."""  import itertools import random import unittest  import numpy as np  from transformers import Dac...

[View in documentation](test_feature_extraction_dac.py_docs.md)

