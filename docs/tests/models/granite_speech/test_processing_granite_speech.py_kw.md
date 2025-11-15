# Keywords: test_processing_granite_speech.py

**File**: `tests/models/granite_speech/test_processing_granite_speech.py`
**Keywords extracted**: 53

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ...ed import parameterized  from transformers import AutoTokenizer, GPT2TokenizerFast from transformers.testing_util...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `GraniteSpeechFeatureExtractor`

Occurrences: 3

Context: ...chaudio_available():     from transformers import GraniteSpeechFeatureExtractor, GraniteSpeechProcessor   @require_torch @require...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `GraniteSpeechProcessor`

Occurrences: 12

Context: ...ransformers import GraniteSpeechFeatureExtractor, GraniteSpeechProcessor   @require_torch @require_torchaudio class Granit...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `GraniteSpeechProcessorTest`

Occurrences: 1

Context: ...cessor   @require_torch @require_torchaudio class GraniteSpeechProcessorTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...chaudio class GraniteSpeechProcessorTest(unittest.TestCase):     def setUp(self):         self.tmpdirname = ...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `TypeError`

Occurrences: 5

Context: ..._processor,         )          with pytest.raises(TypeError):             processor(text=None)      def test_...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `audio_processor`

Occurrences: 32

Context: ...         tokenizer = self.get_tokenizer()         audio_processor = self.get_audio_processor()         processor = ...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `audio_token`

Occurrences: 6

Context: ...vec_dims) - 0.5          audio_tokens = processor.audio_token * vec_dims[0]         inputs = processor(text=f"{...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `audio_token_id`

Occurrences: 4

Context: ...       # Check the number of audio tokens         audio_token_id = tokenizer.get_vocab()[processor.audio_token]   ...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `audio_tokens`

Occurrences: 2

Context: ...    audio = random_func(*vec_dims) - 0.5          audio_tokens = processor.audio_token * vec_dims[0]         inp...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ....3-8b"         processor = GraniteSpeechProcessor.from_pretrained(self.checkpoint)         processor.save_pretraine...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `get_audio_processor`

Occurrences: 10

Context: ...om_pretrained(self.tmpdirname, **kwargs)      def get_audio_processor(self, **kwargs):         return GraniteSpeechFeat...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `get_tokenizer`

Occurrences: 10

Context: ...ocessor.save_pretrained(self.tmpdirname)      def get_tokenizer(self, **kwargs):         return AutoTokenizer.fro...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `get_vocab`

Occurrences: 4

Context: ...me)          self.assertEqual(processor.tokenizer.get_vocab(), tokenizer.get_vocab())         self.assertIsIn...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `input_features`

Occurrences: 2

