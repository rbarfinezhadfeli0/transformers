# Keywords: test_processing_speech_to_text.py

**File**: `tests/models/speech_to_text/test_processing_speech_to_text.py`
**Keywords extracted**: 68

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `Path`

Occurrences: 2

Context: ...port tempfile import unittest from pathlib import Path from shutil import copyfile  from transformers im...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `Speech2TextFeatureExtractor`

Occurrences: 6

Context: ... shutil import copyfile  from transformers import Speech2TextFeatureExtractor, Speech2TextProcessor, Speech2TextTokenizer from ...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `Speech2TextProcessorTest`

Occurrences: 1

Context: ... @require_torchaudio @require_sentencepiece class Speech2TextProcessorTest(unittest.TestCase):     @classmethod     def setU...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ..._additional_features(self):         with tempfile.TemporaryDirectory() as tmpdir:             processor = Speech2TextP...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...encepiece class Speech2TextProcessorTest(unittest.TestCase):     @classmethod     def setUpClass(cls):      ...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 4

Context: ...speech_to_text.tokenization_speech_to_text import VOCAB_FILES_NAMES, save_json from transformers.testing_utils import...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ... 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.ba...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ...gs = Speech2TextTokenizer.from_pretrained(tmpdir, bos_token="(BOS)", eos_token="(EOS)")             feature_e...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `copyfile`

Occurrences: 2

Context: ...ttest from pathlib import Path from shutil import copyfile  from transformers import Speech2TextFeatureExtra...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `decoded_processor`

Occurrences: 2

Context: ..., 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         d...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `decoded_tok`

Occurrences: 2

Context: ...r = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.batch_decode(predicted_ids)          ...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...     "return_attention_mask": False,             "do_normalize": True,         }         feature_extractor = Spe...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `encoded_processor`

Occurrences: 2

Context: ...     input_str = "This is a test string"          encoded_processor = processor(text=input_str)          encoded_tok ...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `encoded_tok`

Occurrences: 3

Context: ...ed_processor = processor(text=input_str)          encoded_tok = tokenizer(input_str)          for key in encode...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `eos_token`

Occurrences: 2

Context: ...enizer.from_pretrained(tmpdir, bos_token="(BOS)", eos_token="(EOS)")             feature_extractor_add_kwargs...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `feature_extractor`

Occurrences: 22

Context: ...          "do_normalize": True,         }         feature_extractor = Speech2TextFeatureExtractor(**feature_extractor...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `feature_extractor_add_kwargs`

Occurrences: 2

Context: ...bos_token="(BOS)", eos_token="(EOS)")             feature_extractor_add_kwargs = Speech2TextFeatureExtractor.from_pretrained(   ...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `feature_extractor_map`

Occurrences: 2

Context: ...okenizer.save_pretrained(cls.tmpdirname)          feature_extractor_map = {             "feature_size": 24,             "...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `feature_size`

Occurrences: 1

Context: ...)          feature_extractor_map = {             "feature_size": 24,             "num_mel_bins": 24,            ...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `floats_list`

Occurrences: 2

Context: ...om .test_feature_extraction_speech_to_text import floats_list   SAMPLE_SP = get_tests_dir("fixtures/test_senten...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...file"])          tokenizer = Speech2TextTokenizer.from_pretrained(cls.tmpdirname)         tokenizer.save_pretrained...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `get_feature_extractor`

Occurrences: 6

Context: ...om_pretrained(self.tmpdirname, **kwargs)      def get_feature_extractor(self, **kwargs):         return Speech2TextFeatur...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `get_tests_dir`

Occurrences: 2

Context: ... save_json from transformers.testing_utils import get_tests_dir, require_sentencepiece, require_torch, require_to...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `get_tokenizer`

Occurrences: 6

Context: ...rocessor.save_pretrained(cls.tmpdirname)      def get_tokenizer(self, **kwargs):         return Speech2TextTokeni...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `get_vocab`

Occurrences: 4

Context: ...me)          self.assertEqual(processor.tokenizer.get_vocab(), tokenizer.get_vocab())         self.assertIsIn...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...Class(cls):         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      def test_save_load_pretrained_default(...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `input_feat_extract`

Occurrences: 3

Context: ...     raw_speech = floats_list((3, 1000))          input_feat_extract = feature_extractor(raw_speech, return_tensors="n...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `input_processor`

Occurrences: 2

Context: ...xtractor(raw_speech, return_tensors="np")         input_processor = processor(raw_speech, return_tensors="np")     ...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `input_str`

Occurrences: 3

Context: ...er, feature_extractor=feature_extractor)          input_str = "This is a test string"          encoded_proces...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `num_mel_bins`

Occurrences: 1

Context: ... = {             "feature_size": 24,             "num_mel_bins": 24,             "padding_value": 0.0,          ...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `padding_value`

Occurrences: 3

Context: ... 24,             "num_mel_bins": 24,             "padding_value": 0.0,             "sampling_rate": 16000,       ...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...mport shutil import tempfile import unittest from pathlib import Path from shutil import copyfile  from tra...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `predicted_ids`

Occurrences: 3

Context: ...er, feature_extractor=feature_extractor)          predicted_ids = [[1, 4, 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]] ...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `raw_speech`

Occurrences: 3

Context: ...er, feature_extractor=feature_extractor)          raw_speech = floats_list((3, 1000))          input_feat_extr...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ... transformers.testing_utils import get_tests_dir, require_sentencepiece, require_torch, require_torchaudio  from .test_fe...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...tils import get_tests_dir, require_sentencepiece, require_torch, require_torchaudio  from .test_feature_extractio...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `require_torchaudio`

