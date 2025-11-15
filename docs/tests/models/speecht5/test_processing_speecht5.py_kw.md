# Keywords: test_processing_speecht5.py

**File**: `tests/models/speecht5/test_processing_speecht5.py`
**Keywords extracted**: 68

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_speecht5.py_docs.md)

### `SpeechT5FeatureExtractor`

Occurrences: 6

Context: ...s_torch_available():     from transformers import SpeechT5FeatureExtractor, SpeechT5Processor      from .test_feature_extrac...

[View in documentation](test_processing_speecht5.py_docs.md)

### `SpeechT5ProcessorTest`

Occurrences: 1

Context: ...ar.model")   @require_torch @require_speech class SpeechT5ProcessorTest(unittest.TestCase):     @classmethod     def setU...

[View in documentation](test_processing_speecht5.py_docs.md)

### `SpeechT5Tokenizer`

Occurrences: 7

Context: ...vailable from transformers.models.speecht5 import SpeechT5Tokenizer from transformers.testing_utils import get_tests_...

[View in documentation](test_processing_speecht5.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ..._additional_features(self):         with tempfile.TemporaryDirectory() as tmpdir:             processor = SpeechT5Proc...

[View in documentation](test_processing_speecht5.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...quire_speech class SpeechT5ProcessorTest(unittest.TestCase):     @classmethod     def setUpClass(cls):      ...

[View in documentation](test_processing_speecht5.py_docs.md)

### `audio_target`

Occurrences: 2

Context: ...)          input_feat_extract = feature_extractor(audio_target=raw_speech, return_tensors="np")         input_pr...

[View in documentation](test_processing_speecht5.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ... 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.ba...

[View in documentation](test_processing_speecht5.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ...wargs = SpeechT5Tokenizer.from_pretrained(tmpdir, bos_token="(BOS)", eos_token="(EOS)")             feature_e...

[View in documentation](test_processing_speecht5.py_docs.md)

### `decoded_processor`

Occurrences: 2

Context: ..., 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         d...

[View in documentation](test_processing_speecht5.py_docs.md)

### `decoded_tok`

Occurrences: 2

Context: ...r = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.batch_decode(predicted_ids)          ...

[View in documentation](test_processing_speecht5.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...             "sampling_rate": 16000,             "do_normalize": False,             "num_mel_bins": 80,         ...

[View in documentation](test_processing_speecht5.py_docs.md)

### `encoded_processor`

Occurrences: 4

Context: ...     input_str = "This is a test string"          encoded_processor = processor(text=input_str)         encoded_tok =...

[View in documentation](test_processing_speecht5.py_docs.md)

### `encoded_tok`

Occurrences: 6

Context: ...ded_processor = processor(text=input_str)         encoded_tok = tokenizer(input_str)          for key in encode...

[View in documentation](test_processing_speecht5.py_docs.md)

### `eos_token`

Occurrences: 2

Context: ...enizer.from_pretrained(tmpdir, bos_token="(BOS)", eos_token="(EOS)")             feature_extractor_add_kwargs...

[View in documentation](test_processing_speecht5.py_docs.md)

### `feature_extractor`

Occurrences: 29

Context: ..."return_attention_mask": True,         }          feature_extractor = SpeechT5FeatureExtractor(**feature_extractor_ma...

[View in documentation](test_processing_speecht5.py_docs.md)

### `feature_extractor_add_kwargs`

Occurrences: 2

Context: ...bos_token="(BOS)", eos_token="(EOS)")             feature_extractor_add_kwargs = SpeechT5FeatureExtractor.from_pretrained(      ...

[View in documentation](test_processing_speecht5.py_docs.md)

### `feature_extractor_map`

Occurrences: 2

Context: ...okenizer.save_pretrained(cls.tmpdirname)          feature_extractor_map = {             "feature_size": 1,             "p...

[View in documentation](test_processing_speecht5.py_docs.md)

### `feature_size`

Occurrences: 1

Context: ...)          feature_extractor_map = {             "feature_size": 1,             "padding_value": 0.0,           ...

[View in documentation](test_processing_speecht5.py_docs.md)

### `floats_list`

Occurrences: 3

Context: ...    from .test_feature_extraction_speecht5 import floats_list   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sen...

[View in documentation](test_processing_speecht5.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ...ractor_map)         tokenizer = SpeechT5Tokenizer.from_pretrained(cls.tmpdirname)         processor = SpeechT5Proce...

[View in documentation](test_processing_speecht5.py_docs.md)

### `get_feature_extractor`

Occurrences: 8

Context: ...om_pretrained(self.tmpdirname, **kwargs)      def get_feature_extractor(self, **kwargs):         return SpeechT5FeatureEx...

[View in documentation](test_processing_speecht5.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ...5Tokenizer from transformers.testing_utils import get_tests_dir, require_speech, require_torch   if is_speech_ava...

[View in documentation](test_processing_speecht5.py_docs.md)

### `get_tokenizer`

Occurrences: 8

Context: ...rocessor.save_pretrained(cls.tmpdirname)      def get_tokenizer(self, **kwargs):         return SpeechT5Tokenizer...

[View in documentation](test_processing_speecht5.py_docs.md)

### `get_vocab`

Occurrences: 4

Context: ...me)          self.assertEqual(processor.tokenizer.get_vocab(), tokenizer.get_vocab())         self.assertIsIn...

[View in documentation](test_processing_speecht5.py_docs.md)

### `hann_window`

Occurrences: 1

Context: ...   "win_length": 64,             "win_function": "hann_window",             "fmin": 80,             "fmax": 760...

[View in documentation](test_processing_speecht5.py_docs.md)

### `hop_length`

Occurrences: 1

Context: ...lse,             "num_mel_bins": 80,             "hop_length": 16,             "win_length": 64,             "...

[View in documentation](test_processing_speecht5.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...Class(cls):         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      def test_save_load_pretrained_default(...

[View in documentation](test_processing_speecht5.py_docs.md)

### `input_feat_extract`

Occurrences: 6

Context: ...     raw_speech = floats_list((3, 1000))          input_feat_extract = feature_extractor(audio=raw_speech, return_tens...

[View in documentation](test_processing_speecht5.py_docs.md)

### `input_processor`

Occurrences: 4

Context: ...or(audio=raw_speech, return_tensors="np")         input_processor = processor(audio=raw_speech, return_tensors="np"...

[View in documentation](test_processing_speecht5.py_docs.md)

### `input_str`

Occurrences: 6

Context: ...er, feature_extractor=feature_extractor)          input_str = "This is a test string"          encoded_proces...

[View in documentation](test_processing_speecht5.py_docs.md)

### `is_speech_available`

Occurrences: 2

Context: ...empfile import unittest  from transformers import is_speech_available, is_torch_available from transformers.models.spee...

[View in documentation](test_processing_speecht5.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...st  from transformers import is_speech_available, is_torch_available from transformers.models.speecht5 import SpeechT5...

[View in documentation](test_processing_speecht5.py_docs.md)

### `mel_floor`

Occurrences: 1

Context: ...fmin": 80,             "fmax": 7600,             "mel_floor": 1e-10,             "reduction_factor": 2,      ...

[View in documentation](test_processing_speecht5.py_docs.md)

### `num_mel_bins`

Occurrences: 1

Context: ...,             "do_normalize": False,             "num_mel_bins": 80,             "hop_length": 16,             "...

[View in documentation](test_processing_speecht5.py_docs.md)

### `padding_value`

Occurrences: 3

Context: ...p = {             "feature_size": 1,             "padding_value": 0.0,             "sampling_rate": 16000,       ...

[View in documentation](test_processing_speecht5.py_docs.md)

### `predicted_ids`

Occurrences: 3

Context: ...er, feature_extractor=feature_extractor)          predicted_ids = [[1, 4, 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]] ...

[View in documentation](test_processing_speecht5.py_docs.md)

### `raw_speech`

Occurrences: 6

Context: ...er, feature_extractor=feature_extractor)          raw_speech = floats_list((3, 1000))          input_feat_extr...

[View in documentation](test_processing_speecht5.py_docs.md)

### `reduction_factor`

Occurrences: 1

Context: ...600,             "mel_floor": 1e-10,             "reduction_factor": 2,             "return_attention_mask": True,  ...

[View in documentation](test_processing_speecht5.py_docs.md)

### `require_speech`

Occurrences: 2

Context: ... transformers.testing_utils import get_tests_dir, require_speech, require_torch   if is_speech_available() and is_...

[View in documentation](test_processing_speecht5.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...sting_utils import get_tests_dir, require_speech, require_torch   if is_speech_available() and is_torch_available...

[View in documentation](test_processing_speecht5.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ...,             "reduction_factor": 2,             "return_attention_mask": True,         }          feature_extractor = Sp...

[View in documentation](test_processing_speecht5.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...eat_extract = feature_extractor(audio=raw_speech, return_tensors="np")         input_processor = processor(audio=r...

[View in documentation](test_processing_speecht5.py_docs.md)

### `sampling_rate`

Occurrences: 1

Context: ...1,             "padding_value": 0.0,             "sampling_rate": 16000,             "do_normalize": False,      ...

[View in documentation](test_processing_speecht5.py_docs.md)

### `save_pretrained`

Occurrences: 4

Context: ...SpeechT5Tokenizer(SAMPLE_VOCAB)         tokenizer.save_pretrained(cls.tmpdirname)          feature_extractor_map = ...

[View in documentation](test_processing_speecht5.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...Test(unittest.TestCase):     @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_speecht5.py_docs.md)

### `shutil`

Occurrences: 2

Context: ... """Tests for the SpeechT5 processors."""  import shutil import tempfile import unittest  from transformer...

[View in documentation](test_processing_speecht5.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...f.tmpdirname, **kwargs)      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname, ignor...

[View in documentation](test_processing_speecht5.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...the SpeechT5 processors."""  import shutil import tempfile import unittest  from transformers import is_spee...

[View in documentation](test_processing_speecht5.py_docs.md)

### `test_feature_extractor`

Occurrences: 1

Context: ...ure_extractor, SpeechT5FeatureExtractor)      def test_feature_extractor(self):         feature_extractor = self.get_featu...

[View in documentation](test_processing_speecht5.py_docs.md)

### `test_feature_extractor_target`

Occurrences: 1

Context: ... input_processor[key].sum(), delta=1e-2)      def test_feature_extractor_target(self):         feature_extractor = self.get_featu...

[View in documentation](test_processing_speecht5.py_docs.md)

### `test_save_load_pretrained_additional_features`

Occurrences: 1

Context: ...ure_extractor, SpeechT5FeatureExtractor)      def test_save_load_pretrained_additional_features(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_processing_speecht5.py_docs.md)

### `test_save_load_pretrained_default`

Occurrences: 1

Context: ...tree(cls.tmpdirname, ignore_errors=True)      def test_save_load_pretrained_default(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_processing_speecht5.py_docs.md)

### `test_sentencepiece_bpe_char`

Occurrences: 1

Context: ...ats_list   SAMPLE_VOCAB = get_tests_dir("fixtures/test_sentencepiece_bpe_char.model")   @require_torch @require_speech class Sp...

[View in documentation](test_processing_speecht5.py_docs.md)

### `test_tokenizer`

Occurrences: 1

Context: ... input_processor[key].sum(), delta=1e-2)      def test_tokenizer(self):         feature_extractor = self.get_featu...

[View in documentation](test_processing_speecht5.py_docs.md)

### `test_tokenizer_decode`

Occurrences: 1

Context: ...ncoded_tok[key], encoded_processor[key])      def test_tokenizer_decode(self):         feature_extractor = self.get_featu...

[View in documentation](test_processing_speecht5.py_docs.md)

### `test_tokenizer_target`

Occurrences: 1

Context: ...ncoded_tok[key], encoded_processor[key])      def test_tokenizer_target(self):         feature_extractor = self.get_featu...

[View in documentation](test_processing_speecht5.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...eecht5 import SpeechT5Tokenizer from transformers.testing_utils import get_tests_dir, require_speech, require_tor...

[View in documentation](test_processing_speecht5.py_docs.md)

### `text_target`

Occurrences: 1

Context: ...st string"          encoded_processor = processor(text_target=input_str)         encoded_tok = tokenizer(input_...

[View in documentation](test_processing_speecht5.py_docs.md)

### `to_json_string`

Occurrences: 4

Context: ...     self.assertEqual(processor.feature_extractor.to_json_string(), feature_extractor.to_json_string())         se...

[View in documentation](test_processing_speecht5.py_docs.md)

### `tokenizer_add_kwargs`

Occurrences: 2

Context: ...   processor.save_pretrained(tmpdir)              tokenizer_add_kwargs = SpeechT5Tokenizer.from_pretrained(tmpdir, bos_t...

[View in documentation](test_processing_speecht5.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...port shutil import tempfile import unittest  from transformers import is_speech_available, is_torch_available fr...

[View in documentation](test_processing_speecht5.py_docs.md)

### `transformers.models.speecht5`

Occurrences: 1

Context: ...port is_speech_available, is_torch_available from transformers.models.speecht5 import SpeechT5Tokenizer from transformers.testin...

[View in documentation](test_processing_speecht5.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ers.models.speecht5 import SpeechT5Tokenizer from transformers.testing_utils import get_tests_dir, require_speech, require_tor...

[View in documentation](test_processing_speecht5.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...cessors."""  import shutil import tempfile import unittest  from transformers import is_speech_available, is...

[View in documentation](test_processing_speecht5.py_docs.md)

### `win_function`

Occurrences: 1

Context: ...": 16,             "win_length": 64,             "win_function": "hann_window",             "fmin": 80,         ...

[View in documentation](test_processing_speecht5.py_docs.md)

### `win_length`

Occurrences: 1

Context: ...": 80,             "hop_length": 16,             "win_length": 64,             "win_function": "hann_window", ...

[View in documentation](test_processing_speecht5.py_docs.md)

