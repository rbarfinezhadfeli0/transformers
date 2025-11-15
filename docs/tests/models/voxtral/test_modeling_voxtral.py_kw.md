# Keywords: test_modeling_voxtral.py

**File**: `tests/models/voxtral/test_modeling_voxtral.py`
**Keywords extracted**: 125

---

## Keyword Index

### `AutoProcessor`

Occurrences: 2

Context: ...e import unittest  from transformers import (     AutoProcessor,     VoxtralConfig,     VoxtralForConditionalGene...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_availabl...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Voxtral model."""  import tempfile import unittes...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `SdpaAttention`

Occurrences: 1

Context: ...module.__class__.__name__                     if "SdpaAttention" in class_name or "SdpaSelfAttention" in class_na...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `SdpaSelfAttention`

Occurrences: 1

Context: ...             if "SdpaAttention" in class_name or "SdpaSelfAttention" in class_name:                         raise Val...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ... = model_class(config)              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ModelTesterMixin, GenerationTesterMixin, unittest.TestCase):     """     Model tester for `VoxtralForConditi...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ion" in class_name:                         raise ValueError("The eager model should not have SDPA attention l...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `VoxtralConfig`

Occurrences: 3

Context: ...from transformers import (     AutoProcessor,     VoxtralConfig,     VoxtralForConditionalGeneration,     is_torc...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `VoxtralForConditionalGeneration`

Occurrences: 12

Context: ...mport (     AutoProcessor,     VoxtralConfig,     VoxtralForConditionalGeneration,     is_torch_available, ) from transformers.test...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `VoxtralForConditionalGenerationIntegrationTest`

Occurrences: 1

Context: ...ve SDPA attention layers")   @require_torch class VoxtralForConditionalGenerationIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `VoxtralForConditionalGenerationModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class VoxtralForConditionalGenerationModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `VoxtralModelTester`

Occurrences: 2

Context: ...if is_torch_available():     import torch   class VoxtralModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `__init__`

Occurrences: 1

Context: ... import torch   class VoxtralModelTester:     def __init__(         self,         parent,         ignore_ind...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...r `VoxtralForConditionalGeneration`.     """      all_model_classes = (VoxtralForConditionalGeneration,) if is_torch_...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `apply_chat_template`

Occurrences: 6

Context: ...device         )          inputs = self.processor.apply_chat_template(conversation)         inputs = inputs.to(torch_de...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `apply_transcription_request`

Occurrences: 2

Context: ..._device         )         inputs = self.processor.apply_transcription_request(             language="en",             audio="ht...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `attention_mask`

Occurrences: 4

Context: ...], config.text_config.vocab_size - 1) + 1         attention_mask = torch.ones(input_ids.shape, dtype=torch.long).t...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...l_eager = model_class.from_pretrained(tmpdirname, attn_implementation="eager")                 model_eager = model_eage...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `audio_config`

Occurrences: 6

Context: ...n id         },         is_training=True,         audio_config={             "model_type": "voxtral_encoder",   ...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `audio_token_id`

Occurrences: 6

Context: ...       parent,         ignore_index=-100,         audio_token_id=0,         seq_length=35,         feat_seq_length...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `audio_tower`

Occurrences: 3

Context: ...er"                 vision_attn = "sdpa" if model.audio_tower._supports_sdpa else "eager"                  # `N...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `batch_decode`

Occurrences: 8

Context: ...ens=500)         decoded_outputs = self.processor.batch_decode(outputs, skip_special_tokens=True)         EXPECT...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...     self.is_training = is_training          self.batch_size = 3         self.encoder_seq_length = seq_length ...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `bcn_weather`

Occurrences: 2

Context: ...internal-testing/dummy-audio-samples/resolve/main/bcn_weather.mp3",                         },                 ...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `checkpoint_name`

Occurrences: 11

Context: ...test.TestCase):     def setUp(self):         self.checkpoint_name = "mistralai/Voxtral-Mini-3B-2507"         self.d...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `class_name`

Occurrences: 3

Context: ... model_eager.named_modules():                     class_name = submodule.__class__.__name__                   ...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=VoxtralConfig, has_text_modality=False)      @uni...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `config_tester`

Occurrences: 1

Context: ...el_tester = VoxtralModelTester(self)         self.config_tester = ConfigTester(self, config_class=VoxtralConfig, ...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `decoded_outputs`

Occurrences: 16

Context: ...uts, do_sample=False, max_new_tokens=500)         decoded_outputs = self.processor.batch_decode(outputs, skip_speci...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `device_map`

Occurrences: 7

Context: ...          self.checkpoint_name, dtype=self.dtype, device_map=torch_device         )          inputs = self.pro...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `disaster`

Occurrences: 2

Context: ...e. I've seen communities like Joplin rebuild from disaster, and cities like Boston show the world that no te...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `do_sample`

Occurrences: 8

Context: ...type)          outputs = model.generate(**inputs, do_sample=False, max_new_tokens=500)         decoded_output...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `dude_where_is_my_car`

Occurrences: 2

Context: ...internal-testing/dummy-audio-samples/resolve/main/dude_where_is_my_car.wav",                     },                 ],  ...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `encoder_seq_length`

Occurrences: 1

Context: ...raining          self.batch_size = 3         self.encoder_seq_length = seq_length      def get_config(self):         r...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `feat_seq_length`

Occurrences: 4

Context: ... audio_token_id=0,         seq_length=35,         feat_seq_length=60,         text_config={             "model_type...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_available():     import...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `from_pretrained`

Occurrences: 10

Context: ...dirname)                 model_sdpa = model_class.from_pretrained(tmpdirname)                 model_sdpa = model_sd...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...def tearDown(self):         cleanup(torch_device, gc_collect=True)      @slow     def test_mini_single_turn_au...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...    self.encoder_seq_length = seq_length      def get_config(self):         return VoxtralConfig(             ...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `get_expectation`

Occurrences: 1

Context: ...mt: on         EXPECTED_OUTPUT = EXPECTED_OUTPUTS.get_expectation()         self.assertEqual(decoded_outputs, EXPEC...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...+text model (not vision+text)         if not self.has_attentions:             self.skipTest(reason="Model architec...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ... = ConfigTester(self, config_class=VoxtralConfig, has_text_modality=False)      @unittest.skip(         reason="This ...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `head_dim`

Occurrences: 1

Context: ...False,             "vocab_size": 99,             "head_dim": 8,             "pad_token_id": 1,  # can't be t...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...          "initializer_range": 0.02,             "hidden_size": 32,             "max_position_embeddings": 52, ...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_available():     import torch   cla...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `ignore_index`

Occurrences: 5

Context: ...f __init__(         self,         parent,         ignore_index=-100,         audio_token_id=0,         seq_lengt...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ...            "intermediate_size": 36,             "initializer_range": 0.02,             "hidden_size": 32,           ...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `input_features`

Occurrences: 1

Context: ...   "attention_mask": attention_mask,             "input_features": input_features_values,         }         return...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `input_features_values`

Occurrences: 4

Context: ...     def prepare_config_and_inputs(self):         input_features_values = floats_tensor(             [                 se...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `input_ids`

Occurrences: 5

Context: ...     num_audio_tokens_per_batch_idx = 30          input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `inputs_dict`

Occurrences: 3

Context: ...ns_per_batch_idx] = config.audio_token_id         inputs_dict = {             "input_ids": input_ids,          ...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...reason="This test does not apply to Voxtral since inputs_embeds corresponding to audio tokens are replaced when i...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...{             "model_type": "llama",             "intermediate_size": 36,             "initializer_range": 0.02,     ...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...lConfig,     VoxtralForConditionalGeneration,     is_torch_available, ) from transformers.testing_utils import (     E...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...the same as the audio token id         },         is_training=True,         audio_config={             "model_t...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `language_model`

Occurrences: 3

Context: ...ice)                  text_attn = "sdpa" if model.language_model._supports_sdpa else "eager"                 visio...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `mary_had_lamb`

Occurrences: 1

Context: ...internal-testing/dummy-audio-samples/resolve/main/mary_had_lamb.mp3",                     },                     ...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `max_new_tokens`

Occurrences: 8

Context: ...tputs = model.generate(**inputs, do_sample=False, max_new_tokens=500)         decoded_outputs = self.processor.bat...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...0.02,             "hidden_size": 32,             "max_position_embeddings": 52,             "num_hidden_layers": 2,        ...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `max_source_positions`

Occurrences: 1

Context: ...: 2,             "num_mel_bins": 80,             "max_source_positions": 30,             "initializer_range": 0.02,     ...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `model_class`

Occurrences: 4

Context: ...0].__name__} does not support SDPA")          for model_class in self.all_model_classes:             config, in...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `model_eager`

Occurrences: 7

Context: ...n_implementation == vision_attn)                  model_eager = model_class.from_pretrained(tmpdirname, attn_im...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `model_id`

Occurrences: 2

Context: ...udio-samples/resolve/main/obama.mp3",             model_id=self.checkpoint_name,         )         inputs = ...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `model_sdpa`

Occurrences: 4

Context: ...model.save_pretrained(tmpdirname)                 model_sdpa = model_class.from_pretrained(tmpdirname)        ...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `model_tester`

Occurrences: 2

Context: ...mposite = True      def setUp(self):         self.model_tester = VoxtralModelTester(self)         self.config_te...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `model_type`

Occurrences: 2

Context: ...seq_length=60,         text_config={             "model_type": "llama",             "intermediate_size": 36,  ...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `named_modules`

Occurrences: 1

Context: ...               for name, submodule in model_eager.named_modules():                     class_name = submodule.__c...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...             "num_hidden_layers": 2,             "num_attention_heads": 4,             "num_key_value_heads": 2,       ...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `num_audio_tokens_per_batch_idx`

Occurrences: 2

Context: ...input_features_values = config_and_inputs         num_audio_tokens_per_batch_idx = 30          input_ids = ids_tensor([self.batch_...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...      "max_position_embeddings": 52,             "num_hidden_layers": 2,             "num_attention_heads": 4,       ...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...           "num_attention_heads": 4,             "num_key_value_heads": 2,             "use_labels": True,             ...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `num_mel_bins`

Occurrences: 2

Context: ...             "num_hidden_layers": 2,             "num_mel_bins": 80,             "max_source_positions": 30,    ...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...ize": 99,             "head_dim": 8,             "pad_token_id": 1,  # can't be the same as the audio token id  ...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...lGeneration,) if is_torch_available() else ()     pipeline_model_mapping = (         {"text-to-speech": VoxtralForConditio...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ..._token_id=self.audio_token_id,         )      def prepare_config_and_inputs(self):         input_features_values = floats_ten...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...    return config, input_features_values      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...utils import (     Expectations,     cleanup,     require_torch,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                 model_sdpa = model_cl...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ...ore_index=-100,         audio_token_id=0,         seq_length=35,         feat_seq_length=60,         text_conf...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... else {}     )      _is_composite = True      def setUp(self):         self.model_tester = VoxtralModelTe...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `skip_special_tokens`

Occurrences: 8

Context: ...ed_outputs = self.processor.batch_decode(outputs, skip_special_tokens=True)         EXPECTED_OUTPUT = [             'Th...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `students`

Occurrences: 2

Context: ...stop pandemics in their tracks. I've learned from students who are building robots and curing diseases and w...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...or.from_pretrained(self.checkpoint_name)      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...g suite for the PyTorch Voxtral model."""  import tempfile import unittest  from transformers import (     A...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `test_eager_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...llava (reference multimodal model)"     )     def test_eager_padding_matches_padding_free_with_position_ids(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `test_flash_attention_2_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...llava (reference multimodal model)"     )     def test_flash_attention_2_padding_matches_padding_free_with_position_ids(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `test_flash_attention_2_padding_matches_padding_free_with_position_ids_and_fa_kwargs`

Occurrences: 1

Context: ...llava (reference multimodal model)"     )     def test_flash_attention_2_padding_matches_padding_free_with_position_ids_and_fa_kwargs(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `test_flash_attention_3_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...llava (reference multimodal model)"     )     def test_flash_attention_3_padding_matches_padding_free_with_position_ids(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `test_flash_attention_3_padding_matches_padding_free_with_position_ids_and_fa_kwargs`

Occurrences: 1

Context: ...llava (reference multimodal model)"     )     def test_flash_attention_3_padding_matches_padding_free_with_position_ids_and_fa_kwargs(self):         pass      def test_sdpa_can_dispat...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `test_inputs_embeds_matches_input_ids`

Occurrences: 1

Context: ... when input features are provided."     )     def test_inputs_embeds_matches_input_ids(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `test_mini_multi_turn_text_and_audio`

Occurrences: 1

Context: ...oded_outputs, EXPECTED_OUTPUT)      @slow     def test_mini_multi_turn_text_and_audio(self):         """         reproducer: https://gi...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `test_mini_single_turn_audio_only`

Occurrences: 1

Context: ...torch_device, gc_collect=True)      @slow     def test_mini_single_turn_audio_only(self):         """         reproducer: https://gi...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `test_mini_single_turn_text_and_audio`

Occurrences: 1

Context: ...oded_outputs, EXPECTED_OUTPUT)      @slow     def test_mini_single_turn_text_and_audio(self):         """         reproducer: https://gi...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `test_mini_single_turn_text_and_multiple_audios`

Occurrences: 1

Context: ...oded_outputs, EXPECTED_OUTPUT)      @slow     def test_mini_single_turn_text_and_multiple_audios(self):         """         reproducer: https://gi...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `test_mini_single_turn_text_and_multiple_audios_batched`

Occurrences: 1

Context: ...oded_outputs, EXPECTED_OUTPUT)      @slow     def test_mini_single_turn_text_and_multiple_audios_batched(self):         """         reproducer: https://gi...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `test_mini_single_turn_text_only`

Occurrences: 1

Context: ...oded_outputs, EXPECTED_OUTPUT)      @slow     def test_mini_single_turn_text_only(self):         """         reproducer: https://gi...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `test_sdpa_can_dispatch_composite_models`

