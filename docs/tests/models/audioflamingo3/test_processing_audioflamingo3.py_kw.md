# Keywords: test_processing_audioflamingo3.py

**File**: `tests/models/audioflamingo3/test_processing_audioflamingo3.py`
**Keywords extracted**: 64

---

## Keyword Index

### `AudioFlamingo3ProcessorTest`

Occurrences: 1

Context: ...MODALITY_INPUT_DATA, ProcessorTesterMixin   class AudioFlamingo3ProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `AudioSkills`

Occurrences: 2

Context: ...  "path": "https://huggingface.co/datasets/nvidia/AudioSkills/resolve/main/assets/dogs_barking_in_sync_with_the...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `AutoProcessor`

Occurrences: 6

Context: ...formers import (     AudioFlamingo3Processor,     AutoProcessor,     AutoTokenizer,     WhisperFeatureExtractor, ...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `AutoTokenizer`

Occurrences: 5

Context: ...  AudioFlamingo3Processor,     AutoProcessor,     AutoTokenizer,     WhisperFeatureExtractor, ) from transformers...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...utf-8 # Copyright 2025 NVIDIA CORPORATION and the HuggingFace Inc. team. All rights # reserved. # # Licensed un...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `MODALITY_INPUT_DATA`

Occurrences: 2

Context: ...torchaudio  from ...test_processing_common import MODALITY_INPUT_DATA, ProcessorTesterMixin   class AudioFlamingo3Proce...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ...est_processing_common import MODALITY_INPUT_DATA, ProcessorTesterMixin   class AudioFlamingo3ProcessorTest(ProcessorTest...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...      self.skipTest("AudioFlamingo3 only supports PyTorch tensors")         self._test_apply_chat_template(...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...tractor=feature_extractor)          with tempfile.TemporaryDirectory() as tmpdir:             processor.save_pretraine...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ingo3ProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = AudioFlamingo3Processor  ...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `WhisperFeatureExtractor`

Occurrences: 2

Context: ...cessor,     AutoProcessor,     AutoTokenizer,     WhisperFeatureExtractor, ) from transformers.testing_utils import require...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `add_generation_prompt`

Occurrences: 2

Context: ...pply_chat_template(conversations, tokenize=False, add_generation_prompt=True)         self.assertEqual(expected_prompt, f...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `apply_chat_template`

Occurrences: 2

Context: ...       ]          formatted = processor.tokenizer.apply_chat_template(conversations, tokenize=False, add_generation_pro...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `apply_transcription_request`

Occurrences: 1

Context: ...f0dd59b26.wav"         helper_outputs = processor.apply_transcription_request(audio=audio_url)          conversation = [       ...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...rue,         )          for key in ("input_ids", "attention_mask", "input_features", "input_features_mask"):      ...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `audio_input_name`

Occurrences: 1

Context: ...            "audio", batch_size, return_tensors, "audio_input_name", "feature_extractor", MODALITY_INPUT_DATA["audio...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `audio_processor`

Occurrences: 1

Context: ...cessor.from_pretrained(self.tmpdirname, **kwargs).audio_processor      @require_torch     @require_torchaudio     d...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `audio_url`

Occurrences: 3

Context: ...ocessor.from_pretrained(self.checkpoint)          audio_url = "https://huggingface.co/datasets/nvidia/AudioSk...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...")])     def test_apply_chat_template_audio(self, batch_size: int, return_tensors: str):         if return_ten...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `dogs_barking_in_sync_with_the_music`

Occurrences: 1

Context: ...o/datasets/nvidia/AudioSkills/resolve/main/assets/dogs_barking_in_sync_with_the_music.wav",                     },                 ],  ...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `expected_prompt`

Occurrences: 2

