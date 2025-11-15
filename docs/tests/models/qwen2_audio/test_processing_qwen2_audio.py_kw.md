# Keywords: test_processing_qwen2_audio.py

**File**: `tests/models/qwen2_audio/test_processing_qwen2_audio.py`
**Keywords extracted**: 50

---

## Keyword Index

### `AutoProcessor`

Occurrences: 5

Context: ...empfile import unittest  from transformers import AutoProcessor, AutoTokenizer, Qwen2AudioProcessor, WhisperFeatu...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `AutoTokenizer`

Occurrences: 5

Context: ...unittest  from transformers import AutoProcessor, AutoTokenizer, Qwen2AudioProcessor, WhisperFeatureExtractor fro...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ...torchaudio  from ...test_processing_common import ProcessorTesterMixin, url_to_local_path   @require_torch @require_torc...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `Qwen2AudioProcessorTest`

Occurrences: 1

Context: ...l_path   @require_torch @require_torchaudio class Qwen2AudioProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...tractor=feature_extractor)          with tempfile.TemporaryDirectory() as tmpdir:             processor.save_pretraine...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...AudioProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = Qwen2AudioProcessor      ...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `WhisperFeatureExtractor`

Occurrences: 2

Context: ...utoProcessor, AutoTokenizer, Qwen2AudioProcessor, WhisperFeatureExtractor from transformers.testing_utils import require_to...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...sor.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)         self.assertEqual(expected_prompt, f...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ...,         ]          formatted_prompt = processor.apply_chat_template(messages, tokenize=False, add_generation_prompt=T...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `audio_bos`

Occurrences: 4

Context: ...nswer the questions.<|im_end|><|im_start|>user\n<|audio_bos|><|AUDIO|><|audio_eos|>\nWhat is it in this audio...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `audio_eos`

Occurrences: 4

Context: ...im_end|><|im_start|>user\n<|audio_bos|><|AUDIO|><|audio_eos|>\nWhat is it in this audio?<|im_end|><|im_start|...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `audio_processor`

Occurrences: 1

Context: ...cessor.from_pretrained(self.tmpdirname, **kwargs).audio_processor      def get_processor(self, **kwargs):         r...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `audio_token`

Occurrences: 2

Context: ...essor.save_pretrained(cls.tmpdirname)         cls.audio_token = processor.audio_token      def get_tokenizer(se...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `audio_url`

Occurrences: 2

Context: ...        "type": "audio",                         "audio_url": url_to_local_path(                             ...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `expected_prompt`

Occurrences: 2

Context: ...rocessor.from_pretrained(self.checkpoint)         expected_prompt = "<|im_start|>system\nYou are a helpful assistan...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `fast_tokenizer`

Occurrences: 2

Context: ...etrained(self.checkpoint, use_fast=False)         fast_tokenizer = AutoTokenizer.from_pretrained(self.checkpoint, ...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `feature_extractor`

Occurrences: 7

Context: ...rocessor.from_pretrained(self.checkpoint)         feature_extractor = processor.feature_extractor          processor ...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `formatted_prompt`

Occurrences: 2

Context: ...             ],             },         ]          formatted_prompt = processor.apply_chat_template(messages, tokeniz...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `from_pretrained`

Occurrences: 12

Context: ...kdtemp()          processor = Qwen2AudioProcessor.from_pretrained(cls.checkpoint)         processor.save_pretrained...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `from_slow`

Occurrences: 1

Context: ... = AutoTokenizer.from_pretrained(self.checkpoint, from_slow=True, legacy=False)          prompt = "<|im_start...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `get_audio_processor`

Occurrences: 1

Context: ...ned(self.tmpdirname, **kwargs).tokenizer      def get_audio_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `get_processor`

Occurrences: 1

Context: ...lf.tmpdirname, **kwargs).audio_processor      def get_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `get_tokenizer`

Occurrences: 1

Context: ... cls.audio_token = processor.audio_token      def get_tokenizer(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...ir)          self.assertEqual(processor.tokenizer.get_vocab(), tokenizer.get_vocab())         self.assertEqua...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...Class(cls):         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      def test_can_load_various_tokenizers(s...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `im_end`

Occurrences: 8

Context: ...mpt = "<|im_start|>system\nAnswer the questions.<|im_end|><|im_start|>user\n<|audio_bos|><|AUDIO|><|audio_...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `im_start`

Occurrences: 11

Context: ...rom_slow=True, legacy=False)          prompt = "<|im_start|>system\nAnswer the questions.<|im_end|><|im_star...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `processor_class`

Occurrences: 1

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = Qwen2AudioProcessor      @classmethod     def s...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...eExtractor from transformers.testing_utils import require_torch, require_torchaudio  from ...test_processing_comm...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `require_torchaudio`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_torchaudio  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...from_pretrained(cls.checkpoint)         processor.save_pretrained(cls.tmpdirname)         cls.audio_token = process...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...s = Qwen2AudioProcessor      @classmethod     def setUpClass(cls):         cls.checkpoint = "Qwen/Qwen2-Audio-...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...sions and # limitations under the License. import shutil import tempfile import unittest  from transformer...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `slow_tokenizer`

Occurrences: 2

Context: ...    def test_tokenizer_integration(self):         slow_tokenizer = AutoTokenizer.from_pretrained(self.checkpoint, ...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...f.tmpdirname, **kwargs)      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname, ignor...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...mitations under the License. import shutil import tempfile import unittest  from transformers import AutoPro...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `test_can_load_various_tokenizers`

Occurrences: 1

Context: ...tree(cls.tmpdirname, ignore_errors=True)      def test_can_load_various_tokenizers(self):         processor = Qwen2AudioProcessor.fr...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `test_chat_template`

Occurrences: 1

Context: ...nizer.tokenize(prompt), EXPECTED_OUTPUT)      def test_chat_template(self):         processor = AutoProcessor.from_pre...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...import require_torch, require_torchaudio  from ...test_processing_common import ProcessorTesterMixin, url_to_local_path   ...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `test_save_load_pretrained_default`

Occurrences: 1

Context: ...okenizer.__class__, tokenizer.__class__)      def test_save_load_pretrained_default(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `test_tokenizer_integration`

Occurrences: 1

Context: ...ture_extractor, WhisperFeatureExtractor)      def test_tokenizer_integration(self):         slow_tokenizer = AutoTokenizer.fro...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...cessor, WhisperFeatureExtractor from transformers.testing_utils import require_torch, require_torchaudio  from .....

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `to_json_string`

Occurrences: 2

Context: ...     self.assertEqual(processor.feature_extractor.to_json_string(), feature_extractor.to_json_string())         se...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...port shutil import tempfile import unittest  from transformers import AutoProcessor, AutoTokenizer, Qwen2AudioPr...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...Qwen2AudioProcessor, WhisperFeatureExtractor from transformers.testing_utils import require_torch, require_torchaudio  from .....

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...the License. import shutil import tempfile import unittest  from transformers import AutoProcessor, AutoToke...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `url_to_local_path`

Occurrences: 3

Context: ...st_processing_common import ProcessorTesterMixin, url_to_local_path   @require_torch @require_torchaudio class Qwen2A...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ... = AutoTokenizer.from_pretrained(self.checkpoint, use_fast=False)         fast_tokenizer = AutoTokenizer.fro...

[View in documentation](test_processing_qwen2_audio.py_docs.md)

