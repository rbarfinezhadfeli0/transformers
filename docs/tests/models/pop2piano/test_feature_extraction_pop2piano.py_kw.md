# Keywords: test_feature_extraction_pop2piano.py

**File**: `tests/models/pop2piano/test_feature_extraction_pop2piano.py`
**Keywords extracted**: 86

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `Pop2PianoFeatureExtractionTest`

Occurrences: 1

Context: ...re_essentia @require_librosa @require_scipy class Pop2PianoFeatureExtractionTest(SequenceFeatureExtractionTestMixin, unittest.Test...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `Pop2PianoFeatureExtractionTester`

Occurrences: 2

Context: ...sformers import Pop2PianoFeatureExtractor   class Pop2PianoFeatureExtractionTester:     def __init__(         self,         parent, ...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `Pop2PianoFeatureExtractor`

Occurrences: 10

Context: ...e:     import torch      from transformers import Pop2PianoFeatureExtractor   class Pop2PianoFeatureExtractionTester:     def...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `SequenceFeatureExtractionTestMixin`

Occurrences: 2

Context: ......test_sequence_feature_extraction_common import SequenceFeatureExtractionTestMixin   requirements_available = (     is_torch_availab...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...(**self.feat_extract_dict)          with tempfile.TemporaryDirectory() as tmpdirname:             saved_file = feat_ex...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...Test(SequenceFeatureExtractionTestMixin, unittest.TestCase):     feature_extraction_class = Pop2PianoFeature...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...  class Pop2PianoFeatureExtractionTester:     def __init__(         self,         parent,         n_bars=2, ...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...5.9018, -4.3778]]         )         torch.testing.assert_close(input_features[0, :3, :3], EXPECTED_INPUT_FEATURE...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `attention_mask`

Occurrences: 4

Context: ...         self.assertTrue(hasattr(input_features, "attention_mask"))          # check shapes         self.assertTru...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `attention_mask_beatsteps`

Occurrences: 3

Context: ...im == 2)         self.assertEqual(input_features["attention_mask_beatsteps"].shape[0], 2)         self.assertEqual(input_fea...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `attention_mask_extrapolated_beatstep`

Occurrences: 3

Context: ...e[0], 2)         self.assertEqual(input_features["attention_mask_extrapolated_beatstep"].shape[0], 2)          # check if they are any v...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `check_json_file_has_correct_format`

Occurrences: 2

Context: ...set  from transformers.testing_utils import (     check_json_file_has_correct_format,     require_essentia,     require_librosa,     r...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...tempfile import unittest  import numpy as np from datasets import load_dataset  from transformers.testing_ut...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `dict_first`

Occurrences: 4

Context: ...action_class.from_pretrained(tmpdirname)          dict_first = feat_extract_first.to_dict()         dict_secon...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `dict_second`

Occurrences: 4

Context: ...dict_first = feat_extract_first.to_dict()         dict_second = feat_extract_second.to_dict()         mel_1 = f...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `extrapolated_beatstep`

Occurrences: 2

Context: ...ndim == 2)         self.assertTrue(input_features.extrapolated_beatstep.ndim == 2)      def test_integration(self):      ...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `feat_extract`

Occurrences: 1

Context: ...       json_file_path = os.path.join(tmpdirname, "feat_extract.json")             feat_extract_first.to_json_fil...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `feat_extract_dict`

Occurrences: 2

Context: ...ract_first = self.feature_extraction_class(**self.feat_extract_dict)          with tempfile.TemporaryDirectory() as t...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `feat_extract_first`

Occurrences: 8

Context: ...t_extract_from_and_save_pretrained(self):         feat_extract_first = self.feature_extraction_class(**self.feat_extra...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `feat_extract_second`

Occurrences: 6

Context: ...n_file_has_correct_format(saved_file)             feat_extract_second = self.feature_extraction_class.from_pretrained(t...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `feat_extract_tester`

Occurrences: 6

Context: ...able else None      def setUp(self):         self.feat_extract_tester = Pop2PianoFeatureExtractionTester(self)      def...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `feature_extraction_class`

Occurrences: 10

Context: ...atureExtractionTestMixin, unittest.TestCase):     feature_extraction_class = Pop2PianoFeatureExtractor if requirements_avail...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `feature_extractor`

Occurrences: 12

Context: ...t, dict_second)      def test_call(self):         feature_extractor = self.feature_extraction_class(**self.feat_extra...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...at_extract_second = self.feature_extraction_class.from_json_file(json_file_path)          dict_first = feat_extrac...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...at_extract_second = self.feature_extraction_class.from_pretrained(tmpdirname)          dict_first = feat_extract_fi...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...ipy,     require_torch, ) from transformers.utils.import_utils import (     is_essentia_available,     is_libros...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `input_features`

Occurrences: 36

Context: ... = np.zeros([1000000], dtype=np.float32)          input_features = feature_extractor(speech_input, sampling_rate=1...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `input_speech`

Occurrences: 2

Context: ...ples = ds.sort("id").select([0])["audio"]         input_speech = [x["array"] for x in speech_samples][0]        ...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `is_essentia_available`

Occurrences: 2

Context: ...from transformers.utils.import_utils import (     is_essentia_available,     is_librosa_available,     is_scipy_available...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `is_librosa_available`

Occurrences: 2

Context: ...ort_utils import (     is_essentia_available,     is_librosa_available,     is_scipy_available,     is_torch_available, ...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `is_scipy_available`

Occurrences: 2

Context: ...essentia_available,     is_librosa_available,     is_scipy_available,     is_torch_available, )  from ...test_sequence...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...is_librosa_available,     is_scipy_available,     is_torch_available, )  from ...test_sequence_feature_extraction_comm...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `json_file_path`

Occurrences: 3

Context: ...e.TemporaryDirectory() as tmpdirname:             json_file_path = os.path.join(tmpdirname, "feat_extract.json")  ...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...):         ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         speech_sam...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...unittest  import numpy as np from datasets import load_dataset  from transformers.testing_utils import (     che...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `max_length`

Occurrences: 4

Context: ...os in batches padding is automatically applied to max_length)"     )     def test_padding_accepts_tensors_pt(s...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `n_bars`

Occurrences: 5

Context: ...f __init__(         self,         parent,         n_bars=2,         sample_rate=22050,         use_mel=Tru...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...import os import tempfile import unittest  import numpy as np from datasets import load_dataset  from tra...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `padding_value`

Occurrences: 5

Context: ... sample_rate=22050,         use_mel=True,         padding_value=0,         vocab_size_special=4,         vocab_si...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `prepare_feat_extract_dict`

Occurrences: 6

Context: ...  self.vocab_size_time = vocab_size_time      def prepare_feat_extract_dict(self):         return {             "n_bars": sel...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `require_essentia`

Occurrences: 2

Context: ...ort (     check_json_file_has_correct_format,     require_essentia,     require_librosa,     require_scipy,     requ...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `require_librosa`

Occurrences: 2

Context: ...ile_has_correct_format,     require_essentia,     require_librosa,     require_scipy,     require_torch, ) from tra...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `require_scipy`

Occurrences: 2

Context: ...t,     require_essentia,     require_librosa,     require_scipy,     require_torch, ) from transformers.utils.imp...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...ntia,     require_librosa,     require_scipy,     require_torch, ) from transformers.utils.import_utils import ( ...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `requirements_available`

Occurrences: 3

Context: ...ommon import SequenceFeatureExtractionTestMixin   requirements_available = (     is_torch_available() and is_essentia_avai...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `return_attention_mask`

Occurrences: 4

Context: ...00],             return_tensors="np",             return_attention_mask=True,         )          self.assertTrue(hasattr(...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...ure_extractor(speech_input, sampling_rate=16_000, return_tensors="np")         self.assertTrue(input_features.inpu...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `sample_rate`

Occurrences: 5

Context: ...  self,         parent,         n_bars=2,         sample_rate=22050,         use_mel=True,         padding_valu...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `sampling_rate`

Occurrences: 9

Context: ... input_features = feature_extractor(speech_input, sampling_rate=16_000, return_tensors="np")         self.assertT...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...name:             saved_file = feat_extract_first.save_pretrained(tmpdirname)[0]             check_json_file_has_co...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `saved_file`

Occurrences: 2

Context: ...e.TemporaryDirectory() as tmpdirname:             saved_file = feat_extract_first.save_pretrained(tmpdirname)[...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...ctor if requirements_available else None      def setUp(self):         self.feat_extract_tester = Pop2Pia...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `speech_input`

Occurrences: 2

Context: ...tract_tester.prepare_feat_extract_dict())         speech_input = np.zeros([1000000], dtype=np.float32)          ...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `speech_samples`

Occurrences: 3

Context: ..._asr_dummy", "clean", split="validation")         speech_samples = ds.sort("id").select([0])["audio"]         inpu...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ... limitations under the License.  import os import tempfile import unittest  import numpy as np from datasets...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `test_attention_mask`

Occurrences: 1

Context: ...ED_INPUT_FEATURES, rtol=1e-4, atol=1e-4)      def test_attention_mask(self):         feature_extractor = self.feature_e...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `test_attention_mask_with_truncation`

Occurrences: 1

Context: ...reExtractor does not support truncation")     def test_attention_mask_with_truncation(self):         pass      @unittest.skip(reason="P...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `test_batch_feature`

Occurrences: 1

Context: ...tion_mask_extrapolated_beatstep"]) == 0)      def test_batch_feature(self):         feature_extractor = self.feature_e...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `test_batch_feature_np`

Occurrences: 1

Context: ...es["extrapolated_beatstep"].shape[0], 3)      def test_batch_feature_np(self):         feature_extractor = self.feature_e...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `test_batch_feature_pt`

Occurrences: 1

Context: ...ut_features["input_features"].shape), 3)      def test_batch_feature_pt(self):         feature_extractor = self.feature_e...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `test_call`

Occurrences: 1

Context: ...elf.assertEqual(dict_first, dict_second)      def test_call(self):         feature_extractor = self.feature_e...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `test_feat_extract_from_and_save_pretrained`

Occurrences: 1

Context: ...= Pop2PianoFeatureExtractionTester(self)      def test_feat_extract_from_and_save_pretrained(self):         feat_extract_first = self.feature_...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `test_feat_extract_to_json_file`

Occurrences: 1

Context: ...elf.assertEqual(dict_first, dict_second)      def test_feat_extract_to_json_file(self):         feat_extract_first = self.feature_...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `test_integration`

Occurrences: 1

Context: ...eatures.extrapolated_beatstep.ndim == 2)      def test_integration(self):         ds = load_dataset("hf-internal-tes...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `test_padding_accepts_tensors_pt`

Occurrences: 1

Context: ...tomatically applied to max_length)"     )     def test_padding_accepts_tensors_pt(self):         pass      @unittest.skip(         ...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `test_padding_accepts_tensors_tf`

