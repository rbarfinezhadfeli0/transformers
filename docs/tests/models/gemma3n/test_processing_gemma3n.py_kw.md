# Keywords: test_processing_gemma3n.py

**File**: `tests/models/gemma3n/test_processing_gemma3n.py`
**Keywords extracted**: 64

---

## Keyword Index

### `Gemma3nAudioFeatureExtractor`

Occurrences: 4

Context: ...le():     from transformers.models.gemma3n import Gemma3nAudioFeatureExtractor, Gemma3nProcessor   # TODO: omni-modal processor ...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `Gemma3nProcessorTest`

Occurrences: 1

Context: ...udio @require_vision @require_sentencepiece class Gemma3nProcessorTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `GemmaTokenizerFast`

Occurrences: 4

Context: ...ed import parameterized  from transformers import GemmaTokenizerFast, SiglipImageProcessorFast, is_speech_available fr...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 1

Context: ... TODO: omni-modal processor can't run tests from `ProcessorTesterMixin` @require_torch @require_torchaudio @require_visi...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `SiglipImageProcessorFast`

Occurrences: 2

Context: ...zed  from transformers import GemmaTokenizerFast, SiglipImageProcessorFast, is_speech_available from transformers.testing_ut...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...sentencepiece class Gemma3nProcessorTest(unittest.TestCase):     def setUp(self):         # TODO: update to ...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ... 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.ba...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ...        tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS-BOS)", eos_token="(EOS-EOS)")         featu...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `decoded_processor`

Occurrences: 2

Context: ..., 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         d...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `decoded_tok`

Occurrences: 2

Context: ...r = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.batch_decode(predicted_ids)          ...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `encoded_processor`

Occurrences: 2

Context: ...     input_str = "This is a test string"          encoded_processor = processor(text=input_str)          encoded_tok ...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `encoded_tok`

Occurrences: 3

Context: ...ed_processor = processor(text=input_str)          encoded_tok = tokenizer(input_str)          for key in encode...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `eos_token`

Occurrences: 2

Context: ...wargs = self.get_tokenizer(bos_token="(BOS-BOS)", eos_token="(EOS-EOS)")         feature_extractor_add_kwargs...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `feature_extractor`

Occurrences: 25

Context: ...ve_load_pretrained_default(self):         # NOTE: feature_extractor and image_processor both use the same filename, p...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `feature_extractor_add_kwargs`

Occurrences: 2

Context: ...token="(BOS-BOS)", eos_token="(EOS-EOS)")         feature_extractor_add_kwargs = self.get_feature_extractor(dither=5.0, padding_...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `floats_list`

Occurrences: 2

Context: ...ion  from .test_feature_extraction_gemma3n import floats_list   if is_speech_available():     from transformers...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...elf, **kwargs):         return GemmaTokenizerFast.from_pretrained(self.model_id, **kwargs)      def get_feature_ext...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `get_feature_extractor`

Occurrences: 8

Context: ...from_pretrained(self.model_id, **kwargs)      def get_feature_extractor(self, **kwargs):         return Gemma3nAudioFeatu...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `get_image_processor`

Occurrences: 7

Context: ...from_pretrained(self.model_id, **kwargs)      def get_image_processor(self, **kwargs):         return SiglipImageProces...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `get_tokenizer`

Occurrences: 8

Context: ...x="gemma3n")         self.maxDiff = None      def get_tokenizer(self, **kwargs):         return GemmaTokenizerFas...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `get_vocab`

Occurrences: 4

Context: ...ast)         self.assertEqual(processor.tokenizer.get_vocab(), tokenizer.get_vocab())          self.assertIsI...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `image_processor`

Occurrences: 20

Context: ...ault(self):         # NOTE: feature_extractor and image_processor both use the same filename, preprocessor_config.j...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...2, 768, 1024])     def test_image_processor(self, image_size: int):         feature_extractor = self.get_featu...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `input_feat_extract`

Occurrences: 3

Context: ...      raw_speech = floats_list((3, 1000))         input_feat_extract = feature_extractor(raw_speech, return_tensors="p...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `input_image_processor`

Occurrences: 4

Context: ...age_size, image_size, 3), dtype=np.uint8)         input_image_processor = image_processor(raw_image, return_tensors="pt")...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `input_processor`

Occurrences: 5

Context: ...processor(raw_image, return_tensors="pt")         input_processor = processor(text="Describe:", images=raw_image, r...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `input_str`

Occurrences: 3

Context: ...mage_processor=image_processor         )          input_str = "This is a test string"          encoded_proces...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `is_speech_available`

Occurrences: 2

Context: ...ort GemmaTokenizerFast, SiglipImageProcessorFast, is_speech_available from transformers.testing_utils import require_se...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `legacy_serialization`

Occurrences: 2

Context: ...       processor.save_pretrained(self.tmpdirname, legacy_serialization=False)         processor = Gemma3nProcessor.from_...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `model_id`

