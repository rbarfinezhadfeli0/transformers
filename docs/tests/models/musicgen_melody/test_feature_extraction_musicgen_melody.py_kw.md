# Keywords: test_feature_extraction_musicgen_melody.py

**File**: `tests/models/musicgen_melody/test_feature_extraction_musicgen_melody.py`
**Keywords extracted**: 94

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `MusicgenMelodyFeatureExtractionTest`

Occurrences: 1

Context: ...inputs   @require_torchaudio @require_torch class MusicgenMelodyFeatureExtractionTest(SequenceFeatureExtractionTestMixin, unittest.Test...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `MusicgenMelodyFeatureExtractionTester`

Occurrences: 2

Context: ...velope   @require_torch @require_torchaudio class MusicgenMelodyFeatureExtractionTester:     def __init__(         self,         parent, ...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `MusicgenMelodyFeatureExtractor`

Occurrences: 3

Context: ...):     import torch      from transformers import MusicgenMelodyFeatureExtractor   global_rng = random.Random()   # Copied from te...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `SequenceFeatureExtractionTestMixin`

Occurrences: 2

Context: ......test_sequence_feature_extraction_common import SequenceFeatureExtractionTestMixin   if is_torchaudio_available():     import torch ...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...(**self.feat_extract_dict)          with tempfile.TemporaryDirectory() as tmpdirname:             saved_file = feat_ex...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...Test(SequenceFeatureExtractionTestMixin, unittest.TestCase):     feature_extraction_class = MusicgenMelodyFe...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `WhisperFeatureExtractionTest`

Occurrences: 1

Context: ...ts.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTest.test_double_precision_pad with input_features->in...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `WhisperFeatureExtractionTester`

Occurrences: 1

Context: ...ts.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTester.prepare_inputs_for_common     def prepare_inputs_...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ss MusicgenMelodyFeatureExtractionTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `_flatten`

Occurrences: 1

Context: ..., equal_length=False, numpify=False):         def _flatten(list_of_lists):             return list(itertools...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `audio_length`

Occurrences: 1

Context: ...          # (batch_size, num_stems, channel_size, audio_length)         inputs = torch.rand([4, 5, 2, 44000])   ...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `batch_encode_plus`

Occurrences: 2

Context: ...    # Tests that all call wrap to encode_plus and batch_encode_plus         feature_extractor = self.feature_extracti...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `batch_idx`

Occurrences: 1

Context: ...        rng = global_rng      values = []     for batch_idx in range(shape[0]):         values.append([])    ...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...f __init__(         self,         parent,         batch_size=7,         min_seq_length=400,         max_seq_le...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `bip_duration`

Occurrences: 3

Context: ...est_modeling_musicgen.get_bip_bip def get_bip_bip(bip_duration=0.125, duration=0.5, sample_rate=32000):     """P...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `channel_size`

Occurrences: 1

Context: ...xtract_dict())          # (batch_size, num_stems, channel_size, audio_length)         inputs = torch.rand([4, 5,...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `check_json_file_has_correct_format`

Occurrences: 2

Context: ... np  from transformers.testing_utils import (     check_json_file_has_correct_format,     require_torch,     require_torchaudio, ) fro...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `dict_first`

Occurrences: 4

Context: ...action_class.from_pretrained(tmpdirname)          dict_first = feat_extract_first.to_dict()         dict_secon...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `dict_second`

Occurrences: 4

Context: ...dict_first = feat_extract_first.to_dict()         dict_second = feat_extract_second.to_dict()         self.asse...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `encode_plus`

Occurrences: 2

Context: ...call(self):         # Tests that all call wrap to encode_plus and batch_encode_plus         feature_extractor =...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `equal_length`

Occurrences: 2

Context: ...or_common     def prepare_inputs_for_common(self, equal_length=False, numpify=False):         def _flatten(list_...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `feat_extract`

Occurrences: 1

Context: ...       json_file_path = os.path.join(tmpdirname, "feat_extract.json")             feat_extract_first.to_json_fil...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `feat_extract_dict`

Occurrences: 2

Context: ...ract_first = self.feature_extraction_class(**self.feat_extract_dict)          with tempfile.TemporaryDirectory() as t...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `feat_extract_first`

Occurrences: 6

Context: ...t_extract_from_and_save_pretrained(self):         feat_extract_first = self.feature_extraction_class(**self.feat_extra...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `feat_extract_second`

Occurrences: 4

Context: ...n_file_has_correct_format(saved_file)             feat_extract_second = self.feature_extraction_class.from_pretrained(t...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `feat_extract_tester`

Occurrences: 4

Context: ...le() else None      def setUp(self):         self.feat_extract_tester = MusicgenMelodyFeatureExtractionTester(self)    ...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `feature_extraction_class`

Occurrences: 8

Context: ...atureExtractionTestMixin, unittest.TestCase):     feature_extraction_class = MusicgenMelodyFeatureExtractor if is_torchaudio...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `feature_extractor`

Occurrences: 18

Context: ...wrap to encode_plus and batch_encode_plus         feature_extractor = self.feature_extraction_class(**self.feat_extra...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `feature_size`

Occurrences: 10

Context: ..._length=400,         max_seq_length=2000,         feature_size=12,         padding_value=0.0,         sampling_r...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `floats_list`

Occurrences: 6

Context: ...ts.models.whisper.test_feature_extraction_whisper.floats_list def floats_list(shape, scale=1.0, rng=None, name=...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...at_extract_second = self.feature_extraction_class.from_json_file(json_file_path)          dict_first = feat_extrac...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...at_extract_second = self.feature_extraction_class.from_pretrained(tmpdirname)          dict_first = feat_extract_fi...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `get_bip_bip`

Occurrences: 4

Context: ...from tests.models.musicgen.test_modeling_musicgen.get_bip_bip def get_bip_bip(bip_duration=0.125, duration=0.5,...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `global_rng`

Occurrences: 2

Context: ...nsformers import MusicgenMelodyFeatureExtractor   global_rng = random.Random()   # Copied from tests.models.wh...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...    require_torchaudio, ) from transformers.utils.import_utils import is_torchaudio_available  from ...test_sequ...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `input_features`

Occurrences: 28

Context: ...eech_inputs]          # Test feature size         input_features = feature_extractor(np_speech_inputs, padding=Tru...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `input_speech`

Occurrences: 2

Context: ...    EXPECTED_INPUT_FEATURES[1, :, 9] = 1          input_speech = [get_bip_bip(duration=0.5), get_bip_bip(duratio...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `is_torchaudio_available`

Occurrences: 3

Context: ...io, ) from transformers.utils.import_utils import is_torchaudio_available  from ...test_sequence_feature_extraction_common ...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `itertools`

Occurrences: 2

Context: ...ons and # limitations under the License.   import itertools import math import os import random import tempfi...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `json_file_path`

Occurrences: 3

Context: ...e.TemporaryDirectory() as tmpdirname:             json_file_path = os.path.join(tmpdirname, "feat_extract.json")  ...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `list_of_lists`

Occurrences: 2

Context: ...ength=False, numpify=False):         def _flatten(list_of_lists):             return list(itertools.chain(*list_o...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `math`

Occurrences: 2

Context: ...ions under the License.   import itertools import math import os import random import tempfile import un...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `max_seq_length`

Occurrences: 6

Context: ...batch_size=7,         min_seq_length=400,         max_seq_length=2000,         feature_size=12,         padding_va...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `min_seq_length`

Occurrences: 5

Context: ...lf,         parent,         batch_size=7,         min_seq_length=400,         max_seq_length=2000,         feature...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `np_processed`

Occurrences: 2

Context: ...[py_speech_inputs, np_speech_inputs]:             np_processed = feature_extractor.pad([{"input_features": input...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `np_speech_inputs`

Occurrences: 9

Context: ...1, x))[0] for x in range(800, 1400, 200)]         np_speech_inputs = [np.asarray(speech_input) for speech_input in s...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `num_chroma`

Occurrences: 1

Context: ...    self.feature_size = feature_size         self.num_chroma = feature_size      def prepare_feat_extract_dict...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `num_stems`

Occurrences: 1

Context: ...pare_feat_extract_dict())          # (batch_size, num_stems, channel_size, audio_length)         inputs = tor...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...rt random import tempfile import unittest  import numpy as np  from transformers.testing_utils import (  ...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `padding_value`

Occurrences: 5

Context: ...seq_length=2000,         feature_size=12,         padding_value=0.0,         sampling_rate=4_000,         return_...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `prepare_feat_extract_dict`

Occurrences: 4

Context: ...e         self.num_chroma = feature_size      def prepare_feat_extract_dict(self):         return {             "feature_size...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `prepare_inputs_for_common`

Occurrences: 2

Context: ...extraction_whisper.WhisperFeatureExtractionTester.prepare_inputs_for_common     def prepare_inputs_for_common(self, equal_len...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `pt_processed`

Occurrences: 2

Context: ...d.input_features.dtype == np.float32)             pt_processed = feature_extractor.pad([{"input_features": input...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `py_speech_inputs`

Occurrences: 2

Context: ...p.random.rand(100, 32).astype(np.float64)         py_speech_inputs = np_speech_inputs.tolist()          for inputs i...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `random`

Occurrences: 5

Context: ....   import itertools import math import os import random import tempfile import unittest  import numpy as ...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...ort (     check_json_file_has_correct_format,     require_torch,     require_torchaudio, ) from transformers.util...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `require_torchaudio`

Occurrences: 4

Context: ...n_file_has_correct_format,     require_torch,     require_torchaudio, ) from transformers.utils.import_utils import is...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `return_attention_mask`

Occurrences: 5

Context: ...g_value=0.0,         sampling_rate=4_000,         return_attention_mask=True,     ):         self.parent = parent        ...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `return_tensors`

Occurrences: 12

Context: ...feature_extractor(np_speech_inputs, padding=True, return_tensors="np").input_features         self.assertTrue(inpu...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `sample_rate`

Occurrences: 3

Context: ...def get_bip_bip(bip_duration=0.125, duration=0.5, sample_rate=32000):     """Produces a series of 'bip bip' sou...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `sampling_rate`

Occurrences: 5

Context: ...ature_size=12,         padding_value=0.0,         sampling_rate=4_000,         return_attention_mask=True,     ):...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...name:             saved_file = feat_extract_first.save_pretrained(tmpdirname)[0]             check_json_file_has_co...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `saved_file`

Occurrences: 2

Context: ...e.TemporaryDirectory() as tmpdirname:             saved_file = feat_extract_first.save_pretrained(tmpdirname)[...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `seq_length_diff`

Occurrences: 2

Context: ...self.max_seq_length = max_seq_length         self.seq_length_diff = (self.max_seq_length - self.min_seq_length) // ...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...r if is_torchaudio_available() else None      def setUp(self):         self.feat_extract_tester = Musicge...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `speech_input`

Occurrences: 2

Context: ...400, 200)]         np_speech_inputs = [np.asarray(speech_input) for speech_input in speech_inputs]          # Te...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `speech_inputs`

