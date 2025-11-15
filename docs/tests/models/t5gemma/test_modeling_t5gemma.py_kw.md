# Keywords: test_modeling_t5gemma.py

**File**: `tests/models/t5gemma/test_modeling_t5gemma.py`
**Keywords extracted**: 274

---

## Keyword Index

### `ConfigTester`

Occurrences: 3

Context: ..._outputs from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `GemmaModelTest`

Occurrences: 5

Context: ...# Based on tests.models.gemma.test_modeling_gemma.GemmaModelTest.test_Gemma_sequence_classification_model with Gem...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 3

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin, has_similar_generate_outputs from ...test_config...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 Google Inc. HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `ModelTesterMixin`

Occurrences: 8

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     i...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch T5Gemma model."""  import copy import inspect imp...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `T5GemmaConfig`

Occurrences: 5

Context: ...from pytest import mark  from transformers import T5GemmaConfig, T5GemmaModuleConfig, is_torch_available from tra...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `T5GemmaEncoderOnlyModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class T5GemmaEncoderOnlyModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `T5GemmaEncoderOnlyModelTester`

Occurrences: 2

Context: ...n_mask, max_new_tokens=2, use_cache=True)   class T5GemmaEncoderOnlyModelTester:     config_class = T5GemmaConfig     module_conf...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `T5GemmaModelTest`

Occurrences: 1

Context: ...snan(output).any().item())   @require_torch class T5GemmaModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `T5GemmaModelTester`

Occurrences: 3

Context: ...assification,         T5GemmaModel,     )   class T5GemmaModelTester:     config_class = T5GemmaConfig     module_conf...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `TestAsymmetricT5Gemma`

Occurrences: 1

Context: ...tricT5 # Adapted for T5Gemma @require_torch class TestAsymmetricT5Gemma(unittest.TestCase):     def build_model_and_check...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...on_class = T5GemmaForTokenClassification      def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `added_hidden_states`

Occurrences: 4

Context: ...ster, "num_hidden_states_types"):                 added_hidden_states = self.model_tester.num_hidden_states_types      ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `all_generative_model_classes`

Occurrences: 2

Context: ...s `generate` call         for model_class in self.all_generative_model_classes:             if model_class == self.model_tester....

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `all_model_classes`

Occurrences: 7

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             T5GemmaModel,          ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `assert_close`

Occurrences: 3

Context: ...ager.hidden_states[-1]              torch.testing.assert_close(states_sdpa, states_eager, atol=1e-5, rtol=1e-5) ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...ion cannot use dropout             config.encoder.attention_dropout = 0             config.decoder.attention_dropout ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `attention_mask`

Occurrences: 65

Context: ..._input_ids[:, 0] = self.pad_token_id + 1          attention_mask = None         decoder_attention_mask = None     ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 12

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `attn_implementation`

Occurrences: 2

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `attn_mask`

Occurrences: 9

Context: ..._device)          # create attention mask         attn_mask = torch.ones(input_ids.shape, dtype=torch.long, d...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `batch_size`

Occurrences: 44

Context: ...f __init__(         self,         parent,         batch_size=13,         is_training=True,         use_attenti...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `bos_token_id`

Occurrences: 16

Context: ...  eos_token_id=1,         pad_token_id=0,         bos_token_id=2,     ):         self.parent = parent         se...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `build_model_and_check_forward_pass`

Occurrences: 3

Context: ...TestAsymmetricT5Gemma(unittest.TestCase):     def build_model_and_check_forward_pass(self, **kwargs):         tester = T5GemmaModelTes...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `causal_lm_class`

Occurrences: 4

Context: ...ble():         model_class = T5GemmaModel         causal_lm_class = T5GemmaForConditionalGeneration         sequenc...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             if...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `check_prepare_lm_labels_via_shift_left`

Occurrences: 2

Context: ...ache), config.decoder.num_hidden_layers)      def check_prepare_lm_labels_via_shift_left(         self,         config,         input_ids,...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `chunk_length`

Occurrences: 10

Context: ...tester, "key_length", encoder_seq_length)         chunk_length = getattr(self.model_tester, "chunk_length", None...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `config_and_inputs`

Occurrences: 35

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `config_class`

Occurrences: 7

Context: ...GemmaModel,     )   class T5GemmaModelTester:     config_class = T5GemmaConfig     module_config_class = T5Gemma...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `config_tester`

Occurrences: 6

Context: ...el_tester = T5GemmaModelTester(self)         self.config_tester = ConfigTester(             self,             con...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `copy`

Occurrences: 4

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `correct_outlen`

Occurrences: 4

Context: ...      if self.is_encoder_decoder:                 correct_outlen = 5                  # loss is at first position ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `create_and_check_decoder_model_attention_mask_past`

Occurrences: 3

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_decoder_model_attention_mask_past(         self,         config,         input_ids,...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `create_and_check_decoder_model_past`

Occurrences: 2

Context: ....assertEqual(outputs["loss"].size(), ())      def create_and_check_decoder_model_past(         self,         config,         input_ids,...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `create_and_check_decoder_model_past_large_inputs`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_decoder_model_past_large_inputs(         self,         config,         input_ids,...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `create_and_check_encoderonly_for_sequence_classification_head`

Occurrences: 2

Context: ....assertEqual(outputs["loss"].size(), ())      def create_and_check_encoderonly_for_sequence_classification_head(         self,         config,         input_ids,...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `create_and_check_encoderonly_for_token_classification_head`

Occurrences: 2

Context: ....assertEqual(outputs["loss"].size(), ())      def create_and_check_encoderonly_for_token_classification_head(         self,         config,         input_ids,...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `create_and_check_generate_with_past_key_values`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_generate_with_past_key_values(         self,         config,         input_ids,...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `create_and_check_model`

Occurrences: 5

Context: ...    }         return config, inputs_dict      def create_and_check_model(         self,         config,         input_ids,...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `create_and_check_model_fp16_forward`

Occurrences: 4

Context: ...ast_cache == output_without_past_cache))      def create_and_check_model_fp16_forward(         self,         config,         input_ids,...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `create_and_check_with_lm_head`

Occurrences: 2

Context: ...== labels_without_ignore_index[:, :-1]))      def create_and_check_with_lm_head(         self,         config,         input_ids,...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `create_and_check_with_sequence_classification_head`

Occurrences: 2

Context: ....assertEqual(outputs["loss"].size(), ())      def create_and_check_with_sequence_classification_head(         self,         config,         input_ids,...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `create_and_check_with_token_classification_head`

Occurrences: 2

Context: ...tFalse(torch.isnan(output).any().item())      def create_and_check_with_token_classification_head(         self,         config,         input_ids,...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `create_and_test_config_from_and_save_pretrained_composite`

Occurrences: 4

Context: ...False      def test_config(self):         # Skip `create_and_test_config_from_and_save_pretrained_composite` because the config has twice the same subconfig ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...         self.parent.assertEqual(len(decoder_past.cross_attention_cache), config.decoder.num_hidden_layers)      def chec...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `cross_attention_hidden_size`

Occurrences: 2

Context: ...rmediate_size=self.intermediate_size,             cross_attention_hidden_size=self.encoder_hidden_size,             hidden_act=...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `cross_attentions`

Occurrences: 5

Context: ...               # cross attentions                 cross_attentions = outputs.cross_attentions                 self.a...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `decoder_attention_mask`

Occurrences: 40

Context: ...ken_id + 1          attention_mask = None         decoder_attention_mask = None         if self.use_attention_mask:       ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `decoder_attentions`

Occurrences: 5

Context: ...             # decoder attentions                 decoder_attentions = outputs.decoder_attentions                 self...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `decoder_dummy_input`

Occurrences: 3

Context: ...ass.main_input_name].to(torch_device)             decoder_dummy_input = torch.ones_like(dummy_input)              model...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `decoder_embedding`

Occurrences: 2

Context: ...odel.get_encoder().get_input_embeddings()         decoder_embedding = model.get_decoder().get_input_embeddings()     ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `decoder_hidden_states`

Occurrences: 4

Context: ...tates=True)              if hasattr(states_sdpa, "decoder_hidden_states"):                 states_sdpa = states_sdpa.deco...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `decoder_input_ids`

Occurrences: 53

Context: ...elf.encoder_seq_length], self.vocab_size)         decoder_input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 4

Context: ... = wte(encoder_input_ids)                 inputs["decoder_inputs_embeds"] = wte(decoder_input_ids)              with torc...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `decoder_key_length`

Occurrences: 3

Context: ...el_tester, "encoder_seq_length", seq_len)         decoder_key_length = getattr(self.model_tester, "decoder_key_length"...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `decoder_output`

Occurrences: 2

Context: ...n_mask=decoder_attention_mask,         )          decoder_output = result.last_hidden_state         decoder_past =...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `decoder_past`

Occurrences: 4

Context: ...decoder_output = result.last_hidden_state         decoder_past = result.past_key_values         encoder_output =...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `decoder_seq_length`

Occurrences: 8

Context: ...tr(self.model_tester, "seq_length", None)         decoder_seq_length = getattr(self.model_tester, "decoder_seq_length"...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `decoder_start_token_id`

Occurrences: 1

Context: ...right(lm_labels)          # first token should be decoder_start_token_id         self.parent.assertTrue(torch.all(shifted_...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `do_sample`

Occurrences: 3

Context: ...        input_ids[:1], num_beams=2, max_length=5, do_sample=True, use_cache=False         )         torch.man...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `dummy_input`

Occurrences: 4

Context: ... model_class(config).to(torch_device)             dummy_input = inputs_dict[model_class.main_input_name].to(tor...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `dummy_inputs`

Occurrences: 6

Context: ... some do not specify their main input             dummy_inputs = {model.main_input_name: inputs_dict[model.main_...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `encoder_attentions`

Occurrences: 3

Context: ...t, model_class))             attentions = outputs.encoder_attentions if config.is_encoder_decoder else outputs.attenti...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `encoder_embedding`

Occurrences: 2

Context: ...f config.pad_token_id is not None else 1          encoder_embedding = model.get_encoder().get_input_embeddings()     ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `encoder_hidden_size`

Occurrences: 10

Context: ...er-specific         encoder_seq_length=7,         encoder_hidden_size=32,         encoder_num_hidden_layers=2,         ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `encoder_hidden_states`

Occurrences: 26

Context: ...ig).get_decoder().to(torch_device).eval()         encoder_hidden_states = torch.ones(             (self.batch_size, self....

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `encoder_input_ids`

Occurrences: 9

Context: ...ts["input_ids"]             else:                 encoder_input_ids = inputs["input_ids"]                 decoder_inp...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `encoder_intermediate_size`

Occurrences: 4

Context: ...4,         encoder_num_key_value_heads=2,         encoder_intermediate_size=37,         # common         hidden_act="gelu",  ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `encoder_key_length`

Occurrences: 6

Context: ..."decoder_key_length", decoder_seq_length)         encoder_key_length = getattr(self.model_tester, "key_length", encode...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 1

Context: ...t.past_key_values         encoder_output = result.encoder_last_hidden_state          self.parent.assertEqual(             enc...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `encoder_no_repeat_ngram_size`

Occurrences: 3

Context: ...y default on some models             # 5. ignore `encoder_no_repeat_ngram_size`, which is set by default in some encoder-decoder...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `encoder_num_attention_heads`

Occurrences: 6

Context: ...=32,         encoder_num_hidden_layers=2,         encoder_num_attention_heads=4,         encoder_num_key_value_heads=2,        ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `encoder_num_hidden_layers`

Occurrences: 6

Context: ...length=7,         encoder_hidden_size=32,         encoder_num_hidden_layers=2,         encoder_num_attention_heads=4,        ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `encoder_num_key_value_heads`

Occurrences: 4

Context: ...2,         encoder_num_attention_heads=4,         encoder_num_key_value_heads=2,         encoder_intermediate_size=37,         ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `encoder_output`

Occurrences: 4

Context: ...    decoder_past = result.past_key_values         encoder_output = result.encoder_last_hidden_state          self....

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `encoder_seq_length`

Occurrences: 22

Context: ...diate_size=37,         # encoder-specific         encoder_seq_length=7,         encoder_hidden_size=32,         encode...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `eos_token_id`

Occurrences: 13

Context: ...        scope=None,         # special ids         eos_token_id=1,         pad_token_id=0,         bos_token_id=2...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `expected_num_hidden_layers`

Occurrences: 1

Context: ...rs = getattr(                 self.model_tester, "expected_num_hidden_layers", self.model_tester.num_hidden_layers + 1        ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `expected_num_layers`

Occurrences: 3

Context: ...r_decoder else outputs.hidden_states              expected_num_layers = getattr(                 self.model_tester, "ex...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         if tokeni...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `feed_forward_proj`

Occurrences: 1

Context: ...     config = config_and_inputs[0]         config.feed_forward_proj = "gated-silu"         self.model_tester.create_a...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `first_caches_scores`

Occurrences: 2

Context: ...          value=1,                 )              first_caches_scores = outputs_cached.scores             outputs_cache...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `flash_attn_test`

Occurrences: 1

Context: ...quire_flash_attn     @require_torch_gpu     @mark.flash_attn_test     def test_generate_beyond_sliding_window_with_...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `flex_attention`

Occurrences: 4

Context: ...mmon()             config._attn_implementation = "flex_attention"             # Flex Attention cannot use dropout ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `forced_eos_token_id`

Occurrences: 2

Context: ...type_ids` for simplicity             # 4. ignore `forced_eos_token_id`, which requires further manipulation of the cont...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `full_cached_scores`

Occurrences: 2

Context: ... **generate_kwargs, max_new_tokens=1)             full_cached_scores = first_caches_scores + outputs_cached.scores    ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `generate_kwargs`

Occurrences: 4

Context: ...l doesn't return `past_key_values`")              generate_kwargs = {                 "pad_token_id": -1,          ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `get_config`

Occurrences: 4

Context: ...ad_token_id=self.pad_token_id,         )      def get_config(self, is_encoder_decoder=True):         return se...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `get_decoder`

Occurrences: 4

Context: ...:         model = self.model_class(config=config).get_decoder().to(torch_device).eval()         encoder_hidden_...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `get_decoder_config`

Occurrences: 2

Context: ...ad_token_id=self.pad_token_id,         )      def get_decoder_config(self):         return self.module_config_class(  ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `get_encoder`

Occurrences: 1

Context: ...ot None else 1          encoder_embedding = model.get_encoder().get_input_embeddings()         decoder_embeddin...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `get_encoder_config`

Occurrences: 4

Context: ...eads == self.encoder_num_attention_heads      def get_encoder_config(self):         return self.module_config_class(  ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `get_input_embeddings`

Occurrences: 3

Context: ...ecoder_input_ids", None)              wte = model.get_input_embeddings()             if not self.is_encoder_decoder:    ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `get_text_config`

Occurrences: 1

Context: ...s_for_common()              if not hasattr(config.get_text_config(), "use_cache"):                 self.skipTest(re...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `half_seq_length`

Occurrences: 3

Context: ..., dtype=torch.long, device=torch_device)          half_seq_length = input_ids.shape[-1] // 2         attn_mask[:, h...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...test_attention_outputs(self):         if not self.has_attentions:             self.skipTest(reason="Model does not...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `has_similar_generate_outputs`

Occurrences: 2

Context: ...neration.test_utils import GenerationTesterMixin, has_similar_generate_outputs from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `head_dim`

Occurrences: 18

Context: ...m_choices         self.scope = scope         self.head_dim = self.hidden_size // self.num_attention_heads   ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `hidden_act`

Occurrences: 12

Context: ...er_intermediate_size=37,         # common         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 12

Context: ...      # common         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `hidden_size`

Occurrences: 30

Context: ... # decoder-specific         seq_length=7,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `hidden_states`

Occurrences: 10

Context: ...  else:                 states_sdpa = states_sdpa.hidden_states[-1]                 states_eager = states_eager.h...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `ids_tensor`

Occurrences: 23

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `initializer_range`

Occurrences: 12

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `input_dict`

Occurrences: 9

Context: ...uence_classification_model(self):         config, input_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `input_ids`

Occurrences: 108

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.encoder_seq_l...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `input_ids_shared_prefix`

Occurrences: 2

Context: ...    input_ids,                 _,                 input_ids_shared_prefix,                 mask_shared_prefix,             ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `inputs.`

Occurrences: 4

Context: ...["input_ids"]                 decoder_input_ids = inputs.get("decoder_input_ids", encoder_input_ids)       ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `inputs_dict`

Occurrences: 33

Context: ...lm_labels,         ) = config_and_inputs          inputs_dict = {             "input_ids": input_ids,          ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `inputs_embeds`

Occurrences: 7

Context: ... self.is_encoder_decoder:                 inputs["inputs_embeds"] = wte(input_ids)             else:             ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...the PyTorch T5Gemma model."""  import copy import inspect import unittest  import pytest from parameterized...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `intermediate_size`

