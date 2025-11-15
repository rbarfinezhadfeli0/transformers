# Keywords: test_modeling_gemma3n.py

**File**: `tests/models/gemma3n/test_modeling_gemma3n.py`
**Keywords extracted**: 315

---

## Keyword Index

### `AssertionError`

Occurrences: 6

Context: ...riginal_sin_short)         with self.assertRaises(AssertionError):             torch.testing.assert_close(ntk_cos_...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...ansformers import (     AutoModelForCausalLM,     AutoProcessor,     AutoTokenizer,     Gemma3nAudioConfig,     G...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `AutoTokenizer`

Occurrences: 4

Context: ...     AutoModelForCausalLM,     AutoProcessor,     AutoTokenizer,     Gemma3nAudioConfig,     Gemma3nAudioFeatureE...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ...attn_2_available  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester from ...generation.test_util...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `ConfigTester`

Occurrences: 3

Context: ..._outputs from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     TEST_EA...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `Gemma3nAudioModelTest`

Occurrences: 1

Context: ...est.skip("Skipped for now!") @require_torch class Gemma3nAudioModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `Gemma3nAudioModelTester`

Occurrences: 2

Context: ...a3nModel,         Gemma3nTextModel,     )   class Gemma3nAudioModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `Gemma3nIntegrationTest`

Occurrences: 1

Context: ...quire_torch_accelerator @require_read_token class Gemma3nIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `Gemma3nTextModelTest`

Occurrences: 1

Context: ...lf.is_decoder = is_decoder   @require_torch class Gemma3nTextModelTest(CausalLMModelTest, unittest.TestCase):     model_...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `Gemma3nTextModelTester`

Occurrences: 3

Context: ...cted_encoder_mask_slice.to(torch_device))   class Gemma3nTextModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `Gemma3nVision2TextModelTest`

Occurrences: 1

Context: ...est.skip("Skipped for now!") @require_torch class Gemma3nVision2TextModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `Gemma3nVision2TextModelTester`

Occurrences: 2

Context: ...t_close(yarn_sin_long, original_sin_long)   class Gemma3nVision2TextModelTester:     text_config = {"activation_sparsity_pattern"...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `GenerationConfig`

Occurrences: 1

Context: ..._generation_beyond_sliding_window`, but passing a GenerationConfig. Regression test for #36684 --         ensures `c...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...MModelTester from ...generation.test_utils import GenerationTesterMixin, has_similar_generate_outputs from ...test_config...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `ModelOutput`

Occurrences: 1

Context: ...ittest.skip("Audio encoder returns a tuple, not a ModelOutput object, skipping equivalence test.")     def test...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ...AGER_MATCHES_SDPA_INFERENCE_PARAMETERIZATION,     ModelTesterMixin,     _test_eager_matches_sdpa_inference,     floa...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `MultiheadAttention`

Occurrences: 1

Context: ...MP works but offload doesn't work when the SigLIP MultiheadAttention is offloaded     # TODO: One potential solution w...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `NumPy`

Occurrences: 1

Context: ...-computed golden values.         This ensures the NumPy-based audio preprocessing is correct and consiste...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...tions under the License. """Testing suite for the PyTorch Gemma3n model."""  import copy import inspect imp...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `QuantizedCache`

Occurrences: 1

Context: ...rate     @unittest.skip("Gemma3n does not support QuantizedCache as it performs cache manipulation in the forward ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `SiglipMultiheadAttentionPoolingHead`

Occurrences: 1

Context: ...would be to add to set preload_module_classes = ["SiglipMultiheadAttentionPoolingHead"]     # in the dispatch_model function     test_c...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `SiglipVisionModel`

Occurrences: 3

Context: ...rn": None},         )      @unittest.skip(reason="SiglipVisionModel (vision backbone) does not support standalone tra...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `StaticCache`

Occurrences: 4

Context: ...ma3nAudioFeatureExtractor,     Gemma3nConfig,     StaticCache,     is_torch_available, ) from transformers.test...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...nditionalGeneration(config)         with tempfile.TemporaryDirectory() as tmp_dir:             model.save_pretrained(t...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `TestCase`

Occurrences: 4

Context: ... Gemma3nAudioModelTest(ModelTesterMixin, unittest.TestCase):     all_model_classes = (Gemma3nAudioEncoder,) ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...l,     )   class Gemma3nAudioModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `_check_hidden_states_for_generate`

Occurrences: 1

Context: ...ue     model_split_percents = [0.5, 0.6]      def _check_hidden_states_for_generate(         self, batch_size, hidden_states, prompt_...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `activation_sparsity_pattern`

Occurrences: 2

Context: ...emma3nVision2TextModelTester:     text_config = {"activation_sparsity_pattern": None}     forced_config_args = ["text_config"] ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `add_generation_prompt`

Occurrences: 5

Context: ...rue,             return_tensors="pt",             add_generation_prompt=True,         ).to(torch_device)          output ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `all_generative_model_classes`

Occurrences: 3

Context: ...ache.         """         for model_class in self.all_generative_model_classes:             # Here, we should ideally not skip a...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...delTest(ModelTesterMixin, unittest.TestCase):     all_model_classes = (Gemma3nAudioEncoder,) if is_torch_available() ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `altup_num_inputs`

Occurrences: 4

Context: ...n_heads=2,         num_key_value_heads=2,         altup_num_inputs=2,         intermediate_size=21,         hidden_a...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `apply_chat_template`

Occurrences: 5

Context: ...to(torch_device)          inputs = self.processor.apply_chat_template(             self.messages,             tokenize=...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `assert_allclose`

Occurrences: 1

Context: ...expected_input_features_shape)         np.testing.assert_allclose(input_features[0, 0, :5], self.expected_input_fea...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `assert_array_equal`

Occurrences: 1

Context: ...hould become False at index 22         np.testing.assert_array_equal(input_features_mask[1, 21:26], self.expected_inpu...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `assert_close`

Occurrences: 18

Context: ...ected_encoder_output_shape)         torch.testing.assert_close(             encoder_output[0, 0, :5], self.expec...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...ze": 37,             "dropout": 0.1,             "attention_dropout": 0.1,             "initializer_range": 0.02,    ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...], config.text_config.vocab_size - 1) + 1         attention_mask = input_ids.ne(self.pad_token_id).to(torch_device...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `attn_implementation`

Occurrences: 4

Context: ...  def test_generation_beyond_sliding_window(self, attn_implementation: str):         """Test that we can correctly gene...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `audio_ds`

Occurrences: 2

Context: ...             ],             },         ]          audio_ds = load_dataset(             "etechgrid/28.5k_wavf...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `audio_encoder_config`

Occurrences: 2

Context: ...fig = self.get_feature_extractor_config()         audio_encoder_config = self.get_audio_encoder_config()          np.ran...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `audio_file_path`

Occurrences: 2

Context: ...dataset/103-1240-0000.wav"         )         self.audio_file_path = audio_ds["train"][0]["audio"].metadata.path    ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `audio_inputs`

Occurrences: 6

Context: ...tureExtractor(**feature_extractor_config)         audio_inputs = feature_extractor(raw_speech, return_tensors="p...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `audio_mel`

Occurrences: 2

Context: ...torch.bool)          inputs_dict = {             "audio_mel": input_features,             "audio_mel_mask": i...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `audio_mel_mask`

Occurrences: 1

Context: ...        "audio_mel": input_features,             "audio_mel_mask": input_features_mask,         }         return a...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `base_model`

Occurrences: 2

Context: ...# named location of the RoPE layer class.         base_model = self.model_tester.base_model_class(config)     ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `base_model_class`

Occurrences: 2

Context: ...odelTester):     if is_torch_available():         base_model_class = Gemma3nTextModel         causal_lm_class = Gemm...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `batch_decode`