Occurrences: 1

Context: ...on_ids_and_fa_kwargs(self):         pass      def test_sdpa_can_dispatch_composite_models(self):         # overwrite because Voxtral is aud...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `test_sdpa_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...llava (reference multimodal model)"     )     def test_sdpa_padding_matches_padding_free_with_position_ids(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `test_transcribe_mode_audio_input`

Occurrences: 1

Context: ...oded_outputs, EXPECTED_OUTPUT)      @slow     def test_transcribe_mode_audio_input(self):         """         To test transcribe mod...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...tion,     is_torch_available, ) from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `text_attn`

Occurrences: 2

Context: ...del_sdpa.eval().to(torch_device)                  text_attn = "sdpa" if model.language_model._supports_sdpa e...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `text_config`

Occurrences: 10

Context: ...eq_length=35,         feat_seq_length=60,         text_config={             "model_type": "llama",             ...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `torch`

Occurrences: 4

Context: ... ids_tensor   if is_torch_available():     import torch   class VoxtralModelTester:     def __init__(    ...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `torch_device`

Occurrences: 20

Context: ...ns,     cleanup,     require_torch,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `transformers`

Occurrences: 3

Context: ... model."""  import tempfile import unittest  from transformers import (     AutoProcessor,     VoxtralConfig,   ...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...itionalGeneration,     is_torch_available, ) from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `unittest`

Occurrences: 10

Context: ...PyTorch Voxtral model."""  import tempfile import unittest  from transformers import (     AutoProcessor,   ...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `use_labels`

Occurrences: 1

Context: ...           "num_key_value_heads": 2,             "use_labels": True,             "use_mrope": False,          ...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `use_mrope`

Occurrences: 1

Context: ...: 2,             "use_labels": True,             "use_mrope": False,             "vocab_size": 99,           ...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `vision_attn`

Occurrences: 2

Context: ...model._supports_sdpa else "eager"                 vision_attn = "sdpa" if model.audio_tower._supports_sdpa else...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...rue,             "use_mrope": False,             "vocab_size": 99,             "head_dim": 8,             "pad...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `voxtral_encoder`

Occurrences: 1

Context: ...        audio_config={             "model_type": "voxtral_encoder",             "hidden_size": 16,             "num...

[View in documentation](test_modeling_voxtral.py_docs.md)

### `winning_call`

Occurrences: 2

Context: ...internal-testing/dummy-audio-samples/resolve/main/winning_call.mp3",                     },                     ...

[View in documentation](test_modeling_voxtral.py_docs.md)

