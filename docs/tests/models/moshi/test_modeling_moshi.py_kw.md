# Keywords: test_modeling_moshi.py

**File**: `tests/models/moshi/test_modeling_moshi.py`
**Keywords extracted**: 267

---

## Keyword Index

### `Audio`

Occurrences: 2

Context: ...rt numpy as np import pytest from datasets import Audio, load_dataset from parameterized import parameter...

[View in documentation](test_modeling_moshi.py_docs.md)

### `AutoFeatureExtractor`

Occurrences: 2

Context: ...ort torch      from transformers import (         AutoFeatureExtractor,         AutoTokenizer,         MoshiForCausalLM,...

[View in documentation](test_modeling_moshi.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...rs import (         AutoFeatureExtractor,         AutoTokenizer,         MoshiForCausalLM,         MoshiForCondit...

[View in documentation](test_modeling_moshi.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     TEST_EA...

[View in documentation](test_modeling_moshi.py_docs.md)

### `GatheredParameters`

Occurrences: 2

Context: ...o3_enabled():                 with deepspeed.zero.GatheredParameters(model_embed.weight, modifier_rank=None):         ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 3

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_moshi.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024, The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_moshi.py_docs.md)

### `ModelTesterMixin`

Occurrences: 5

Context: ...AGER_MATCHES_SDPA_INFERENCE_PARAMETERIZATION,     ModelTesterMixin,     floats_tensor,     ids_tensor, ) from ...tes...

[View in documentation](test_modeling_moshi.py_docs.md)

### `MoshiConfig`

Occurrences: 4

Context: ...ort parameterized  from transformers import (     MoshiConfig,     PreTrainedConfig, ) from transformers.integr...

[View in documentation](test_modeling_moshi.py_docs.md)

### `MoshiDecoderTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class MoshiDecoderTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_moshi.py_docs.md)

### `MoshiDecoderTester`

Occurrences: 2

Context: ...nit_subconfig)     return configs_no_init   class MoshiDecoderTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `MoshiForConditionalGeneration`

Occurrences: 7

Context: ... AutoTokenizer,         MoshiForCausalLM,         MoshiForConditionalGeneration,         MoshiModel,     )   def _config_zero_ini...

[View in documentation](test_modeling_moshi.py_docs.md)

### `MoshiIntegrationTests`

Occurrences: 1

Context: ...)     return dict_to_place   @require_torch class MoshiIntegrationTests(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `MoshiModel`

Occurrences: 4

Context: ...M,         MoshiForConditionalGeneration,         MoshiModel,     )   def _config_zero_init(config):     confi...

[View in documentation](test_modeling_moshi.py_docs.md)

### `MoshiTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class MoshiTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_moshi.py_docs.md)

### `MoshiTester`

Occurrences: 2

Context: ...d(self):         super().test_save_load()   class MoshiTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ... ids_tensor, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_deepspeed_available():     import deepspe...

[View in documentation](test_modeling_moshi.py_docs.md)

### `PreTrainedConfig`

Occurrences: 2

Context: ...  from transformers import (     MoshiConfig,     PreTrainedConfig, ) from transformers.integrations.deepspeed impor...

