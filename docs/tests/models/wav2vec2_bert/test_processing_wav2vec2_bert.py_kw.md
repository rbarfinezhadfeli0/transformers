# Keywords: test_processing_wav2vec2_bert.py

**File**: `tests/models/wav2vec2_bert/test_processing_wav2vec2_bert.py`
**Keywords extracted**: 70

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ...tProcessor  from ...test_processing_common import ProcessorTesterMixin from ..wav2vec2.test_feature_extraction_wav2vec2 ...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `SeamlessM4TFeatureExtractor`

Occurrences: 6

Context: ...est  from transformers.models.seamless_m4t import SeamlessM4TFeatureExtractor from transformers.models.wav2vec2 import Wav2Vec2...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...tractor=feature_extractor)          with tempfile.TemporaryDirectory() as tmpdir:             processor.save_pretraine...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...2BertProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = Wav2Vec2BertProcessor    ...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 2

Context: ...mers.models.wav2vec2.tokenization_wav2vec2 import VOCAB_FILES_NAMES from transformers.models.wav2vec2_bert import Wav...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `Wav2Vec2BertProcessor`

Occurrences: 10

Context: ...MES from transformers.models.wav2vec2_bert import Wav2Vec2BertProcessor  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `Wav2Vec2BertProcessorTest`

Occurrences: 1

Context: ...re_extraction_wav2vec2 import floats_list   class Wav2Vec2BertProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `Wav2Vec2CTCTokenizer`

Occurrences: 5

Context: ...xtractor from transformers.models.wav2vec2 import Wav2Vec2CTCTokenizer from transformers.models.wav2vec2.tokenization_wa...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `add_kwargs_tokens_map`

Occurrences: 3

Context: ... dict(zip(vocab, range(len(vocab))))          cls.add_kwargs_tokens_map = {             "pad_token": "<pad>",            ...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `audio_inputs`

Occurrences: 2

Context: ...processor()          text = "lower newer"         audio_inputs = self.prepare_audio_inputs()          inputs = p...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ... 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.ba...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `bos_token`

Occurrences: 3

Context: ...",             "unk_token": "<unk>",             "bos_token": "<s>",             "eos_token": "</s>",        ...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `decoded_processor`

Occurrences: 2

Context: ..., 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         d...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `decoded_tok`

Occurrences: 2

Context: ...r = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.batch_decode(predicted_ids)          ...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...     "return_attention_mask": False,             "do_normalize": True,         }          cls.tmpdirname = tempf...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `encoded_processor`

Occurrences: 2

Context: ...      input_str = "This is a test string"         encoded_processor = processor(text=input_str)          encoded_tok ...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `encoded_tok`

Occurrences: 3

Context: ...ed_processor = processor(text=input_str)          encoded_tok = tokenizer(input_str)          for key in encode...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `eos_token`

Occurrences: 3

Context: ...k>",             "bos_token": "<s>",             "eos_token": "</s>",         }         feature_extractor_map...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `feature_extractor`

Occurrences: 22

Context: ...         tokenizer = cls.get_tokenizer()          feature_extractor = SeamlessM4TFeatureExtractor(**feature_extractor...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `feature_extractor_add_kwargs`

Occurrences: 2

Context: ... "eos_token": "(EOS)"})             )             feature_extractor_add_kwargs = SeamlessM4TFeatureExtractor.from_pretrained(   ...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `feature_extractor_map`

Occurrences: 2

Context: ...           "eos_token": "</s>",         }         feature_extractor_map = {             "feature_size": 80,             "...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `feature_size`

Occurrences: 1

Context: ... }         feature_extractor_map = {             "feature_size": 80,             "padding_value": 0.0,          ...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `floats_list`

Occurrences: 2

Context: ....wav2vec2.test_feature_extraction_wav2vec2 import floats_list   class Wav2Vec2BertProcessorTest(ProcessorTester...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...(kwargs_init)         return Wav2Vec2CTCTokenizer.from_pretrained(cls.tmpdirname, **kwargs)      @classmethod     d...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `get_feature_extractor`

Occurrences: 6

Context: ...s.tmpdirname, **kwargs)      @classmethod     def get_feature_extractor(cls, **kwargs):         return SeamlessM4TFeature...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `get_processor`

Occurrences: 1

Context: ...model_input_names(self):         processor = self.get_processor()          text = "lower newer"         audio_inp...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `get_tokenizer`

Occurrences: 7

Context: ...mps(vocab_tokens) + "\n")         tokenizer = cls.get_tokenizer()          feature_extractor = SeamlessM4TFeature...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `get_vocab`

Occurrences: 4