Occurrences: 11

Context: ...n_heads=4,         num_key_value_heads=2,         intermediate_size=37,         # encoder-specific         encoder_se...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `is_decoder`

Occurrences: 3

Context: ...type_vocab_size=self.type_vocab_size,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `is_encoder_decoder`

Occurrences: 45

Context: ...pad_token_id,         )      def get_config(self, is_encoder_decoder=True):         return self.config_class(         ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...odel_tester.num_hidden_layers,         )      def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `is_torch_available`

Occurrences: 8

Context: ...ormers import T5GemmaConfig, T5GemmaModuleConfig, is_torch_available from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `is_training`

Occurrences: 6

Context: ...f,         parent,         batch_size=13,         is_training=True,         use_attention_mask=True,         us...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `key_length`

Occurrences: 1

Context: ... encoder_key_length = getattr(self.model_tester, "key_length", encoder_seq_length)         chunk_length = geta...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `labels_without_ignore_index`

Occurrences: 2

Context: ...y one, with -100 replaced by pad_token_id         labels_without_ignore_index = lm_labels.masked_fill(lm_labels == -100, config...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `last_hidden_state`

Occurrences: 10

Context: ..._mask,         )          decoder_output = result.last_hidden_state         decoder_past = result.past_key_values    ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `lm_labels`

