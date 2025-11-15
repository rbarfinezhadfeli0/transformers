# Keywords: test_feature_extraction_wav2vec2.py

**File**: `tests/models/wav2vec2/test_feature_extraction_wav2vec2.py`
**Keywords extracted**: 68

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `SequenceFeatureExtractionTestMixin`

Occurrences: 2

Context: ......test_sequence_feature_extraction_common import SequenceFeatureExtractionTestMixin   global_rng = random.Random()   # Copied from te...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...Test(SequenceFeatureExtractionTestMixin, unittest.TestCase):     feature_extraction_class = Wav2Vec2FeatureE...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `Wav2Vec2Config`

Occurrences: 2

Context: ...est  import numpy as np  from transformers import Wav2Vec2Config, Wav2Vec2FeatureExtractor from transformers.testi...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `Wav2Vec2FeatureExtractionTest`

Occurrences: 1

Context: ...ech_inputs]          return speech_inputs   class Wav2Vec2FeatureExtractionTest(SequenceFeatureExtractionTestMixin, unittest.Test...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `Wav2Vec2FeatureExtractionTester`

Occurrences: 2

Context: ...(rng.random() * scale)      return values   class Wav2Vec2FeatureExtractionTester:     def __init__(         self,         parent, ...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...   class Wav2Vec2FeatureExtractionTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `_check_zero_mean_unit_variance`

Occurrences: 16

Context: ... = Wav2Vec2FeatureExtractionTester(self)      def _check_zero_mean_unit_variance(self, input_vector):         self.assertTrue(np.a...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `_flatten`

Occurrences: 2

Context: ..., equal_length=False, numpify=False):         def _flatten(list_of_lists):             return list(itertools...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...have their feature extractor return the         # attention_mask         model_id = "facebook/wav2vec2-base-960h" ...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `batch_encode_plus`

Occurrences: 1

Context: ...    # Tests that all call wrap to encode_plus and batch_encode_plus         feat_extract = self.feature_extraction_cl...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `batch_idx`

Occurrences: 1

Context: ...        rng = global_rng      values = []     for batch_idx in range(shape[0]):         values.append([])    ...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=7,         min_seq_length=400,         max_seq_le...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `do_normalize`

Occurrences: 5

Context: ...6000,         return_attention_mask=True,         do_normalize=True,     ):         self.parent = parent        ...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `do_not_pad`

Occurrences: 2

Context: ...)]          paddings = ["longest", "max_length", "do_not_pad"]         max_lengths = [None, 1600, None]       ...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `encode_plus`

Occurrences: 1

Context: ...call(self):         # Tests that all call wrap to encode_plus and batch_encode_plus         feat_extract = self...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `equal_length`

Occurrences: 2