Occurrences: 4

Context: ...):         # TODO: update to google?         self.model_id = "hf-internal-testing/namespace-google-repo_name...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...rt shutil import tempfile import unittest  import numpy as np from parameterized import parameterized  fr...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `padding_value`

Occurrences: 2

Context: ...d_kwargs = self.get_feature_extractor(dither=5.0, padding_value=1.0)          processor = Gemma3nProcessor.from_p...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ...tempfile import unittest  import numpy as np from parameterized import parameterized  from transformers import Ge...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...processor[key].sum(), delta=1e-2)             if "pixel_values" in key:                 # NOTE: all images shoul...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `predicted_ids`

Occurrences: 3

Context: ...mage_processor=image_processor         )          predicted_ids = [[1, 4, 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]] ...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `preprocessor_config`

Occurrences: 1

Context: ...r and image_processor both use the same filename, preprocessor_config.json, when saved to         # disk, but the files...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `raw_image`

Occurrences: 3

Context: ...mage_processor=image_processor         )          raw_image = np.random.randint(0, 256, size=(image_size, ima...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `raw_speech`

Occurrences: 3

Context: ...mage_processor=image_processor         )          raw_speech = floats_list((3, 1000))         input_feat_extra...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `repo_name`

Occurrences: 1

Context: ....model_id = "hf-internal-testing/namespace-google-repo_name-gemma-3n-E4B-it"         self.tmpdirname = tempfi...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ..._available from transformers.testing_utils import require_sentencepiece, require_torch, require_torchaudio, require_visio...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...rmers.testing_utils import require_sentencepiece, require_torch, require_torchaudio, require_vision  from .test_f...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `require_torchaudio`

Occurrences: 2

Context: ...tils import require_sentencepiece, require_torch, require_torchaudio, require_vision  from .test_feature_extraction_ge...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...sentencepiece, require_torch, require_torchaudio, require_vision  from .test_feature_extraction_gemma3n import flo...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...nput_image_processor = image_processor(raw_image, return_tensors="pt")         input_processor = processor(text="D...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ... disk, but the files are overwritten by processor.save_pretrained(). This test does not attempt to address         ...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `setUp`

Occurrences: 1

Context: ... Gemma3nProcessorTest(unittest.TestCase):     def setUp(self):         # TODO: update to google?         ...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...ions and # limitations under the License.  import shutil import tempfile import unittest  import numpy as ...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...from_pretrained(self.model_id, **kwargs)      def tearDown(self):         shutil.rmtree(self.tmpdirname)    ...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...itations under the License.  import shutil import tempfile import unittest  import numpy as np from paramete...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `test_audio_feature_extractor`

Occurrences: 1

Context: ..._processor[key].shape, (1, 3, 768, 768))      def test_audio_feature_extractor(self):         feature_extractor = self.get_featu...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `test_image_processor`

Occurrences: 1

Context: ...rameterized.expand([256, 512, 768, 1024])     def test_image_processor(self, image_size: int):         feature_extractor...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `test_save_load_pretrained_additional_features`

Occurrences: 1

Context: ...g(), feature_extractor.to_json_string())      def test_save_load_pretrained_additional_features(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `test_save_load_pretrained_default`

Occurrences: 1

Context: ...:         shutil.rmtree(self.tmpdirname)      def test_save_load_pretrained_default(self):         # NOTE: feature_extractor and imag...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `test_tokenizer`

Occurrences: 1

Context: ... input_processor[key].sum(), delta=1e-2)      def test_tokenizer(self):         feature_extractor = self.get_featu...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `test_tokenizer_decode`

Occurrences: 1

Context: ...ded_tok[key], encoded_processor[key][0])      def test_tokenizer_decode(self):         feature_extractor = self.get_featu...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...cessorFast, is_speech_available from transformers.testing_utils import require_sentencepiece, require_torch, requ...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `to_json_string`

Occurrences: 4

Context: ...     self.assertEqual(processor.feature_extractor.to_json_string(), feature_extractor.to_json_string())      def t...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `tokenizer_add_kwargs`

Occurrences: 2

Context: ....tmpdirname, legacy_serialization=False)          tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS-BOS)", eos_t...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `transformers`

Occurrences: 3

Context: ... np from parameterized import parameterized  from transformers import GemmaTokenizerFast, SiglipImageProcessorFa...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `transformers.models.gemma3n`

Occurrences: 1

Context: ... floats_list   if is_speech_available():     from transformers.models.gemma3n import Gemma3nAudioFeatureExtractor, Gemma3nProce...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...iglipImageProcessorFast, is_speech_available from transformers.testing_utils import require_sentencepiece, require_torch, requ...

[View in documentation](test_processing_gemma3n.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...he License.  import shutil import tempfile import unittest  import numpy as np from parameterized import par...

[View in documentation](test_processing_gemma3n.py_docs.md)