Occurrences: 2

Context: ..._tests_dir, require_sentencepiece, require_torch, require_torchaudio  from .test_feature_extraction_speech_to_text imp...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ...             "sampling_rate": 16000,             "return_attention_mask": False,             "do_normalize": True,       ...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...nput_feat_extract = feature_extractor(raw_speech, return_tensors="np")         input_processor = processor(raw_spe...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `sampling_rate`

Occurrences: 1

Context: ...4,             "padding_value": 0.0,             "sampling_rate": 16000,             "return_attention_mask": Fal...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `save_dir`

Occurrences: 4

Context: ...ens = dict(zip(vocab, range(len(vocab))))         save_dir = Path(cls.tmpdirname)         save_json(vocab_to...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `save_json`

Occurrences: 2

Context: ...nization_speech_to_text import VOCAB_FILES_NAMES, save_json from transformers.testing_utils import get_tests_...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `save_pretrained`

Occurrences: 4

Context: ...from_pretrained(cls.tmpdirname)         tokenizer.save_pretrained(cls.tmpdirname)          feature_extractor_map = ...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...Test(unittest.TestCase):     @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `shutil`

Occurrences: 3

Context: ...ions and # limitations under the License.  import shutil import tempfile import unittest from pathlib impo...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `speech_to_text`

Occurrences: 1

Context: ...or, Speech2TextTokenizer from transformers.models.speech_to_text.tokenization_speech_to_text import VOCAB_FILES_NA...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `spm_file`

Occurrences: 2

Context: ..."])         if not (save_dir / VOCAB_FILES_NAMES["spm_file"]).exists():             copyfile(SAMPLE_SP, save...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...f.tmpdirname, **kwargs)      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname, ignor...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...itations under the License.  import shutil import tempfile import unittest from pathlib import Path from shu...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `test_feature_extraction_speech_to_text`

Occurrences: 1

Context: ...cepiece, require_torch, require_torchaudio  from .test_feature_extraction_speech_to_text import floats_list   SAMPLE_SP = get_tests_dir("f...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `test_feature_extractor`

Occurrences: 1

Context: ..._extractor, Speech2TextFeatureExtractor)      def test_feature_extractor(self):         feature_extractor = self.get_featu...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `test_save_load_pretrained_additional_features`

Occurrences: 1

Context: ..._extractor, Speech2TextFeatureExtractor)      def test_save_load_pretrained_additional_features(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `test_save_load_pretrained_default`

Occurrences: 1

Context: ...tree(cls.tmpdirname, ignore_errors=True)      def test_save_load_pretrained_default(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `test_sentencepiece`

Occurrences: 1

Context: ...floats_list   SAMPLE_SP = get_tests_dir("fixtures/test_sentencepiece.model")   @require_torch @require_torchaudio @req...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `test_tokenizer`

Occurrences: 1

Context: ... input_processor[key].sum(), delta=1e-2)      def test_tokenizer(self):         feature_extractor = self.get_featu...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `test_tokenizer_decode`

Occurrences: 1

Context: ...ncoded_tok[key], encoded_processor[key])      def test_tokenizer_decode(self):         feature_extractor = self.get_featu...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rt VOCAB_FILES_NAMES, save_json from transformers.testing_utils import get_tests_dir, require_sentencepiece, requ...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `to_json_string`

Occurrences: 4

Context: ...     self.assertEqual(processor.feature_extractor.to_json_string(), feature_extractor.to_json_string())         se...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `tokenization_speech_to_text`

Occurrences: 1

Context: ...Tokenizer from transformers.models.speech_to_text.tokenization_speech_to_text import VOCAB_FILES_NAMES, save_json from transfor...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `tokenizer_add_kwargs`

Occurrences: 2

Context: ...   processor.save_pretrained(tmpdir)              tokenizer_add_kwargs = Speech2TextTokenizer.from_pretrained(tmpdir, bo...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...lib import Path from shutil import copyfile  from transformers import Speech2TextFeatureExtractor, Speech2TextPr...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `transformers.models.speech_to_text.tokenization_speech_to_text`

Occurrences: 1

Context: ..., Speech2TextProcessor, Speech2TextTokenizer from transformers.models.speech_to_text.tokenization_speech_to_text import VOCAB_FILES_NAMES, save_json from transfor...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ..._to_text import VOCAB_FILES_NAMES, save_json from transformers.testing_utils import get_tests_dir, require_sentencepiece, requ...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...he License.  import shutil import tempfile import unittest from pathlib import Path from shutil import copyf...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `vocab_file`

Occurrences: 1

Context: ..._json(vocab_tokens, save_dir / VOCAB_FILES_NAMES["vocab_file"])         if not (save_dir / VOCAB_FILES_NAMES["...

[View in documentation](test_processing_speech_to_text.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: ...unk>", "▁This", "▁is", "▁a", "▁t", "est"]         vocab_tokens = dict(zip(vocab, range(len(vocab))))         sav...

[View in documentation](test_processing_speech_to_text.py_docs.md)