Context: ...       }      def prepare_inputs_for_common(self, equal_length=False, numpify=False):         def _flatten(list_...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `feat_extract`

Occurrences: 18

Context: ...wrap to encode_plus and batch_encode_plus         feat_extract = self.feature_extraction_class(**self.feat_extra...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `feat_extract_norm`

Occurrences: 1

Context: ...tEqual(feat_extract.return_attention_mask, config.feat_extract_norm == "layer") ...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `feat_extract_tester`

Occurrences: 7

Context: ...atureExtractor      def setUp(self):         self.feat_extract_tester = Wav2Vec2FeatureExtractionTester(self)      def ...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `feature_extraction_class`

Occurrences: 7

Context: ...atureExtractionTestMixin, unittest.TestCase):     feature_extraction_class = Wav2Vec2FeatureExtractor      def setUp(self): ...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...recision_pad(self):         import torch          feature_extractor = self.feature_extraction_class(**self.feat_extra...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `feature_size`

Occurrences: 6

Context: ..._length=400,         max_seq_length=2000,         feature_size=1,         padding_value=0.0,         sampling_ra...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `floats_list`

Occurrences: 11

Context: ...ts.models.whisper.test_feature_extraction_whisper.floats_list def floats_list(shape, scale=1.0, rng=None, name=...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...v2vec2-base-960h"         config = Wav2Vec2Config.from_pretrained(model_id)         feat_extract = Wav2Vec2FeatureE...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `global_rng`

Occurrences: 2

Context: ...ommon import SequenceFeatureExtractionTestMixin   global_rng = random.Random()   # Copied from tests.models.wh...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `input_values`

Occurrences: 39

Context: ...at_extract(speech_inputs[0], return_tensors="np").input_values         encoded_sequences_2 = feat_extract(np_spe...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `input_vector`

Occurrences: 3

Context: ...lf)      def _check_zero_mean_unit_variance(self, input_vector):         self.assertTrue(np.all(np.mean(input_ve...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `itertools`

Occurrences: 2

Context: ...ons and # limitations under the License.   import itertools import random import unittest  import numpy as np...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `list_of_lists`

Occurrences: 2

Context: ...ength=False, numpify=False):         def _flatten(list_of_lists):             return list(itertools.chain(*list_o...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `max_length`

Occurrences: 15

Context: ...800, 1400, 200)]          paddings = ["longest", "max_length", "do_not_pad"]         max_lengths = [None, 1600...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `max_lengths`

Occurrences: 4

Context: ...= ["longest", "max_length", "do_not_pad"]         max_lengths = [None, 1600, None]         for max_length, padd...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `max_seq_length`

Occurrences: 6

Context: ...batch_size=7,         min_seq_length=400,         max_seq_length=2000,         feature_size=1,         padding_val...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `min_seq_length`

Occurrences: 5

Context: ...lf,         parent,         batch_size=7,         min_seq_length=400,         max_seq_length=2000,         feature...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `model_id`

Occurrences: 3

Context: ...actor return the         # attention_mask         model_id = "facebook/wav2vec2-base-960h"         config = ...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `np_processed`

Occurrences: 2

Context: ...[py_speech_inputs, np_speech_inputs]:             np_processed = feature_extractor.pad([{"input_values": inputs}...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `np_speech_inputs`

Occurrences: 8

Context: ...1, x))[0] for x in range(800, 1400, 200)]         np_speech_inputs = [np.asarray(speech_input) for speech_input in s...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...t itertools import random import unittest  import numpy as np  from transformers import Wav2Vec2Config, W...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `padding_value`

Occurrences: 5

Context: ..._seq_length=2000,         feature_size=1,         padding_value=0.0,         sampling_rate=16000,         return_...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `prepare_feat_extract_dict`

Occurrences: 7

Context: ...        self.do_normalize = do_normalize      def prepare_feat_extract_dict(self):         return {             "feature_size...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `prepare_inputs_for_common`

Occurrences: 1

Context: ...normalize": self.do_normalize,         }      def prepare_inputs_for_common(self, equal_length=False, numpify=False):        ...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `pt_processed`

Occurrences: 2

Context: ...sed.input_values.dtype == np.float32)             pt_processed = feature_extractor.pad([{"input_values": inputs}...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `py_speech_inputs`

Occurrences: 2

Context: ... = np.random.rand(100).astype(np.float64)         py_speech_inputs = np_speech_inputs.tolist()          for inputs i...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `random`

Occurrences: 5

Context: ...ions under the License.   import itertools import random import unittest  import numpy as np  from transfo...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...eExtractor from transformers.testing_utils import require_torch, slow  from ...test_sequence_feature_extraction_c...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `return_attention_mask`

Occurrences: 6

Context: ...g_value=0.0,         sampling_rate=16000,         return_attention_mask=True,         do_normalize=True,     ):         s...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `return_tensors`

Occurrences: 12

Context: ...oded_sequences_1 = feat_extract(speech_inputs[0], return_tensors="np").input_values         encoded_sequences_2 = ...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `sampling_rate`

Occurrences: 5

Context: ...eature_size=1,         padding_value=0.0,         sampling_rate=16000,         return_attention_mask=True,       ...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `seq_length_diff`

Occurrences: 2

Context: ...self.max_seq_length = max_seq_length         self.seq_length_diff = (self.max_seq_length - self.min_seq_length) // ...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...raction_class = Wav2Vec2FeatureExtractor      def setUp(self):         self.feat_extract_tester = Wav2Vec...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `speech_input`

Occurrences: 2

Context: ...400, 200)]         np_speech_inputs = [np.asarray(speech_input) for speech_input in speech_inputs]          # Te...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `speech_inputs`

Occurrences: 22

Context: ..._of_lists))          if equal_length:             speech_inputs = floats_list((self.batch_size, self.max_seq_leng...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `test_call`

Occurrences: 1

Context: ....var(input_vector, axis=0) - 1) < 1e-3))      def test_call(self):         # Tests that all call wrap to enco...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `test_double_precision_pad`

Occurrences: 1

Context: ...s.shape == (3, 1200))      @require_torch     def test_double_precision_pad(self):         import torch          feature_extr...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `test_feature_extraction_whisper`

Occurrences: 1

Context: ...dom.Random()   # Copied from tests.models.whisper.test_feature_extraction_whisper.floats_list def floats_list(shape, scale=1.0, rng...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `test_pretrained_checkpoints_are_set_correctly`

Occurrences: 1

Context: ...ch.float32)      @slow     @require_torch     def test_pretrained_checkpoints_are_set_correctly(self):         # this test makes sure that models...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `test_sequence_feature_extraction_common`