Context: ...ir)          self.assertEqual(processor.tokenizer.get_vocab(), tokenizer.get_vocab())         self.assertIsIn...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...Class(cls):         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      def test_save_load_pretrained_default(...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `input_feat_extract`

Occurrences: 3

Context: ...     raw_speech = floats_list((3, 1000))          input_feat_extract = feature_extractor(raw_speech, return_tensors="n...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `input_processor`

Occurrences: 2

Context: ...xtractor(raw_speech, return_tensors="np")         input_processor = processor(raw_speech, return_tensors="np")     ...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `input_str`

Occurrences: 3

Context: ...er, feature_extractor=feature_extractor)          input_str = "This is a test string"         encoded_process...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `json`

Occurrences: 2

Context: ...ions and # limitations under the License.  import json import os import shutil import tempfile import un...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `kwargs_init`

Occurrences: 2

Context: ...e)      @classmethod     def get_tokenizer(cls, **kwargs_init):         kwargs = cls.add_kwargs_tokens_map.copy...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ....assertSetEqual(set(inputs.keys()), set(processor.model_input_names)) ...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...       cls.add_kwargs_tokens_map = {             "pad_token": "<pad>",             "unk_token": "<unk>",     ...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `padding_value`

Occurrences: 3

Context: ... = {             "feature_size": 80,             "padding_value": 0.0,             "sampling_rate": 16000,       ...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `predicted_ids`

Occurrences: 3

Context: ...er, feature_extractor=feature_extractor)          predicted_ids = [[1, 4, 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]] ...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `prepare_audio_inputs`

Occurrences: 1

Context: ... text = "lower newer"         audio_inputs = self.prepare_audio_inputs()          inputs = processor(text=text, audio=au...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `processor_class`

Occurrences: 1

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = Wav2Vec2BertProcessor     text_input_name = "la...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `raw_speech`

Occurrences: 3

Context: ...er, feature_extractor=feature_extractor)          raw_speech = floats_list((3, 1000))          input_feat_extr...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `return_attention_mask`

Occurrences: 2

Context: ...             "sampling_rate": 16000,             "return_attention_mask": False,             "do_normalize": True,       ...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...nput_feat_extract = feature_extractor(raw_speech, return_tensors="np")         input_processor = processor(raw_spe...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `sampling_rate`

Occurrences: 1

Context: ...0,             "padding_value": 0.0,             "sampling_rate": 16000,             "return_attention_mask": Fal...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...re_extractor=feature_extractor)         processor.save_pretrained(cls.tmpdirname)      @classmethod     def get_tok...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...t_input_name = "labels"      @classmethod     def setUpClass(cls):         vocab = "<pad> <s> </s> <unk> | E T...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `shutil`

Occurrences: 2

Context: ... under the License.  import json import os import shutil import tempfile import unittest  from transformer...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...s.tmpdirname, **kwargs)      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname, ignor...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...ense.  import json import os import shutil import tempfile import unittest  from transformers.models.seamles...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `test_feature_extractor`

Occurrences: 1

Context: ..._extractor, SeamlessM4TFeatureExtractor)      def test_feature_extractor(self):         feature_extractor = self.get_featu...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `test_model_input_names`

Occurrences: 1

Context: ...istEqual(decoded_tok, decoded_processor)      def test_model_input_names(self):         processor = self.get_processor()  ...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...v2vec2_bert import Wav2Vec2BertProcessor  from ...test_processing_common import ProcessorTesterMixin from ..wav2vec2.test_...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `test_save_load_pretrained_additional_features`

Occurrences: 1

Context: ..._extractor, SeamlessM4TFeatureExtractor)      def test_save_load_pretrained_additional_features(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `test_save_load_pretrained_default`

Occurrences: 1

Context: ...tree(cls.tmpdirname, ignore_errors=True)      def test_save_load_pretrained_default(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `test_tokenizer`

Occurrences: 1

Context: ... input_processor[key].sum(), delta=1e-2)      def test_tokenizer(self):         feature_extractor = self.get_featu...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `test_tokenizer_decode`

Occurrences: 1

Context: ...ncoded_tok[key], encoded_processor[key])      def test_tokenizer_decode(self):         feature_extractor = self.get_featu...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `text_input_name`

Occurrences: 1

Context: ...:     processor_class = Wav2Vec2BertProcessor     text_input_name = "labels"      @classmethod     def setUpClass(c...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `to_json_string`

Occurrences: 4

Context: ...     self.assertEqual(processor.feature_extractor.to_json_string(), feature_extractor.to_json_string())         se...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `tokenizer_add_kwargs`

Occurrences: 2

Context: ...   processor.save_pretrained(tmpdir)              tokenizer_add_kwargs = Wav2Vec2CTCTokenizer.from_pretrained(          ...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `transformers.models.seamless_m4t`

Occurrences: 1

Context: ...port shutil import tempfile import unittest  from transformers.models.seamless_m4t import SeamlessM4TFeatureExtractor from transform...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `transformers.models.wav2vec2`

Occurrences: 2

Context: ...mless_m4t import SeamlessM4TFeatureExtractor from transformers.models.wav2vec2 import Wav2Vec2CTCTokenizer from transformers.mod...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `transformers.models.wav2vec2.tokenization_wav2vec2`

Occurrences: 1

Context: ....models.wav2vec2 import Wav2Vec2CTCTokenizer from transformers.models.wav2vec2.tokenization_wav2vec2 import VOCAB_FILES_NAMES from transformers.models...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `transformers.models.wav2vec2_bert`

Occurrences: 1

Context: ...kenization_wav2vec2 import VOCAB_FILES_NAMES from transformers.models.wav2vec2_bert import Wav2Vec2BertProcessor  from ...test_proces...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...on import os import shutil import tempfile import unittest  from transformers.models.seamless_m4t import Sea...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `unk_token`

Occurrences: 1

Context: ... {             "pad_token": "<pad>",             "unk_token": "<unk>",             "bos_token": "<s>",       ...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `vocab_file`

Occurrences: 3

Context: ...  cls.tmpdirname = tempfile.mkdtemp()         cls.vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES[...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: ...M W C F G Y P B V K ' X J Q Z".split(" ")         vocab_tokens = dict(zip(vocab, range(len(vocab))))          cl...

[View in documentation](test_processing_wav2vec2_bert.py_docs.md)

