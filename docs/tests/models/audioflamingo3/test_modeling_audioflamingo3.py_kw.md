# Keywords: test_modeling_audioflamingo3.py

**File**: `tests/models/audioflamingo3/test_modeling_audioflamingo3.py`
**Keywords extracted**: 118

---

## Keyword Index

### `AudioFlamingo3ForConditionalGenerationIntegrationTest`

Occurrences: 1

Context: ...ve SDPA attention layers")   @require_torch class AudioFlamingo3ForConditionalGenerationIntegrationTest(unittest.TestCase):     """     Slow tests agains...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `AudioFlamingo3ForConditionalGenerationModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class AudioFlamingo3ForConditionalGenerationModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `AudioFlamingo3ModelTester`

Occurrences: 2

Context: ...if is_torch_available():     import torch   class AudioFlamingo3ModelTester:     """     Builds a tiny AudioFlamingo3 config ...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `AudioSkills`

Occurrences: 3

Context: ...  "path": "https://huggingface.co/datasets/nvidia/AudioSkills/resolve/main/assets/Why_do_we_ask_questions_conve...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...,     AudioFlamingo3ForConditionalGeneration,     AutoProcessor,     is_torch_available, ) from transformers.test...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...utf-8 # Copyright 2025 NVIDIA CORPORATION and the HuggingFace Inc. team. All rights # reserved. # # Licensed un...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_availabl...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `Path`

Occurrences: 3

Context: ...port tempfile import unittest from pathlib import Path  import pytest  from transformers import (     Au...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch AudioFlamingo3 model."""  import json import temp...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `SdpaAttention`

Occurrences: 1

Context: ...module.__class__.__name__                     if "SdpaAttention" in class_name or "SdpaSelfAttention" in class_na...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `SdpaSelfAttention`

Occurrences: 1

Context: ...             if "SdpaAttention" in class_name or "SdpaSelfAttention" in class_name:                         raise Val...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ... = model_class(config)              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ModelTesterMixin, GenerationTesterMixin, unittest.TestCase):     """     Model tester for `AudioFlamingo3For...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ion" in class_name:                         raise ValueError("The eager model should not have SDPA attention l...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...sample == post-pool frame count.     """      def __init__(         self,         parent,         audio_toke...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `_post_pool_tokens_per_window`

Occurrences: 2

Context: ...put_features_values, input_features_mask      def _post_pool_tokens_per_window(self, T_mel):         # Mirror AF3 processor math...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `add_generation_prompt`

Occurrences: 2

Context: ...emplate(             conversation, tokenize=True, add_generation_prompt=True, return_dict=True         ).to(model.device,...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...oFlamingo3ForConditionalGeneration`.     """      all_model_classes = (AudioFlamingo3ForConditionalGeneration,) if is...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `apply_chat_template`

Occurrences: 2

Context: ...         ).eval()          batch = self.processor.apply_chat_template(             conversation, tokenize=True, add_gen...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...ape[1] >= inp_len else seq          torch.testing.assert_close(gen_ids.cpu(), exp_ids)         txt = self.proces...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `attention_mask`

Occurrences: 4

Context: ...], config.text_config.vocab_size - 2) + 2         attention_mask = torch.ones_like(input_ids, dtype=torch.long, de...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...l_eager = model_class.from_pretrained(tmpdirname, attn_implementation="eager")                 model_eager = model_eage...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `audio_attn`

Occurrences: 2

Context: ...model._supports_sdpa else "eager"                 audio_attn = "sdpa" if model.audio_tower._supports_sdpa else...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `audio_config`

Occurrences: 8

Context: ..._seq_length=60,         text_config=None,         audio_config=None,         is_training=True,     ):         se...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `audio_token_id`

Occurrences: 6