Occurrences: 12

Context: ..._of_lists))          if equal_length:             speech_inputs = [floats_list((self.max_seq_length, self.feature...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...rtools import math import os import random import tempfile import unittest  import numpy as np  from transfo...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `test_call`

Occurrences: 1

Context: ...elf.assertEqual(dict_first, dict_second)      def test_call(self):         # Tests that all call wrap to enco...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `test_call_from_demucs`

Occurrences: 1

Context: ...q_2, atol=1e-3))      @require_torchaudio     def test_call_from_demucs(self):         # Tests that all call wrap to enco...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `test_double_precision_pad`

Occurrences: 2

Context: ...e_extraction_whisper.WhisperFeatureExtractionTest.test_double_precision_pad with input_features->input_features     def test_...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `test_feat_extract_from_and_save_pretrained`

Occurrences: 2

Context: ...ion_seamless_m4t.SeamlessM4TFeatureExtractionTest.test_feat_extract_from_and_save_pretrained     def test_feat_extract_from_and_save_pretraine...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `test_feat_extract_to_json_file`

Occurrences: 2

Context: ...ion_seamless_m4t.SeamlessM4TFeatureExtractionTest.test_feat_extract_to_json_file     def test_feat_extract_to_json_file(self):    ...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `test_feature_extraction_whisper`

Occurrences: 3

Context: ...dom.Random()   # Copied from tests.models.whisper.test_feature_extraction_whisper.floats_list def floats_list(shape, scale=1.0, rng...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `test_integration`

Occurrences: 1

Context: ...d.input_features.dtype == torch.float32)      def test_integration(self):         EXPECTED_INPUT_FEATURES = torch.ze...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `test_modeling_musicgen`