Context: ...rocessor.from_pretrained(self.checkpoint)         expected_prompt = (             "<|im_start|>system\nYou are a he...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `fast_tokenizer`

Occurrences: 2

Context: ...etrained(self.checkpoint, use_fast=False)         fast_tokenizer = AutoTokenizer.from_pretrained(self.checkpoint, ...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `feature_extractor`

Occurrences: 8

Context: ...rocessor.from_pretrained(self.checkpoint)         feature_extractor = processor.feature_extractor          processor ...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `from_pretrained`

Occurrences: 13

Context: ...mp()          processor = AudioFlamingo3Processor.from_pretrained(cls.checkpoint)         processor.save_pretrained...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `from_slow`

Occurrences: 1

Context: ... = AutoTokenizer.from_pretrained(self.checkpoint, from_slow=True, legacy=False)          prompt = (          ...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `get_audio_processor`

Occurrences: 1

Context: ...   @require_torch     @require_torchaudio     def get_audio_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `get_processor`

Occurrences: 1

Context: ...   @require_torch     @require_torchaudio     def get_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `get_tokenizer`

Occurrences: 1

Context: ...   @require_torch     @require_torchaudio     def get_tokenizer(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...dir)          self.assertEqual(reloaded.tokenizer.get_vocab(), tokenizer.get_vocab())         self.assertEqua...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `helper_outputs`

Occurrences: 3

Context: ...837b89f2-26aa-4ee2-bdf6-f73f0dd59b26.wav"         helper_outputs = processor.apply_transcription_request(audio=aud...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...Class(cls):         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      @require_torch     @require_torchaudio...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `im_end`

Occurrences: 6

Context: ...      "<|im_start|>system\nAnswer the questions.<|im_end|>"             "<|im_start|>user\n<sound>What is ...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `im_start`

Occurrences: 9

Context: ... legacy=False)          prompt = (             "<|im_start|>system\nAnswer the questions.<|im_end|>"        ...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `input_features`

Occurrences: 1

Context: ...      for key in ("input_ids", "attention_mask", "input_features", "input_features_mask"):             self.assert...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `input_features_mask`

Occurrences: 1

Context: ..."input_ids", "attention_mask", "input_features", "input_features_mask"):             self.assertIn(key, helper_outputs)...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...return_dict=True,         )          for key in ("input_ids", "attention_mask", "input_features", "input_feat...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `manual_outputs`

Occurrences: 2

Context: ...               ],             }         ]         manual_outputs = processor.apply_chat_template(             conv...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ...port shutil import tempfile import unittest  from parameterized import parameterized  from transformers import ( ...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `processor_class`

Occurrences: 1

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = AudioFlamingo3Processor      @classmethod     @...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `require_librosa`

Occurrences: 2

Context: ...tractor, ) from transformers.testing_utils import require_librosa, require_torch, require_torchaudio  from ...test_...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `require_torch`

Occurrences: 10

Context: ...ransformers.testing_utils import require_librosa, require_torch, require_torchaudio  from ...test_processing_comm...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `require_torchaudio`

Occurrences: 10

Context: ...ting_utils import require_librosa, require_torch, require_torchaudio  from ...test_processing_common import MODALITY_I...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...          add_generation_prompt=True,             return_dict=True,         )          for key in ("input_ids",...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ..._apply_chat_template_audio(self, batch_size: int, return_tensors: str):         if return_tensors == "np":        ...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...from_pretrained(cls.checkpoint)         processor.save_pretrained(cls.tmpdirname)      @require_torch     @require_...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...   @require_torch     @require_torchaudio     def setUpClass(cls):         cls.checkpoint = "nvidia/audio-flam...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...ions and # limitations under the License.  import shutil import tempfile import unittest  from parameteriz...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `slow_tokenizer`

Occurrences: 2

Context: ...    def test_tokenizer_integration(self):         slow_tokenizer = AutoTokenizer.from_pretrained(self.checkpoint, ...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...f.tmpdirname, **kwargs)      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname, ignor...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...itations under the License.  import shutil import tempfile import unittest  from parameterized import parame...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `test_apply_chat_template_audio`

Occurrences: 1

Context: ... "np"), (1, "pt"), (2, "np"), (2, "pt")])     def test_apply_chat_template_audio(self, batch_size: int, return_tensors: str):     ...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `test_apply_transcription_request_single`

Occurrences: 1

Context: ...   @require_torch     @require_torchaudio     def test_apply_transcription_request_single(self):         processor = AutoProcessor.from_pre...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `test_can_load_various_tokenizers`

Occurrences: 1

Context: ...   @require_torch     @require_torchaudio     def test_can_load_various_tokenizers(self):         processor = AudioFlamingo3Processo...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `test_chat_template`

Occurrences: 1

Context: ...   @require_torch     @require_torchaudio     def test_chat_template(self):         processor = AutoProcessor.from_pre...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...brosa, require_torch, require_torchaudio  from ...test_processing_common import MODALITY_INPUT_DATA, ProcessorTesterMixin ...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `test_save_load_pretrained_default`

Occurrences: 1

Context: ...   @require_torch     @require_torchaudio     def test_save_load_pretrained_default(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `test_tokenizer_integration`

Occurrences: 1

Context: ...   @require_torch     @require_torchaudio     def test_tokenizer_integration(self):         slow_tokenizer = AutoTokenizer.fro...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...     WhisperFeatureExtractor, ) from transformers.testing_utils import require_librosa, require_torch, require_to...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `to_json_string`

Occurrences: 2

Context: ...      self.assertEqual(reloaded.feature_extractor.to_json_string(), feature_extractor.to_json_string())         se...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...st  from parameterized import parameterized  from transformers import (     AudioFlamingo3Processor,     AutoPro...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...utoTokenizer,     WhisperFeatureExtractor, ) from transformers.testing_utils import require_librosa, require_torch, require_to...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...he License.  import shutil import tempfile import unittest  from parameterized import parameterized  from tr...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ... = AutoTokenizer.from_pretrained(self.checkpoint, use_fast=False)         fast_tokenizer = AutoTokenizer.fro...

[View in documentation](test_processing_audioflamingo3.py_docs.md)