[View in documentation](test_modeling_moshi.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Moshi model."""  import copy import tempfile impo...

[View in documentation](test_modeling_moshi.py_docs.md)

### `SdpaAttention`

Occurrences: 2

Context: ...module.__class__.__name__                     if "SdpaAttention" in class_name or "SdpaSelfAttention" in class_na...

[View in documentation](test_modeling_moshi.py_docs.md)

### `SdpaSelfAttention`

Occurrences: 2

Context: ...             if "SdpaAttention" in class_name or "SdpaSelfAttention" in class_name:                         raise Val...

[View in documentation](test_modeling_moshi.py_docs.md)

### `SlidingWindowCache`

Occurrences: 2

Context: ...or fix for fullgraph compile because it hardcodes SlidingWindowCache in custom generation loop."     )     def test_gr...

[View in documentation](test_modeling_moshi.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ... = model_class(config)              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_moshi.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (MoshiModel, MoshiForCa...

[View in documentation](test_modeling_moshi.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...     with self.assertRaisesRegex(                 ValueError,                 "Asking to pad the embedding mat...

[View in documentation](test_modeling_moshi.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...nfigs_no_init   class MoshiDecoderTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_moshi.py_docs.md)

### `_check_generate_outputs`

Occurrences: 2

Context: ...     return config, filtered_inputs_dict      def _check_generate_outputs(self, output, config, use_cache=False, num_return...

[View in documentation](test_modeling_moshi.py_docs.md)

### `_config_zero_init`

Occurrences: 2

Context: ...tionalGeneration,         MoshiModel,     )   def _config_zero_init(config):     configs_no_init = copy.deepcopy(conf...

[View in documentation](test_modeling_moshi.py_docs.md)

### `_get_input_ids_and_config`

Occurrences: 6

Context: ..._can_compile_dynamic(self):         pass      def _get_input_ids_and_config(self, batch_size=1):         config, inputs_dict ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `_get_logits_processor_kwargs`

Occurrences: 1

Context: ..., input_ids, attention_mask, inputs_dict      def _get_logits_processor_kwargs(self, do_sample=False, config=None):         logi...

[View in documentation](test_modeling_moshi.py_docs.md)

### `_load_datasample`

Occurrences: 2

Context: ...nizer.from_pretrained("kmhf/hf-moshiko")      def _load_datasample(self):         ds = load_dataset("hf-internal-tes...

[View in documentation](test_modeling_moshi.py_docs.md)

### `_prepare_for_class`

Occurrences: 4

Context: ...deepspeed is enabled                 model(**self._prepare_for_class(inputs_dict, model_class))              # Check t...

[View in documentation](test_modeling_moshi.py_docs.md)

### `all_generative_model_classes`

Occurrences: 5

Context: ...x_new_tokens = 5          for model_class in self.all_generative_model_classes:             if not model_class._supports_sdpa:  ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (MoshiModel, MoshiForCausalLM) if is_torch_avai...

[View in documentation](test_modeling_moshi.py_docs.md)

### `assert_close`

Occurrences: 4

Context: ....data[-10:, :], axis=0)             torch.testing.assert_close(old_embeddings_mean, new_embeddings_mean, rtol=1e...

[View in documentation](test_modeling_moshi.py_docs.md)

### `attention_mask`

Occurrences: 12

Context: ...size)         config = self.get_config()          attention_mask = input_ids.ne(self.pad_token_id)          inputs...

[View in documentation](test_modeling_moshi.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 6

Context: ..._dim=32,         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=100,        ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `attn_implementation`

Occurrences: 11

Context: ...oks=4,         audio_encoder_type="mimi",         attn_implementation="eager",     ):         self.parent = parent     ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `audio_channels`

Occurrences: 1

Context: ...odel_type": self.audio_encoder_type,             "audio_channels": 1,             "hidden_size": self.mimi_hidden_...

[View in documentation](test_modeling_moshi.py_docs.md)

### `audio_code_sums`

Occurrences: 8

Context: ...make sure audio encoded codes are correct         audio_code_sums = model_outputs.audio_codes.sum().item()         ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `audio_codes`

Occurrences: 11

Context: ...e we only return `input_ids`.         # Note that audio_codes will still be generated internally, so the abilit...

[View in documentation](test_modeling_moshi.py_docs.md)

### `audio_encoder`

Occurrences: 3

Context: ...es_length))              user_audio_codes = model.audio_encoder.encode(user_input_values, num_quantizers=model.nu...

[View in documentation](test_modeling_moshi.py_docs.md)

### `audio_encoder_config`

Occurrences: 4

Context: ...id,             ffn_dim=self.ffn_dim,             audio_encoder_config={"model_type": self.audio_encoder_type},         ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `audio_encoder_type`

Occurrences: 9

Context: ...pad_token_id=25,         num_codebooks=4,         audio_encoder_type="mimi",         attn_implementation="eager",     ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `audio_sequences`

Occurrences: 6

Context: ...             torch.testing.assert_close(res_eager.audio_sequences, res_sdpa.audio_sequences)      @pytest.mark.gene...

[View in documentation](test_modeling_moshi.py_docs.md)

### `audio_vocab_size`

Occurrences: 1

Context: ....dtype, device=torch_device)             * config.audio_vocab_size         )         padded_moshi_audio_codes = torc...

[View in documentation](test_modeling_moshi.py_docs.md)

### `batch_size`

Occurrences: 34

Context: ...f __init__(         self,         parent,         batch_size=4,  # need batch_size != num_hidden_layers       ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `bos_token_id`

Occurrences: 5

Context: ..._embeddings=100,         pad_token_id=25,         bos_token_id=25,         num_codebooks=4,         audio_encode...

[View in documentation](test_modeling_moshi.py_docs.md)

### `cached_property`

Occurrences: 3

Context: ...rt tempfile import unittest from functools import cached_property  import numpy as np import pytest from datasets i...

[View in documentation](test_modeling_moshi.py_docs.md)

### `cast_column`

Occurrences: 1

Context: ..."clean", split="validation")         dataset = ds.cast_column("audio", Audio(sampling_rate=self.feature_extract...

[View in documentation](test_modeling_moshi.py_docs.md)

### `class_name`

Occurrences: 6

Context: ... model_eager.named_modules():                     class_name = submodule.__class__.__name__                   ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `cloned_embeddings`

Occurrences: 6

Context: ...ze_token_embeddings(model_vocab_size)             cloned_embeddings = model_embed.weight.clone()              # Check...

[View in documentation](test_modeling_moshi.py_docs.md)

### `codebook_dim`

Occurrences: 1

Context: ...g_window": self.mimi_sliding_window,             "codebook_dim": self.mimi_codebook_dim,             "use_cache"...

[View in documentation](test_modeling_moshi.py_docs.md)

### `codebook_size`

Occurrences: 1

Context: ...atios": self.mimi_upsampling_ratios,             "codebook_size": self.mimi_codebook_size,             "vector_qu...

[View in documentation](test_modeling_moshi.py_docs.md)

### `concat_unconditional_inputs`

Occurrences: 4

Context: ...return_audio_codes"] = False         inputs_dict["concat_unconditional_inputs"] = False          return config, input_ids, atte...

[View in documentation](test_modeling_moshi.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...ter = ConfigTester(             self,             config_class=MoshiConfig,             hidden_size=16,         ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `config_tester`

Occurrences: 1

Context: ...el_tester = MoshiDecoderTester(self)         self.config_tester = ConfigTester(             self,             con...

[View in documentation](test_modeling_moshi.py_docs.md)

### `configs_no_init`

Occurrences: 7

Context: ...Model,     )   def _config_zero_init(config):     configs_no_init = copy.deepcopy(config)     for key in configs_no...

[View in documentation](test_modeling_moshi.py_docs.md)

### `copy`

Occurrences: 5

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_moshi.py_docs.md)

### `d_ff`

Occurrences: 2

Context: ...ntion_heads=self.num_attention_heads,             d_ff=self.intermediate_size,             num_codebooks...

[View in documentation](test_modeling_moshi.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...d_property  import numpy as np import pytest from datasets import Audio, load_dataset from parameterized imp...

[View in documentation](test_modeling_moshi.py_docs.md)

### `decoder_input_ids`

Occurrences: 3

Context: ...ocab_size - 15 - 1)              # make sure that decoder_input_ids are resized as well             if not is_deepspe...

[View in documentation](test_modeling_moshi.py_docs.md)

### `deepspeed`

Occurrences: 9

Context: ...reTrainedConfig, ) from transformers.integrations.deepspeed import (     is_deepspeed_available,     is_deeps...

[View in documentation](test_modeling_moshi.py_docs.md)

### `depth_decoder_config`

Occurrences: 1

Context: ...udio_encoder_config=mimi_dict_config,             depth_decoder_config=depth_dict_config,             attn_implementatio...

[View in documentation](test_modeling_moshi.py_docs.md)

### `depth_decoder_do_sample`

Occurrences: 9

Context: ...             do_sample=False,                     depth_decoder_do_sample=False,                 )                  res_sdp...

[View in documentation](test_modeling_moshi.py_docs.md)

### `depth_decoder_num_beams`

Occurrences: 1

Context: ...ns=5, **input_dict, depth_decoder_do_sample=True, depth_decoder_num_beams=5             )      def test_generate_from_uncon...

[View in documentation](test_modeling_moshi.py_docs.md)

### `depth_dict_config`

Occurrences: 2

Context: ...ing_rate": self.sampling_rate,         }          depth_dict_config = {             "hidden_size": self.depth_hidden_...

[View in documentation](test_modeling_moshi.py_docs.md)

### `depth_ffn_dim`

Occurrences: 4

Context: ...s=5,         depth_num_attention_heads=8,         depth_ffn_dim=16,         depth_sliding_window=4,         mimi_...

[View in documentation](test_modeling_moshi.py_docs.md)

### `depth_hidden_size`

Occurrences: 4

Context: ...mi",         attn_implementation="eager",         depth_hidden_size=16,         depth_num_hidden_layers=2,         de...

[View in documentation](test_modeling_moshi.py_docs.md)

### `depth_max_position_embeddings`

Occurrences: 4

Context: ...ze=16,         depth_num_hidden_layers=2,         depth_max_position_embeddings=5,         depth_num_attention_heads=8,         d...

[View in documentation](test_modeling_moshi.py_docs.md)

### `depth_num_attention_heads`

Occurrences: 4

Context: ...         depth_max_position_embeddings=5,         depth_num_attention_heads=8,         depth_ffn_dim=16,         depth_slidin...

[View in documentation](test_modeling_moshi.py_docs.md)

### `depth_num_hidden_layers`

Occurrences: 4

Context: ...on="eager",         depth_hidden_size=16,         depth_num_hidden_layers=2,         depth_max_position_embeddings=5,      ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `depth_sliding_window`

Occurrences: 4

Context: ...ention_heads=8,         depth_ffn_dim=16,         depth_sliding_window=4,         mimi_intermediate_size=40,         mim...

[View in documentation](test_modeling_moshi.py_docs.md)

### `device_map`

Occurrences: 5

Context: ...          "kmhf/hf-moshika", dtype=torch.float16, device_map="auto"         )         inputs = self.feature_ex...

[View in documentation](test_modeling_moshi.py_docs.md)

### `dict_to_place`

Occurrences: 7

Context: ...h_decoder={}         )   def place_dict_on_device(dict_to_place, device):     for key in dict_to_place:         i...

[View in documentation](test_modeling_moshi.py_docs.md)

### `do_sample`

Occurrences: 9

Context: ..._dict      def _get_logits_processor_kwargs(self, do_sample=False, config=None):         logits_processor_kwa...

[View in documentation](test_modeling_moshi.py_docs.md)

### `dummy_input`

Occurrences: 6

Context: ...epare_config_and_inputs_for_common()              dummy_input = inputs_dict[model_class.main_input_name]       ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `enable_kernels`

Occurrences: 2

Context: ...ding_side, use_attention_mask, output_attentions, enable_kernels     ):         if use_attention_mask or (not use_...

[View in documentation](test_modeling_moshi.py_docs.md)

### `expected_audio_codesum`

Occurrences: 6

Context: ...rch.float32, device_map="auto"         )          expected_audio_codesum = 72065         expected_text_tokens = [3, 3, 3, ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `expected_audio_tokens`

Occurrences: 2

Context: ...     )          expected_text_token = 452         expected_audio_tokens = [916, 1396, 1238, 579, 1105, 914, 1257, 810]  #...

[View in documentation](test_modeling_moshi.py_docs.md)

### `expected_text_token`

Occurrences: 2

Context: ...             max_new_tokens=2,         )          expected_text_token = 452         expected_audio_tokens = [916, 1396,...

[View in documentation](test_modeling_moshi.py_docs.md)

### `expected_text_tokens`

Occurrences: 6

Context: ...)          expected_audio_codesum = 72065         expected_text_tokens = [3, 3, 3, 0, 11725, 261, 3, 3, 3, 3]  # fmt: sk...

[View in documentation](test_modeling_moshi.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...(unittest.TestCase):     @cached_property     def feature_extractor(self):         return AutoFeatureExtractor.from_p...

[View in documentation](test_modeling_moshi.py_docs.md)

### `ffn_dim`

Occurrences: 11

Context: ...n_act="silu",         rms_norm_eps=0.001,         ffn_dim=32,         hidden_dropout_prob=0.1,         atte...

[View in documentation](test_modeling_moshi.py_docs.md)

### `filtered_inputs_dict`

Occurrences: 5

Context: ...for_generate(self, batch_size=2):         config, filtered_inputs_dict = super().prepare_config_and_inputs_for_generate(...

[View in documentation](test_modeling_moshi.py_docs.md)

### `floats_tensor`

Occurrences: 3

Context: ...RENCE_PARAMETERIZATION,     ModelTesterMixin,     floats_tensor,     ids_tensor, ) from ...test_pipeline_mixin im...

[View in documentation](test_modeling_moshi.py_docs.md)

### `frame_rate`

Occurrences: 1

Context: ...onfig.sampling_rate / config.audio_encoder_config.frame_rate             )              user_input_values = fl...

[View in documentation](test_modeling_moshi.py_docs.md)

### `from_pretrained`

Occurrences: 9

Context: ...irname)                  model_sdpa = model_class.from_pretrained(                     tmpdirname,                 ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `functools`

Occurrences: 1

Context: ... import copy import tempfile import unittest from functools import cached_property  import numpy as np import...

[View in documentation](test_modeling_moshi.py_docs.md)

### `generated_audio_codes`

Occurrences: 2

Context: ...ittest.skip(reason="Moshi requires setting `model.generated_audio_codes` in generate() before preparing inputs")     def ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `get_config`

Occurrences: 4

Context: ...q_length], self.vocab_size)         config = self.get_config()          attention_mask = input_ids.ne(self.pad...

[View in documentation](test_modeling_moshi.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...vice)              model_embed_pre_resize = model.get_input_embeddings()             type_model_embed_pre_resize = type(...

[View in documentation](test_modeling_moshi.py_docs.md)

### `get_text_config`

Occurrences: 8

Context: ...del.eval()              model_vocab_size = config.get_text_config().vocab_size             # Retrieve the embedding...

[View in documentation](test_modeling_moshi.py_docs.md)

### `get_unconditional_inputs`

Occurrences: 2

Context: ...          model.generate(                 **model.get_unconditional_inputs(num_samples=4), max_new_tokens=5, concat_uncondit...

[View in documentation](test_modeling_moshi.py_docs.md)

### `has_sdpa`

Occurrences: 3

Context: ...not have SDPA attention layers")                  has_sdpa = False                 for name, submodule in mo...

[View in documentation](test_modeling_moshi.py_docs.md)

### `hidden_act`

Occurrences: 6

Context: ...ion_heads=4,         intermediate_size=4,         hidden_act="silu",         rms_norm_eps=0.001,         ffn_d...

[View in documentation](test_modeling_moshi.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 6

Context: ...  rms_norm_eps=0.001,         ffn_dim=32,         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `hidden_size`

Occurrences: 14

Context: ... is_training=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_moshi.py_docs.md)

### `ids_tensor`

Occurrences: 5

Context: ...ION,     ModelTesterMixin,     floats_tensor,     ids_tensor, ) from ...test_pipeline_mixin import PipelineTes...

[View in documentation](test_modeling_moshi.py_docs.md)

### `initializer_factor`

Occurrences: 1

Context: ...:         if "_range" in key or "_std" in key or "initializer_factor" in key or "layer_scale" in key:             seta...

[View in documentation](test_modeling_moshi.py_docs.md)

### `input_dict`

Occurrences: 4

Context: ..._model_classes:             config, input_ids, _, input_dict = self._get_input_ids_and_config()              m...

[View in documentation](test_modeling_moshi.py_docs.md)

### `input_ids`

Occurrences: 33

Context: ...ize if batch_size is None else batch_size         input_ids = ids_tensor([batch_size, self.seq_length], self....

[View in documentation](test_modeling_moshi.py_docs.md)

### `input_values_length`

Occurrences: 3

Context: ...lass(config).to(torch_device).eval()              input_values_length = int(                 self.model_tester.seq_leng...

[View in documentation](test_modeling_moshi.py_docs.md)

### `inputs_dict`

Occurrences: 39

Context: ...n_mask = input_ids.ne(self.pad_token_id)          inputs_dict = {"input_ids": input_ids, "attention_mask": atte...

[View in documentation](test_modeling_moshi.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...because the generate method actually always uses `inputs_embeds` so `use_cache` is always `True`         super()....

[View in documentation](test_modeling_moshi.py_docs.md)

### `intermediate_size`

Occurrences: 8

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=4,         hidden_act="silu",         rms_norm_ep...

[View in documentation](test_modeling_moshi.py_docs.md)

### `is_deepspeed_available`

Occurrences: 2

Context: ... transformers.integrations.deepspeed import (     is_deepspeed_available,     is_deepspeed_zero3_enabled, ) from transform...

[View in documentation](test_modeling_moshi.py_docs.md)

### `is_flaky`

Occurrences: 4

Context: ...d, ) from transformers.testing_utils import (     is_flaky,     is_torch_available,     require_torch,     r...

[View in documentation](test_modeling_moshi.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...sformers.testing_utils import (     is_flaky,     is_torch_available,     require_torch,     require_torch_fp16,     s...

[View in documentation](test_modeling_moshi.py_docs.md)

### `is_training`

Occurrences: 7

Context: ...= num_hidden_layers         seq_length=7,         is_training=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_moshi.py_docs.md)

### `kwargs_depth_decoder`

Occurrences: 1

Context: ...         last_hidden_state=torch.randn(2, 3, 32), kwargs_depth_decoder={}         )   def place_dict_on_device(dict_to_p...

[View in documentation](test_modeling_moshi.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...nputs_for_generation_kwargs_forwards(             last_hidden_state=torch.randn(2, 3, 32), kwargs_depth_decoder={}   ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `layer_scale`

Occurrences: 1

Context: ... "_std" in key or "initializer_factor" in key or "layer_scale" in key:             setattr(configs_no_init, key...

[View in documentation](test_modeling_moshi.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...):         ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         dataset = ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...y as np import pytest from datasets import Audio, load_dataset from parameterized import parameterized  from tra...

[View in documentation](test_modeling_moshi.py_docs.md)

### `logits_processor_kwargs`

Occurrences: 2

Context: ...args(self, do_sample=False, config=None):         logits_processor_kwargs = {}         return logits_processor_kwargs      ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `main_input_name`

Occurrences: 2

Context: ...            dummy_input = inputs_dict[model_class.main_input_name]             if dummy_input.dtype in [torch.float...

[View in documentation](test_modeling_moshi.py_docs.md)

### `max_attempts`

Occurrences: 3

Context: ..._inputs_embeds(self):         pass      @is_flaky(max_attempts=5, description="flaky on some models.")     def t...

[View in documentation](test_modeling_moshi.py_docs.md)

### `max_new_tokens`

Occurrences: 20

Context: ...ustom inputs and custom output checks"""          max_new_tokens = 5          for model_class in self.all_generati...

[View in documentation](test_modeling_moshi.py_docs.md)

### `max_position_embeddings`

Occurrences: 9

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=100,         pad_token_id=25,         num_codeboo...

[View in documentation](test_modeling_moshi.py_docs.md)

### `mimi_codebook_dim`

Occurrences: 4

Context: ..._vector_quantization_hidden_dimension=64,         mimi_codebook_dim=64,         mimi_upsample_groups=32,         mimi...

[View in documentation](test_modeling_moshi.py_docs.md)

### `mimi_codebook_size`

Occurrences: 6

Context: ...1,         mimi_upsampling_ratios=[8, 4],         mimi_codebook_size=64,         mimi_vector_quantization_hidden_dimen...

[View in documentation](test_modeling_moshi.py_docs.md)

### `mimi_dict_config`

Occurrences: 2

Context: ...g, inputs_dict      def get_config(self):         mimi_dict_config = {             "model_type": self.audio_encoder_...

[View in documentation](test_modeling_moshi.py_docs.md)

### `mimi_hidden_size`

Occurrences: 4

Context: ...dow=4,         mimi_intermediate_size=40,         mimi_hidden_size=32,         mimi_num_filters=8,         mimi_num_...

[View in documentation](test_modeling_moshi.py_docs.md)

### `mimi_intermediate_size`

Occurrences: 3

Context: ...n_dim=16,         depth_sliding_window=4,         mimi_intermediate_size=40,         mimi_hidden_size=32,         mimi_num...

[View in documentation](test_modeling_moshi.py_docs.md)

### `mimi_num_attention_heads`

Occurrences: 4

Context: ...ups=32,         mimi_num_hidden_layers=2,         mimi_num_attention_heads=2,         mimi_num_key_value_heads=2,         mi...

[View in documentation](test_modeling_moshi.py_docs.md)

### `mimi_num_filters`

Occurrences: 4

Context: ...ate_size=40,         mimi_hidden_size=32,         mimi_num_filters=8,         mimi_num_residual_layers=1,         mi...

[View in documentation](test_modeling_moshi.py_docs.md)

### `mimi_num_hidden_layers`

Occurrences: 4

Context: ..._dim=64,         mimi_upsample_groups=32,         mimi_num_hidden_layers=2,         mimi_num_attention_heads=2,         mi...

[View in documentation](test_modeling_moshi.py_docs.md)

### `mimi_num_key_value_heads`

Occurrences: 4

Context: ...rs=2,         mimi_num_attention_heads=2,         mimi_num_key_value_heads=2,         mimi_sliding_window=3,         samplin...

[View in documentation](test_modeling_moshi.py_docs.md)

### `mimi_num_residual_layers`

Occurrences: 4

Context: ...dden_size=32,         mimi_num_filters=8,         mimi_num_residual_layers=1,         mimi_upsampling_ratios=[8, 4],        ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `mimi_sliding_window`

Occurrences: 4

Context: ...ds=2,         mimi_num_key_value_heads=2,         mimi_sliding_window=3,         sampling_rate=800,     ):         self...

[View in documentation](test_modeling_moshi.py_docs.md)

### `mimi_upsample_groups`

Occurrences: 4

Context: ...mension=64,         mimi_codebook_dim=64,         mimi_upsample_groups=32,         mimi_num_hidden_layers=2,         mim...

[View in documentation](test_modeling_moshi.py_docs.md)

### `mimi_upsampling_ratios`

Occurrences: 4

Context: ...rs=8,         mimi_num_residual_layers=1,         mimi_upsampling_ratios=[8, 4],         mimi_codebook_size=64,         mi...

[View in documentation](test_modeling_moshi.py_docs.md)

### `mimi_vector_quantization_hidden_dimension`

Occurrences: 4

Context: ...os=[8, 4],         mimi_codebook_size=64,         mimi_vector_quantization_hidden_dimension=64,         mimi_codebook_dim=64,         mimi_up...

[View in documentation](test_modeling_moshi.py_docs.md)

### `model_class`

Occurrences: 27

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             config = c...

[View in documentation](test_modeling_moshi.py_docs.md)

### `model_eager`

Occurrences: 4

Context: ...._attn_implementation == "sdpa")                  model_eager = model_class.from_pretrained(                   ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `model_embed`

Occurrences: 30

Context: ...trieve the embeddings and clone theme             model_embed = model.resize_token_embeddings(model_vocab_size)...

[View in documentation](test_modeling_moshi.py_docs.md)

### `model_embed_pre_resize`

Occurrences: 2

Context: ...              model.to(torch_device)              model_embed_pre_resize = model.get_input_embeddings()             type_m...

[View in documentation](test_modeling_moshi.py_docs.md)

### `model_outputs`

Occurrences: 17

Context: ...des[:, :, : moshi_audio_codes.shape[-1]]          model_outputs = model.generate(             user_audio_codes=us...

[View in documentation](test_modeling_moshi.py_docs.md)

### `model_sdpa`

Occurrences: 4

Context: ...odel.save_pretrained(tmpdirname)                  model_sdpa = model_class.from_pretrained(                   ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `model_tester`

Occurrences: 12

Context: ... else {}     )      def setUp(self):         self.model_tester = MoshiDecoderTester(self)         self.config_te...

[View in documentation](test_modeling_moshi.py_docs.md)

### `model_type`

Occurrences: 3

Context: ...=self.ffn_dim,             audio_encoder_config={"model_type": self.audio_encoder_type},             attn_impl...

[View in documentation](test_modeling_moshi.py_docs.md)

### `model_vocab_size`

Occurrences: 18

Context: ... False:                 model.eval()              model_vocab_size = config.get_text_config().vocab_size            ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `models_equal`

Occurrences: 3

Context: ...e first part of the embedding matrix.             models_equal = True             for p1, p2 in zip(cloned_embed...

[View in documentation](test_modeling_moshi.py_docs.md)

### `modifier_rank`

Occurrences: 2

Context: ...speed.zero.GatheredParameters(model_embed.weight, modifier_rank=None):                     old_embeddings_mean = ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `moshi_audio_codes`

Occurrences: 18

Context: ...size, self.seq_length], self.vocab_size)          moshi_audio_codes = ids_tensor([batch_size, self.num_codebooks, sel...

[View in documentation](test_modeling_moshi.py_docs.md)

### `moshi_input_values`

Occurrences: 4

Context: ...ds.shape[0], 1, input_values_length))             moshi_input_values = floats_tensor((input_ids.shape[0], 1, input_val...

[View in documentation](test_modeling_moshi.py_docs.md)

### `named_modules`

Occurrences: 2

Context: ...               for name, submodule in model_eager.named_modules():                     class_name = submodule.__c...

[View in documentation](test_modeling_moshi.py_docs.md)

### `new_embeddings_mean`

Occurrences: 6

Context: ...weight.data[:-10, :], axis=0)                     new_embeddings_mean = torch.mean(model_embed.weight.data[-10:, :], ax...

[View in documentation](test_modeling_moshi.py_docs.md)

### `new_model_vocab_size`

Occurrences: 11

Context: ...ken_embeddings(model_vocab_size + 10)             new_model_vocab_size = model.config.get_text_config().vocab_size      ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `no_init_subconfig`

Occurrences: 2

Context: ..._init, key, None), PreTrainedConfig):             no_init_subconfig = _config_zero_init(getattr(configs_no_init, key)...

[View in documentation](test_modeling_moshi.py_docs.md)

### `num_attention_heads`

Occurrences: 12

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=4,         hidden_ac...

[View in documentation](test_modeling_moshi.py_docs.md)

### `num_beams`

Occurrences: 3

Context: ... config, use_cache=False, num_return_sequences=1, num_beams=1):         # Overwrite because the generate meth...

[View in documentation](test_modeling_moshi.py_docs.md)

### `num_codebooks`

Occurrences: 15

Context: ..._embeddings=100,         pad_token_id=25,         num_codebooks=4,         audio_encoder_type="mimi",         att...

[View in documentation](test_modeling_moshi.py_docs.md)

### `num_filters`

Occurrences: 1

Context: ...hidden_size": self.mimi_hidden_size,             "num_filters": self.mimi_num_filters,             "num_residua...

[View in documentation](test_modeling_moshi.py_docs.md)

### `num_hidden_layers`

Occurrences: 14

Context: ...rent,         batch_size=4,  # need batch_size != num_hidden_layers         seq_length=7,         is_training=True,  ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `num_hidden_states_types`

Occurrences: 1

Context: ... self.sampling_rate = sampling_rate          self.num_hidden_states_types = 2      def prepare_config_and_inputs(self, batc...

[View in documentation](test_modeling_moshi.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...ads": self.mimi_num_attention_heads,             "num_key_value_heads": self.mimi_num_key_value_heads,             "sli...

[View in documentation](test_modeling_moshi.py_docs.md)

### `num_quantizers`

Occurrences: 3

Context: ...s = model.audio_encoder.encode(user_input_values, num_quantizers=model.num_codebooks)[0]             moshi_audio_c...

[View in documentation](test_modeling_moshi.py_docs.md)

### `num_residual_layers`

Occurrences: 1

Context: ...num_filters": self.mimi_num_filters,             "num_residual_layers": self.mimi_num_residual_layers,             "ups...

[View in documentation](test_modeling_moshi.py_docs.md)

### `num_return_sequences`

Occurrences: 3

Context: ...te_outputs(self, output, config, use_cache=False, num_return_sequences=1, num_beams=1):         # Overwrite because the ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `num_samples`

Occurrences: 2

Context: ...                 **model.get_unconditional_inputs(num_samples=4), max_new_tokens=5, concat_unconditional_inputs...

[View in documentation](test_modeling_moshi.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...est from functools import cached_property  import numpy as np import pytest from datasets import Audio, l...

[View in documentation](test_modeling_moshi.py_docs.md)

### `old_embeddings_mean`

Occurrences: 6

Context: ....weight, modifier_rank=None):                     old_embeddings_mean = torch.mean(model_embed.weight.data[:-10, :], ax...

[View in documentation](test_modeling_moshi.py_docs.md)

### `original_config`

Occurrences: 2

Context: ...ddings is set to `False`")          (             original_config,             inputs_dict,         ) = self.model_...

[View in documentation](test_modeling_moshi.py_docs.md)

### `output_attentions`

Occurrences: 3

Context: ...f, name, dtype, padding_side, use_attention_mask, output_attentions, enable_kernels     ):         if use_attention_m...

[View in documentation](test_modeling_moshi.py_docs.md)

### `output_ids_generate`

Occurrences: 3

Context: ...rch_device)             model.eval()              output_ids_generate = model.generate(                 do_sample=False...

[View in documentation](test_modeling_moshi.py_docs.md)

### `outputs_from_audio_codes`

Occurrences: 3

Context: ...m_quantizers=model.num_codebooks)[0]              outputs_from_audio_codes = model.generate(                 input_ids, max_...

[View in documentation](test_modeling_moshi.py_docs.md)

### `outputs_from_audio_values`

Occurrences: 3

Context: ...odes=moshi_audio_codes             )              outputs_from_audio_values = model.generate(                 input_ids, max_...

[View in documentation](test_modeling_moshi.py_docs.md)

### `outputs_from_none`

Occurrences: 3

Context: ...onditional_inputs=False             )             outputs_from_none = model.generate(max_new_tokens=5)              s...

[View in documentation](test_modeling_moshi.py_docs.md)

### `outputs_from_unconditional`

Occurrences: 3

Context: ...sults from unconditional or no inputs             outputs_from_unconditional = model.generate(                 **model.get_unc...

[View in documentation](test_modeling_moshi.py_docs.md)

### `pad_size`

Occurrences: 2

Context: ..._codes = inputs_dict["user_audio_codes"]          pad_size = (input_ids.shape[0], 32)         padding = (   ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `pad_to_multiple`

Occurrences: 1

Context: ...   # Check that resizing a model to a multiple of pad_to_multiple leads to a model of exactly that size            ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 5

Context: ...el.resize_token_embeddings(model_vocab_size + 10, pad_to_multiple_of=1)             new_model_vocab_size = model.confi...

[View in documentation](test_modeling_moshi.py_docs.md)

### `pad_token_id`

Occurrences: 13

Context: ...0.1,         max_position_embeddings=100,         pad_token_id=25,         num_codebooks=4,         audio_encode...

[View in documentation](test_modeling_moshi.py_docs.md)

### `padded_custom_inputs`

Occurrences: 3

Context: ...es, "user_audio_codes": user_audio_codes}         padded_custom_inputs = {             "moshi_audio_codes": padded_moshi...

[View in documentation](test_modeling_moshi.py_docs.md)

### `padded_moshi_audio_codes`

Occurrences: 2

Context: ...      * config.audio_vocab_size         )         padded_moshi_audio_codes = torch.cat((padding, moshi_audio_codes), dim=2) ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `padded_user_audio_codes`

Occurrences: 2

Context: ....cat((padding, moshi_audio_codes), dim=2)         padded_user_audio_codes = torch.cat((padding, user_audio_codes), dim=2)  ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `padding_side`

Occurrences: 2

Context: ...atches_sdpa_inference(         self, name, dtype, padding_side, use_attention_mask, output_attentions, enable_ke...

[View in documentation](test_modeling_moshi.py_docs.md)

### `parameterized`

Occurrences: 4

Context: ...est from datasets import Audio, load_dataset from parameterized import parameterized  from transformers import ( ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `parent_parameterized_test`

Occurrences: 2

Context: ...f.skipTest("Test is failing, fix me :) ")         parent_parameterized_test = getattr(ModelTesterMixin, self._testMethodName)...

[View in documentation](test_modeling_moshi.py_docs.md)

### `past`

Occurrences: 1

Context: ...    )      @unittest.skip(reason="Continuing from past key values is not straightforward as we're dealin...

[View in documentation](test_modeling_moshi.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...() else ()      test_resize_embeddings = True     pipeline_model_mapping = (         {             "feature-extraction": M...

[View in documentation](test_modeling_moshi.py_docs.md)

### `place_dict_on_device`

Occurrences: 1

Context: ..., 3, 32), kwargs_depth_decoder={}         )   def place_dict_on_device(dict_to_place, device):     for key in dict_to_pl...

[View in documentation](test_modeling_moshi.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 4

Context: ...ttn_implementation = attn_implementation      def prepare_config_and_inputs(self, batch_size=None):         batch_size = self...

[View in documentation](test_modeling_moshi.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 6

Context: ...ntation,         )         return config      def prepare_config_and_inputs_for_common(self, batch_size=None):         config, inputs_di...

[View in documentation](test_modeling_moshi.py_docs.md)

### `prepare_config_and_inputs_for_generate`

Occurrences: 4

Context: ..., input_ids, attention_mask, inputs_dict      def prepare_config_and_inputs_for_generate(self, batch_size=2):         config, filtered_inp...

[View in documentation](test_modeling_moshi.py_docs.md)

### `pytest`

Occurrences: 6

Context: ...import cached_property  import numpy as np import pytest from datasets import Audio, load_dataset from par...

[View in documentation](test_modeling_moshi.py_docs.md)

### `remove_invalid_values`

Occurrences: 1

Context: ...sample=False, max_new_tokens=self.max_new_tokens, remove_invalid_values=True             )             print(output_ids_g...

[View in documentation](test_modeling_moshi.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...mport (     is_flaky,     is_torch_available,     require_torch,     require_torch_fp16,     slow,     torch_devi...

[View in documentation](test_modeling_moshi.py_docs.md)

### `res_eager`

Occurrences: 3

Context: ...t a large cache works as expected                 res_eager = model_eager.generate(                     **inp...

[View in documentation](test_modeling_moshi.py_docs.md)

### `res_sdpa`

Occurrences: 3

Context: ..._sample=False,                 )                  res_sdpa = model_sdpa.generate(                     **inpu...

[View in documentation](test_modeling_moshi.py_docs.md)

### `resize_token_embeddings`

Occurrences: 10

Context: ...s and clone theme             model_embed = model.resize_token_embeddings(model_vocab_size)             cloned_embeddings =...

[View in documentation](test_modeling_moshi.py_docs.md)

### `return_audio_codes`

Occurrences: 7

Context: ...rn_audio_waveforms"] = False         inputs_dict["return_audio_codes"] = False         inputs_dict["concat_uncondition...

[View in documentation](test_modeling_moshi.py_docs.md)

### `return_audio_waveforms`

Occurrences: 2

Context: ...nd codes are well generated.         inputs_dict["return_audio_waveforms"] = False         inputs_dict["return_audio_codes...

[View in documentation](test_modeling_moshi.py_docs.md)

### `return_labels`

Occurrences: 4

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = super()._prepare_fo...

[View in documentation](test_modeling_moshi.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...= self.feature_extractor(self._load_datasample(), return_tensors="pt").to(             device=torch_device, dtype=...

[View in documentation](test_modeling_moshi.py_docs.md)

### `rms_norm_eps`

Occurrences: 10

Context: ...ediate_size=4,         hidden_act="silu",         rms_norm_eps=0.001,         ffn_dim=32,         hidden_dropout...

[View in documentation](test_modeling_moshi.py_docs.md)

### `sampling_rate`

Occurrences: 8

Context: ...e_heads=2,         mimi_sliding_window=3,         sampling_rate=800,     ):         self.parent = parent         ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                  model_sdpa = model_c...

[View in documentation](test_modeling_moshi.py_docs.md)

### `seq_length`

Occurrences: 12

Context: ...,  # need batch_size != num_hidden_layers         seq_length=7,         is_training=True,         vocab_size=9...

[View in documentation](test_modeling_moshi.py_docs.md)

### `setUp`

Occurrences: 2

Context: ..._torch_available()         else {}     )      def setUp(self):         self.model_tester = MoshiDecoderTe...

[View in documentation](test_modeling_moshi.py_docs.md)

### `sliding_window`

Occurrences: 2

Context: ...ads": self.mimi_num_key_value_heads,             "sliding_window": self.mimi_sliding_window,             "codebook...

[View in documentation](test_modeling_moshi.py_docs.md)

### `some_expected_audio_tokens`

Occurrences: 8

Context: ...orch.float16, device_map="auto"         )         some_expected_audio_tokens = [[1049, 127], [1700, 243], [1626, 457], [546, 2...

[View in documentation](test_modeling_moshi.py_docs.md)

### `speech_sample`

Occurrences: 2

Context: ...    # automatic decoding with librispeech         speech_sample = dataset.sort("id")[0]["audio"]["array"]        ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `target_dimension`

Occurrences: 3

Context: ...leads to a model of exactly that size             target_dimension = 128             model_embed = model.resize_toke...

[View in documentation](test_modeling_moshi.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...r the PyTorch Moshi model."""  import copy import tempfile import unittest from functools import cached_prop...

[View in documentation](test_modeling_moshi.py_docs.md)

### `test_beam_search_generate_dict_outputs_use_cache`

Occurrences: 1

Context: ...owCache in custom generation loop."     )     def test_beam_search_generate_dict_outputs_use_cache(self):         pass      @parameterized.expand(TE...

[View in documentation](test_modeling_moshi.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `test_cpu_offload`

Occurrences: 2

Context: ...t versions of this model. Skip for now.")     def test_cpu_offload(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_moshi.py_docs.md)

### `test_disk_offload_bin`

Occurrences: 2

Context: ...t versions of this model. Skip for now.")     def test_disk_offload_bin(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_moshi.py_docs.md)

### `test_disk_offload_safetensors`

Occurrences: 2

Context: ...t versions of this model. Skip for now.")     def test_disk_offload_safetensors(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_moshi.py_docs.md)

### `test_eager_matches_sdpa_generate`

Occurrences: 2

Context: ... @unittest.skip(reason="Unimplemented. Relies on `test_eager_matches_sdpa_generate` to check correctness.")     def test_eager_match...

[View in documentation](test_modeling_moshi.py_docs.md)

### `test_eager_matches_sdpa_inference`

Occurrences: 2

Context: ..._MATCHES_SDPA_INFERENCE_PARAMETERIZATION)     def test_eager_matches_sdpa_inference(         self, name, dtype, padding_side, use_att...

[View in documentation](test_modeling_moshi.py_docs.md)

### `test_generate_continue_from_inputs_embeds`

Occurrences: 2

Context: ...hi requiring multiple input modalities.")     def test_generate_continue_from_inputs_embeds(self):         pass      @is_flaky(max_attempts=5...

[View in documentation](test_modeling_moshi.py_docs.md)

### `test_generate_continue_from_past_key_values`

Occurrences: 1

Context: ...tforward as we're dealing with 3 inputs")     def test_generate_continue_from_past_key_values(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `test_generate_depth_decoder_kwargs`

Occurrences: 1

Context: ...io_values.audio_sequences)             )      def test_generate_depth_decoder_kwargs(self):         # test sampling and beam search   ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `test_generate_from_input_values`

Occurrences: 1

Context: ..._use_reentrant_false(self):         pass      def test_generate_from_input_values(self):         for model_class in self.all_genera...

[View in documentation](test_modeling_moshi.py_docs.md)

### `test_generate_from_unconditional`

Occurrences: 1

Context: ... depth_decoder_num_beams=5             )      def test_generate_from_unconditional(self):         # test sampling and beam search   ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `test_generate_without_input_ids`

Occurrences: 1

Context: ...dio_sequences)      @pytest.mark.generate     def test_generate_without_input_ids(self):         config, _, _, _ = self._get_input_...

[View in documentation](test_modeling_moshi.py_docs.md)

### `test_greedy_generate_dict_outputs_use_cache`

Occurrences: 1

Context: ...owCache in custom generation loop."     )     def test_greedy_generate_dict_outputs_use_cache(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `test_left_padding_compatibility`

Occurrences: 2

Context: ...:         pass      @pytest.mark.generate     def test_left_padding_compatibility(self):         # Overwrite -- Moshi needs to prep...

[View in documentation](test_modeling_moshi.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     TEST_EAGER_MATCHES_SDPA_INFERENCE_PA...

[View in documentation](test_modeling_moshi.py_docs.md)

### `test_moshika_conditional_greedy`

Occurrences: 1

Context: ...]         return speech_sample      @slow     def test_moshika_conditional_greedy(self):         model = MoshiForConditionalGenerat...

[View in documentation](test_modeling_moshi.py_docs.md)

### `test_moshika_greedy_unconditional_fp16`

Occurrences: 1

Context: ...ist())      @slow     @require_torch_fp16     def test_moshika_greedy_unconditional_fp16(self):         model = MoshiForConditionalGenerat...

[View in documentation](test_modeling_moshi.py_docs.md)

### `test_moshiko_greedy_unconditional_fp16`

Occurrences: 1

Context: ...ist())      @slow     @require_torch_fp16     def test_moshiko_greedy_unconditional_fp16(self):         model = MoshiForConditionalGenerat...

[View in documentation](test_modeling_moshi.py_docs.md)

### `test_moshiko_greedy_unconditional_fp16_eager`

Occurrences: 1

Context: ...udio_codes[0, :, -1].tolist())      @slow     def test_moshiko_greedy_unconditional_fp16_eager(self):         model = MoshiForConditionalGenerat...

[View in documentation](test_modeling_moshi.py_docs.md)

### `test_moshiko_greedy_unconditional_fp32`

Occurrences: 1

Context: ...udio_codes[0, :, :2].tolist())      @slow     def test_moshiko_greedy_unconditional_fp32(self):         model = MoshiForConditionalGenerat...

[View in documentation](test_modeling_moshi.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...xin,     floats_tensor,     ids_tensor, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_deepspeed_avai...

[View in documentation](test_modeling_moshi.py_docs.md)

### `test_prepare_inputs_for_generation_kwargs_forwards`

Occurrences: 2

Context: ...` in generate() before preparing inputs")     def test_prepare_inputs_for_generation_kwargs_forwards(self):         # If in the future `model.generate...

[View in documentation](test_modeling_moshi.py_docs.md)

### `test_resize_embeddings`

Occurrences: 4

Context: ...ForCausalLM) if is_torch_available() else ()      test_resize_embeddings = True     pipeline_model_mapping = (         {  ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `test_resize_tokens_embeddings`

Occurrences: 2

Context: ... from tests.test_modeling_common.ModelTesterMixin.test_resize_tokens_embeddings     def test_resize_tokens_embeddings(self):     ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `test_save_load`

Occurrences: 4

Context: ...s=5, description="flaky on some models.")     def test_save_load(self):         super().test_save_load()   class M...

[View in documentation](test_modeling_moshi.py_docs.md)

### `test_sdpa_can_compile_dynamic`

Occurrences: 2

Context: ...yet")     @pytest.mark.torch_compile_test     def test_sdpa_can_compile_dynamic(self):         pass      def _get_input_ids_and_c...

[View in documentation](test_modeling_moshi.py_docs.md)

### `test_sdpa_can_dispatch_on_flash`

Occurrences: 1

Context: ...t yet supported because in Moshi models")     def test_sdpa_can_dispatch_on_flash(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_moshi.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...on="The audio encoder has no gradients.")     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_moshi.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...on="The audio encoder has no gradients.")     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_moshi.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...on="The audio encoder has no gradients.")     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      def test_generate_from_i...

[View in documentation](test_modeling_moshi.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_moshi.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...  is_deepspeed_zero3_enabled, ) from transformers.testing_utils import (     is_flaky,     is_torch_available,   ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `tests.test_modeling_common.ModelTesterMixin.test_resize_tokens_embeddings`

Occurrences: 1

Context: ...arent_parameterized_test(self)      # Copied from tests.test_modeling_common.ModelTesterMixin.test_resize_tokens_embeddings     def test_resize_tokens_embeddings(self):     ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `text_labels`

Occurrences: 1

Context: ...       if return_labels:             inputs_dict["text_labels"] = torch.zeros(                 (self.model_test...

[View in documentation](test_modeling_moshi.py_docs.md)

### `tie_word_embeddings`

Occurrences: 2

Context: ...      rms_norm_eps=self.rms_norm_eps,             tie_word_embeddings=False,             pad_token_id=self.pad_token_id...

[View in documentation](test_modeling_moshi.py_docs.md)

### `tokenizer`

Occurrences: 2

Context: ...("kmhf/hf-moshiko")      @cached_property     def tokenizer(self):         return AutoTokenizer.from_pretrain...

[View in documentation](test_modeling_moshi.py_docs.md)

### `torch`

Occurrences: 34

Context: ...rt deepspeed  if is_torch_available():     import torch      from transformers import (         AutoFeatu...

[View in documentation](test_modeling_moshi.py_docs.md)

### `torch_compile_test`

Occurrences: 2

Context: ...ve support dynamic compile yet")     @pytest.mark.torch_compile_test     def test_sdpa_can_compile_dynamic(self):     ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `torch_device`

Occurrences: 19

Context: ...uire_torch,     require_torch_fp16,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_moshi.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...set from parameterized import parameterized  from transformers import (     MoshiConfig,     PreTrainedConfig, )...

[View in documentation](test_modeling_moshi.py_docs.md)

### `transformers.integrations.deepspeed`

Occurrences: 1

Context: ...t (     MoshiConfig,     PreTrainedConfig, ) from transformers.integrations.deepspeed import (     is_deepspeed_available,     is_deeps...

[View in documentation](test_modeling_moshi.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...available,     is_deepspeed_zero3_enabled, ) from transformers.testing_utils import (     is_flaky,     is_torch_available,   ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `type_model_embed_post_resize`

Occurrences: 4

Context: ...ost resizing is same as type of input             type_model_embed_post_resize = type(model_embed)             self.assertEqual(...

[View in documentation](test_modeling_moshi.py_docs.md)

### `type_model_embed_pre_resize`

Occurrences: 3

Context: ...resize = model.get_input_embeddings()             type_model_embed_pre_resize = type(model_embed_pre_resize)              if se...

[View in documentation](test_modeling_moshi.py_docs.md)

### `unconditional`

Occurrences: 1

Context: ...         )              # check same results from unconditional or no inputs             outputs_from_uncondition...

[View in documentation](test_modeling_moshi.py_docs.md)

### `unittest`

Occurrences: 23

Context: ...shi model."""  import copy import tempfile import unittest from functools import cached_property  import num...

[View in documentation](test_modeling_moshi.py_docs.md)

### `unpadded_custom_inputs`

Occurrences: 3

Context: ... test to be valid -- we need to pass both         unpadded_custom_inputs = {"moshi_audio_codes": moshi_audio_codes, "user_...

[View in documentation](test_modeling_moshi.py_docs.md)

### `upsample_groups`

Occurrences: 1

Context: ...ector_quantization_hidden_dimension,             "upsample_groups": self.mimi_upsample_groups,             "num_hid...

[View in documentation](test_modeling_moshi.py_docs.md)

### `upsampling_ratios`

Occurrences: 1

Context: ...ers": self.mimi_num_residual_layers,             "upsampling_ratios": self.mimi_upsampling_ratios,             "codeb...

[View in documentation](test_modeling_moshi.py_docs.md)

### `use_attention_mask`

Occurrences: 4

Context: ...ference(         self, name, dtype, padding_side, use_attention_mask, output_attentions, enable_kernels     ):        ...

[View in documentation](test_modeling_moshi.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...debook_dim": self.mimi_codebook_dim,             "use_cache": False,             "sampling_rate": self.sampli...

[View in documentation](test_modeling_moshi.py_docs.md)

### `user_audio_codes`

Occurrences: 17

Context: ...elf.seq_length], self.mimi_codebook_size)         user_audio_codes = ids_tensor([batch_size, self.num_codebooks, sel...

[View in documentation](test_modeling_moshi.py_docs.md)

### `user_input_values`

Occurrences: 4

Context: ...oder_config.frame_rate             )              user_input_values = floats_tensor((input_ids.shape[0], 1, input_val...

[View in documentation](test_modeling_moshi.py_docs.md)

### `vector_quantization_hidden_dimension`

Occurrences: 1

Context: ...book_size": self.mimi_codebook_size,             "vector_quantization_hidden_dimension": self.mimi_vector_quantization_hidden_dimension,...

[View in documentation](test_modeling_moshi.py_docs.md)

### `vocab_size`

Occurrences: 23

Context: ...  seq_length=7,         is_training=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_moshi.py_docs.md)

