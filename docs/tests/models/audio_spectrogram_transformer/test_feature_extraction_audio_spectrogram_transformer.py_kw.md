# Keywords: test_feature_extraction_audio_spectrogram_transformer.py

**File**: `tests/models/audio_spectrogram_transformer/test_feature_extraction_audio_spectrogram_transformer.py`
**Keywords extracted**: 92

---

## Keyword Index

### `ASTFeatureExtractionTest`

Occurrences: 2

Context: ...inputs   @require_torch @require_torchaudio class ASTFeatureExtractionTest(SequenceFeatureExtractionTestMixin, unittest.Test...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `ASTFeatureExtractionTester`

Occurrences: 2

Context: ...(rng.random() * scale)      return values   class ASTFeatureExtractionTester:     def __init__(         self,         parent, ...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `ASTFeatureExtractionWithoutTorchaudioTest`

Occurrences: 1

Context: ....is_speech_available",     lambda: False, ) class ASTFeatureExtractionWithoutTorchaudioTest(ASTFeatureExtractionTest):     def test_using_aud...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `ASTFeatureExtractor`

Occurrences: 3

Context: ...est  import numpy as np  from transformers import ASTFeatureExtractor from transformers.testing_utils import check_json...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `SequenceFeatureExtractionTestMixin`

Occurrences: 2

Context: ......test_sequence_feature_extraction_common import SequenceFeatureExtractionTestMixin   global_rng = random.Random()  if is_torch_avail...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...(**self.feat_extract_dict)          with tempfile.TemporaryDirectory() as tmpdirname:             saved_file = feat_ex...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...Test(SequenceFeatureExtractionTestMixin, unittest.TestCase):     feature_extraction_class = ASTFeatureExtrac...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...alues   class ASTFeatureExtractionTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `_flatten`

Occurrences: 2

Context: ..., equal_length=False, numpify=False):         def _flatten(list_of_lists):             return list(itertools...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `_load_datasamples`

Occurrences: 2

Context: ...sed.input_values.dtype == torch.float32)      def _load_datasamples(self, num_samples):         from datasets import ...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...lues.shape, (1, 1024, 128))         torch.testing.assert_close(input_values[0, 0, :30], EXPECTED_INPUT_VALUES, r...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `audio_spectrogram_transformer`

Occurrences: 2

Context: ...ch @unittest.mock.patch(     "transformers.models.audio_spectrogram_transformer.feature_extraction_audio_spectrogram_transformer....

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `audio_utils`

Occurrences: 1

Context: ...g_audio_utils(self):         # Tests that it uses audio_utils instead of torchaudio         feat_extract = self...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `batch_encode_plus`

Occurrences: 1

Context: ...    # Tests that all call wrap to encode_plus and batch_encode_plus         feat_extract = self.feature_extraction_cl...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `batch_idx`

Occurrences: 1

Context: ...        rng = global_rng      values = []     for batch_idx in range(shape[0]):         values.append([])    ...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=7,         min_seq_length=400,         max_seq_le...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `check_json_file_has_correct_format`

Occurrences: 2

Context: ...eExtractor from transformers.testing_utils import check_json_file_has_correct_format, require_torch, require_torchaudio from transform...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...load_datasamples(self, num_samples):         from datasets import load_dataset          ds = load_dataset("h...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `dict_first`

Occurrences: 4

Context: ...action_class.from_pretrained(tmpdirname)          dict_first = feat_extract_first.to_dict()         dict_secon...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `dict_second`

Occurrences: 4

Context: ...dict_first = feat_extract_first.to_dict()         dict_second = feat_extract_second.to_dict()         self.asse...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `do_normalize`

Occurrences: 5

Context: ...6000,         return_attention_mask=True,         do_normalize=True,     ):         self.parent = parent        ...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `encode_plus`

Occurrences: 1

Context: ...call(self):         # Tests that all call wrap to encode_plus and batch_encode_plus         feat_extract = self...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `equal_length`

Occurrences: 2

Context: ...       }      def prepare_inputs_for_common(self, equal_length=False, numpify=False):         def _flatten(list_...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `feat_extract`

Occurrences: 11

Context: ...wrap to encode_plus and batch_encode_plus         feat_extract = self.feature_extraction_class(**self.feat_extra...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `feat_extract_dict`

Occurrences: 2

Context: ...ract_first = self.feature_extraction_class(**self.feat_extract_dict)          with tempfile.TemporaryDirectory() as t...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `feat_extract_first`

Occurrences: 6

Context: ...t_extract_from_and_save_pretrained(self):         feat_extract_first = self.feature_extraction_class(**self.feat_extra...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `feat_extract_second`

Occurrences: 4

Context: ...n_file_has_correct_format(saved_file)             feat_extract_second = self.feature_extraction_class.from_pretrained(t...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `feat_extract_tester`

Occurrences: 4

Context: ...atureExtractor      def setUp(self):         self.feat_extract_tester = ASTFeatureExtractionTester(self)      def test_...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `feature_extraction_audio_spectrogram_transformer`

Occurrences: 2

Context: ...transformers.models.audio_spectrogram_transformer.feature_extraction_audio_spectrogram_transformer.is_speech_available",     lambda: False, ) class ...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `feature_extraction_class`

Occurrences: 8

Context: ...atureExtractionTestMixin, unittest.TestCase):     feature_extraction_class = ASTFeatureExtractor      def setUp(self):      ...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `feature_extractor`

Occurrences: 5

Context: ...recision_pad(self):         import torch          feature_extractor = self.feature_extraction_class(**self.feat_extra...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `feature_size`

Occurrences: 6

Context: ..._length=400,         max_seq_length=2000,         feature_size=1,         padding_value=0.0,         sampling_ra...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `floats_list`

Occurrences: 6

Context: ...ts.models.whisper.test_feature_extraction_whisper.floats_list def floats_list(shape, scale=1.0, rng=None, name=...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...at_extract_second = self.feature_extraction_class.from_json_file(json_file_path)          dict_first = feat_extrac...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...at_extract_second = self.feature_extraction_class.from_pretrained(tmpdirname)          dict_first = feat_extract_fi...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `global_rng`

Occurrences: 2

Context: ...ommon import SequenceFeatureExtractionTestMixin   global_rng = random.Random()  if is_torch_available():     i...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...torch, require_torchaudio from transformers.utils.import_utils import is_torch_available  from ...test_sequence_...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `input_speech`

Occurrences: 2

Context: ...65, -0.7869]         )         # fmt: on          input_speech = self._load_datasamples(1)         feature_extra...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `input_values`

Occurrences: 14

Context: ...at_extract(speech_inputs[0], return_tensors="np").input_values         encoded_sequences_2 = feat_extract(np_spe...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `is_speech_available`

Occurrences: 3

Context: ....feature_extraction_audio_spectrogram_transformer.is_speech_available",     lambda: False, ) class ASTFeatureExtraction...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...audio from transformers.utils.import_utils import is_torch_available  from ...test_sequence_feature_extraction_common ...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `itertools`

Occurrences: 2

Context: ...ons and # limitations under the License.   import itertools import os import random import tempfile import un...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `json_file_path`

Occurrences: 3

Context: ...e.TemporaryDirectory() as tmpdirname:             json_file_path = os.path.join(tmpdirname, "feat_extract.json")  ...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...t          ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         # automati...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `list_of_lists`

Occurrences: 2

Context: ...ength=False, numpify=False):         def _flatten(list_of_lists):             return list(itertools.chain(*list_o...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...(self, num_samples):         from datasets import load_dataset          ds = load_dataset("hf-internal-testing/l...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `max_seq_length`

Occurrences: 6

Context: ...batch_size=7,         min_seq_length=400,         max_seq_length=2000,         feature_size=1,         padding_val...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `mel_filters`

Occurrences: 1

Context: ...))         self.assertTrue(hasattr(feat_extract, "mel_filters"))          from transformers.models.audio_spectr...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `min_seq_length`

Occurrences: 5

Context: ...lf,         parent,         batch_size=7,         min_seq_length=400,         max_seq_length=2000,         feature...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `np_processed`

Occurrences: 2

Context: ...[py_speech_inputs, np_speech_inputs]:             np_processed = feature_extractor.pad([{"input_values": inputs}...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `np_speech_inputs`

Occurrences: 8

Context: ...1, x))[0] for x in range(800, 1400, 200)]         np_speech_inputs = [np.asarray(speech_input) for speech_input in s...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `num_samples`

Occurrences: 2

Context: ...= torch.float32)      def _load_datasamples(self, num_samples):         from datasets import load_dataset      ...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...rt random import tempfile import unittest  import numpy as np  from transformers import ASTFeatureExtract...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `padding_value`

Occurrences: 5

Context: ..._seq_length=2000,         feature_size=1,         padding_value=0.0,         sampling_rate=16000,         return_...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `prepare_feat_extract_dict`

Occurrences: 4

Context: ...        self.do_normalize = do_normalize      def prepare_feat_extract_dict(self):         return {             "feature_size...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `prepare_inputs_for_common`

Occurrences: 1

Context: ...normalize": self.do_normalize,         }      def prepare_inputs_for_common(self, equal_length=False, numpify=False):        ...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `pt_processed`

Occurrences: 2

Context: ...sed.input_values.dtype == np.float32)             pt_processed = feature_extractor.pad([{"input_values": inputs}...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `py_speech_inputs`

Occurrences: 2

Context: ... = np.random.rand(100).astype(np.float64)         py_speech_inputs = np_speech_inputs.tolist()          for inputs i...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `random`

Occurrences: 5

Context: ... the License.   import itertools import os import random import tempfile import unittest  import numpy as ...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `require_torch`

Occurrences: 5

Context: ..._utils import check_json_file_has_correct_format, require_torch, require_torchaudio from transformers.utils.impor...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `require_torchaudio`

Occurrences: 2

Context: ...heck_json_file_has_correct_format, require_torch, require_torchaudio from transformers.utils.import_utils import is_to...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `return_attention_mask`

Occurrences: 5

Context: ...g_value=0.0,         sampling_rate=16000,         return_attention_mask=True,         do_normalize=True,     ):         s...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `return_tensors`

Occurrences: 9

Context: ...oded_sequences_1 = feat_extract(speech_inputs[0], return_tensors="np").input_values         encoded_sequences_2 = ...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `sampling_rate`

Occurrences: 5

Context: ...eature_size=1,         padding_value=0.0,         sampling_rate=16000,         return_attention_mask=True,       ...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...name:             saved_file = feat_extract_first.save_pretrained(tmpdirname)[0]             check_json_file_has_co...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `saved_file`

Occurrences: 2

Context: ...e.TemporaryDirectory() as tmpdirname:             saved_file = feat_extract_first.save_pretrained(tmpdirname)[...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `seq_length_diff`

Occurrences: 2

Context: ...self.max_seq_length = max_seq_length         self.seq_length_diff = (self.max_seq_length - self.min_seq_length) // ...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...e_extraction_class = ASTFeatureExtractor      def setUp(self):         self.feat_extract_tester = ASTFeat...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `speech_input`

Occurrences: 2

Context: ...400, 200)]         np_speech_inputs = [np.asarray(speech_input) for speech_input in speech_inputs]          # Te...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `speech_inputs`

Occurrences: 12

Context: ..._of_lists))          if equal_length:             speech_inputs = floats_list((self.batch_size, self.max_seq_leng...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `speech_samples`

Occurrences: 2

Context: ...    # automatic decoding with librispeech         speech_samples = ds.sort("id")[:num_samples]["audio"]          r...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...  import itertools import os import random import tempfile import unittest  import numpy as np  from transfo...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `test_call`

Occurrences: 1

Context: ...ester = ASTFeatureExtractionTester(self)      def test_call(self):         # Tests that all call wrap to enco...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `test_double_precision_pad`

Occurrences: 1

Context: ...nc_seq_2, atol=1e-3))      @require_torch     def test_double_precision_pad(self):         import torch          feature_extr...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `test_feat_extract_from_and_save_pretrained`

Occurrences: 1

Context: ...CTED_INPUT_VALUES, rtol=1e-4, atol=1e-4)      def test_feat_extract_from_and_save_pretrained(self):         feat_extract_first = self.feature_...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `test_feat_extract_to_json_file`

Occurrences: 1

Context: ...assertDictEqual(dict_first, dict_second)      def test_feat_extract_to_json_file(self):         feat_extract_first = self.feature_...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `test_feature_extraction_whisper`

Occurrences: 1

Context: ...import torch   # Copied from tests.models.whisper.test_feature_extraction_whisper.floats_list def floats_list(shape, scale=1.0, rng...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `test_integration`

Occurrences: 1

Context: ... x in speech_samples]      @require_torch     def test_integration(self):         # fmt: off         EXPECTED_INPUT_...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `test_sequence_feature_extraction_common`