Occurrences: 1

Context: ...tomatically applied to max_length)"     )     def test_padding_accepts_tensors_tf(self):         pass      @unittest.skip(         ...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `test_padding_from_array`

Occurrences: 1

Context: ...tomatically applied to max_length)"     )     def test_padding_from_array(self):         pass      @unittest.skip(reason="P...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `test_padding_from_list`

Occurrences: 1

Context: ...tomatically applied to max_length)"     )     def test_padding_from_list(self):         pass      @unittest.skip(         ...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `test_sequence_feature_extraction_common`

Occurrences: 1

Context: ...ipy_available,     is_torch_available, )  from ...test_sequence_feature_extraction_common import SequenceFeatureExtractionTestMixin   requi...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `test_truncation_from_array`

Occurrences: 1

Context: ...eExtractor does not supports truncation")     def test_truncation_from_array(self):         pass      @unittest.skip(reason="P...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `test_truncation_from_list`

Occurrences: 1

Context: ...eExtractor does not supports truncation")     def test_truncation_from_list(self):         pass ...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...m datasets import load_dataset  from transformers.testing_utils import (     check_json_file_has_correct_format, ...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `to_dict`

Occurrences: 4

Context: ...dirname)          dict_first = feat_extract_first.to_dict()         dict_second = feat_extract_second.to_di...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `to_json_file`