Occurrences: 8

Context: ...ample=False)         output_text = self.processor.batch_decode(output, skip_special_tokens=True)         EXPECTE...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `batch_size`

Occurrences: 15

Context: ...f __init__(         self,         parent,         batch_size=2,         num_channels=32,  # feature_size / inp...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `boi_token_index`

Occurrences: 5

Context: ...per_image=2,         image_token_index=1,         boi_token_index=2,         eoi_token_index=3,         seq_length=...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...   num_choices=4,         pad_token_id=0,         bos_token_id=1,         eos_token_id=2,         is_decoder=Fal...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `cache_implementation`

Occurrences: 3

Context: ...max_new_tokens": max_new_tokens,                 "cache_implementation": "static",                 "return_dict_in_gener...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `cache_shape`

Occurrences: 4

Context: ...w_tokens + inputs_embeds.shape[1] - 1             cache_shape = [batch_size, num_key_value_heads, max_length, h...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `causal_lm_class`

Occurrences: 1

Context: ...      base_model_class = Gemma3nTextModel         causal_lm_class = Gemma3nForCausalLM      def __init__(         s...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...s.utils import is_flash_attn_2_available  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester fro...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `conf_attention_chunk_size`

Occurrences: 1

Context: ...             conf_conv_kernel_size=3,             conf_attention_chunk_size=4,             conf_attention_context_left=5,    ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `conf_attention_context_left`

Occurrences: 1

Context: ...         conf_attention_chunk_size=4,             conf_attention_context_left=5,         )      def prepare_config_and_inputs_f...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `conf_conv_kernel_size`

Occurrences: 1

Context: ...      sscp_conv_channel_size=(16, 8),             conf_conv_kernel_size=3,             conf_attention_chunk_size=4,      ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `conf_num_attention_heads`

Occurrences: 1

Context: ...channels,             hidden_size=32,             conf_num_attention_heads=4,             conf_num_hidden_layers=2,         ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `conf_num_hidden_layers`

Occurrences: 1

Context: ...          conf_num_attention_heads=4,             conf_num_hidden_layers=2,             sscp_conv_channel_size=(16, 8),   ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...)         self.config_tester = ConfigTester(self, config_class=Gemma3nAudioConfig, hidden_size=37)         torch...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...ster = Gemma3nAudioModelTester(self)         self.config_tester = ConfigTester(self, config_class=Gemma3nAudioCon...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `data_files`

Occurrences: 1

Context: ...   "etechgrid/28.5k_wavfiles_dataset", "default", data_files="wav_dataset/103-1240-0000.wav"         )        ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `datasets`

Occurrences: 5

Context: ...t unittest  import numpy as np import pytest from datasets import load_dataset from parameterized import par...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `device_map`

Occurrences: 7

Context: ...ined(             model_id, dtype=torch.bfloat16, device_map=torch_device         )          messages = [     ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `dispatch_model`

Occurrences: 1

Context: ...iglipMultiheadAttentionPoolingHead"]     # in the dispatch_model function     test_cpu_offload = False     test_di...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `do_sample`

Occurrences: 8

Context: ...put = model.generate(**inputs, max_new_tokens=30, do_sample=False)         output_text = self.processor.batch...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `dynamic_cache_generation`

Occurrences: 2

Context: ...ar to the case with dynamic cache                 dynamic_cache_generation = model.generate(**generation_kwargs, **inputs_di...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `embeds_length`

Occurrences: 1

Context: ... get `max_length - 1` in shape, not `max_length - embeds_length`.             # -1 because the last generated tok...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `enable_kernels`

Occurrences: 2

Context: ...ttention_mask,         output_attentions,         enable_kernels,     ):         "We need to relax a bit the `atol...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `encoder_mask`

Occurrences: 3

Context: ...with torch.no_grad():             encoder_output, encoder_mask = model(**inputs_dict)          # Check output en...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `encoder_output`

Occurrences: 3

Context: ...eval()          with torch.no_grad():             encoder_output, encoder_mask = model(**inputs_dict)          # C...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `encoder_seq_length`

Occurrences: 1

Context: ...e_size = vision_config["image_size"]         self.encoder_seq_length = seq_length         self.use_cache = use_cache  ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `eoi_token_index`

Occurrences: 5

Context: ...token_index=1,         boi_token_index=2,         eoi_token_index=3,         seq_length=25,         is_training=Tru...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `eos_token_id`

Occurrences: 5

Context: ...  pad_token_id=0,         bos_token_id=1,         eos_token_id=2,         is_decoder=False,     ):         self....

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `expected_encoder_mask_shape`

Occurrences: 2

Context: ...59, 0.6459, 0.6305, 2.2902, 0.9683])         self.expected_encoder_mask_shape = (2, 3)         self.expected_encoder_mask_slice...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `expected_encoder_mask_slice`