Occurrences: 23

Context: ...ch_size, self.seq_length], vocab_size=2)          lm_labels = None         if self.use_labels:             lm...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `logits_shared_prefix`

Occurrences: 3

Context: ...its.shape == torch.Size([3, 4, ...])              logits_shared_prefix = model(                 input_ids=input_ids[:1, ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `main_input_name`

Occurrences: 5

Context: ...            dummy_input = inputs_dict[model_class.main_input_name].to(torch_device)             decoder_dummy_input...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `manual_seed`

Occurrences: 2

Context: ...fig=config).to(torch_device).eval()         torch.manual_seed(0)         output_without_past_cache = model.gene...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `mark`

Occurrences: 3

Context: ...meterized import parameterized from pytest import mark  from transformers import T5GemmaConfig, T5GemmaM...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `mask_shared_prefix`

Occurrences: 2

Context: ...         input_ids_shared_prefix,                 mask_shared_prefix,                 _,             ) = self._get_cus...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...d         labels_without_ignore_index = lm_labels.masked_fill(lm_labels == -100, config.decoder.pad_token_id)  ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...generate(             input_ids[:1], num_beams=2, max_length=5, do_sample=True, use_cache=False         )     ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `max_new_tokens`

Occurrences: 4

Context: ...uts = model.generate(**inputs, **generate_kwargs, max_new_tokens=4)              # Let's generate again, but passi...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `max_position_embeddings`

