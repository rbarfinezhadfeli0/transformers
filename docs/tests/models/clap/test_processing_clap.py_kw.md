# Keywords: test_processing_clap.py

**File**: `tests/models/clap/test_processing_clap.py`
**Keywords extracted**: 49

---

## Keyword Index

### `ClapFeatureExtractor`

Occurrences: 4

Context: ...empfile import unittest  from transformers import ClapFeatureExtractor, ClapProcessor, RobertaTokenizer, RobertaTokenize...

[View in documentation](test_processing_clap.py_docs.md)

### `ClapProcessor`

Occurrences: 8

Context: ...t  from transformers import ClapFeatureExtractor, ClapProcessor, RobertaTokenizer, RobertaTokenizerFast from tran...

[View in documentation](test_processing_clap.py_docs.md)

### `ClapProcessorTest`

Occurrences: 1

Context: ... @require_torchaudio @require_sentencepiece class ClapProcessorTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_processing_clap.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_clap.py_docs.md)

### `RobertaTokenizer`

Occurrences: 2

Context: ...rmers import ClapFeatureExtractor, ClapProcessor, RobertaTokenizer, RobertaTokenizerFast from transformers.testing_u...

[View in documentation](test_processing_clap.py_docs.md)

### `RobertaTokenizerFast`

Occurrences: 3

Context: ...eatureExtractor, ClapProcessor, RobertaTokenizer, RobertaTokenizerFast from transformers.testing_utils import require_se...