Occurrences: 1

Context: ...eat_extract.json")             feat_extract_first.to_json_file(json_file_path)             feat_extract_second =...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `torch`

Occurrences: 4

Context: ...ilable() )  if requirements_available:     import torch      from transformers import Pop2PianoFeatureExt...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...mpy as np from datasets import load_dataset  from transformers.testing_utils import (     check_json_file_has_co...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...mpy as np from datasets import load_dataset  from transformers.testing_utils import (     check_json_file_has_correct_format, ...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...osa,     require_scipy,     require_torch, ) from transformers.utils.import_utils import (     is_essentia_available,     is_libros...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `unittest`

Occurrences: 9

Context: ...er the License.  import os import tempfile import unittest  import numpy as np from datasets import load_dat...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `use_mel`

Occurrences: 9

Context: ...     n_bars=2,         sample_rate=22050,         use_mel=True,         padding_value=0,         vocab_size...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `vocab_size_note`

Occurrences: 5

Context: ...ng_value=0,         vocab_size_special=4,         vocab_size_note=128,         vocab_size_velocity=2,         vocab...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `vocab_size_special`

Occurrences: 5

Context: ...   use_mel=True,         padding_value=0,         vocab_size_special=4,         vocab_size_note=128,         vocab_siz...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `vocab_size_time`

Occurrences: 5

Context: ..._note=128,         vocab_size_velocity=2,         vocab_size_time=100,     ):         self.parent = parent         ...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

### `vocab_size_velocity`

Occurrences: 5

Context: ...e_special=4,         vocab_size_note=128,         vocab_size_velocity=2,         vocab_size_time=100,     ):         se...

[View in documentation](test_feature_extraction_pop2piano.py_docs.md)