Occurrences: 12

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `model`

Occurrences: 130

Context: ...License. """Testing suite for the PyTorch T5Gemma model."""  import copy import inspect import unittest  ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `model_class`

Occurrences: 51

Context: ...oduleConfig      if is_torch_available():         model_class = T5GemmaModel         causal_lm_class = T5GemmaF...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `model_forward_args`

Occurrences: 2

Context: ...el.to(torch_device)         model.eval()          model_forward_args = inspect.signature(model.forward).parameters    ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `model_name`

Occurrences: 4

Context: ...lass:                 continue             if any(model_name in model_class.__name__.lower() for model_name in...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `model_tester`

Occurrences: 121

Context: ...   # won't fix      def setUp(self):         self.model_tester = T5GemmaModelTester(self)         self.config_te...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `module_config_class`

Occurrences: 5

Context: ...ModelTester:     config_class = T5GemmaConfig     module_config_class = T5GemmaModuleConfig      if is_torch_available(...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `multi_label_classification`

Occurrences: 1

Context: ...fig.num_labels = 3         config.problem_type = "multi_label_classification"         input_ids = input_dict["input_ids"]     ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `new_attention_len`

Occurrences: 2

Context: ...es"] = outputs_cached.past_key_values             new_attention_len = outputs_cached.sequences.shape[-1]             ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_attention_mask = torch.cat([attention_mask, next_mask], dim=-1) ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `next_input_ids`

Occurrences: 9

Context: ...   # create hypothetical next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `next_mask`

Occurrences: 2

Context: ...((self.batch_size, 3), config.vocab_size)         next_mask = ids_tensor((self.batch_size, 3), vocab_size=2) ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `next_tokens`

Occurrences: 10

Context: ...l next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 1), config.vocab_s...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `no_grad`

Occurrences: 6

Context: ... = wte(decoder_input_ids)              with torch.no_grad():                 model(**inputs)[0]      @unitt...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `num_attention_heads`

Occurrences: 31

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         num_key_value_heads=2,         interme...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `num_beams`

Occurrences: 2

Context: ...ache = model.generate(             input_ids[:1], num_beams=2, max_length=5, do_sample=True, use_cache=False ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `num_choices`

Occurrences: 6

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,         # special ids     ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `num_hashes`

Occurrences: 2

Context: ...ength is not None and hasattr(self.model_tester, "num_hashes"):             encoder_seq_length = encoder_seq_l...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `num_hidden_layers`

Occurrences: 27

Context: ...    seq_length=7,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         num_key...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `num_hidden_states_types`

Occurrences: 2

Context: ...ass))              if hasattr(self.model_tester, "num_hidden_states_types"):                 added_hidden_states = self.mod...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `num_key_value_heads`