[View in documentation](test_processing_clap.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...re_sentencepiece class ClapProcessorTest(unittest.TestCase):     def setUp(self):         self.checkpoint = ...

[View in documentation](test_processing_clap.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ... 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.ba...

[View in documentation](test_processing_clap.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ...        tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")         feature_extra...

[View in documentation](test_processing_clap.py_docs.md)

### `decoded_processor`

Occurrences: 2

Context: ..., 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         d...

[View in documentation](test_processing_clap.py_docs.md)

### `decoded_tok`

Occurrences: 2

Context: ...r = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.batch_decode(predicted_ids)          ...

[View in documentation](test_processing_clap.py_docs.md)

### `do_normalize`

Occurrences: 2

Context: ...extractor_add_kwargs = self.get_feature_extractor(do_normalize=False, padding_value=1.0)          processor = Cl...

[View in documentation](test_processing_clap.py_docs.md)

### `encoded_processor`

Occurrences: 2

Context: ...     input_str = "This is a test string"          encoded_processor = processor(text=input_str)          encoded_tok ...

[View in documentation](test_processing_clap.py_docs.md)

### `encoded_tok`

Occurrences: 3

Context: ...ed_processor = processor(text=input_str)          encoded_tok = tokenizer(input_str)          for key in encode...

[View in documentation](test_processing_clap.py_docs.md)

### `eos_token`

Occurrences: 2

Context: ...dd_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")         feature_extractor_add_kwargs = s...

[View in documentation](test_processing_clap.py_docs.md)

### `feature_extractor`

Occurrences: 19

Context: ...         tokenizer = self.get_tokenizer()         feature_extractor = self.get_feature_extractor()          processor...

[View in documentation](test_processing_clap.py_docs.md)

### `feature_extractor_add_kwargs`

Occurrences: 2

Context: ...zer(bos_token="(BOS)", eos_token="(EOS)")         feature_extractor_add_kwargs = self.get_feature_extractor(do_normalize=False, ...

[View in documentation](test_processing_clap.py_docs.md)

### `floats_list`

Occurrences: 2

Context: ...haudio  from .test_feature_extraction_clap import floats_list   @require_torchaudio @require_sentencepiece clas...

[View in documentation](test_processing_clap.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...(self, **kwargs):         return RobertaTokenizer.from_pretrained(self.checkpoint, **kwargs)      def get_feature_e...

[View in documentation](test_processing_clap.py_docs.md)

### `get_feature_extractor`

Occurrences: 7

Context: ...om_pretrained(self.checkpoint, **kwargs)      def get_feature_extractor(self, **kwargs):         return ClapFeatureExtrac...

[View in documentation](test_processing_clap.py_docs.md)

### `get_tokenizer`

Occurrences: 7

Context: ...    self.tmpdirname = tempfile.mkdtemp()      def get_tokenizer(self, **kwargs):         return RobertaTokenizer....

[View in documentation](test_processing_clap.py_docs.md)

### `get_vocab`

Occurrences: 4

Context: ...me)          self.assertEqual(processor.tokenizer.get_vocab(), tokenizer.get_vocab())         self.assertIsIn...

[View in documentation](test_processing_clap.py_docs.md)

### `input_feat_extract`

Occurrences: 3

Context: ...     raw_speech = floats_list((3, 1000))          input_feat_extract = feature_extractor(raw_speech, return_tensors="n...

[View in documentation](test_processing_clap.py_docs.md)

### `input_processor`

Occurrences: 2

Context: ...xtractor(raw_speech, return_tensors="np")         input_processor = processor(audio=raw_speech, return_tensors="np"...

[View in documentation](test_processing_clap.py_docs.md)

### `input_str`

Occurrences: 3

Context: ...er, feature_extractor=feature_extractor)          input_str = "This is a test string"          encoded_proces...

[View in documentation](test_processing_clap.py_docs.md)

### `padding_value`

Occurrences: 2

Context: ... = self.get_feature_extractor(do_normalize=False, padding_value=1.0)          processor = ClapProcessor.from_pret...

[View in documentation](test_processing_clap.py_docs.md)

### `predicted_ids`

Occurrences: 3

Context: ...er, feature_extractor=feature_extractor)          predicted_ids = [[1, 4, 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]] ...

[View in documentation](test_processing_clap.py_docs.md)

### `raw_speech`

Occurrences: 3

Context: ...er, feature_extractor=feature_extractor)          raw_speech = floats_list((3, 1000))          input_feat_extr...

[View in documentation](test_processing_clap.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ...enizerFast from transformers.testing_utils import require_sentencepiece, require_torchaudio  from .test_feature_extractio...

[View in documentation](test_processing_clap.py_docs.md)

### `require_torchaudio`

Occurrences: 2

Context: ...rmers.testing_utils import require_sentencepiece, require_torchaudio  from .test_feature_extraction_clap import floats...

[View in documentation](test_processing_clap.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...nput_feat_extract = feature_extractor(raw_speech, return_tensors="np")         input_processor = processor(audio=r...

[View in documentation](test_processing_clap.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...e_extractor=feature_extractor)          processor.save_pretrained(self.tmpdirname)         processor = ClapProcesso...

[View in documentation](test_processing_clap.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...ass ClapProcessorTest(unittest.TestCase):     def setUp(self):         self.checkpoint = "laion/clap-htsa...

[View in documentation](test_processing_clap.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...ions and # limitations under the License.  import shutil import tempfile import unittest  from transformer...

[View in documentation](test_processing_clap.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...om_pretrained(self.checkpoint, **kwargs)      def tearDown(self):         shutil.rmtree(self.tmpdirname)    ...

[View in documentation](test_processing_clap.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...itations under the License.  import shutil import tempfile import unittest  from transformers import ClapFea...

[View in documentation](test_processing_clap.py_docs.md)

### `test_feature_extraction_clap`

Occurrences: 1

Context: ... require_sentencepiece, require_torchaudio  from .test_feature_extraction_clap import floats_list   @require_torchaudio @require...

[View in documentation](test_processing_clap.py_docs.md)

### `test_feature_extractor`

Occurrences: 1

Context: ...feature_extractor, ClapFeatureExtractor)      def test_feature_extractor(self):         feature_extractor = self.get_featu...

[View in documentation](test_processing_clap.py_docs.md)

### `test_save_load_pretrained_additional_features`

Occurrences: 1

Context: ...feature_extractor, ClapFeatureExtractor)      def test_save_load_pretrained_additional_features(self):         processor = ClapProcessor(tokenize...

[View in documentation](test_processing_clap.py_docs.md)

### `test_save_load_pretrained_default`

Occurrences: 1

Context: ...:         shutil.rmtree(self.tmpdirname)      def test_save_load_pretrained_default(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_processing_clap.py_docs.md)

### `test_tokenizer`

Occurrences: 1

Context: ... input_processor[key].sum(), delta=1e-2)      def test_tokenizer(self):         feature_extractor = self.get_featu...

[View in documentation](test_processing_clap.py_docs.md)

### `test_tokenizer_decode`

Occurrences: 1

Context: ...ncoded_tok[key], encoded_processor[key])      def test_tokenizer_decode(self):         feature_extractor = self.get_featu...

[View in documentation](test_processing_clap.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...Tokenizer, RobertaTokenizerFast from transformers.testing_utils import require_sentencepiece, require_torchaudio ...

[View in documentation](test_processing_clap.py_docs.md)

### `to_json_string`

Occurrences: 4

Context: ...     self.assertEqual(processor.feature_extractor.to_json_string(), feature_extractor.to_json_string())         se...

[View in documentation](test_processing_clap.py_docs.md)

### `tokenizer_add_kwargs`

Occurrences: 2

Context: ...ocessor.save_pretrained(self.tmpdirname)          tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token...

[View in documentation](test_processing_clap.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...port shutil import tempfile import unittest  from transformers import ClapFeatureExtractor, ClapProcessor, Rober...

[View in documentation](test_processing_clap.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ssor, RobertaTokenizer, RobertaTokenizerFast from transformers.testing_utils import require_sentencepiece, require_torchaudio ...

[View in documentation](test_processing_clap.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...he License.  import shutil import tempfile import unittest  from transformers import ClapFeatureExtractor, C...

[View in documentation](test_processing_clap.py_docs.md)