Occurrences: 1

Context: ...s.import_utils import is_torch_available  from ...test_sequence_feature_extraction_common import SequenceFeatureExtractionTestMixin   globa...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `test_using_audio_utils`

Occurrences: 1

Context: ...TorchaudioTest(ASTFeatureExtractionTest):     def test_using_audio_utils(self):         # Tests that it uses audio_utils i...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...mers import ASTFeatureExtractor from transformers.testing_utils import check_json_file_has_correct_format, requir...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `tests.models.whisper.test_feature_extraction_whisper.floats_list`

Occurrences: 1

Context: ...rch_available():     import torch   # Copied from tests.models.whisper.test_feature_extraction_whisper.floats_list def floats_list(shape, scale=1.0, rng=None, name=...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `to_dict`

Occurrences: 4

Context: ...dirname)          dict_first = feat_extract_first.to_dict()         dict_second = feat_extract_second.to_di...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `to_json_file`

Occurrences: 1

Context: ...eat_extract.json")             feat_extract_first.to_json_file(json_file_path)             feat_extract_second =...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `torch`

Occurrences: 5

Context: ...dom.Random()  if is_torch_available():     import torch   # Copied from tests.models.whisper.test_feature...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...empfile import unittest  import numpy as np  from transformers import ASTFeatureExtractor from transformers.test...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `transformers.models.audio_spectrogram_transformer.feature_extraction_audio_spectrogram_transformer`

Occurrences: 2

Context: ...ailable @require_torch @unittest.mock.patch(     "transformers.models.audio_spectrogram_transformer.feature_extraction_audio_spectrogram_transformer.is_speech_available",     lambda: False, ) class ...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...from transformers import ASTFeatureExtractor from transformers.testing_utils import check_json_file_has_correct_format, requir...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...ct_format, require_torch, require_torchaudio from transformers.utils.import_utils import is_torch_available  from ...test_sequence_...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ls import os import random import tempfile import unittest  import numpy as np  from transformers import AST...

[View in documentation](test_feature_extraction_audio_spectrogram_transformer.py_docs.md)