Occurrences: 15

Context: ..._layers=2,         num_attention_heads=4,         num_key_value_heads=2,         intermediate_size=37,         # encode...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `num_labels`

Occurrences: 20

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,    ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `ones_like`

Occurrences: 2

Context: ...h_device)             decoder_dummy_input = torch.ones_like(dummy_input)              model.config._attn_impl...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `out_embeds`

Occurrences: 2

Context: ...t_ids=decoder_input_ids, **inputs)[0]             out_embeds = model(inputs_embeds=inputs_embeds, decoder_inpu...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `out_ids`

Occurrences: 2

Context: ...ut_ids)         with torch.no_grad():             out_ids = model(input_ids=encoder_input_ids, decoder_inpu...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `out_last_tokens`

Occurrences: 2

Context: ...fix.shape == torch.Size([1, 6, ...])              out_last_tokens = logits[:, -1, :]  # last tokens in each batch l...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `out_len`

Occurrences: 3

Context: ...ncoder_key_length],                 )             out_len = len(outputs)              if self.is_encoder_de...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `out_shared_prefix_last_tokens`

Occurrences: 2

Context: ... :]  # last tokens in each batch line             out_shared_prefix_last_tokens = logits_shared_prefix[0, -3:, :]  # last three t...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `output_attentions`

Occurrences: 5

Context: ...               continue              inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `output_from_no_past`

Occurrences: 6

Context: ...ch.cat([input_ids, next_tokens], dim=-1)          output_from_no_past = model(next_input_ids, encoder_hidden_states=enc...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 6

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -1, random_slice_idx].de...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `output_from_past`

Occurrences: 9

Context: ...coder_hidden_states)["last_hidden_state"]         output_from_past = model(             next_tokens, encoder_hidden_...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `output_from_past_slice`

Occurrences: 7

Context: ...no_past[:, -1, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, 0, random_slice_idx].detach...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `output_hidden_states`

Occurrences: 8

Context: ...mmy_input, decoder_input_ids=decoder_dummy_input, output_hidden_states=True)              model.config._attn_implementat...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `output_scores`

Occurrences: 1