Occurrences: 1

Context: ...turn values   # Copied from tests.models.musicgen.test_modeling_musicgen.get_bip_bip def get_bip_bip(bip_duration=0.125, d...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `test_sequence_feature_extraction_common`

Occurrences: 1

Context: ...ort_utils import is_torchaudio_available  from ...test_sequence_feature_extraction_common import SequenceFeatureExtractionTestMixin   if is...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...t unittest  import numpy as np  from transformers.testing_utils import (     check_json_file_has_correct_format, ...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `tests.models.musicgen.test_modeling_musicgen.get_bip_bip`

Occurrences: 1

Context: ...dom() * scale)      return values   # Copied from tests.models.musicgen.test_modeling_musicgen.get_bip_bip def get_bip_bip(bip_duration=0.125, duration=0.5,...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `tests.models.seamless_m4t.test_feature_extraction_seamless_m4t.SeamlessM4TFeatureExtractionTest.test_feat_extract_from_and_save_pretrained`

Occurrences: 1

Context: ...yFeatureExtractionTester(self)      # Copied from tests.models.seamless_m4t.test_feature_extraction_seamless_m4t.SeamlessM4TFeatureExtractionTest.test_feat_extract_from_and_save_pretrained     def test_feat_extract_from_and_save_pretraine...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `tests.models.seamless_m4t.test_feature_extraction_seamless_m4t.SeamlessM4TFeatureExtractionTest.test_feat_extract_to_json_file`

