# Keywords: test_modeling_qwen2_audio.py

**File**: `tests/models/qwen2_audio/test_modeling_qwen2_audio.py`
**Keywords extracted**: 123

---

## Keyword Index

### `AutoProcessor`

Occurrences: 2

Context: ...osa import pytest  from transformers import (     AutoProcessor,     Qwen2AudioConfig,     Qwen2AudioForCondition...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `BytesIO`

Occurrences: 4

Context: ..."  import tempfile import unittest from io import BytesIO from urllib.request import urlopen  import libros...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_availabl...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Qwen2Audio model."""  import tempfile import unit...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `Qwen2AudioForConditionalGenerationIntegrationTest`

Occurrences: 1

Context: ...ve SDPA attention layers")   @require_torch class Qwen2AudioForConditionalGenerationIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `Qwen2AudioForConditionalGenerationModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class Qwen2AudioForConditionalGenerationModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `Qwen2AudioModelTester`

Occurrences: 2

Context: ...if is_torch_available():     import torch   class Qwen2AudioModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `SdpaAttention`

Occurrences: 1

Context: ...module.__class__.__name__                     if "SdpaAttention" in class_name or "SdpaSelfAttention" in class_na...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `SdpaSelfAttention`

Occurrences: 1

Context: ...             if "SdpaAttention" in class_name or "SdpaSelfAttention" in class_name:                         raise Val...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ... = model_class(config)              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ModelTesterMixin, GenerationTesterMixin, unittest.TestCase):     """     Model tester for `Qwen2AudioForCond...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ion" in class_name:                         raise ValueError("The eager model should not have SDPA attention l...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...port torch   class Qwen2AudioModelTester:     def __init__(         self,         parent,         ignore_ind...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `add_generation_prompt`

Occurrences: 3

Context: ...pt = self.processor.apply_chat_template(messages, add_generation_prompt=True)          inputs = self.processor(text=forma...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...Qwen2AudioForConditionalGeneration`.     """      all_model_classes = (Qwen2AudioForConditionalGeneration,) if is_tor...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `apply_chat_template`

Occurrences: 3

Context: ..._rate)          formatted_prompt = self.processor.apply_chat_template(messages, add_generation_prompt=True)          in...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...        )         # fmt: on         torch.testing.assert_close(inputs["input_ids"], EXPECTED_INPUT_IDS)         ...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `attention_mask`

Occurrences: 4

Context: ...], config.text_config.vocab_size - 1) + 1         attention_mask = torch.ones(input_ids.shape, dtype=torch.long).t...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...l_eager = model_class.from_pretrained(tmpdirname, attn_implementation="eager")                 model_eager = model_eage...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `audio_bos`

Occurrences: 1

Context: ...ssistant.<|im_end|>\n<|im_start|>user\nAudio 1: <|audio_bos|>" + "<|AUDIO|>" * 101 + "<|audio_eos|>\nWhat's t...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `audio_config`

Occurrences: 6