Context: ..."return_dict_in_generate": True,                 "output_scores": True,             }              # Traditional ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `output_with_past_cache`

Occurrences: 2

Context: ...se         )         torch.manual_seed(0)         output_with_past_cache = model.generate(input_ids[:1], num_beams=2, max_...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `output_without_past_cache`

Occurrences: 2

Context: ...vice).eval()         torch.manual_seed(0)         output_without_past_cache = model.generate(             input_ids[:1], num_...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `outputs_cached`

Occurrences: 10

Context: ...ate` calls (like the attention mask).             outputs_cached = model.generate(**inputs, **generate_kwargs, max...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `outputs_no_past`

Occurrences: 2

Context: ...oder_hidden_states=encoder_hidden_states)         outputs_no_past = model(input_ids, encoder_hidden_states=encoder_...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `outputs_use_cache_conf`

Occurrences: 2

Context: ...es=encoder_hidden_states, use_cache=True)         outputs_use_cache_conf = model(input_ids, encoder_hidden_states=encoder_...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `pad_token_id`

Occurrences: 23

Context: ...    # special ids         eos_token_id=1,         pad_token_id=0,         bos_token_id=2,     ):         self.pa...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `padding_tensor`

Occurrences: 2

Context: ...t included in the original inputs                 padding_tensor = torch.ones_like(decoder_attention_mask[:, :1]) ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `parameterized`

Occurrences: 4

Context: ...mport inspect import unittest  import pytest from parameterized import parameterized from pytest import mark  fro...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `past`

Occurrences: 4

Context: ...     # Tests that we can continue generating from past key values, returned from a previous `generate` c...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `past_key_values`

Occurrences: 19

Context: ...t.last_hidden_state         decoder_past = result.past_key_values         encoder_output = result.encoder_last_hidd...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": T...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 2

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 22

Context: ...layers=self.num_hidden_layers,         )      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 15

Context: ...n_mask,             lm_labels,         )      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `problem_type`

Occurrences: 2

Context: ...on()         config.num_labels = 3         config.problem_type = "single_label_classification"         input_ids...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         if tokenizer_name is None:       ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `pytest`

Occurrences: 3

Context: ...mport copy import inspect import unittest  import pytest from parameterized import parameterized from pyte...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `random_other_next_tokens`

Occurrences: 2

Context: ..._tensor((1,), half_seq_length).item() + 1         random_other_next_tokens = ids_tensor((self.batch_size, 1), config.vocab_s...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `random_seq_idx_to_change`

Occurrences: 2

Context: ...ange a random masked slice from input_ids         random_seq_idx_to_change = ids_tensor((1,), half_seq_length).item() + 1   ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `random_slice_idx`

Occurrences: 9

Context: ...en_state"]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `require_flash_attn`

Occurrences: 2

Context: ...able from transformers.testing_utils import (     require_flash_attn,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...esting_utils import (     require_flash_attn,     require_torch,     require_torch_accelerator,     require_torch...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `require_torch_accelerator`

Occurrences: 4

Context: ... (     require_flash_attn,     require_torch,     require_torch_accelerator,     require_torch_gpu,     torch_device, )  from...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `require_torch_gpu`

Occurrences: 2

Context: ...require_torch,     require_torch_accelerator,     require_torch_gpu,     torch_device, )  from ...generation.test_uti...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `return_dict_in_generate`

Occurrences: 2

Context: ...             "do_sample": False,                 "return_dict_in_generate": True,                 "output_scores": True,   ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `run_common_tests`

Occurrences: 2

Context: ...mposite = lambda: None         self.config_tester.run_common_tests()      def test_shift_right(self):         config...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...         self.parent.assertEqual(len(decoder_past.self_attention_cache), config.decoder.num_hidden_layers)         self....

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `self_attentions`

Occurrences: 4

Context: ...+ added_hidden_states, len(outputs))              self_attentions = outputs.encoder_attentions if config.is_encoder...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `seq_len`

Occurrences: 6

Context: ...   config._attn_implementation = "eager"          seq_len = getattr(self.model_tester, "seq_length", None) ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `seq_length`

Occurrences: 31

Context: ...vocab_size=99,         # decoder-specific         seq_length=7,         hidden_size=32,         num_hidden_lay...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `sequence_classification_class`

Occurrences: 8

Context: ...m_class = T5GemmaForConditionalGeneration         sequence_classification_class = T5GemmaForSequenceClassification         token_...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `sequence_labels`

Occurrences: 6

Context: ...n_mask = input_ids.ne(1).to(torch_device)         sequence_labels = ids_tensor([self.model_tester.batch_size], self...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...mplementation = "eager"      # won't fix      def setUp(self):         self.model_tester = T5GemmaModelTe...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `set_attn_implementation`

Occurrences: 1

Context: ...loat16, device=torch_device).eval()         model.set_attn_implementation("flash_attention_2")          # Only generate bey...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `shifted_labels`

Occurrences: 3

Context: ...# _shift_right should be called on labels         shifted_labels = model._shift_right(lm_labels)          # first ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `single_label_classification`

Occurrences: 1

Context: ...fig.num_labels = 3         config.problem_type = "single_label_classification"         input_ids = input_dict["input_ids"]     ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `sliding_window`

Occurrences: 1

Context: ...repare_config_and_inputs()         config.decoder.sliding_window = 2  # arbitrary but less than seq_len          m...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `states_eager`

Occurrences: 6

Context: ...config._attn_implementation = "eager"             states_eager = model(dummy_input, decoder_input_ids=decoder_du...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `states_sdpa`

Occurrences: 7

Context: ....config._attn_implementation = "sdpa"             states_sdpa = model(dummy_input, decoder_input_ids=decoder_du...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_T5Gemma_sequence_classification_model`

Occurrences: 1

Context: ...> T5Gemma (Add is_encoder_decoder option)     def test_T5Gemma_sequence_classification_model(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_T5Gemma_sequence_classification_model_for_multi_label`

Occurrences: 1

Context: ...> T5Gemma (Add is_encoder_decoder option)     def test_T5Gemma_sequence_classification_model_for_multi_label(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_T5Gemma_sequence_classification_model_for_single_label`

Occurrences: 1

Context: ...> T5Gemma (Add is_encoder_decoder option)     def test_T5Gemma_sequence_classification_model_for_single_label(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_T5Gemma_token_classification_model`

Occurrences: 1

Context: ...> T5Gemma (Add is_encoder_decoder option)     def test_T5Gemma_token_classification_model(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_attention_outputs`

Occurrences: 2

Context: ...ed on tests.test_modeling_common.ModelTesterMixin.test_attention_outputs     # Skip token classification     @unittest.ski...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_config`

Occurrences: 2

Context: ...       return True          return False      def test_config(self):         # Skip `create_and_test_config_fro...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_config_and_model_silu_gated`

Occurrences: 1

Context: ...es need the attribute to be overwritten")     def test_config_and_model_silu_gated(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...TesterMixin, has_similar_generate_outputs from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_custom_4d_attention_mask`

Occurrences: 2

Context: ...d on tests.models.t5.test_modeling_t5.T5ModelTest.test_custom_4d_attention_mask     # Excluding the final token from input_ids   ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_decoder_model_past`

Occurrences: 1

Context: ...es need the attribute to be overwritten")     def test_decoder_model_past(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_decoder_model_past_with_3d_attn_mask`

Occurrences: 2

Context: ...d on tests.models.t5.test_modeling_t5.T5ModelTest.test_decoder_model_past_with_3d_attn_mask     def test_decoder_model_past_with_3d_attn_mask...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_decoder_model_past_with_attn_mask`

Occurrences: 1

Context: ...k_decoder_model_past(*config_and_inputs)      def test_decoder_model_past_with_attn_mask(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_decoder_model_past_with_large_inputs`

Occurrences: 1

Context: ...n_mask,             lm_labels,         )      def test_decoder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_defaulting_to_symmetry`

Occurrences: 1

Context: ...   assert len(model.decoder.layers) == 1      def test_defaulting_to_symmetry(self):         model = self.build_model_and_check...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_encoderonly_sequence_classification_head`

Occurrences: 1

Context: ...parameterized.expand([(True,), (False,)])     def test_encoderonly_sequence_classification_head(self, is_encoder_decoder):         config_and_inp...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_encoderonly_token_classification_head`

Occurrences: 1

Context: ...parameterized.expand([(True,), (False,)])     def test_encoderonly_token_classification_head(self, is_encoder_decoder):         config_and_inp...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_flash_attn_2_equivalence`

Occurrences: 1

Context: ...on outputs are expected to be different")     def test_flash_attn_2_equivalence(self):         pass      # Based on tests.test_mo...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_flex_attention_with_grads`

Occurrences: 4

Context: ...ed on tests.test_modeling_common.ModelTesterMixin.test_flex_attention_with_grads     # Update hidden size for encoder and decoder ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_generate_beyond_sliding_window_with_flash_attn`

Occurrences: 1

Context: ...quire_torch_gpu     @mark.flash_attn_test     def test_generate_beyond_sliding_window_with_flash_attn(self):         config, input_ids, _, attention_ma...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_generate_continue_from_past_key_values`

Occurrences: 2

Context: ...tests.generation.test_utils.GenerationTesterMixin.test_generate_continue_from_past_key_values     # Updated decoder_attention_mask to consider ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_generate_with_past_key_values`

Occurrences: 1

Context: ...el_past_large_inputs(*config_and_inputs)      def test_generate_with_past_key_values(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...es need the attribute to be overwritten")     def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_inputs_embeds`

Occurrences: 2

Context: ...d on tests.models.t5.test_modeling_t5.T5ModelTest.test_inputs_embeds     def test_inputs_embeds(self):         config,...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_inputs_embeds_matches_input_ids`

Occurrences: 3

Context: ...ed on tests.test_modeling_common.ModelTesterMixin.test_inputs_embeds_matches_input_ids     # Update encoder and decoder embeddings     d...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_load_with_mismatched_shapes`

Occurrences: 1

Context: ...ismatch issue doesn't exist in T5Gemma.")     def test_load_with_mismatched_shapes(self):         pass      # Based on tests.generat...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_model`

Occurrences: 2

Context: ...es need the attribute to be overwritten")     def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_model_fp16_forward`

Occurrences: 2

Context: ...vice == "cpu", "Can't do half precision")     def test_model_fp16_forward(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_modeling_common`

Occurrences: 6

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_modeling_gemma`

Occurrences: 5

Context: ...ig_and_inputs)      # Based on tests.models.gemma.test_modeling_gemma.GemmaModelTest.test_Gemma_sequence_classification...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...ssification) if is_torch_available() else ()      test_resize_embeddings = False     _is_stateful = True     is_encoder_de...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_sdpa_equivalence`

Occurrences: 2

Context: ...s.models.gemma.test_modeling_gemma.GemmaModelTest.test_sdpa_equivalence     # Add decoder_input_ids and adjust hidden sta...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_shift_right`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_shift_right(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_small_decoder`

Occurrences: 1

Context: ....size() == ()         return model.model      def test_small_decoder(self):         model = self.build_model_and_check...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_torch_compile_for_training`

Occurrences: 1

Context: ...rue     is_encoder_decoder = True      # used in `test_torch_compile_for_training`     _torch_compile_train_cls = T5GemmaForConditi...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_training`

Occurrences: 1

Context: ...ss in the output of T5GemmaEncoderModel")     def test_training(self):         pass      @unittest.skip("No loss ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...ss in the output of T5GemmaEncoderModel")     def test_training_gradient_checkpointing(self):         pass      @unittest.skip("No loss ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...ss in the output of T5GemmaEncoderModel")     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip("No loss ...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...ss in the output of T5GemmaEncoderModel")     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      # Based on tests.test_mo...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_utils`

Occurrences: 2

Context: ...orch_gpu,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin, has_similar_generat...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_with_lm_head`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_with_lm_head(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_with_sequence_classification_head`

Occurrences: 1

Context: ...d_check_with_lm_head(*config_and_inputs)      def test_with_sequence_classification_head(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `test_with_token_classification_head`

Occurrences: 1

Context: ...k_model_fp16_forward(*config_and_inputs)      def test_with_token_classification_head(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...oduleConfig, is_torch_available from transformers.testing_utils import (     require_flash_attn,     require_torc...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `to_tuple`

Occurrences: 3

Context: ...) + 1)          output, past_key_values = outputs.to_tuple()          # create hypothetical next token and e...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `token_classification_class`

Occurrences: 6

Context: ..._class = T5GemmaForSequenceClassification         token_classification_class = T5GemmaForTokenClassification      def __init__...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `token_labels`

Occurrences: 2

Context: ...n_mask = input_ids.ne(1).to(torch_device)         token_labels = ids_tensor([self.model_tester.batch_size, self....

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `token_type_ids`

Occurrences: 3

Context: ...ate beyond an EOS token)             # 3. ignore `token_type_ids` for simplicity             # 4. ignore `forced_e...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `tokenizer_name`

Occurrences: 3

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `torch`

Occurrences: 56

Context: ...TesterMixin   if is_torch_available():     import torch     import torch.nn.functional as F      from tra...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `torch.nn.functional`

Occurrences: 2

Context: ...is_torch_available():     import torch     import torch.nn.functional as F      from transformers import (         T5Ge...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `torch_device`

Occurrences: 52

Context: ...ire_torch_accelerator,     require_torch_gpu,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...mport parameterized from pytest import mark  from transformers import T5GemmaConfig, T5GemmaModuleConfig, is_tor...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...fig, T5GemmaModuleConfig, is_torch_available from transformers.testing_utils import (     require_flash_attn,     require_torc...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `type_sequence_label_size`

Occurrences: 9

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `type_vocab_size`

Occurrences: 12

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `unittest`

Occurrences: 18

Context: ...emma model."""  import copy import inspect import unittest  import pytest from parameterized import paramete...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `use_attention_mask`

Occurrences: 9

Context: ... batch_size=13,         is_training=True,         use_attention_mask=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `use_cache`

Occurrences: 9

Context: ...` and `T5GemmaForSequenceClassification` specify `use_cache=False` when         # calling `self.model`. For `...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `use_labels`

Occurrences: 7

Context: ...ng=True,         use_attention_mask=True,         use_labels=True,         vocab_size=99,         # decoder-sp...

[View in documentation](test_modeling_t5gemma.py_docs.md)

### `vocab_size`

Occurrences: 36

Context: ...ntion_mask=True,         use_labels=True,         vocab_size=99,         # decoder-specific         seq_length...

[View in documentation](test_modeling_t5gemma.py_docs.md)

