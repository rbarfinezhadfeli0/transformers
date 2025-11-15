# Keywords: test_processing_qwen3_omni_moe.py

**File**: `tests/models/qwen3_omni_moe/test_processing_qwen3_omni_moe.py`
**Keywords extracted**: 119

---

## Keyword Index

### `AutoProcessor`

Occurrences: 6

Context: ...ort parameterized  from transformers import (     AutoProcessor,     Qwen2TokenizerFast,     Qwen3OmniMoeProcesso...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...pyright 2025 The Qwen team, Alibaba Group and the HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin, url_to_local_path   if is_torch_available():    ...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `Qwen2VLImageProcessorFast`

Occurrences: 2

Context: ..._vision_available():     from transformers import Qwen2VLImageProcessorFast   @require_vision @require_torch @require_torchau...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeProcessorTest`

Occurrences: 1

Context: ...ch @require_torchaudio @require_torchvision class Qwen3OmniMoeProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...niMoeProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = Qwen3OmniMoeProcessor    ...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...hen no input is passed         with pytest.raises(ValueError):             processor()          # test if it r...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `WhisperFeatureExtractor`

Occurrences: 2

Context: ...wen2TokenizerFast,     Qwen3OmniMoeProcessor,     WhisperFeatureExtractor, ) from transformers.testing_utils import (     r...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `_test_apply_chat_template`

Occurrences: 1

Context: ...r(images=image_input)      @require_torch     def _test_apply_chat_template(         self,         modality: str,         bat...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `add_generation_prompt`

Occurrences: 16

Context: ...t = processor.apply_chat_template(batch_messages, add_generation_prompt=True, tokenize=False)         self.assertEqual(le...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `add_special_tokens`

Occurrences: 4

Context: ..., return_tensors=return_tensors         )         add_special_tokens = True         if processor.tokenizer.bos_token i...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `all_kwargs`

Occurrences: 2

Context: ...    # Define the kwargs for each modality         all_kwargs = {             "common_kwargs": {"return_tensors...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `apply_chat_template`

Occurrences: 16

Context: ...n be applied         formatted_prompt = processor.apply_chat_template(batch_messages, add_generation_prompt=True, token...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `attention_mask`

Occurrences: 7

Context: ...  [                 "input_ids",                 "attention_mask",                 "pixel_values",                ...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `audio_input`

Occurrences: 2

Context: ...image_input = self.prepare_image_inputs()         audio_input = self.prepare_audio_inputs()         inputs = pr...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `audio_input_name`

Occurrences: 2

Context: ...ideo=True,         )         self.assertTrue(self.audio_input_name in out_dict)         self.assertTrue(self.videos_...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `audio_inputs`

Occurrences: 2

Context: ...ction prepares a list of numpy audios."""         audio_inputs = [np.random.rand(160000) * 2 - 1] * 3  # batch-s...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `audio_kwargs`

Occurrences: 1

Context: ...n_kwargs": {"return_tensors": "pt"},             "audio_kwargs": {"max_length": 800},         }          inputs ...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `batch_messages`

Occurrences: 8

Context: ... not present in {self.processor_class}")          batch_messages = [             [                 {              ...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `batch_size`

Occurrences: 11

Context: ...ate(         self,         modality: str,         batch_size: int,         return_tensors: str,         input_...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ...cial_tokens = True         if processor.tokenizer.bos_token is not None and formatted_prompt[0].startswith(pr...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `chat_template`

Occurrences: 3

Context: ...essor = self.get_processor()         if processor.chat_template is None:             self.skipTest("Processor has...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `common_kwargs`

Occurrences: 1

Context: ...each modality         all_kwargs = {             "common_kwargs": {"return_tensors": "pt"},             "audio_kw...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `do_sample_frames`

Occurrences: 1

Context: ...                return_dict=True,                 do_sample_frames=True,                 num_frames=num_frames,     ...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `expected_output`

Occurrences: 4

Context: ...ecial_tokens=add_special_tokens         )         expected_output = tok_output.input_ids         self.assertListEqu...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `expected_video_token_count`

Occurrences: 3

Context: ...o token count based on video_grid_thw             expected_video_token_count = 0             for thw in out_dict["video_grid_t...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `feature_attention_mask`

Occurrences: 1

Context: ...               "image_grid_thw",                 "feature_attention_mask",                 "input_features",             ]...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `feature_extractor`

Occurrences: 45

Context: ...ults_preserved_by_kwargs_audio(self):         if "feature_extractor" not in self.processor_class.get_attributes():   ...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `formatted_prompt`

Occurrences: 9

Context: ...         # Test that jinja can be applied         formatted_prompt = processor.apply_chat_template(batch_messages, a...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `formatted_prompt_tokenized`

Occurrences: 4

Context: ...y with `self.tokenizer` gives same output         formatted_prompt_tokenized = processor.apply_chat_template(             batc...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ...dtemp()         processor = Qwen3OmniMoeProcessor.from_pretrained("Qwen/Qwen2.5-Omni-7B")         processor.image_p...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `get_attributes`

Occurrences: 12

Context: ...f "feature_extractor" not in self.processor_class.get_attributes():             self.skipTest(f"feature_extractor ...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `get_component`

Occurrences: 26

Context: ...ocessor_class}")         feature_extractor = self.get_component("feature_extractor")         if hasattr(self, "ge...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `get_feature_extractor`

Occurrences: 4

Context: ...lf.tmpdirname, **kwargs).video_processor      def get_feature_extractor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `get_image_processor`

Occurrences: 4

Context: ...ned(self.tmpdirname, **kwargs).tokenizer      def get_image_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `get_processor`

Occurrences: 4

Context: ....tmpdirname, **kwargs).feature_extractor      def get_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `get_tokenizer`

Occurrences: 15

Context: ...nt("feature_extractor")         if hasattr(self, "get_tokenizer"):             tokenizer = self.get_tokenizer(max...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `get_video_processor`

Occurrences: 4

Context: ...lf.tmpdirname, **kwargs).image_processor      def get_video_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `get_vocab`

Occurrences: 2

Context: ...ue)          self.assertEqual(processor.tokenizer.get_vocab(), tokenizer.get_vocab())         self.assertEqua...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...y as np import pytest from huggingface_hub import hf_hub_download from parameterized import parameterized  from tra...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...t unittest  import numpy as np import pytest from huggingface_hub import hf_hub_download from parameterized import ...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...Class(cls):         shutil.rmtree(cls.tmpdirname, ignore_errors=True)      def prepare_audio_inputs(self):       ...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `image_grid_thw`

Occurrences: 1

Context: ...                 "pixel_values",                 "image_grid_thw",                 "feature_attention_mask",      ...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `image_input`

Occurrences: 6

Context: ...age_processor=image_processor,         )          image_input = self.prepare_image_inputs()          input_imag...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `image_processor`

Occurrences: 45

Context: ...   tokenizer.pad_token = "[TEST_PAD]"         if "image_processor" not in self.processor_class.get_attributes():   ...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `input_data`

Occurrences: 2

Context: ...t_name: str,         processor_name: str,         input_data: list[str],     ):         processor = self.get_p...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `input_features`

Occurrences: 1

Context: ...       "feature_attention_mask",                 "input_features",             ],         )          # test if it ...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `input_ids`

Occurrences: 15

Context: ...udio=raw_speech, return_tensors="pt")         if "input_ids" in inputs:             self.assertEqual(len(inpu...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `input_image_proc`

Occurrences: 3

Context: ...mage_input = self.prepare_image_inputs()          input_image_proc = image_processor(image_input, return_tensors="pt...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `input_name`

Occurrences: 5

Context: ...h_size: int,         return_tensors: str,         input_name: str,         processor_name: str,         input_...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `input_processor`

Occurrences: 2

Context: ...ocessor(image_input, return_tensors="pt")         input_processor = processor(images=image_input, text="dummy", ret...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `input_str`

Occurrences: 8

Context: ...processor_without_typed_kwargs(processor)         input_str = "lower newer"         raw_speech = self.prepare...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `inspect`

Occurrences: 5

Context: ...sions and # limitations under the License. import inspect import shutil import tempfile import unittest  im...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ... require_vision, ) from transformers.utils import is_torch_available, is_vision_available  from ...test_processing_com...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `load_audio_from_video`

Occurrences: 1

Context: ...rue,             return_tensors="pt",             load_audio_from_video=True,         )         self.assertTrue(self.audi...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `longest_edge`

Occurrences: 2

Context: ...mage_processor.size = {"shortest_edge": 28 * 28, "longest_edge": 56 * 56}         processor.video_processor.size...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `max_length`

Occurrences: 13

Context: ...zer"):             tokenizer = self.get_tokenizer(max_length=800, padding="max_length")         elif hasattr(s...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `mm_len`

Occurrences: 4

Context: ...ken_count += thw[0] * thw[1] * thw[2]             mm_len = expected_video_token_count         elif modalit...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `num_frames`

Occurrences: 10

Context: ...       return_tensors=return_tensors,             num_frames=2,  # by default no more than 2 frames, otherwise...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...rt shutil import tempfile import unittest  import numpy as np import pytest from huggingface_hub import h...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `out_dict`

Occurrences: 17

Context: ...nt"][0], {"type": modality, "url": url}]          out_dict = processor.apply_chat_template(             batc...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `out_dict_text`

Occurrences: 4

Context: ...` returns text related inputs in the dict         out_dict_text = processor.apply_chat_template(             batc...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `out_dict_with_video`

Occurrences: 14

Context: ...       }         )         num_frames = 3         out_dict_with_video = processor.apply_chat_template(             mess...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `pad_token`

Occurrences: 10

Context: ... get_component defined")         if not tokenizer.pad_token:             tokenizer.pad_token = "[TEST_PAD]"  ...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ... from huggingface_hub import hf_hub_download from parameterized import parameterized  from transformers import ( ...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...               "attention_mask",                 "pixel_values",                 "image_grid_thw",              ...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `prepare_audio_inputs`

Occurrences: 5

Context: ...put_str = "lower newer"         raw_speech = self.prepare_audio_inputs()         inputs = processor(text=input_str, audi...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `prepare_image_inputs`

Occurrences: 2

Context: ..._processor,         )          image_input = self.prepare_image_inputs()          input_image_proc = image_processor(ima...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `processor_class`

Occurrences: 34

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = Qwen3OmniMoeProcessor      #  text + audio kwar...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `processor_name`

Occurrences: 3

Context: ...rn_tensors: str,         input_name: str,         processor_name: str,         input_data: list[str],     ):      ...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `pytest`

Occurrences: 3

Context: ...mpfile import unittest  import numpy as np import pytest from huggingface_hub import hf_hub_download from ...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `raw_speech`

Occurrences: 6

Context: ...cessor)         input_str = "lower newer"         raw_speech = self.prepare_audio_inputs()         inputs = pr...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ...   video_file_path = hf_hub_download(             repo_id="raushan-testing-hf/videos-test", filename="sampl...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...ng-hf/videos-test", filename="sample_demo_1.mp4", repo_type="dataset"         )         messages = [         ...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `require_av`

Occurrences: 3

Context: ...r, ) from transformers.testing_utils import (     require_av,     require_librosa,     require_torch,     requ...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `require_librosa`

Occurrences: 2

Context: ...ormers.testing_utils import (     require_av,     require_librosa,     require_torch,     require_torchaudio,     r...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `require_torch`

Occurrences: 8

Context: ...import (     require_av,     require_librosa,     require_torch,     require_torchaudio,     require_torchvision,...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `require_torchaudio`

Occurrences: 2

Context: ...e_av,     require_librosa,     require_torch,     require_torchaudio,     require_torchvision,     require_vision, ) f...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `require_torchvision`

Occurrences: 2

Context: ...a,     require_torch,     require_torchaudio,     require_torchvision,     require_vision, ) from transformers.utils im...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `require_vision`

Occurrences: 3

Context: ... require_torchaudio,     require_torchvision,     require_vision, ) from transformers.utils import is_torch_availa...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `return_dict`