Context: ...f __init__(         self,         parent,         audio_token_id=0,         seq_length=25,         feat_seq_length...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `audio_tower`

Occurrences: 3

Context: ...ger"                 audio_attn = "sdpa" if model.audio_tower._supports_sdpa else "eager"                  self...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ..._ids.cpu(), exp_ids)         txt = self.processor.batch_decode(gen_ids, skip_special_tokens=True)         self.a...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...   self.audio_config = audio_config          self.batch_size = 3         self.vocab_size = text_config["vocab_...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `class_name`

Occurrences: 3

Context: ... model_eager.named_modules():                     class_name = submodule.__class__.__name__                   ...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=AudioFlamingo3Config, has_text_modality=False)   ...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `config_tester`

Occurrences: 1

Context: ...er = AudioFlamingo3ModelTester(self)         self.config_tester = ConfigTester(self, config_class=AudioFlamingo3C...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `device_map`

Occurrences: 2

Context: ...ion.from_pretrained(             self.checkpoint, device_map=torch_device, dtype=torch.bfloat16         ).eval...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `dogs_barking_in_sync_with_the_music`

Occurrences: 1

Context: ...o/datasets/nvidia/AudioSkills/resolve/main/assets/dogs_barking_in_sync_with_the_music.wav",                         },                 ...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `encoder_seq_length`

Occurrences: 1

Context: ...s = text_config["num_hidden_layers"]         self.encoder_seq_length = seq_length      def get_config(self):         r...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `exp_ids`

Occurrences: 4

Context: ...-8") as f:             raw = json.load(f)         exp_ids = torch.tensor(raw["token_ids"])         exp_txt ...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `exp_txt`

Occurrences: 4

Context: ... exp_ids = torch.tensor(raw["token_ids"])         exp_txt = raw["transcriptions"]          conversation = [...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `expected_results_batched`

Occurrences: 1

Context: ...).parent.parent.parent / "fixtures/audioflamingo3/expected_results_batched.json"         with open(path, "r", encoding="utf-...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `expected_results_single`

Occurrences: 1

Context: ...).parent.parent.parent / "fixtures/audioflamingo3/expected_results_single.json"         with open(path, "r", encoding="utf-...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `feat_seq_length`

Occurrences: 5

Context: ... audio_token_id=0,         seq_length=25,         feat_seq_length=60,         text_config=None,         audio_confi...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_available():     import...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...default)                 model_sdpa = model_class.from_pretrained(tmpdirname)                 model_sdpa = model_sd...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `gc_collect`

Occurrences: 2

Context: ...    def setUp(cls):         cleanup(torch_device, gc_collect=True)         cls.checkpoint = "nvidia/audio-flam...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `gen_ids`

Occurrences: 6

Context: ...    inp_len = batch["input_ids"].shape[1]         gen_ids = seq[:, inp_len:] if seq.shape[1] >= inp_len els...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...    self.encoder_seq_length = seq_length      def get_config(self):         return AudioFlamingo3Config(      ...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...gles propagate to submodules.         if not self.has_attentions:             self.skipTest(reason="Model architec...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...igTester(self, config_class=AudioFlamingo3Config, has_text_modality=False)      @unittest.skip(         reason="This ...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...      "initializer_range": 0.02,                 "hidden_size": 32,                 "max_position_embeddings": ...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_available():     import torch   cla...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ...        "intermediate_size": 36,                 "initializer_range": 0.02,                 "hidden_size": 32,       ...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `inp_len`

Occurrences: 6

Context: ...pe)         seq = model.generate(**batch)         inp_len = batch["input_ids"].shape[1]         gen_ids = s...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `input_features`

Occurrences: 1

Context: ...io_token_id          inputs_dict = {             "input_features": input_features_values,             "input_featu...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `input_features_mask`

Occurrences: 5

Context: ...ow mel validity (all ones => full length)         input_features_mask = torch.ones([self.batch_size, self.feat_seq_leng...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `input_features_values`

Occurrences: 5

Context: ...# (#windows == batch_size, n_mels, T_mel)         input_features_values = floats_tensor(             [self.batch_size, se...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `input_ids`

Occurrences: 7

Context: ...ids with valid range and K <sound> tokens         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `inputs_dict`

Occurrences: 3

Context: ...kens_per_sample] = config.audio_token_id          inputs_dict = {             "input_features": input_features_...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ..."This test does not apply to AudioFlamingo3 since inputs_embeds corresponding to audio tokens are replaced when i...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...          "model_type": "qwen2",                 "intermediate_size": 36,                 "initializer_range": 0.02, ...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...3ForConditionalGeneration,     AutoProcessor,     is_torch_available, ) from transformers.testing_utils import (     c...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...t_config=None,         audio_config=None,         is_training=True,     ):         self.parent = parent        ...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `json`

Occurrences: 5

Context: ... for the PyTorch AudioFlamingo3 model."""  import json import tempfile import unittest from pathlib impo...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `language_model`

Occurrences: 3

Context: ...ice)                  text_attn = "sdpa" if model.language_model._supports_sdpa else "eager"                 audio...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...              "hidden_size": 32,                 "max_position_embeddings": 52,                 "num_hidden_layers": 2,    ...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `max_source_positions`

Occurrences: 1

Context: ...             "num_mel_bins": 80,                 "max_source_positions": 30,                 "initializer_range": 0.02, ...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `model_class`

Occurrences: 4

Context: ...0].__name__} does not support SDPA")          for model_class in self.all_model_classes:             config, in...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `model_eager`

Occurrences: 7

Context: ...io_attn)                  # Eager                 model_eager = model_class.from_pretrained(tmpdirname, attn_im...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `model_sdpa`

Occurrences: 4

Context: ...                 # SDPA (default)                 model_sdpa = model_class.from_pretrained(tmpdirname)        ...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `model_tester`

Occurrences: 2

Context: ...mposite = True      def setUp(self):         self.model_tester = AudioFlamingo3ModelTester(self)         self.co...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `model_type`

Occurrences: 2

Context: ...one:             text_config = {                 "model_type": "qwen2",                 "intermediate_size": 3...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `n_mels`

Occurrences: 1

Context: ..._inputs(self):         # (#windows == batch_size, n_mels, T_mel)         input_features_values = floats_te...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `named_modules`

Occurrences: 1

Context: ...                  for _, submodule in model_eager.named_modules():                     class_name = submodule.__c...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...         "num_hidden_layers": 2,                 "num_attention_heads": 4,                 "num_key_value_heads": 2,   ...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `num_audio_tokens_per_sample`

Occurrences: 2

Context: ...       # Every window has same T_mel here         num_audio_tokens_per_sample = self._post_pool_tokens_per_window(input_feature...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...  "max_position_embeddings": 52,                 "num_hidden_layers": 2,                 "num_attention_heads": 4,   ...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...       "num_attention_heads": 4,                 "num_key_value_heads": 2,                 "use_labels": True,         ...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `num_mel_bins`

Occurrences: 2

Context: ...         "num_hidden_layers": 2,                 "num_mel_bins": 80,                 "max_source_positions": 30,...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...ocab_size - 2) + 2         attention_mask = torch.ones_like(input_ids, dtype=torch.long, device=torch_device)...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...               "vocab_size": 99,                 "pad_token_id": 1,  # Ensure pad token != audio token          ...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ... import json import tempfile import unittest from pathlib import Path  import pytest  from transformers imp...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...lGeneration,) if is_torch_available() else ()     pipeline_model_mapping = (         {             "text-to-speech": Audio...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ..._token_id=self.audio_token_id,         )      def prepare_config_and_inputs(self):         # (#windows == batch_size, n_mels,...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...= (pre - 2) // 2 + 1         return post      def prepare_config_and_inputs_for_common(self):         config, input_features_values, inp...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `pytest`

Occurrences: 2

Context: ... import unittest from pathlib import Path  import pytest  from transformers import (     AudioFlamingo3Con...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...nsformers.testing_utils import (     cleanup,     require_torch,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...ation, tokenize=True, add_generation_prompt=True, return_dict=True         ).to(model.device, dtype=model.dtype...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                  # SDPA (default)    ...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ...        parent,         audio_token_id=0,         seq_length=25,         feat_seq_length=60,         text_conf...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...  else {}     )     _is_composite = True      def setUp(self):         self.model_tester = AudioFlamingo3...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...       txt = self.processor.batch_decode(gen_ids, skip_special_tokens=True)         self.assertListEqual(txt, exp_txt) ...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...rocessor.from_pretrained(cls.checkpoint)      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...orch AudioFlamingo3 model."""  import json import tempfile import unittest from pathlib import Path  import ...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `test_fixture_batched_matches`

Occurrences: 1

Context: ....assertListEqual(txt, exp_txt)      @slow     def test_fixture_batched_matches(self):         """         reproducer (creates JS...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `test_fixture_single_matches`

Occurrences: 1

Context: ...torch_device, gc_collect=True)      @slow     def test_fixture_single_matches(self):         """         reproducer (creates JS...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `test_flash_attn_2_inference_equivalence_right_padding`

Occurrences: 1

Context: ...adding equivalence; fusion is in-place.")     def test_flash_attn_2_inference_equivalence_right_padding(self):         pass      def test_sdpa_can_dispat...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `test_inputs_embeds_matches_input_ids`

Occurrences: 1

Context: ... when input features are provided."     )     def test_inputs_embeds_matches_input_ids(self):         pass      @unittest.skip(reason="C...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `test_sdpa_can_compile_dynamic`

Occurrences: 1

Context: ...els")     @pytest.mark.torch_compile_test     def test_sdpa_can_compile_dynamic(self):         pass      @unittest.skip(reason="C...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `test_sdpa_can_dispatch_composite_models`

Occurrences: 1

Context: ...alence_right_padding(self):         pass      def test_sdpa_can_dispatch_composite_models(self):         # AF3 is audio+text composite; ver...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `test_sdpa_can_dispatch_on_flash`

Occurrences: 1

Context: ...yet supported for AudioFlamingo3 models")     def test_sdpa_can_dispatch_on_flash(self):         pass      @unittest.skip(reason="A...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ssor,     is_torch_available, ) from transformers.testing_utils import (     cleanup,     require_torch,     slow...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `text_attn`

Occurrences: 2

Context: ...del_sdpa.eval().to(torch_device)                  text_attn = "sdpa" if model.language_model._supports_sdpa e...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `text_config`

Occurrences: 12

Context: ...eq_length=25,         feat_seq_length=60,         text_config=None,         audio_config=None,         is_train...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `token_ids`

Occurrences: 2

Context: ... json.load(f)         exp_ids = torch.tensor(raw["token_ids"])         exp_txt = raw["transcriptions"]       ...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `torch`

Occurrences: 11

Context: ... ids_tensor   if is_torch_available():     import torch   class AudioFlamingo3ModelTester:     """     Bu...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ...rted for AudioFlamingo3 models")     @pytest.mark.torch_compile_test     def test_sdpa_can_compile_dynamic(self):     ...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `torch_device`

Occurrences: 9

Context: ...t (     cleanup,     require_torch,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...est from pathlib import Path  import pytest  from transformers import (     AudioFlamingo3Config,     AudioFlami...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...    AutoProcessor,     is_torch_available, ) from transformers.testing_utils import (     cleanup,     require_torch,     slow...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `unittest`

Occurrences: 7

Context: ...go3 model."""  import json import tempfile import unittest from pathlib import Path  import pytest  from tra...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `use_labels`

Occurrences: 1

Context: ...       "num_key_value_heads": 2,                 "use_labels": True,                 "use_mrope": False,      ...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `use_mrope`

Occurrences: 1

Context: ...             "use_labels": True,                 "use_mrope": False,                 "vocab_size": 99,       ...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...             "use_mrope": False,                 "vocab_size": 99,                 "pad_token_id": 1,  # Ensur...

[View in documentation](test_modeling_audioflamingo3.py_docs.md)