Context: ...] == audio_token_id))         assert list(inputs["input_features"].shape) == [vec_dims[0], 844, 160]         asser...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...         num_audio_tokens = int(torch.sum(inputs["input_ids"] == audio_token_id))         assert list(inputs[...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `is_torchaudio_available`

Occurrences: 2

Context: ...   torch_device, ) from transformers.utils import is_torchaudio_available   if is_torchaudio_available():     from transfor...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `num_audio_tokens`

Occurrences: 4

Context: ...] for _ in range(vec_dims[0])],         )         num_audio_tokens = int(torch.sum(inputs["input_ids"] == audio_toke...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `num_calculated_features`

Occurrences: 2

Context: ...dio tokens matches the number of features         num_calculated_features = processor.audio_processor._get_num_audio_featur...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `num_computed_features`

Occurrences: 2

Context: ...dio tokens matches the number of features         num_computed_features = processor.audio_processor._get_num_audio_featur...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `num_expected_features`

Occurrences: 3

Context: ..._filling_same_len_feature_tensors(self, vec_dims, num_expected_features, random_func):         """Ensure audio token fill...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...rt shutil import tempfile import unittest  import numpy as np import pytest import torch from parameteriz...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ...mport numpy as np import pytest import torch from parameterized import parameterized  from transformers import Au...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `pytest`

Occurrences: 6

Context: ...mpfile import unittest  import numpy as np import pytest import torch from parameterized import parameteri...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `random_func`

Occurrences: 2

Context: ...re_tensors(self, vec_dims, num_expected_features, random_func):         """Ensure audio token filling is handle...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...Fast from transformers.testing_utils import (     require_torch,     require_torch_accelerator,     require_torch...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...ers.testing_utils import (     require_torch,     require_torch_accelerator,     require_torchaudio,     torch_device, ) from...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `require_torchaudio`

Occurrences: 2

Context: ...require_torch,     require_torch_accelerator,     require_torchaudio,     torch_device, ) from transformers.utils impo...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...okens} Can you compare this audio?", audio=audio, return_tensors="pt")          # Check the number of audio tokens...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...rom_pretrained(self.checkpoint)         processor.save_pretrained(self.tmpdirname)      def get_tokenizer(self, **k...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...teSpeechProcessorTest(unittest.TestCase):     def setUp(self):         self.tmpdirname = tempfile.mkdtemp...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...sions and # limitations under the License. import shutil import tempfile import unittest  import numpy as ...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...om_pretrained(self.tmpdirname, **kwargs)      def tearDown(self):         shutil.rmtree(self.tmpdirname)    ...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...mitations under the License. import shutil import tempfile import unittest  import numpy as np import pytest...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `test_audio_token_filling_same_len_feature_tensors`

Occurrences: 1

Context: ..., [171], np.random.rand),         ]     )     def test_audio_token_filling_same_len_feature_tensors(self, vec_dims, num_expected_features, random_fun...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `test_audio_token_filling_varying_len_feature_list`

Occurrences: 1

Context: ...m_computed_features) == num_audio_tokens      def test_audio_token_filling_varying_len_feature_list(self):         """Ensure audio token filling is h...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `test_bad_audio_fails`

Occurrences: 1

Context: ...       processor(text=[424], audio=None)      def test_bad_audio_fails(self):         """Ensure we gracefully fail if au...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `test_bad_nested_text_fails`

Occurrences: 1

Context: ...         processor(text=424, audio=None)      def test_bad_nested_text_fails(self):         """Ensure we gracefully fail if te...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `test_bad_text_fails`

Occurrences: 1

Context: ...Error):             processor(text=None)      def test_bad_text_fails(self):         """Ensure we gracefully fail if te...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `test_device_override`

Occurrences: 1

Context: ...io_tokens      @require_torch_accelerator     def test_device_override(self):         """Ensure that we regardless of th...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `test_nested_bad_audio_fails`

Occurrences: 1

Context: ...       processor(text=None, audio="foo")      def test_nested_bad_audio_fails(self):         """Ensure we gracefully fail if au...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `test_requires_text`

Occurrences: 1

Context: ...rocessor, GraniteSpeechFeatureExtractor)      def test_requires_text(self):         """Ensure we require text"""      ...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `test_save_load_pretrained_default`

Occurrences: 1

Context: ...:         shutil.rmtree(self.tmpdirname)      def test_save_load_pretrained_default(self):         """Ensure we can save / reload a p...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...utoTokenizer, GPT2TokenizerFast from transformers.testing_utils import (     require_torch,     require_torch_acc...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `to_json_string`

Occurrences: 2

Context: ...       self.assertEqual(processor.audio_processor.to_json_string(), audio_processor.to_json_string())         self...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `torch`

Occurrences: 6

Context: ...unittest  import numpy as np import pytest import torch from parameterized import parameterized  from tra...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `torch_device`

Occurrences: 2

Context: ...re_torch_accelerator,     require_torchaudio,     torch_device, ) from transformers.utils import is_torchaudio_a...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...rch from parameterized import parameterized  from transformers import AutoTokenizer, GPT2TokenizerFast from tran...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...mers import AutoTokenizer, GPT2TokenizerFast from transformers.testing_utils import (     require_torch,     require_torch_acc...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...     require_torchaudio,     torch_device, ) from transformers.utils import is_torchaudio_available   if is_torchaudio...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...the License. import shutil import tempfile import unittest  import numpy as np import pytest import torch fr...

[View in documentation](test_processing_granite_speech.py_docs.md)

### `vec_dims`

Occurrences: 11

Context: ...udio_token_filling_same_len_feature_tensors(self, vec_dims, num_expected_features, random_func):         """...

[View in documentation](test_processing_granite_speech.py_docs.md)