Occurrences: 12

Context: ...enized_prompt_100[0]), 100)          # Test that `return_dict=True` returns text related inputs in the dict    ...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `return_tensor_to_type`

Occurrences: 2

Context: ...Equal(len(out_dict[input_name]), mm_len)          return_tensor_to_type = {"pt": torch.Tensor, "np": np.ndarray, None: li...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `return_tensors`

Occurrences: 20

Context: ...uts = processor(text=input_str, audio=raw_speech, return_tensors="pt")         if "input_ids" in inputs:          ...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ... * 28, "longest_edge": 56 * 56}         processor.save_pretrained(cls.tmpdirname)      def get_tokenizer(self, **kw...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...ge_processor,         )      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `shortest_edge`

Occurrences: 2

Context: ...i-7B")         processor.image_processor.size = {"shortest_edge": 28 * 28, "longest_edge": 56 * 56}         proce...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...itations under the License. import inspect import shutil import tempfile import unittest  import numpy as ...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `skip_processor_without_typed_kwargs`

Occurrences: 3

Context: ...processor=image_processor,         )         self.skip_processor_without_typed_kwargs(processor)         input_str = "lower newer"     ...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...f.tmpdirname, **kwargs)      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname, ignor...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ... the License. import inspect import shutil import tempfile import unittest  import numpy as np import pytest...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `test_apply_chat_template_image`