Context: ...n id         },         is_training=True,         audio_config={             "model_type": "qwen2_audio_encoder"...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `audio_eos`

Occurrences: 1

Context: ...nAudio 1: <|audio_bos|>" + "<|AUDIO|>" * 101 + "<|audio_eos|>\nWhat's that sound?<|im_end|>\n<|im_start|>assi...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `audio_token_index`

Occurrences: 6

Context: ...       parent,         ignore_index=-100,         audio_token_index=0,         seq_length=25,         feat_seq_length...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `audio_tower`

Occurrences: 3

Context: ...er"                 vision_attn = "sdpa" if model.audio_tower._supports_sdpa else "eager"                  # `N...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `audio_url`

Occurrences: 8

Context: ...ontent": [                     {"type": "audio", "audio_url": url},                     {"type": "text", "tex...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...     self.assertEqual(             self.processor.batch_decode(output, skip_special_tokens=True),             EX...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ...     self.is_training = is_training          self.batch_size = 3         self.encoder_seq_length = seq_length ...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `class_name`

Occurrences: 3

Context: ... model_eager.named_modules():                     class_name = submodule.__class__.__name__                   ...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=Qwen2AudioConfig, has_text_modality=False)      @...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `config_tester`

Occurrences: 1

Context: ...tester = Qwen2AudioModelTester(self)         self.config_tester = ConfigTester(self, config_class=Qwen2AudioConfi...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `d_model`

Occurrences: 1

Context: ..."model_type": "qwen2_audio_encoder",             "d_model": 16,             "encoder_attention_heads": 4,  ...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `device_map`

Occurrences: 3

Context: ...ined(             "Qwen/Qwen2-Audio-7B-Instruct", device_map=torch_device, dtype=torch.float16         )      ...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ...encoder",             "d_model": 16,             "encoder_attention_heads": 4,             "encoder_ffn_dim": 16,          ...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 1

Context: ...       "encoder_attention_heads": 4,             "encoder_ffn_dim": 16,             "encoder_layers": 2,           ...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `encoder_layers`

Occurrences: 1

Context: ...,             "encoder_ffn_dim": 16,             "encoder_layers": 2,             "num_mel_bins": 80,             ...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `encoder_seq_length`

Occurrences: 1

Context: ...raining          self.batch_size = 3         self.encoder_seq_length = seq_length      def get_config(self):         r...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `feat_seq_length`

Occurrences: 5

Context: ...dio_token_index=0,         seq_length=25,         feat_seq_length=60,         text_config={             "model_type...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `feature_attention_mask`

Occurrences: 5

Context: ...     )         config = self.get_config()         feature_attention_mask = torch.ones([self.batch_size, self.feat_seq_leng...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...d(BytesIO(urlopen(url).read()), sr=self.processor.feature_extractor.sampling_rate)          formatted_prompt = self.p...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_available():     import...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `formatted_prompt`

Occurrences: 4

Context: ...ocessor.feature_extractor.sampling_rate)          formatted_prompt = self.processor.apply_chat_template(messages, ad...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...dirname)                 model_sdpa = model_class.from_pretrained(tmpdirname)                 model_sdpa = model_sd...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `gc_collect`

Occurrences: 2

Context: ...   def setUp(self):         cleanup(torch_device, gc_collect=True)         self.processor = AutoProcessor.from...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...    self.encoder_seq_length = seq_length      def get_config(self):         return Qwen2AudioConfig(          ...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...+text model (not vision+text)         if not self.has_attentions:             self.skipTest(reason="Model architec...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...ConfigTester(self, config_class=Qwen2AudioConfig, has_text_modality=False)      @unittest.skip(reason="Compile not ye...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `hidden_size`

Occurrences: 3

Context: ...          "initializer_range": 0.02,             "hidden_size": 32,             "max_position_embeddings": 52, ...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_available():     import torch   cla...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `ignore_index`

Occurrences: 5

Context: ...f __init__(         self,         parent,         ignore_index=-100,         audio_token_index=0,         seq_le...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `im_end`

Occurrences: 3

Context: ...<|im_start|>system\nYou are a helpful assistant.<|im_end|>\n<|im_start|>user\nAudio 1: <|audio_bos|>" + "<...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `im_start`

Occurrences: 3

Context: ...    # fmt: off         EXPECTED_DECODED_TEXT = "<|im_start|>system\nYou are a helpful assistant.<|im_end|>\n...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ...            "intermediate_size": 36,             "initializer_range": 0.02,             "hidden_size": 32,           ...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `input_features`

Occurrences: 1

Context: ..._token_index         inputs_dict = {             "input_features": input_features_values,             "feature_att...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `input_features_values`

Occurrences: 5

Context: ...     def prepare_config_and_inputs(self):         input_features_values = floats_tensor(             [                 se...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `input_ids`

Occurrences: 6

Context: ...udio_tokens = (input_length - 2) // 2 + 1         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `input_length`

Occurrences: 2

Context: ...eature_attention_mask = config_and_inputs         input_length = (input_features_values.shape[-1] - 1) // 2 + 1 ...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `inputs_dict`

Occurrences: 3

Context: ..._audio_tokens] = config.audio_token_index         inputs_dict = {             "input_features": input_features_...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...{             "model_type": "qwen2",             "intermediate_size": 36,             "initializer_range": 0.02,     ...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...nfig,     Qwen2AudioForConditionalGeneration,     is_torch_available, ) from transformers.testing_utils import (     c...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...the same as the audio token id         },         is_training=True,         audio_config={             "model_t...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `language_model`

Occurrences: 3

Context: ...ice)                  text_attn = "sdpa" if model.language_model._supports_sdpa else "eager"                 visio...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `librosa`

Occurrences: 4

Context: ...ytesIO from urllib.request import urlopen  import librosa import pytest  from transformers import (     Aut...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `manual_seed`

Occurrences: 3

Context: ...            torch_device         )          torch.manual_seed(42)         output = model.generate(**inputs, max...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `max_new_tokens`

Occurrences: 3

Context: ...eed(42)         output = model.generate(**inputs, max_new_tokens=32)          # fmt: off         EXPECTED_INPUT_ID...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...0.02,             "hidden_size": 32,             "max_position_embeddings": 52,             "num_hidden_layers": 2,        ...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `max_source_positions`

Occurrences: 1

Context: ...: 2,             "num_mel_bins": 80,             "max_source_positions": 30,             "initializer_range": 0.02,     ...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `model_class`

Occurrences: 4

Context: ...0].__name__} does not support SDPA")          for model_class in self.all_model_classes:             config, in...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `model_eager`

Occurrences: 7

Context: ...n_implementation == vision_attn)                  model_eager = model_class.from_pretrained(tmpdirname, attn_im...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `model_sdpa`

Occurrences: 4

Context: ...model.save_pretrained(tmpdirname)                 model_sdpa = model_class.from_pretrained(tmpdirname)        ...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `model_tester`

Occurrences: 2

Context: ...mposite = True      def setUp(self):         self.model_tester = Qwen2AudioModelTester(self)         self.config...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `model_type`

Occurrences: 2

Context: ...seq_length=60,         text_config={             "model_type": "qwen2",             "intermediate_size": 36,  ...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `named_modules`

Occurrences: 1

Context: ...               for name, submodule in model_eager.named_modules():                     class_name = submodule.__c...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ...             "num_hidden_layers": 2,             "num_attention_heads": 4,             "num_key_value_heads": 2,       ...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `num_audio_tokens`

Occurrences: 2

Context: ...t_features_values.shape[-1] - 1) // 2 + 1         num_audio_tokens = (input_length - 2) // 2 + 1         input_ids =...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `num_hidden_layers`

Occurrences: 3

Context: ...      "max_position_embeddings": 52,             "num_hidden_layers": 2,             "num_attention_heads": 4,       ...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...           "num_attention_heads": 4,             "num_key_value_heads": 2,             "use_labels": True,             ...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `num_mel_bins`

Occurrences: 2

Context: ...16,             "encoder_layers": 2,             "num_mel_bins": 80,             "max_source_positions": 30,    ...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...False,             "vocab_size": 99,             "pad_token_id": 1,  # can't be the same as the audio token id  ...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ..._index=self.audio_token_index,         )      def prepare_config_and_inputs(self):         input_features_values = floats_ten...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ..._features_values, feature_attention_mask      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...lib.request import urlopen  import librosa import pytest  from transformers import (     AutoProcessor,   ...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `raw_audio`

Occurrences: 2

Context: ...              ],             }         ]          raw_audio, _ = librosa.load(BytesIO(urlopen(url).read()), s...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...nsformers.testing_utils import (     cleanup,     require_torch,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...ocessor(text=formatted_prompt, audio=[raw_audio], return_tensors="pt", padding=True).to(             torch_device ...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `sampling_rate`

Occurrences: 3

Context: ...url).read()), sr=self.processor.feature_extractor.sampling_rate)          formatted_prompt = self.processor.apply...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                 model_sdpa = model_cl...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ..._index=-100,         audio_token_index=0,         seq_length=25,         feat_seq_length=60,         text_conf...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...able() else ()      _is_composite = True      def setUp(self):         self.model_tester = Qwen2AudioMode...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...ual(             self.processor.decode(output[0], skip_special_tokens=False),             EXPECTED_DECODED_TEXT,       ...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...etrained("Qwen/Qwen2-Audio-7B-Instruct")      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...uite for the PyTorch Qwen2Audio model."""  import tempfile import unittest from io import BytesIO from urlli...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `test_sdpa_can_compile_dynamic`

Occurrences: 1

Context: ...els")     @pytest.mark.torch_compile_test     def test_sdpa_can_compile_dynamic(self):         pass      @unittest.skip(reason="C...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `test_sdpa_can_dispatch_composite_models`

Occurrences: 1

Context: ...an_dispatch_on_flash(self):         pass      def test_sdpa_can_dispatch_composite_models(self):         # overwrite because Qwen2 is audio...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `test_sdpa_can_dispatch_on_flash`

Occurrences: 1

Context: ... supported because in Qwen2Audio models")     def test_sdpa_can_dispatch_on_flash(self):         pass      def test_sdpa_can_dispat...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `test_small_model_integration_test_batch`

Occurrences: 1

Context: ...PECTED_DECODED_TEXT,         )      @slow     def test_small_model_integration_test_batch(self):         # Let' s make sure we test the pre...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `test_small_model_integration_test_multiurn`

Occurrences: 1

Context: ...PECTED_DECODED_TEXT,         )      @slow     def test_small_model_integration_test_multiurn(self):         # Let' s make sure we test the pre...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `test_small_model_integration_test_single`

Occurrences: 1

Context: ...torch_device, gc_collect=True)      @slow     def test_small_model_integration_test_single(self):         # Let' s make sure we test the pre...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...tion,     is_torch_available, ) from transformers.testing_utils import (     cleanup,     require_torch,     slow...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `text_attn`

Occurrences: 2

Context: ...del_sdpa.eval().to(torch_device)                  text_attn = "sdpa" if model.language_model._supports_sdpa e...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `text_config`

Occurrences: 10

Context: ...eq_length=25,         feat_seq_length=60,         text_config={             "model_type": "qwen2",             ...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `top_k`

Occurrences: 1

Context: ...put = model.generate(**inputs, max_new_tokens=32, top_k=1)          EXPECTED_DECODED_TEXT = [            ...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `torch`

Occurrences: 13

Context: ... ids_tensor   if is_torch_available():     import torch   class Qwen2AudioModelTester:     def __init__( ...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ...d because in Qwen2Audio models")     @pytest.mark.torch_compile_test     def test_sdpa_can_compile_dynamic(self):     ...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `torch_device`

Occurrences: 14

Context: ...t (     cleanup,     require_torch,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...mport urlopen  import librosa import pytest  from transformers import (     AutoProcessor,     Qwen2AudioConfig,...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...itionalGeneration,     is_torch_available, ) from transformers.testing_utils import (     cleanup,     require_torch,     slow...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `unittest`

Occurrences: 5

Context: ...orch Qwen2Audio model."""  import tempfile import unittest from io import BytesIO from urllib.request import...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `urllib.request`

Occurrences: 1

Context: ...pfile import unittest from io import BytesIO from urllib.request import urlopen  import librosa import pytest  fro...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `urlopen`

Occurrences: 4

Context: ...from io import BytesIO from urllib.request import urlopen  import librosa import pytest  from transformers ...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `use_labels`

Occurrences: 1

Context: ...           "num_key_value_heads": 2,             "use_labels": True,             "use_mrope": False,          ...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `use_mrope`

Occurrences: 1

Context: ...: 2,             "use_labels": True,             "use_mrope": False,             "vocab_size": 99,           ...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `vision_attn`

Occurrences: 2

Context: ...model._supports_sdpa else "eager"                 vision_attn = "sdpa" if model.audio_tower._supports_sdpa else...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...rue,             "use_mrope": False,             "vocab_size": 99,             "pad_token_id": 1,  # can't be ...

[View in documentation](test_modeling_qwen2_audio.py_docs.md)