Occurrences: 1

Context: ...Equal(dict_first, dict_second)      # Copied from tests.models.seamless_m4t.test_feature_extraction_seamless_m4t.SeamlessM4TFeatureExtractionTest.test_feat_extract_to_json_file     def test_feat_extract_to_json_file(self):    ...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `tests.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTest.test_double_precision_pad`

Occurrences: 1

Context: ...input_features[0], atol=1e-3))      # Copied from tests.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTest.test_double_precision_pad with input_features->input_features     def test_...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `tests.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTester.prepare_inputs_for_common`

Occurrences: 1

Context: ...turn_attention_mask,         }      # Copied from tests.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTester.prepare_inputs_for_common     def prepare_inputs_for_common(self, equal_len...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `tests.models.whisper.test_feature_extraction_whisper.floats_list`

Occurrences: 1

Context: ...or   global_rng = random.Random()   # Copied from tests.models.whisper.test_feature_extraction_whisper.floats_list def floats_list(shape, scale=1.0, rng=None, name=...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `time_period`

Occurrences: 2

Context: ...  wav = np.cos(2 * math.pi * 440 * timesteps)     time_period = (timesteps % (2 * bip_duration)) / (2 * bip_dur...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `to_dict`

Occurrences: 4

Context: ...dirname)          dict_first = feat_extract_first.to_dict()         dict_second = feat_extract_second.to_di...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `to_json_file`

Occurrences: 1

Context: ...eat_extract.json")             feat_extract_first.to_json_file(json_file_path)             feat_extract_second =...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `torch`

Occurrences: 5

Context: ...tMixin   if is_torchaudio_available():     import torch      from transformers import MusicgenMelodyFeatu...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...empfile import unittest  import numpy as np  from transformers.testing_utils import (     check_json_file_has_co...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...empfile import unittest  import numpy as np  from transformers.testing_utils import (     check_json_file_has_correct_format, ...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...    require_torch,     require_torchaudio, ) from transformers.utils.import_utils import is_torchaudio_available  from ...test_sequ...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...th import os import random import tempfile import unittest  import numpy as np  from transformers.testing_ut...

[View in documentation](test_feature_extraction_musicgen_melody.py_docs.md)