Occurrences: 1

Context: ...ameterized.expand([(1, "pt"), (2, "pt")])     def test_apply_chat_template_image(self, batch_size: int, return_tensors: str):     ...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `test_apply_chat_template_video_frame_sampling`

Occurrences: 1

Context: ...sors: str):         pass      @require_av     def test_apply_chat_template_video_frame_sampling(self):         processor = self.get_processor()  ...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `test_chat_template_audio_from_video`

Occurrences: 1

Context: ...  )      @require_librosa     @require_av     def test_chat_template_audio_from_video(self):         processor = self.get_processor()  ...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `test_doubly_passed_kwargs_audio`

Occurrences: 1

Context: ...s["labels"][0]), 800)      @require_torch     def test_doubly_passed_kwargs_audio(self):         if "feature_extractor" not in self...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `test_image_processor`

Occurrences: 1

Context: ...ture_extractor, WhisperFeatureExtractor)      def test_image_processor(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `test_kwargs_overrides_default_tokenizer_kwargs_audio`

Occurrences: 1

Context: ... after cleaning model      @require_torch     def test_kwargs_overrides_default_tokenizer_kwargs_audio(self):         if "feature_extractor" not in self...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_processing_common import ProcessorTesterMixin, url_to_local_path   ...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `test_processor`

Occurrences: 1

Context: ... input_processor[key].sum(), delta=1e-2)      def test_processor(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `test_save_load_pretrained_default`

Occurrences: 1

Context: ...batch-size=3         return audio_inputs      def test_save_load_pretrained_default(self):         image_processor = self.get_image_p...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `test_structured_kwargs_audio_nested`

Occurrences: 1

Context: ...)      @require_torch     @require_vision     def test_structured_kwargs_audio_nested(self):         if "feature_extractor" not in self...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `test_tokenizer_defaults_preserved_by_kwargs_audio`

