# Keywords: test_processing_clvp.py

**File**: `tests/models/clvp/test_processing_clvp.py`
**Keywords extracted**: 54

---

## Keyword Index

### `ClvpFeatureExtractor`

Occurrences: 4

Context: ...empfile import unittest  from transformers import ClvpFeatureExtractor, ClvpProcessor, ClvpTokenizer from transformers.t...

[View in documentation](test_processing_clvp.py_docs.md)

### `ClvpProcessor`

Occurrences: 8

Context: ...t  from transformers import ClvpFeatureExtractor, ClvpProcessor, ClvpTokenizer from transformers.testing_utils im...

[View in documentation](test_processing_clvp.py_docs.md)

### `ClvpProcessorTest`

Occurrences: 1

Context: ...on_clvp import floats_list   @require_torch class ClvpProcessorTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_processing_clvp.py_docs.md)

### `ClvpTokenizer`

Occurrences: 4

Context: ...rmers import ClvpFeatureExtractor, ClvpProcessor, ClvpTokenizer from transformers.testing_utils import require_to...

[View in documentation](test_processing_clvp.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_clvp.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...  @require_torch class ClvpProcessorTest(unittest.TestCase):     def setUp(self):         self.checkpoint = ...

[View in documentation](test_processing_clvp.py_docs.md)

### `WhisperProcessorTest`

Occurrences: 6

Context: ...mers.tests.models.whisper.test_processing_whisper.WhisperProcessorTest.get_tokenizer with Whisper->Clvp     def get_toke...

[View in documentation](test_processing_clvp.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ... 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.ba...

[View in documentation](test_processing_clvp.py_docs.md)

### `clvp_dev`

Occurrences: 1

Context: ...f setUp(self):         self.checkpoint = "susnato/clvp_dev"         self.tmpdirname = tempfile.mkdtemp()    ...

[View in documentation](test_processing_clvp.py_docs.md)

### `decoded_processor`

Occurrences: 2

Context: ..., 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         d...

[View in documentation](test_processing_clvp.py_docs.md)

### `decoded_tok`

Occurrences: 2

Context: ...r = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.batch_decode(predicted_ids)          ...

[View in documentation](test_processing_clvp.py_docs.md)

### `encoded_processor`

Occurrences: 2

Context: ...     input_str = "This is a test string"          encoded_processor = processor(text=input_str)          encoded_tok ...

[View in documentation](test_processing_clvp.py_docs.md)

### `encoded_tok`

Occurrences: 3

Context: ...ed_processor = processor(text=input_str)          encoded_tok = tokenizer(input_str)          for key in encode...

[View in documentation](test_processing_clvp.py_docs.md)

### `feature_extractor`

Occurrences: 19

Context: ...         tokenizer = self.get_tokenizer()         feature_extractor = self.get_feature_extractor()          processor...

[View in documentation](test_processing_clvp.py_docs.md)

### `feature_extractor_add_kwargs`

Occurrences: 2

Context: ...s = self.get_tokenizer(pad_token="(PAD)")         feature_extractor_add_kwargs = self.get_feature_extractor(sampling_rate=16000)...

[View in documentation](test_processing_clvp.py_docs.md)

### `floats_list`

Occurrences: 2

Context: ..._torch  from .test_feature_extraction_clvp import floats_list   @require_torch class ClvpProcessorTest(unittest...

[View in documentation](test_processing_clvp.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...zer(self, **kwargs):         return ClvpTokenizer.from_pretrained(self.checkpoint, **kwargs)      # Copied from tra...

[View in documentation](test_processing_clvp.py_docs.md)

### `get_feature_extractor`

Occurrences: 8

Context: ...sper.test_processing_whisper.WhisperProcessorTest.get_feature_extractor with Whisper->Clvp     def get_feature_extractor(...

[View in documentation](test_processing_clvp.py_docs.md)

### `get_tokenizer`

Occurrences: 8

Context: ...sper.test_processing_whisper.WhisperProcessorTest.get_tokenizer with Whisper->Clvp     def get_tokenizer(self, **...

[View in documentation](test_processing_clvp.py_docs.md)

### `get_vocab`

Occurrences: 4

Context: ...me)          self.assertEqual(processor.tokenizer.get_vocab(), tokenizer.get_vocab())         self.assertIsIn...

[View in documentation](test_processing_clvp.py_docs.md)

### `input_feat_extract`

Occurrences: 3

Context: ...     raw_speech = floats_list((3, 1000))          input_feat_extract = feature_extractor(raw_speech, return_tensors="n...

[View in documentation](test_processing_clvp.py_docs.md)

### `input_processor`

Occurrences: 2

Context: ...xtractor(raw_speech, return_tensors="np")         input_processor = processor(raw_speech=raw_speech, return_tensors...

[View in documentation](test_processing_clvp.py_docs.md)

### `input_str`

Occurrences: 3

Context: ...er, feature_extractor=feature_extractor)          input_str = "This is a test string"          encoded_proces...

[View in documentation](test_processing_clvp.py_docs.md)

### `pad_token`

Occurrences: 2

Context: ...        tokenizer_add_kwargs = self.get_tokenizer(pad_token="(PAD)")         feature_extractor_add_kwargs = s...

[View in documentation](test_processing_clvp.py_docs.md)

### `predicted_ids`

Occurrences: 3

Context: ...er, feature_extractor=feature_extractor)          predicted_ids = [[1, 4, 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]] ...

[View in documentation](test_processing_clvp.py_docs.md)

### `raw_speech`

Occurrences: 7

Context: ...st_feature_extractor with Whisper->Clvp,processor(raw_speech->processor(raw_speech=raw_speech     def test_fea...

[View in documentation](test_processing_clvp.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...pTokenizer from transformers.testing_utils import require_torch  from .test_feature_extraction_clvp import floats...

[View in documentation](test_processing_clvp.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...nput_feat_extract = feature_extractor(raw_speech, return_tensors="np")         input_processor = processor(raw_spe...

[View in documentation](test_processing_clvp.py_docs.md)

### `sampling_rate`

Occurrences: 2

Context: ...extractor_add_kwargs = self.get_feature_extractor(sampling_rate=16000)          processor = ClvpProcessor.from_pr...

[View in documentation](test_processing_clvp.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...e_extractor=feature_extractor)          processor.save_pretrained(self.tmpdirname)         processor = ClvpProcesso...

[View in documentation](test_processing_clvp.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...ass ClvpProcessorTest(unittest.TestCase):     def setUp(self):         self.checkpoint = "susnato/clvp_de...

[View in documentation](test_processing_clvp.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...limitations under the License.   import gc import shutil import tempfile import unittest  from transformer...

[View in documentation](test_processing_clvp.py_docs.md)

### `tearDown`

Occurrences: 2

Context: ...    self.tmpdirname = tempfile.mkdtemp()      def tearDown(self):         super().tearDown()         shutil....

[View in documentation](test_processing_clvp.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...der the License.   import gc import shutil import tempfile import unittest  from transformers import ClvpFea...

[View in documentation](test_processing_clvp.py_docs.md)

### `test_feature_extraction_clvp`

Occurrences: 1

Context: ...formers.testing_utils import require_torch  from .test_feature_extraction_clvp import floats_list   @require_torch class ClvpPro...

[View in documentation](test_processing_clvp.py_docs.md)

### `test_feature_extractor`

Occurrences: 2

Context: ...sper.test_processing_whisper.WhisperProcessorTest.test_feature_extractor with Whisper->Clvp,processor(raw_speech->processo...

[View in documentation](test_processing_clvp.py_docs.md)

### `test_processing_whisper`

Occurrences: 6

Context: ...  # Copied from transformers.tests.models.whisper.test_processing_whisper.WhisperProcessorTest.get_tokenizer with Whisper->...

[View in documentation](test_processing_clvp.py_docs.md)

### `test_save_load_pretrained_additional_features`

Occurrences: 1

Context: ...istEqual(decoded_tok, decoded_processor)      def test_save_load_pretrained_additional_features(self):         processor = ClvpProcessor(tokenize...

[View in documentation](test_processing_clvp.py_docs.md)

### `test_save_load_pretrained_default`

Occurrences: 2

Context: ...sper.test_processing_whisper.WhisperProcessorTest.test_save_load_pretrained_default with Whisper->Clvp     def test_save_load_pretrai...

[View in documentation](test_processing_clvp.py_docs.md)

### `test_tokenizer`

Occurrences: 2

Context: ...sper.test_processing_whisper.WhisperProcessorTest.test_tokenizer with Whisper->Clvp     def test_tokenizer(self): ...

[View in documentation](test_processing_clvp.py_docs.md)

### `test_tokenizer_decode`

Occurrences: 2

Context: ...sper.test_processing_whisper.WhisperProcessorTest.test_tokenizer_decode with Whisper->Clvp     def test_tokenizer_decode(...

[View in documentation](test_processing_clvp.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...r, ClvpProcessor, ClvpTokenizer from transformers.testing_utils import require_torch  from .test_feature_extracti...

[View in documentation](test_processing_clvp.py_docs.md)

### `to_json_string`

Occurrences: 4

Context: ...     self.assertEqual(processor.feature_extractor.to_json_string(), feature_extractor.to_json_string())         se...

[View in documentation](test_processing_clvp.py_docs.md)

### `tokenizer_add_kwargs`

Occurrences: 2

Context: ...ocessor.save_pretrained(self.tmpdirname)          tokenizer_add_kwargs = self.get_tokenizer(pad_token="(PAD)")         f...

[View in documentation](test_processing_clvp.py_docs.md)

### `transformers`

Occurrences: 8

Context: ...port shutil import tempfile import unittest  from transformers import ClvpFeatureExtractor, ClvpProcessor, ClvpT...

[View in documentation](test_processing_clvp.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...atureExtractor, ClvpProcessor, ClvpTokenizer from transformers.testing_utils import require_torch  from .test_feature_extracti...

[View in documentation](test_processing_clvp.py_docs.md)

### `transformers.tests.models.whisper.test_processing_whisper.WhisperProcessorTest.get_feature_extractor`

Occurrences: 1

Context: ...ned(self.checkpoint, **kwargs)      # Copied from transformers.tests.models.whisper.test_processing_whisper.WhisperProcessorTest.get_feature_extractor with Whisper->Clvp     def get_feature_extractor(...

[View in documentation](test_processing_clvp.py_docs.md)

### `transformers.tests.models.whisper.test_processing_whisper.WhisperProcessorTest.get_tokenizer`

Occurrences: 1

Context: ...pdirname)         gc.collect()      # Copied from transformers.tests.models.whisper.test_processing_whisper.WhisperProcessorTest.get_tokenizer with Whisper->Clvp     def get_tokenizer(self, **...

[View in documentation](test_processing_clvp.py_docs.md)

### `transformers.tests.models.whisper.test_processing_whisper.WhisperProcessorTest.test_feature_extractor`

Occurrences: 1

Context: ...tractor, ClvpFeatureExtractor)      # Copied from transformers.tests.models.whisper.test_processing_whisper.WhisperProcessorTest.test_feature_extractor with Whisper->Clvp,processor(raw_speech->processo...

[View in documentation](test_processing_clvp.py_docs.md)

### `transformers.tests.models.whisper.test_processing_whisper.WhisperProcessorTest.test_save_load_pretrained_default`

Occurrences: 1

Context: ...ned(self.checkpoint, **kwargs)      # Copied from transformers.tests.models.whisper.test_processing_whisper.WhisperProcessorTest.test_save_load_pretrained_default with Whisper->Clvp     def test_save_load_pretrai...

[View in documentation](test_processing_clvp.py_docs.md)

### `transformers.tests.models.whisper.test_processing_whisper.WhisperProcessorTest.test_tokenizer`

Occurrences: 1

Context: ...cessor[key].sum(), delta=1e-2)      # Copied from transformers.tests.models.whisper.test_processing_whisper.WhisperProcessorTest.test_tokenizer with Whisper->Clvp     def test_tokenizer(self): ...

[View in documentation](test_processing_clvp.py_docs.md)

### `transformers.tests.models.whisper.test_processing_whisper.WhisperProcessorTest.test_tokenizer_decode`

Occurrences: 1

Context: ...[key], encoded_processor[key])      # Copied from transformers.tests.models.whisper.test_processing_whisper.WhisperProcessorTest.test_tokenizer_decode with Whisper->Clvp     def test_tokenizer_decode(...

[View in documentation](test_processing_clvp.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...   import gc import shutil import tempfile import unittest  from transformers import ClvpFeatureExtractor, C...

[View in documentation](test_processing_clvp.py_docs.md)

