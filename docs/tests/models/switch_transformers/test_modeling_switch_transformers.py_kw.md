# Keywords: test_modeling_switch_transformers.py

**File**: `tests/models/switch_transformers/test_modeling_switch_transformers.py`
**Keywords extracted**: 236

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 3

Context: ...onal as F      from transformers import (         AutoTokenizer,         SwitchTransformersEncoderModel,         ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `ConfigTester`

Occurrences: 3

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...yright 2022 Google SwitchTransformers Authors and HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     i...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `SwitchTransformerModelIntegrationTests`

Occurrences: 1

Context: ...   @slow @require_torch @require_tokenizers class SwitchTransformerModelIntegrationTests(unittest.TestCase):     @require_torch_accelerato...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `SwitchTransformerRouterTest`

Occurrences: 1

Context: ...(model.encoder.block) == 2   @require_torch class SwitchTransformerRouterTest(unittest.TestCase):     r"""     Switch Transform...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `SwitchTransformers`

Occurrences: 2

Context: ...# Copyright 2022 Google SwitchTransformers Authors and HuggingFace Inc. team. # # Licensed u...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `SwitchTransformersConfig`

Occurrences: 10

Context: ...empfile import unittest  from transformers import SwitchTransformersConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `SwitchTransformersEncoderModel`

Occurrences: 4

Context: ...nsformers import (         AutoTokenizer,         SwitchTransformersEncoderModel,         SwitchTransformersForConditionalGenerati...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `SwitchTransformersEncoderOnlyModelTest`

Occurrences: 1

Context: ...     }         return config, inputs_dict   class SwitchTransformersEncoderOnlyModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `SwitchTransformersEncoderOnlyModelTester`

Occurrences: 2

Context: ...den_states_attentions(self):         pass   class SwitchTransformersEncoderOnlyModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `SwitchTransformersForConditionalGeneration`

Occurrences: 12

Context: ...,         SwitchTransformersEncoderModel,         SwitchTransformersForConditionalGeneration,         SwitchTransformersModel,         SwitchT...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `SwitchTransformersModel`

Occurrences: 12

Context: ...itchTransformersForConditionalGeneration,         SwitchTransformersModel,         SwitchTransformersSparseMLP,         Swi...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `SwitchTransformersModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class SwitchTransformersModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `SwitchTransformersModelTester`

Occurrences: 3

Context: ...s_func,         router_z_loss_func,     )   class SwitchTransformersModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `SwitchTransformersSparseMLPTests`

Occurrences: 1

Context: ...t[i], batch_output[i + 1])   @require_torch class SwitchTransformersSparseMLPTests(unittest.TestCase):     def test_token_dropping(s...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...g and loading are equal             with tempfile.TemporaryDirectory() as tmpdirname:                 tied_model.save_...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `TestAsymmetricSwitchTransformers`

Occurrences: 1

Context: ...ask_specific_params[task])   @require_torch class TestAsymmetricSwitchTransformers(unittest.TestCase):     def build_model_and_check...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `TestCase`

Occurrences: 6

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (SwitchTransf...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... )   class SwitchTransformersModelTester:     def __init__(         self,         parent,         vocab_size...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `all_generative_model_classes`

Occurrences: 1

Context: ...ntion_mask(self):         for model_class in self.all_generative_model_classes:             config, input_dict = self.model_test...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (SwitchTransformersModel, SwitchTrans...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...red_prefix_last_tokens)             torch.testing.assert_close(normalized_0, normalized_1, rtol=1e-3, atol=1e-4)...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `attention_mask`

Occurrences: 49

Context: ...lf.decoder_seq_length], self.vocab_size)          attention_mask = None         decoder_attention_mask = None     ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `attn_mask`

Occurrences: 9

Context: ...l.eval()          # create attention mask         attn_mask = torch.ones(input_ids.shape, dtype=torch.long, d...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `auxiliary_loss`

Occurrences: 2

Context: ..._loss = router_z_loss_func(router_logits)         auxiliary_loss = load_balancing_loss_func(router_probs, torch.ar...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `batch_decode`

Occurrences: 3

Context: ...enerate(input_ids)         output_str = tokenizer.batch_decode(sequences, skip_special_tokens=True)[0]         s...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `batch_encode_plus`

Occurrences: 1

Context: ... ] * BATCH_SIZE         encoded_input = tokenizer.batch_encode_plus(inputs, return_tensors="pt")          sequences =...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `batch_output`

Occurrences: 3

Context: ...quences = model.generate(**encoded_input)         batch_output = tokenizer.batch_decode(sequences, skip_special_...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `batch_size`

Occurrences: 28

Context: ...f,         parent,         vocab_size=99,         batch_size=13,         encoder_seq_length=7,         decoder...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...      eos_token_id=self.eos_token_id,             bos_token_id=self.pad_token_id,             pad_token_id=self....

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `build_model_and_check_forward_pass`

Occurrences: 3

Context: ...ricSwitchTransformers(unittest.TestCase):     def build_model_and_check_forward_pass(self, **kwargs):         tester = SwitchTransform...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `check_prepare_lm_labels_via_shift_left`

Occurrences: 2

Context: ...elf.num_sparse_decoder_layers,         )      def check_prepare_lm_labels_via_shift_left(         self,         config,         input_ids,...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `check_resize_embeddings_switch_transformers_v1_1`

Occurrences: 2

Context: ...                     )                 )      def check_resize_embeddings_switch_transformers_v1_1(         self,         config,     ):         pre...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `classic`

Occurrences: 1

Context: ...    Switch Transformers has different blocks from classic transformer based models.     The Swift MLP conta...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `config_and_inputs`

Occurrences: 32

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...)         self.config_tester = ConfigTester(self, config_class=SwitchTransformersConfig, d_model=37)      def te...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `config_tester`

Occurrences: 4

Context: ... SwitchTransformersModelTester(self)         self.config_tester = ConfigTester(self, config_class=SwitchTransform...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `create_and_check_decoder_model_attention_mask_past`

Occurrences: 3

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_decoder_model_attention_mask_past(         self,         config,         input_ids,...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `create_and_check_decoder_model_past`

Occurrences: 2

Context: ....assertEqual(outputs["loss"].size(), ())      def create_and_check_decoder_model_past(         self,         config,         input_ids,...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `create_and_check_decoder_model_past_large_inputs`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_decoder_model_past_large_inputs(         self,         config,         input_ids,...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `create_and_check_encoder_decoder_shared_weights`

Occurrences: 2

Context: ...tFalse(torch.isnan(output).any().item())      def create_and_check_encoder_decoder_shared_weights(         self,         config,         input_ids,...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `create_and_check_generate_with_past_key_values`

Occurrences: 2

Context: ...rom_no_past_slice, atol=1e-3))      @slow     def create_and_check_generate_with_past_key_values(         self,         config,         input_ids,...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `create_and_check_model`

Occurrences: 6

Context: ...tolist(), lm_labels_slice[:-1].tolist())      def create_and_check_model(         self,         config,         input_ids,...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `create_and_check_model_fp16_forward`

Occurrences: 4

Context: ...ast_cache == output_without_past_cache))      def create_and_check_model_fp16_forward(         self,         config,         input_ids,...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `create_and_check_with_lm_head`

Occurrences: 2

Context: ...al(len(decoder_past), config.num_layers)      def create_and_check_with_lm_head(         self,         config,         input_ids,...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `d_ff`

Occurrences: 13

Context: ..._layers=2,         num_attention_heads=4,         d_ff=37,         relative_attention_num_buckets=8,    ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `d_kv`

Occurrences: 3

Context: ...den_size,             d_ff=self.d_ff,             d_kv=self.hidden_size // self.num_attention_heads,    ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `d_model`

Occurrences: 5

Context: ..._transformers forces 100 extra tokens             d_model=self.hidden_size,             d_ff=self.d_ff,    ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `decoder_attention_mask`

Occurrences: 32

Context: ...ocab_size)          attention_mask = None         decoder_attention_mask = None         if self.use_attention_mask:       ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `decoder_input_ids`

Occurrences: 42

Context: ...elf.encoder_seq_length], self.vocab_size)         decoder_input_ids = ids_tensor([self.batch_size, self.decoder_seq_l...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `decoder_input_ids_slice`

Occurrences: 6

Context: ... = model._shift_right(lm_labels)          for i, (decoder_input_ids_slice, lm_labels_slice) in enumerate(zip(decoder_input_...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `decoder_layers`

Occurrences: 6

Context: ...n_id=0,         decoder_start_token_id=0,         decoder_layers=None,         sparse_step=1,         num_sparse_d...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `decoder_output`

Occurrences: 2

Context: ...ids, decoder_input_ids=decoder_input_ids)         decoder_output = result.last_hidden_state         decoder_past =...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `decoder_past`

Occurrences: 3

Context: ...decoder_output = result.last_hidden_state         decoder_past = result.past_key_values         encoder_output =...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `decoder_seq_length`

Occurrences: 12

Context: ...ch_size=13,         encoder_seq_length=7,         decoder_seq_length=9,         # For common tests         is_training...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `decoder_start_token_id`

Occurrences: 9

Context: ...  eos_token_id=1,         pad_token_id=0,         decoder_start_token_id=0,         decoder_layers=None,         sparse_st...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `do_sample`

Occurrences: 2

Context: ...        input_ids[:1], num_beams=2, max_length=5, do_sample=True, use_cache=False         )         torch.man...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `dropout_rate`

Occurrences: 12

Context: ...        relative_attention_num_buckets=8,         dropout_rate=0.1,         initializer_factor=0.002,         eo...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `dropped_token_results`

Occurrences: 3

Context: ...moe = SwitchTransformersSparseMLP(config)         dropped_token_results = moe(torch.randn(2, 3, 768))[0]          assert ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `encoded_input`

Occurrences: 2

Context: ... of <extra_id_3>."         ] * BATCH_SIZE         encoded_input = tokenizer.batch_encode_plus(inputs, return_tens...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 1

Context: ...t.past_key_values         encoder_output = result.encoder_last_hidden_state          self.parent.assertEqual(encoder_output.s...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `encoder_output`

Occurrences: 4

Context: ...    decoder_past = result.past_key_values         encoder_output = result.encoder_last_hidden_state          self....

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `encoder_seq_length`

Occurrences: 15

Context: ...    vocab_size=99,         batch_size=13,         encoder_seq_length=7,         decoder_seq_length=9,         # For co...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `eos_token_id`

Occurrences: 13

Context: ...te=0.1,         initializer_factor=0.002,         eos_token_id=1,         pad_token_id=0,         decoder_start_...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `expected_dispatch_mask`

Occurrences: 1

Context: ...torch.allclose(expert_index.bool().unsqueeze(-1), expected_dispatch_mask))      def test_max_routing_capacity(self):      ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `expert_capacity`

Occurrences: 9

Context: ...s=2,         num_sparse_encoder_layers=2,         expert_capacity=100,         router_jitter_noise=0.0,     ):     ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `expert_capacity_mask`

Occurrences: 2

Context: ...rity = torch.cumsum(expert_index, dim=-2)         expert_capacity_mask = token_priority <= self.config.expert_capacity  ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `expert_index`

Occurrences: 10

Context: ...          ],             ).t()         )          expert_index, _, router_logits = model(input_tokens)         r...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `expert_indices`

Occurrences: 2

Context: ...07, 0.71474564],             ]         )          expert_indices = torch.Tensor([[0], [1], [1], [0], [0]]).to(torc...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `feed_forward_proj`

Occurrences: 2

Context: ...config.tie_word_embeddings = False         config.feed_forward_proj = "gated-gelu"         self.model_tester.create_a...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...       SwitchTransformersForConditionalGeneration.from_pretrained("google/switch-base-8").to(torch_device).eval()  ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `get_config`

Occurrences: 2

Context: ..._length], self.vocab_size)          config = self.get_config()          return (             config,          ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `get_decoder`

Occurrences: 3

Context: ...   model = SwitchTransformersModel(config=config).get_decoder().to(torch_device).eval()         # first forward...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `get_expectation`

Occurrences: 1

Context: ... EXPECTED_MEAN_LOGITS = torch.tensor(expectations.get_expectation()).to(torch_device, dtype=torch.bfloat16)        ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...size - 10)          self.parent.assertEqual(model.get_input_embeddings().weight.shape[0], prev_vocab_size - 10)         ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._size - 10)         self.parent.assertEqual(model.get_output_embeddings().weight.shape[0], prev_vocab_size - 10)         ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `get_pipeline_config`

Occurrences: 1

Context: ...n_mask,             lm_labels,         )      def get_pipeline_config(self):         return SwitchTransformersConfig(  ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `half_seq_length`

Occurrences: 3

Context: ..., dtype=torch.long, device=torch_device)          half_seq_length = input_ids.shape[-1] // 2         attn_mask[:, h...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `here`

Occurrences: 4

Context: ...ented      Original implementation of the routers here:      """      config = SwitchTransformersConfig(...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `hf_logits`

Occurrences: 4

Context: ... dtype=torch.bfloat16)         # fmt: on          hf_logits = model(input_ids, decoder_input_ids=decoder_inpu...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `hidden_size`

Occurrences: 17

Context: ...ntion_mask=True,         use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `hidden_states`

Occurrences: 2

Context: ...     seq_len = 128         batch_size = 4         hidden_states = torch.stack(batch_size * [torch.rand((seq_len, ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `ids_tensor`

Occurrences: 21

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `initializer_factor`

Occurrences: 12

Context: ..._num_buckets=8,         dropout_rate=0.1,         initializer_factor=0.002,         eos_token_id=1,         pad_token_...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `input_dict`

Occurrences: 3

Context: ...all_generative_model_classes:             config, input_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `input_ids`

Occurrences: 76

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.encoder_seq_l...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `input_ids_shared_prefix`

Occurrences: 2

Context: ...    input_ids,                 _,                 input_ids_shared_prefix,                 mask_shared_prefix,             ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `input_tokens`

Occurrences: 2

Context: ...rom here: TODO: provide link         """          input_tokens = torch.Tensor(             [                 [  ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `inputs_dict`

Occurrences: 4

Context: ...lm_labels,         ) = config_and_inputs          inputs_dict = {             "input_ids": input_ids,          ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `is_encoder_decoder`

Occurrences: 6

Context: ...e {}     )      test_resize_embeddings = True     is_encoder_decoder = True     # The small SWITCH_TRANSFORMERS model ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...rom transformers import SwitchTransformersConfig, is_torch_available from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `is_training`

Occurrences: 6

Context: ..._seq_length=9,         # For common tests         is_training=True,         use_attention_mask=True,         us...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `last_hidden_state`

Occurrences: 11

Context: ...ecoder_input_ids)         decoder_output = result.last_hidden_state         decoder_past = result.past_key_values    ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `lm_labels`

Occurrences: 26

Context: ... self.decoder_seq_length], vocab_size=2)          lm_labels = None         if self.use_labels:             lm...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `lm_labels_slice`

Occurrences: 4

Context: ...labels)          for i, (decoder_input_ids_slice, lm_labels_slice) in enumerate(zip(decoder_input_ids, lm_labels)):...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `load_balancing_loss_func`

Occurrences: 3

Context: ...ers.modeling_switch_transformers import (         load_balancing_loss_func,         router_z_loss_func,     )   class Switch...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...s but does not tie them             model.encoder.load_state_dict(model.decoder.state_dict(), strict=False)        ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `logical_not`

Occurrences: 1

Context: ...= torch.tril(lm_labels.new_ones(lm_labels.shape)).logical_not()         lm_labels.masked_fill_(triangular_mask,...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `logits_shared_prefix`

Occurrences: 3

Context: ...its.shape == torch.Size([3, 4, ...])              logits_shared_prefix = model(                 input_ids=input_dict["in...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `manual_seed`

Occurrences: 4

Context: ...).to(torch_device).eval()         )         torch.manual_seed(0)         output_without_past_cache = model.gene...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `mask_shared_prefix`

Occurrences: 2

Context: ...         input_ids_shared_prefix,                 mask_shared_prefix,                 _,             ) = self._get_cus...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `masked_fill_`

Occurrences: 2

Context: ...correctly padded from the right         lm_labels.masked_fill_((lm_labels == self.decoder_start_token_id), self....

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...generate(             input_ids[:1], num_beams=2, max_length=5, do_sample=True, use_cache=False         )     ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `model_class`

Occurrences: 6

Context: ...ntion_mask,         lm_labels,     ):         for model_class in [SwitchTransformersModel, SwitchTransformersFo...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "google/switch-base-8"         model = SwitchTr...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `model_result`

Occurrences: 5

Context: ...tied_config).to(torch_device).eval()              model_result = model(                 input_ids=input_ids,    ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ...del needs higher percentages for CPU/MP tests     model_split_percents = [0.5, 0.8, 0.9]     # `SwitchTransformers` is a...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `model_tester`

Occurrences: 39

Context: ...asking = False      def setUp(self):         self.model_tester = SwitchTransformersModelTester(self)         sel...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `modeling_switch_transformers`

Occurrences: 1

Context: ...     from transformers.models.switch_transformers.modeling_switch_transformers import (         load_balancing_loss_func,       ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `new_ones`

Occurrences: 1

Context: ...sk         triangular_mask = torch.tril(lm_labels.new_ones(lm_labels.shape)).logical_not()         lm_labels...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_attention_mask = torch.cat([attention_mask, next_mask], dim=-1) ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `next_input_ids`

Occurrences: 9

Context: ...   # create hypothetical next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `next_mask`

Occurrences: 2

Context: ...((self.batch_size, 3), config.vocab_size)         next_mask = ids_tensor((self.batch_size, 3), vocab_size=2) ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `next_tokens`

Occurrences: 10

Context: ...l next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 1), config.vocab_s...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `num_attention_heads`

Occurrences: 12

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         d_ff=37,         relative_attention_nu...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `num_beams`

Occurrences: 2

Context: ...ache = model.generate(             input_ids[:1], num_beams=2, max_length=5, do_sample=True, use_cache=False ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ...index = torch.nn.functional.one_hot(expert_index, num_classes=self.config.num_experts)          token_priority ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `num_decoder_layers`

Occurrences: 2

Context: ...   num_layers=self.num_hidden_layers,             num_decoder_layers=self.decoder_layers,             num_heads=self.n...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `num_experts`

Occurrences: 3

Context: ..."      config = SwitchTransformersConfig(         num_experts=2,         hidden_size=8,         d_ff=16,       ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `num_heads`

Occurrences: 3

Context: ...m_decoder_layers=self.decoder_layers,             num_heads=self.num_attention_heads,             relative_at...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `num_hidden_layers`

Occurrences: 13

Context: ... use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         d_ff=37...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `num_layers`

Occurrences: 7

Context: ...den_size // self.num_attention_heads,             num_layers=self.num_hidden_layers,             num_decoder_l...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `num_sparse_decoder_layers`

Occurrences: 5

Context: ...coder_layers=None,         sparse_step=1,         num_sparse_decoder_layers=2,         num_sparse_encoder_layers=2,         e...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `num_sparse_encoder_layers`

Occurrences: 5

Context: ...p=1,         num_sparse_decoder_layers=2,         num_sparse_encoder_layers=2,         expert_capacity=100,         router_ji...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `one_hot`

Occurrences: 1

Context: ...im=-1)         expert_index = torch.nn.functional.one_hot(expert_index, num_classes=self.config.num_experts...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `out_last_tokens`

Occurrences: 2

Context: ...fix.shape == torch.Size([1, 6, ...])              out_last_tokens = logits[:, -1, :]  # last tokens in each batch l...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `out_shared_prefix_last_tokens`

Occurrences: 2

Context: ... :]  # last tokens in each batch line             out_shared_prefix_last_tokens = logits_shared_prefix[0, -3:, :]  # last three t...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `output_attentions`

Occurrences: 1

Context: ...n_mask,             labels=lm_labels,             output_attentions=True,             output_router_logits=True,     ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `output_from_no_past`

Occurrences: 6

Context: ...ch.cat([input_ids, next_tokens], dim=-1)          output_from_no_past = model(next_input_ids, output_router_logits=Fals...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 6

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -1, random_slice_idx].de...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `output_from_past`

Occurrences: 9

Context: ...router_logits=False)["last_hidden_state"]         output_from_past = model(next_tokens, past_key_values=past_key_val...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `output_from_past_slice`

Occurrences: 7

Context: ...no_past[:, -1, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, 0, random_slice_idx].detach...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ...           output_router_logits=True,             output_hidden_states=True,         )         self.parent.assertEqual(l...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `output_router_logits`

Occurrences: 14

Context: ...,             output_attentions=True,             output_router_logits=True,             output_hidden_states=True,     ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `output_str`

Occurrences: 4

Context: ...    sequences = model.generate(input_ids)         output_str = tokenizer.batch_decode(sequences, skip_special_...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `output_with_past_cache`

Occurrences: 2

Context: ...se         )         torch.manual_seed(0)         output_with_past_cache = model.generate(input_ids[:1], num_beams=2, max_...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `output_without_past_cache`

Occurrences: 2

Context: ...()         )         torch.manual_seed(0)         output_without_past_cache = model.generate(             input_ids[:1], num_...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `outputs_no_past`

Occurrences: 2

Context: ...el(input_ids, output_router_logits=False)         outputs_no_past = model(input_ids, use_cache=False, output_router...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `outputs_use_cache_conf`

Occurrences: 2

Context: ...e_cache=True, output_router_logits=False)         outputs_use_cache_conf = model(input_ids, output_router_logits=False)   ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `pad_token_id`

Occurrences: 16

Context: ...zer_factor=0.002,         eos_token_id=1,         pad_token_id=0,         decoder_start_token_id=0,         deco...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `past_key_values`

Occurrences: 10

Context: ...t.last_hidden_state         decoder_past = result.past_key_values         encoder_output = result.encoder_last_hidd...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...ration) if is_torch_available() else ()     )     pipeline_model_mapping = (         {             "feature-extraction": S...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 20

Context: ...outer_jitter_noise = router_jitter_noise      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ...config.vocab_size, prev_vocab_size - 10)      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `prev_vocab_size`

Occurrences: 5

Context: ...1_1(         self,         config,     ):         prev_vocab_size = config.vocab_size          config.tie_word_embe...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `random_other_next_tokens`

Occurrences: 2

Context: ..._tensor((1,), half_seq_length).item() + 1         random_other_next_tokens = ids_tensor((self.batch_size, 1), config.vocab_s...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `random_seq_idx_to_change`

Occurrences: 2

Context: ...ange a random masked slice from input_ids         random_seq_idx_to_change = ids_tensor((1,), half_seq_length).item() + 1   ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `random_slice_idx`

Occurrences: 15

Context: ...         ]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `relative_attention_num_buckets`

Occurrences: 12

Context: ...  num_attention_heads=4,         d_ff=37,         relative_attention_num_buckets=8,         dropout_rate=0.1,         initializer_...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...mers.testing_utils import (     Expectations,     require_tokenizers,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `require_torch`

Occurrences: 6

Context: ...t (     Expectations,     require_tokenizers,     require_torch,     require_torch_accelerator,     require_torch...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...s,     require_tokenizers,     require_torch,     require_torch_accelerator,     require_torch_bf16,     slow,     torch_devi...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `resize_token_embeddings`

Occurrences: 1

Context: ...fig=config).to(torch_device).eval()         model.resize_token_embeddings(prev_vocab_size - 10)          self.parent.assert...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...uman walks into a bar and orders a <extra_id_0>", return_tensors="pt"         ).input_ids.to(torch_device)        ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `router_jitter_noise`

Occurrences: 6

Context: ...er_layers=2,         expert_capacity=100,         router_jitter_noise=0.0,     ):         self.parent = parent         ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `router_logits`

Occurrences: 3

Context: ...        ).t()         )          expert_index, _, router_logits = model(input_tokens)         router_probs = torc...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `router_probs`

Occurrences: 6

Context: ...n of the Switch Transformer .         """         router_probs = torch.Tensor(             [                 [0....

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `router_z_loss`

Occurrences: 2

Context: ...s = torch.softmax(router_logits, dim=-1)          router_z_loss = router_z_loss_func(router_logits)         auxil...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `router_z_loss_func`

Occurrences: 3

Context: ...mport (         load_balancing_loss_func,         router_z_loss_func,     )   class SwitchTransformersModelTester:    ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `run_common_tests`

Occurrences: 2

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_shift_right(self):         config...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...ctory() as tmpdirname:                 tied_model.save_pretrained(tmpdirname)                 tied_model = model_cl...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ...SwitchTransformersTop1Router(self.config)         seq_len = 128         batch_size = 4         hidden_state...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ...eq_length         # For common tests         self.seq_length = self.decoder_seq_length         self.is_trainin...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...nt = False     test_head_masking = False      def setUp(self):         self.model_tester = SwitchTransfor...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...   output_str = tokenizer.batch_decode(sequences, skip_special_tokens=True)[0]         self.assertEqual(output_str, "dr...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `sparse_step`

Occurrences: 5

Context: ..._token_id=0,         decoder_layers=None,         sparse_step=1,         num_sparse_decoder_layers=2,         n...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...      model.encoder.load_state_dict(model.decoder.state_dict(), strict=False)              torch.manual_seed(0...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `switch_transformers`

Occurrences: 2

Context: ...ersTop1Router,     )     from transformers.models.switch_transformers.modeling_switch_transformers import (         loa...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `task_specific_params`

Occurrences: 1

Context: ...odel, task):     model.config.update(model.config.task_specific_params[task])   @require_torch class TestAsymmetricSwitc...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...mitations under the License.   import copy import tempfile import unittest  from transformers import SwitchT...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `test_all_params_have_gradient`

Occurrences: 1

Context: ...hey are not all used in a single forward pass     test_all_params_have_gradient = False     test_head_masking = False      def se...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `test_config`

Occurrences: 2

Context: ...ss=SwitchTransformersConfig, d_model=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `test_config_and_model_silu_gated`

Occurrences: 1

Context: ...ck_model(config, *config_and_inputs[1:])      def test_config_and_model_silu_gated(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `test_custom_4d_attention_mask`

Occurrences: 1

Context: ... as input and expects `decoder_input_ids`     def test_custom_4d_attention_mask(self):         for model_class in self.all_genera...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `test_decoder_model_past`

Occurrences: 1

Context: ...d_check_with_lm_head(*config_and_inputs)      def test_decoder_model_past(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `test_decoder_model_past_with_3d_attn_mask`

Occurrences: 1

Context: ..._attention_mask_past(*config_and_inputs)      def test_decoder_model_past_with_3d_attn_mask(self):         (             config,             ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `test_decoder_model_past_with_attn_mask`

Occurrences: 1

Context: ...k_decoder_model_past(*config_and_inputs)      def test_decoder_model_past_with_attn_mask(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `test_decoder_model_past_with_large_inputs`

Occurrences: 1

Context: ...d_0, normalized_1, rtol=1e-3, atol=1e-4)      def test_decoder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `test_defaulting_to_symmetry`

Occurrences: 1

Context: ...    assert len(model.decoder.block) == 1      def test_defaulting_to_symmetry(self):         # num_hidden_layers is passed to S...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `test_encoder_decoder_shared_weights`

Occurrences: 1

Context: ...with_past_key_values(*config_and_inputs)      def test_encoder_decoder_shared_weights(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `test_equivalency_balancy_loss`

Occurrences: 1

Context: ...oise=0,         expert_capacity=4,     )      def test_equivalency_balancy_loss(self):         r"""         This test checks if t...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `test_equivalency_router_z_loss`

Occurrences: 1

Context: ...tEqual(loss.item(), 0.8741045, places=5)      def test_equivalency_router_z_loss(self):         r"""         This test checks if t...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `test_equivalency_token_chose_masked_router`

Occurrences: 1

Context: ...tEqual(loss.item(), 13.786719, places=5)      def test_equivalency_token_chose_masked_router(self):         r"""         This test tests the e...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `test_generate_with_past_key_values`

Occurrences: 1

Context: ...el_past_large_inputs(*config_and_inputs)      def test_generate_with_past_key_values(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `test_head_masking`

Occurrences: 2

Context: ...ass     test_all_params_have_gradient = False     test_head_masking = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `test_load_save_without_tied_weights`

Occurrences: 2

Context: ...pull/31771#issuecomment-2210915245"     )     def test_load_save_without_tied_weights(self):         pass      @unittest.skip("TODO ART...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `test_max_routing_capacity`

Occurrences: 1

Context: ....unsqueeze(-1), expected_dispatch_mask))      def test_max_routing_capacity(self):         model = SwitchTransformersTop1Rout...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `test_model`

Occurrences: 2

Context: ...abels_via_shift_left(*config_and_inputs)      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `test_model_fp16_forward`

Occurrences: 2

Context: ...vice == "cpu", "Can't do half precision")     def test_model_fp16_forward(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...itch_transformers_v1_1(config)      @slow     def test_model_from_pretrained(self):         model_name = "google/switch-base-8...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `test_model_parallel`

Occurrences: 1

Context: ...) else ()      test_resize_embeddings = False     test_model_parallel = False     test_head_masking = False      def se...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `test_model_v1_1`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_model_v1_1(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `test_resize_embeddings`

Occurrences: 2

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = True     is_encoder_decoder = True     # The sm...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ... will be fixed with t5 modular refactor")     def test_retain_grad_hidden_states_attentions(self):         pass   class SwitchTransformersEnc...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `test_shift_right`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_shift_right(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `test_small_batch_generate`

Occurrences: 1

Context: ...ansformers/pull/23909 to be merged"     )     def test_small_batch_generate(self):         BATCH_SIZE = 4         model = Swi...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `test_small_decoder`

Occurrences: 1

Context: ...loss"].size() == ()         return model      def test_small_decoder(self):         # num_hidden_layers is passed to S...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `test_small_generate`

Occurrences: 1

Context: ...ansformers/pull/23909 to be merged"     )     def test_small_generate(self):         # Generate test using the smalled ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `test_small_logits`

Occurrences: 1

Context: ...torch_accelerator     @require_torch_bf16     def test_small_logits(self):         r"""         Logits testing to che...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `test_token_dropping`

Occurrences: 1

Context: ...formersSparseMLPTests(unittest.TestCase):     def test_token_dropping(self):         r"""         This test checks if t...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `test_v1_1_resize_embeddings`

Occurrences: 1

Context: ...k_model_fp16_forward(*config_and_inputs)      def test_v1_1_resize_embeddings(self):         config = self.model_tester.prepare...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `test_with_lm_head`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_with_lm_head(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rmersConfig, is_torch_available from transformers.testing_utils import (     Expectations,     require_tokenizers...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `tie_encoder_decoder`

Occurrences: 1

Context: ...g = copy.deepcopy(config)             tied_config.tie_encoder_decoder = True             tied_model = model_class(confi...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `tie_word_embeddings`

Occurrences: 2

Context: ...ev_vocab_size = config.vocab_size          config.tie_word_embeddings = False         model = SwitchTransformersForCond...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `tied_config`

Occurrences: 3

Context: ...se)              torch.manual_seed(0)             tied_config = copy.deepcopy(config)             tied_config.t...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `tied_model`

Occurrences: 7

Context: ...ied_config.tie_encoder_decoder = True             tied_model = model_class(config=tied_config).to(torch_device...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `tied_model_result`

Occurrences: 4

Context: ...ecoder_attention_mask,             )              tied_model_result = tied_model(                 input_ids=input_ids...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `to_tuple`

Occurrences: 3

Context: ...) + 1)          output, past_key_values = outputs.to_tuple()          # create hypothetical next token and e...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `token_priority`

Occurrences: 2

Context: ...ex, num_classes=self.config.num_experts)          token_priority = torch.cumsum(expert_index, dim=-2)         expe...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `torch`

Occurrences: 55

Context: ...TesterMixin   if is_torch_available():     import torch     import torch.nn.functional as F      from tra...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `torch.nn.functional`

Occurrences: 2

Context: ...is_torch_available():     import torch     import torch.nn.functional as F      from transformers import (         Auto...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `torch_device`

Occurrences: 28

Context: ...ccelerator,     require_torch_bf16,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `transformers`

Occurrences: 10

Context: ...import copy import tempfile import unittest  from transformers import SwitchTransformersConfig, is_torch_availab...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `transformers.models.switch_transformers.modeling_switch_transformers`

Occurrences: 1

Context: ...     SwitchTransformersTop1Router,     )     from transformers.models.switch_transformers.modeling_switch_transformers import (         load_balancing_loss_func,       ...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...SwitchTransformersConfig, is_torch_available from transformers.testing_utils import (     Expectations,     require_tokenizers...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `triangular_mask`

Occurrences: 2

Context: ..._id)          # add casaul pad token mask         triangular_mask = torch.tril(lm_labels.new_ones(lm_labels.shape))...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `unittest`

Occurrences: 14

Context: ...the License.   import copy import tempfile import unittest  from transformers import SwitchTransformersConfi...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `use_attention_mask`

Occurrences: 8

Context: ...or common tests         is_training=True,         use_attention_mask=True,         use_labels=True,         hidden_siz...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `use_cache`

Occurrences: 6

Context: ...t forward pass         outputs = model(input_ids, use_cache=True, output_router_logits=False)         outputs...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `use_fast`

Occurrences: 2

Context: ...toTokenizer.from_pretrained("google-t5/t5-small", use_fast=False, legacy=False)         model = model.to(tor...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...ng=True,         use_attention_mask=True,         use_labels=True,         hidden_size=32,         num_hidden_...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `use_task_specific_params`

Occurrences: 1

Context: ...ve_without_tied_weights(self):         pass   def use_task_specific_params(model, task):     model.config.update(model.confi...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

### `vocab_size`

Occurrences: 29

Context: ...f __init__(         self,         parent,         vocab_size=99,         batch_size=13,         encoder_seq_le...

[View in documentation](test_modeling_switch_transformers.py_docs.md)