Occurrences: 1

Context: ...+ audio kwargs testing     @require_torch     def test_tokenizer_defaults_preserved_by_kwargs_audio(self):         if "feature_extractor" not in self...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `test_unstructured_kwargs_audio`

Occurrences: 1

Context: ...uts["labels"][0]), 2)      @require_torch     def test_unstructured_kwargs_audio(self):         if "feature_extractor" not in self...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...     WhisperFeatureExtractor, ) from transformers.testing_utils import (     require_av,     require_librosa,    ...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `tiny_video`

Occurrences: 1

Context: ...asets/raushan-testing-hf/videos-test/resolve/main/tiny_video.mp4"                 ),             }         )  ...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `to_json_string`

Occurrences: 4

Context: ...       self.assertEqual(processor.image_processor.to_json_string(), image_processor.to_json_string())         self...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `tok_output`

Occurrences: 2

Context: ...):             add_special_tokens = False         tok_output = processor.tokenizer(             formatted_prom...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `torch`

Occurrences: 2

Context: ..._local_path   if is_torch_available():     import torch  if is_vision_available():     from transformers ...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...oad from parameterized import parameterized  from transformers import (     AutoProcessor,     Qwen2TokenizerFas...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...MoeProcessor,     WhisperFeatureExtractor, ) from transformers.testing_utils import (     require_av,     require_librosa,    ...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...  require_torchvision,     require_vision, ) from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...port inspect import shutil import tempfile import unittest  import numpy as np import pytest from huggingfac...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `url_to_local_path`

Occurrences: 2

Context: ...st_processing_common import ProcessorTesterMixin, url_to_local_path   if is_torch_available():     import torch  if i...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...OmniMoeProcessor.from_pretrained(self.tmpdirname, use_fast=True)          self.assertEqual(processor.tokeniz...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `video_file_path`

Occurrences: 2

Context: ... not present in {self.processor_class}")          video_file_path = hf_hub_download(             repo_id="raushan-t...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `video_grid_thw`

Occurrences: 2

Context: ...ls, calculate expected video token count based on video_grid_thw             expected_video_token_count = 0       ...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `video_processor`

Occurrences: 31

Context: ...r = self.get_component("image_processor")         video_processor = self.get_component("video_processor")         p...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

### `videos_input_name`

Occurrences: 10

Context: ...um_frames,         )         self.assertTrue(self.videos_input_name in out_dict_with_video)         self.assertEqual(...

[View in documentation](test_processing_qwen3_omni_moe.py_docs.md)