Occurrences: 2

Context: ...expected_encoder_mask_shape = (2, 3)         self.expected_encoder_mask_slice = torch.tensor([False, False, True])          # P...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `expected_encoder_output_shape`

Occurrences: 2

Context: ...ay([True, True, True, True, False])          self.expected_encoder_output_shape = (2, 3, 32)         self.expected_encoder_output...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `expected_encoder_output_slice`

Occurrences: 2

Context: ...ed_encoder_output_shape = (2, 3, 32)         self.expected_encoder_output_slice = torch.tensor([-0.4159, 0.6459, 0.6305, 2.2902, ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `expected_input_features_mask_shape`

Occurrences: 2

Context: ..., -4.916284, -4.378989, -3.7622747])         self.expected_input_features_mask_shape = (2, 48)         self.expected_input_features_ma...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `expected_input_features_mask_slice`

Occurrences: 2

Context: ..._input_features_mask_shape = (2, 48)         self.expected_input_features_mask_slice = np.array([True, True, True, True, False])      ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `expected_input_features_shape`

Occurrences: 2

Context: ...om.seed(0) and torch.manual_seed(0).         self.expected_input_features_shape = (2, 48, 32)         self.expected_input_feature...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `expected_input_features_slice`

Occurrences: 2

Context: ...d_input_features_shape = (2, 48, 32)         self.expected_input_features_slice = np.array([-5.733152, -5.337127, -4.916284, -4.3...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...th = prompt_length + generated_length             expected_shape = (config.altup_num_inputs, batch_size, model_inp...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `feature_extractor`

Occurrences: 4

Context: ...aw_speech = [raw_speech_1, raw_speech_2]          feature_extractor = Gemma3nAudioFeatureExtractor(**feature_extracto...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `feature_extractor_config`

Occurrences: 2

Context: ...   # Prepare inputs for the audio encoder         feature_extractor_config = self.get_feature_extractor_config()         aud...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `feature_size`

Occurrences: 2

Context: ...        batch_size=2,         num_channels=32,  # feature_size / input_feat_size         sampling_rate=16_000,  ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ...ixin,     _test_eager_matches_sdpa_inference,     floats_tensor,     ids_tensor, )   if is_torch_available():    ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `for_causal_lm`

Occurrences: 2

Context: ...       model.save_pretrained(tmp_dir)             for_causal_lm = AutoModelForCausalLM.from_pretrained(tmp_dir)  ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `forced_config_args`

Occurrences: 1

Context: ...onfig = {"activation_sparsity_pattern": None}     forced_config_args = ["text_config"]      def __init__(         self...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `frame_length_ms`

Occurrences: 1

Context: ...      "return_attention_mask": True,             "frame_length_ms": 32.0,             "hop_length_ms": 10.0,       ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `from`

Occurrences: 14

Context: ...import unittest  import numpy as np import pytest from datasets import load_dataset from parameterized i...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `from_pretrained`

Occurrences: 14

Context: ...n config, i.e. that         `AutoModelForCausalLM.from_pretrained` pulls the text config before loading the model  ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `full_attention`

Occurrences: 6

Context: ...nt to override         layer_types=[             "full_attention",             "sliding_attention",             "f...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `gc_collect`

Occurrences: 2

Context: ...dio"].metadata.path         cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(to...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `gelu_pytorch_tanh`

Occurrences: 1

Context: ... intermediate_size=21,         hidden_activation="gelu_pytorch_tanh",         max_position_embeddings=512,         ty...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `generated_length`

Occurrences: 3

Context: ...ponding to the         # new token(s)         for generated_length, iter_hidden_states in enumerate(hidden_states): ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `generation_config`

Occurrences: 2

Context: ... at eos and go until max-length             model.generation_config.eos_token_id = model.config.get_text_config().eos...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `generation_kwargs`

Occurrences: 5

Context: ...g.get_text_config().eos_token_id = -1             generation_kwargs = {                 "max_new_tokens": max_new_tok...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `get_audio_encoder_config`

Occurrences: 2

Context: ...,  # Important for determinism         }      def get_audio_encoder_config(self):         return Gemma3nAudioConfig(        ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `get_config`

Occurrences: 4

Context: ...arent)         self.text_config = self.llm_tester.get_config()         self.vision_config = vision_config     ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `get_expectation`

Occurrences: 5

Context: ...s blue with a few white clouds. The'],         }).get_expectation()  # fmt: skip         self.assertEqual(output_te...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `get_feature_extractor_config`

Occurrences: 3

Context: ...h         self.is_training = is_training      def get_feature_extractor_config(self):         return {             "feature_size...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ..._hidden_layers              inputs_embeds = model.get_input_embeddings()(input_ids)             outputs = model.generate...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `get_text_config`

Occurrences: 4

Context: ...del.generation_config.eos_token_id = model.config.get_text_config().eos_token_id = -1             generation_kwargs...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `global_rotary_emb`

Occurrences: 1

Context: ...   "rotary_emb",  # most common case             "global_rotary_emb",             "local_rotary_emb",         ]      ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `has_similar_generate_outputs`

Occurrences: 2

Context: ...neration.test_utils import GenerationTesterMixin, has_similar_generate_outputs from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `head_dim`

Occurrences: 7

Context: ...    self.eos_token_id = eos_token_id         self.head_dim = self.hidden_size // self.num_attention_heads   ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `hidden_activation`

Occurrences: 3

Context: ...m_inputs=2,         intermediate_size=21,         hidden_activation="gelu_pytorch_tanh",         max_position_embeddi...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `hidden_size`

Occurrences: 13

Context: ...   input_feat_size=self.num_channels,             hidden_size=32,             conf_num_attention_heads=4,      ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `hidden_size_per_layer_input`

Occurrences: 3

Context: ...r_layer_input=99,         hidden_size=16,         hidden_size_per_layer_input=16,         num_hidden_layers=4,  # override to c...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `hidden_states`

Occurrences: 6

Context: ...en_states_for_generate(         self, batch_size, hidden_states, prompt_length, output_length, config, use_cache=...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `hop_length_ms`

Occurrences: 1

Context: ...            "frame_length_ms": 32.0,             "hop_length_ms": 10.0,             "dither": 0.0,  # Important f...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...er_matches_sdpa_inference,     floats_tensor,     ids_tensor, )   if is_torch_available():     import torch   ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `image_size`

Occurrences: 5

Context: ...ig={             "use_labels": True,             "image_size": 20,             "patch_size": 5,             "n...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `image_token_index`

Occurrences: 9

Context: ...   parent,         mm_tokens_per_image=2,         image_token_index=1,         boi_token_index=2,         eoi_token_i...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `input_feat_size`

Occurrences: 2

Context: ...ize=2,         num_channels=32,  # feature_size / input_feat_size         sampling_rate=16_000,         raw_audio_l...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `input_features`

Occurrences: 7

Context: ...tractor(raw_speech, return_tensors="pt")          input_features = audio_inputs["input_features"]         # The en...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `input_features_mask`

Occurrences: 7

Context: ...rue for valid tokens). We must invert it.         input_features_mask = ~audio_inputs["input_features_mask"].to(torch.b...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `input_ids`

Occurrences: 16

Context: ...port `inputs_embeds` in generation")              input_ids = inputs_dict.pop("input_ids")              model...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `input_len`

Occurrences: 2

Context: ...   ).to(torch_device, dtype=model.dtype)          input_len = inputs["input_ids"].shape[-1]          output =...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `input_size`

Occurrences: 6

Context: ...ure prefill is larger than sliding window         input_size = inputs.input_ids.shape[-1]         self.assertT...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `input_text`

Occurrences: 4

Context: ...     model_id = "google/gemma-3n-E2B-it"          input_text = [             "This is a nice place. " * 800 + ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `inputs_dict`

Occurrences: 15

Context: ...ts["input_features_mask"].to(torch.bool)          inputs_dict = {             "audio_mel": input_features,     ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `inputs_embeds`

Occurrences: 7

Context: ..."         Test that StaticCache can generate from inputs_embeds and calculates max_cache_length         correctly...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...the PyTorch Gemma3n model."""  import copy import inspect import tempfile import unittest  import numpy as ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...alue_heads=2,         altup_num_inputs=2,         intermediate_size=21,         hidden_activation="gelu_pytorch_tanh"...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `inv_freq`

Occurrences: 1

Context: ... increase         # with scaling_factor (or that `inv_freq` decreases)         rope_params = {"rope_type": "...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `is_decoder`

Occurrences: 5

Context: ...  bos_token_id=1,         eos_token_id=2,         is_decoder=False,     ):         self._verify_and_infer_mode...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `is_encoder_decoder`

Occurrences: 2

Context: ..._and_inputs_for_generate()              if config.is_encoder_decoder:                 self.skipTest(reason="This model...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `is_flash_attn_2_available`

Occurrences: 2

Context: ...   torch_device, ) from transformers.utils import is_flash_attn_2_available  from ...causal_lm_tester import CausalLMModelTes...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `is_floating_point`

Occurrences: 1

Context: ...o(dtype) if isinstance(v, torch.Tensor) and torch.is_floating_point(v) else v                     for k, v in inputs_...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `is_generative`

Occurrences: 1

Context: ...able() else ()      test_missing_keys = False     is_generative = False     _is_stateful = True     main_input_na...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `is_torch_available`

Occurrences: 6

Context: ...xtractor,     Gemma3nConfig,     StaticCache,     is_torch_available, ) from transformers.testing_utils import (     E...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `is_training`

Occurrences: 10

Context: ...e=16_000,         raw_audio_length=8_000,         is_training=True,     ):         self.parent = parent        ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `iter_hidden_states`

Occurrences: 5

Context: ...    self.assertListEqual(             [isinstance(iter_hidden_states, tuple) for iter_hidden_states in hidden_states],...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `layer_hidden_states`

Occurrences: 2

Context: ...           self.assertListEqual(                 [layer_hidden_states.shape for layer_hidden_states in iter_hidden_stat...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `layer_type`

Occurrences: 8

Context: ..._sin_short = original_rope(x, position_ids_short, layer_type="sliding_attention")         original_cos_long, o...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `layer_types`

Occurrences: 3

Context: ...shared_layers=2,  # important to override         layer_types=[             "full_attention",             "slid...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `linear_cos_long`

Occurrences: 3

Context: ...ds_short, layer_type="sliding_attention")         linear_cos_long, linear_sin_long = linear_scaling_rope(x, positio...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `linear_cos_short`

Occurrences: 2

Context: ...ope_class(config=config).to(torch_device)         linear_cos_short, linear_sin_short = linear_scaling_rope(x, positi...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `linear_scaling_rope`

Occurrences: 3

Context: ...pe_params, "full_attention": rope_params}         linear_scaling_rope = rope_class(config=config).to(torch_device)     ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `linear_sin_long`

Occurrences: 3

Context: ...ype="sliding_attention")         linear_cos_long, linear_sin_long = linear_scaling_rope(x, position_ids_long, layer...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `linear_sin_short`

Occurrences: 2

Context: ...onfig).to(torch_device)         linear_cos_short, linear_sin_short = linear_scaling_rope(x, position_ids_short, laye...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `llm_tester`

Occurrences: 2

Context: ...lf.eoi_token_index = eoi_token_index         self.llm_tester = Gemma3nTextModelTester(self.parent)         sel...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...rt numpy as np import pytest from datasets import load_dataset from parameterized import parameterized  from tra...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `local_rotary_emb`

Occurrences: 1

Context: ...ase             "global_rotary_emb",             "local_rotary_emb",         ]         for name, module in base_mode...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `long_input_length`

Occurrences: 3

Context: ...ctor = 10         short_input_length = 10         long_input_length = int(config.max_position_embeddings * 1.5)      ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `main_input`

Occurrences: 2

Context: ...et_config_for_less_flaky_test(config)             main_input = inputs_dict[model_class.main_input_name]       ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `main_input_name`

Occurrences: 2

Context: ...is_generative = False     _is_stateful = True     main_input_name = "audio_mel"      def setUp(self):         self....

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `manual_seed`

Occurrences: 2

Context: ...Gemma3nAudioConfig, hidden_size=37)         torch.manual_seed(0)          # The following values are golden out...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `max_cache_len`

Occurrences: 2

Context: ...es must match the expected shapes                 max_cache_len = seq_length + max_new_tokens - 1  # cache len = ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `max_cache_length`

Occurrences: 1

Context: ...he can generate from inputs_embeds and calculates max_cache_length         correctly in `generate()`. We force the m...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `max_length`

Occurrences: 4

Context: ...rgs, **inputs_dict)              # we should get `max_length - 1` in shape, not `max_length - embeds_length`. ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `max_new_tokens`

Occurrences: 16

Context: ...      batch_size = input_ids.shape[0]             max_new_tokens = 10              # here we force to not stop at ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...   hidden_activation="gelu_pytorch_tanh",         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `mm_tokens_per_image`

Occurrences: 5

Context: ...f __init__(         self,         parent,         mm_tokens_per_image=2,         image_token_index=1,         boi_token...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `model_class`

Occurrences: 7

Context: ...x when slicing the cache.         """         for model_class in self.all_generative_model_classes:            ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `model_id`

Occurrences: 19

Context: ...=True)      def test_model_4b_bf16(self):         model_id = "Google/gemma-3n-E4B-it"          model = Gemma...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `model_input_length`

Occurrences: 3

Context: ...e_cache and generated_length > 0:                 model_input_length = 1             else:                 model_input...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `model_split_percents`

Occurrences: 2

Context: ...emma3nTextModelTester     _is_stateful = True     model_split_percents = [0.5, 0.6]      def _check_hidden_states_for_ge...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `model_tester`

Occurrences: 10

Context: ... = "audio_mel"      def setUp(self):         self.model_tester = Gemma3nAudioModelTester(self)         self.conf...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = Gemma3nTextModelTester     _is_stateful = True ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `named_modules`

Occurrences: 2

Context: ...oPE layer class from the base model class. Uses `.named_modules()` to avoid hardcoding the         # named locati...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `new_position`

Occurrences: 4

Context: ..._sin_long[:, :short_input_length, :])         for new_position in range(0, long_input_length, scaling_factor):  ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...nfig).to(torch_device).eval()          with torch.no_grad():             encoder_output, encoder_mask = mod...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `ntk_cos_long`

Occurrences: 2

Context: ...ds_short, layer_type="sliding_attention")         ntk_cos_long, ntk_sin_long = ntk_scaling_rope(x, position_ids_...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `ntk_cos_short`

Occurrences: 2

Context: ...ope_class(config=config).to(torch_device)         ntk_cos_short, ntk_sin_short = ntk_scaling_rope(x, position_ids...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `ntk_scaling_rope`

Occurrences: 4

Context: ...pe_params, "full_attention": rope_params}         ntk_scaling_rope = rope_class(config=config).to(torch_device)     ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `ntk_sin_long`

Occurrences: 2

Context: ...r_type="sliding_attention")         ntk_cos_long, ntk_sin_long = ntk_scaling_rope(x, position_ids_long, layer_ty...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `ntk_sin_short`

Occurrences: 2

Context: ...g=config).to(torch_device)         ntk_cos_short, ntk_sin_short = ntk_scaling_rope(x, position_ids_short, layer_t...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `num_attention_heads`

Occurrences: 11

Context: ...rly we want to test sharing on both types         num_attention_heads=2,         num_key_value_heads=2,         altup_n...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `num_channels`

Occurrences: 9

Context: ...lf,         parent,         batch_size=2,         num_channels=32,  # feature_size / input_feat_size         sam...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `num_choices`

Occurrences: 3

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         pad_token_id=0,         bos_token_id=1...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `num_hidden_layers`

Occurrences: 12

Context: ...,         hidden_size_per_layer_input=16,         num_hidden_layers=4,  # override to correctly test sharing cache pa...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `num_key_value_heads`

Occurrences: 12

Context: ...both types         num_attention_heads=2,         num_key_value_heads=2,         altup_num_inputs=2,         intermedia...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `num_kv_shared_layers`

Occurrences: 5

Context: ...e to correctly test sharing cache pattern         num_kv_shared_layers=2,  # important to override         layer_types=[...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `num_labels`

Occurrences: 3

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         pad_token_id=0,...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...t inspect import tempfile import unittest  import numpy as np import pytest from datasets import load_dat...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `original_cos_long`

Occurrences: 5

Context: ...ds_short, layer_type="sliding_attention")         original_cos_long, original_sin_long = original_rope(x, position_id...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `original_cos_short`

Occurrences: 4

Context: ...ope_class(config=config).to(torch_device)         original_cos_short, original_sin_short = original_rope(x, position_i...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `original_position`

Occurrences: 3

Context: ..., long_input_length, scaling_factor):             original_position = int(new_position // scaling_factor)            ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `original_rope`

Occurrences: 4

Context: ...pe_params, "full_attention": rope_params}         original_rope = rope_class(config=config).to(torch_device)     ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `original_sin_long`

Occurrences: 5

Context: ...e="sliding_attention")         original_cos_long, original_sin_long = original_rope(x, position_ids_long, layer_type=...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `original_sin_short`

Occurrences: 4

Context: ...fig).to(torch_device)         original_cos_short, original_sin_short = original_rope(x, position_ids_short, layer_type...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `output_attentions`

Occurrences: 2

Context: ...padding_side,         use_attention_mask,         output_attentions,         enable_kernels,     ):         "We need ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ...(output_length - prompt_length))          # When `output_hidden_states=True`, each iteration of generate appends the hid...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `output_length`

Occurrences: 2

Context: ...  self, batch_size, hidden_states, prompt_length, output_length, config, use_cache=False     ):         "Gemma3n ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `output_scores`

Occurrences: 1

Context: ... to return `past_key_values`                     "output_scores": True,                     "use_cache": True,   ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `output_text`

Occurrences: 16

Context: ...puts, max_new_tokens=30, do_sample=False)         output_text = self.processor.batch_decode(output, skip_specia...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 1

Context: ...(             self.raw_speech, padding="longest", pad_to_multiple_of=128, return_tensors="np"         )          input...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `pad_token_id`

Occurrences: 7

Context: ...     num_labels=3,         num_choices=4,         pad_token_id=0,         bos_token_id=1,         eos_token_id=2...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `padding_side`

Occurrences: 4

Context: ...       self,         name,         dtype,         padding_side,         use_attention_mask,         output_atten...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `padding_value`

Occurrences: 1

Context: ..."sampling_rate": self.sampling_rate,             "padding_value": 0.0,             "return_attention_mask": True,...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `parameterized`

Occurrences: 4

Context: ...ort pytest from datasets import load_dataset from parameterized import parameterized  from transformers import ( ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `past_key_values`

Occurrences: 8

Context: ...n_dict_in_generate": True,  # Required to return `past_key_values`             }              text_config = model.c...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ... True,             "image_size": 20,             "patch_size": 5,             "num_channels": 3,             "...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `pixel_values`

Occurrences: 6

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor(             [                 se...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `pos_emb`

Occurrences: 1

Context: ...        possible_rope_attributes = [             "pos_emb",             "rotary_emb",  # most common case  ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `position_ids_long`

Occurrences: 7

Context: ...s_short = position_ids_short.unsqueeze(0)         position_ids_long = torch.arange(long_input_length, dtype=torch.lon...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `position_ids_short`

Occurrences: 7

Context: ...clusively to get the dtype and the device         position_ids_short = torch.arange(short_input_length, dtype=torch.lo...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `possible_rope_attributes`

Occurrences: 2

Context: ...elf.model_tester.base_model_class(config)         possible_rope_attributes = [             "pos_emb",             "rotary_em...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `potential_name`

Occurrences: 2

Context: ...in base_model.named_modules():             if any(potential_name in name for potential_name in possible_rope_attri...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `preload_module_classes`

Occurrences: 1

Context: ...DO: One potential solution would be to add to set preload_module_classes = ["SiglipMultiheadAttentionPoolingHead"]     # i...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ...mage=self.mm_tokens_per_image,         )      def prepare_config_and_inputs(self):         pixel_values = floats_tensor(     ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ...conf_attention_context_left=5,         )      def prepare_config_and_inputs_for_common(self):         # Prepare inputs for the audio enc...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `prepare_config_and_inputs_for_generate`

Occurrences: 2

Context: ... format")              config, inputs_dict = self.prepare_config_and_inputs_for_generate()              if config.is_encoder_decoder:     ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 1

Context: ...if "inputs_embeds" not in inspect.signature(model.prepare_inputs_for_generation).parameters:                 self.skipTest(reason...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `prompt_length`

Occurrences: 3

Context: ...enerate(         self, batch_size, hidden_states, prompt_length, output_length, config, use_cache=False     ):   ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `pytest`

Occurrences: 4

Context: ...mpfile import unittest  import numpy as np import pytest from datasets import load_dataset from parameteri...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `raw_audio_length`

Occurrences: 7

Context: ...t_feat_size         sampling_rate=16_000,         raw_audio_length=8_000,         is_training=True,     ):         s...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `raw_speech`

Occurrences: 4

Context: ...raw_audio_length // 2).astype(np.float32)         raw_speech = [raw_speech_1, raw_speech_2]          feature_e...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `require_deterministic_for_xpu`

Occurrences: 3

Context: ...utils import (     Expectations,     cleanup,     require_deterministic_for_xpu,     require_read_token,     require_torch,     r...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `require_read_token`

Occurrences: 2

Context: ...  cleanup,     require_deterministic_for_xpu,     require_read_token,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...eterministic_for_xpu,     require_read_token,     require_torch,     require_torch_accelerator,     set_config_fo...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...u,     require_read_token,     require_torch,     require_torch_accelerator,     set_config_for_less_flaky_test,     set_mode...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `resize_embeddings`

Occurrences: 1

Context: ...       # `image_token_index` is set to 0 to pass "resize_embeddings" test, do not modify         self.mm_tokens_per_i...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ...e,             "padding_value": 0.0,             "return_attention_mask": True,             "frame_length_ms": 32.0,     ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `return_dict`

Occurrences: 5

Context: ....messages,             tokenize=True,             return_dict=True,             return_tensors="pt",           ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `return_dict_in_generate`

Occurrences: 2

Context: ...cache_implementation": "static",                 "return_dict_in_generate": True,  # Required to return `past_key_values`  ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `return_tensors`

Occurrences: 10

Context: ...     audio_inputs = feature_extractor(raw_speech, return_tensors="pt")          input_features = audio_inputs["inp...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `rope_class`

Occurrences: 5

Context: ...ame in possible_rope_attributes):                 rope_class = type(module)                 break          sca...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `rope_parameters`

Occurrences: 4

Context: ..."default", "rope_theta": 10_000.0}         config.rope_parameters = {"sliding_attention": rope_params, "full_attent...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `rope_params`

Occurrences: 12

Context: ...(0)          # Sanity check original RoPE         rope_params = {"rope_type": "default", "rope_theta": 10_000.0...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `rope_theta`

Occurrences: 4

Context: ...E         rope_params = {"rope_type": "default", "rope_theta": 10_000.0}         config.rope_parameters = {"sl...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...anity check original RoPE         rope_params = {"rope_type": "default", "rope_theta": 10_000.0}         conf...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ...ttributes = [             "pos_emb",             "rotary_emb",  # most common case             "global_rotary_...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `sampling_rate`

Occurrences: 5

Context: ...els=32,  # feature_size / input_feat_size         sampling_rate=16_000,         raw_audio_length=8_000,         i...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...emporaryDirectory() as tmp_dir:             model.save_pretrained(tmp_dir)             for_causal_lm = AutoModelFor...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `scaling_factor`

Occurrences: 8

Context: ...ass = type(module)                 break          scaling_factor = 10         short_input_length = 10         long...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `seq_length`

Occurrences: 11

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `setUp`

Occurrences: 3

Context: ...= True     main_input_name = "audio_mel"      def setUp(self):         self.model_tester = Gemma3nAudioMo...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `set_config_for_less_flaky_test`

Occurrences: 2

Context: ...require_torch,     require_torch_accelerator,     set_config_for_less_flaky_test,     set_model_for_less_flaky_test,     slow,    ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `set_model_for_less_flaky_test`

Occurrences: 2

Context: ...elerator,     set_config_for_less_flaky_test,     set_model_for_less_flaky_test,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `short_input_length`

Occurrences: 8

Context: ...       break          scaling_factor = 10         short_input_length = 10         long_input_length = int(config.max_p...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `skip_special_tokens`

Occurrences: 6

Context: ...output_text = self.processor.batch_decode(output, skip_special_tokens=True)         EXPECTED_TEXTS = Expectations({    ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `sliding_attention`

Occurrences: 14

Context: ...ypes=[             "full_attention",             "sliding_attention",             "full_attention",             "slid...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `sliding_attention_inv_freq`

Occurrences: 2

Context: ...   self.assertTrue(             (ntk_scaling_rope.sliding_attention_inv_freq <= original_rope.sliding_attention_inv_freq).all(...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `sliding_window`

Occurrences: 2

Context: ...tTrue(input_size > model.config.get_text_config().sliding_window)          out = model.generate(**inputs, max_new_...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `sscp_conv_channel_size`

Occurrences: 1

Context: ...            conf_num_hidden_layers=2,             sscp_conv_channel_size=(16, 8),             conf_conv_kernel_size=3,    ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `static_cache_generation`

Occurrences: 5

Context: ..._cache": True,                 }                  static_cache_generation = model.generate(                     **generatio...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...ma3n model."""  import copy import inspect import tempfile import unittest  import numpy as np import pytest...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...coder does not support attention output")     def test_attention_outputs(self):         pass      @unittest.skip("Audio en...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `test_audio_encoder`

Occurrences: 1

Context: ...self.expected_input_features_mask_slice)      def test_audio_encoder(self):         """         Tests the audio encode...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `test_automodelforcausallm`

Occurrences: 1

Context: ...ee_with_position_ids(self):         pass      def test_automodelforcausallm(self):         """         Regression test for #3...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `test_batching_equivalence`

Occurrences: 1

Context: ...to test with the generic batching test.")     def test_batching_equivalence(self):         pass      def test_feature_extract...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...TesterMixin, has_similar_generate_outputs from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `test_cpu_offload`

Occurrences: 1

Context: ...ngHead"]     # in the dispatch_model function     test_cpu_offload = False     test_disk_offload_safetensors = False...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `test_disk_offload_bin`

Occurrences: 1

Context: ...lse     test_disk_offload_safetensors = False     test_disk_offload_bin = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `test_disk_offload_safetensors`

Occurrences: 1

Context: ...h_model function     test_cpu_offload = False     test_disk_offload_safetensors = False     test_disk_offload_bin = False      de...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `test_eager_matches_sdpa_inference`

Occurrences: 1

Context: ..._MATCHES_SDPA_INFERENCE_PARAMETERIZATION)     def test_eager_matches_sdpa_inference(         self,         name,         dtype,      ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `test_eager_padding_matches_padding_free_with_position_ids`

Occurrences: 2

Context: ...ry norm which doesn't work with packing")     def test_eager_padding_matches_padding_free_with_position_ids(self):         pass      @unittest.skip("Gemma3n ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `test_feature_extractor`

Occurrences: 1

Context: ...batching_equivalence(self):         pass      def test_feature_extractor(self):         """         Tests the feature extr...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `test_flash_attn_2_fp32_ln`

Occurrences: 1

Context: ...3n only support fp16 and bf16 data type")     def test_flash_attn_2_fp32_ln(self):         pass      @pytest.mark.generate   ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `test_flex_attention_with_grads`

Occurrences: 1

Context: ...t/test attn in VLMs. TODO @raushan"     )     def test_flex_attention_with_grads(self):         pass      @unittest.skip("Gemma3n ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `test_generate_from_inputs_embeds_with_static_cache`

Occurrences: 1

Context: ...:         pass      @pytest.mark.generate     def test_generate_from_inputs_embeds_with_static_cache(self):         """         Test that StaticCache ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `test_generate_with_quant_cache`

Occurrences: 1

Context: ... cache manipulation in the forward pass")     def test_generate_with_quant_cache(self):         pass      @unittest.skip("Gemma3n ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `test_generate_with_static_cache`

Occurrences: 1

Context: ..., cache_shape)      @pytest.mark.generate     def test_generate_with_static_cache(self):         """         Tests that generating ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `test_generation_beyond_sliding_window`

Occurrences: 2

Context: ...",), ("eager",), ("flash_attention_2",)])     def test_generation_beyond_sliding_window(self, attn_implementation: str):         """Test ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `test_generation_beyond_sliding_window_with_generation_config`

Occurrences: 1

Context: ...IONS)      @require_deterministic_for_xpu     def test_generation_beyond_sliding_window_with_generation_config(self):         """Same as `test_generation_beyond...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...er does not support hidden state output")     def test_hidden_states_output(self):         pass      @unittest.skip("Audio en...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `test_missing_keys`

Occurrences: 2

Context: ...dioEncoder,) if is_torch_available() else ()      test_missing_keys = False     is_generative = False     _is_statefu...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `test_model_1b_text_only`

Occurrences: 1

Context: ...odel with the 3n class is not supported")     def test_model_1b_text_only(self):         model_id = "google/gemma-3-1b-it" ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `test_model_4b_batch`

Occurrences: 1

Context: ...assertEqual(output_text, EXPECTED_TEXTS)      def test_model_4b_batch(self):         model_id = "Google/gemma-3n-E4B-it...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `test_model_4b_bf16`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def test_model_4b_bf16(self):         model_id = "Google/gemma-3n-E4B-it...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `test_model_4b_image`

Occurrences: 1

Context: ...assertEqual(output_text, EXPECTED_TEXTS)      def test_model_4b_image(self):         model_id = "Google/gemma-3n-E4B-it...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `test_model_4b_multiimage`

Occurrences: 1

Context: ...EXTS)      @require_deterministic_for_xpu     def test_model_4b_multiimage(self):         model_id = "Google/gemma-3n-E4B-it...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ... not have a concept of token embeddings")     def test_model_get_set_embeddings(self):         pass      @unittest.skip("Audio en...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `test_model_outputs_equivalence`

Occurrences: 1

Context: ...tput object, skipping equivalence test.")     def test_model_outputs_equivalence(self):         pass      @unittest.skip("Audio en...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `test_model_rope_scaling_frequencies`

Occurrences: 1

Context: ...he_generation, static_cache_generation))      def test_model_rope_scaling_frequencies(self):         """Tests the frequency properties ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `test_model_with_audio`

Occurrences: 1

Context: ...assertEqual(output_text, EXPECTED_TEXTS)      def test_model_with_audio(self):         """         Tests the full model p...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     TEST_EAGER_MATCHES_SDPA_INFERENCE_PA...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `test_resize_tokens_embeddings`

Occurrences: 1

Context: ... not have a concept of token embeddings")     def test_resize_tokens_embeddings(self):         pass      @unittest.skip("This mod...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ... gradients on hidden states/attentions.")     def test_retain_grad_hidden_states_attentions(self):         pass      @unittest.skip("Audio en...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `test_sdpa_padding_matches_padding_free_with_position_ids`

Occurrences: 2

Context: ...ry norm which doesn't work with packing")     def test_sdpa_padding_matches_padding_free_with_position_ids(self):         pass      @unittest.skip("Gemma3n ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...e) does not support standalone training")     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...e) does not support standalone training")     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...e) does not support standalone training")     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...ModelTest, CausalLMModelTester from ...generation.test_utils import GenerationTesterMixin, has_similar_generat...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ache,     is_torch_available, ) from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `text_config`

Occurrences: 32

Context: ...turn `past_key_values`             }              text_config = model.config.get_text_config()             head...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `tmp_dir`

Occurrences: 3

Context: ...ig)         with tempfile.TemporaryDirectory() as tmp_dir:             model.save_pretrained(tmp_dir)      ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `token_type_ids`

Occurrences: 4

Context: ...ut_ids[:, :1] = config.image_token_index          token_type_ids = torch.zeros_like(input_ids)         token_type_...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `torch`

Occurrences: 68

Context: ...s_tensor, )   if is_torch_available():     import torch      from transformers import (         Gemma3nAu...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `torch_device`

Occurrences: 32

Context: ...     set_model_for_less_flaky_test,     slow,     torch_device, ) from transformers.utils import is_flash_attn_2...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...set from parameterized import parameterized  from transformers import (     AutoModelForCausalLM,     AutoProces...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...,     StaticCache,     is_torch_available, ) from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...ss_flaky_test,     slow,     torch_device, ) from transformers.utils import is_flash_attn_2_available  from ...causal_...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `type_sequence_label_size`

Occurrences: 3

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `type_vocab_size`

Occurrences: 3

Context: ...nh",         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `unittest`

Occurrences: 25

Context: ...import copy import inspect import tempfile import unittest  import numpy as np import pytest from datasets i...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `use_attention_mask`

Occurrences: 2

Context: ...ame,         dtype,         padding_side,         use_attention_mask,         output_attentions,         enable_kernel...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `use_cache`

Occurrences: 7

Context: ...den_states, prompt_length, output_length, config, use_cache=False     ):         "Gemma3n has special hidden ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `use_input_mask`

Occurrences: 3

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_token_type_ids=False,         u...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...k=True,         use_token_type_ids=False,         use_labels=True,         vocab_size=99,         vocab_size_p...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `use_token_type_ids`

Occurrences: 3

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=False,         use_labels=True,         vocab_siz...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `vision_config`

Occurrences: 10

Context: ... seq_length=25,         is_training=True,         vision_config={             "use_labels": True,             "im...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ..._type_ids=False,         use_labels=True,         vocab_size=99,         vocab_size_per_layer_input=99,       ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `vocab_size_per_layer_input`

Occurrences: 3

Context: ...  use_labels=True,         vocab_size=99,         vocab_size_per_layer_input=99,         hidden_size=16,         hidden_size_p...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `wav_dataset`

Occurrences: 1

Context: ...d/28.5k_wavfiles_dataset", "default", data_files="wav_dataset/103-1240-0000.wav"         )         self.audio_f...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `yarn_cos_long`

Occurrences: 3

Context: ...ds_short, layer_type="sliding_attention")         yarn_cos_long, yarn_sin_long = yarn_scaling_rope(x, position_id...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `yarn_cos_short`

Occurrences: 3

Context: ...ope_class(config=config).to(torch_device)         yarn_cos_short, yarn_sin_short = yarn_scaling_rope(x, position_i...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `yarn_scaling_rope`

Occurrences: 3

Context: ...pe_params, "full_attention": rope_params}         yarn_scaling_rope = rope_class(config=config).to(torch_device)     ...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `yarn_sin_long`

Occurrences: 3

Context: ..._type="sliding_attention")         yarn_cos_long, yarn_sin_long = yarn_scaling_rope(x, position_ids_long, layer_t...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `yarn_sin_short`

Occurrences: 3

Context: ...=config).to(torch_device)         yarn_cos_short, yarn_sin_short = yarn_scaling_rope(x, position_ids_short, layer_...

[View in documentation](test_modeling_gemma3n.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...image_token_index          token_type_ids = torch.zeros_like(input_ids)         token_type_ids[input_ids == co...

[View in documentation](test_modeling_gemma3n.py_docs.md)