Occurrences: 1

Context: ...testing_utils import require_torch, slow  from ...test_sequence_feature_extraction_common import SequenceFeatureExtractionTestMixin   globa...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `test_zero_mean_unit_variance_normalization`

Occurrences: 1

Context: ...an_unit_variance(input_values[2][:1200])      def test_zero_mean_unit_variance_normalization(self):         feat_extract = self.feature_extrac...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `test_zero_mean_unit_variance_normalization_np`

Occurrences: 1

Context: ...lclose(enc_seq_1, enc_seq_2, atol=1e-3))      def test_zero_mean_unit_variance_normalization_np(self):         feat_extract = self.feature_extrac...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `test_zero_mean_unit_variance_normalization_trunc_np_longest`

Occurrences: 1

Context: ...zero_mean_unit_variance(input_values[2])      def test_zero_mean_unit_variance_normalization_trunc_np_longest(self):         feat_extract = self.feature_extrac...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `test_zero_mean_unit_variance_normalization_trunc_np_max_length`

Occurrences: 1

Context: ...an_unit_variance(input_values[2][:1200])      def test_zero_mean_unit_variance_normalization_trunc_np_max_length(self):         feat_extract = self.feature_extrac...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...onfig, Wav2Vec2FeatureExtractor from transformers.testing_utils import require_torch, slow  from ...test_sequence...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `tests.models.whisper.test_feature_extraction_whisper.floats_list`

Occurrences: 1

Context: ...in   global_rng = random.Random()   # Copied from tests.models.whisper.test_feature_extraction_whisper.floats_list def floats_list(shape, scale=1.0, rng=None, name=...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `torch`

Occurrences: 2

Context: ...f test_double_precision_pad(self):         import torch          feature_extractor = self.feature_extract...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `transformers`

Occurrences: 2

Context: ... random import unittest  import numpy as np  from transformers import Wav2Vec2Config, Wav2Vec2FeatureExtractor f...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ort Wav2Vec2Config, Wav2Vec2FeatureExtractor from transformers.testing_utils import require_torch, slow  from ...test_sequence...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

### `unittest`

Occurrences: 2

Context: ... License.   import itertools import random import unittest  import numpy as np  from transformers import Wav...

[View in documentation](test_feature_extraction_wav2vec2.py_docs.md)

