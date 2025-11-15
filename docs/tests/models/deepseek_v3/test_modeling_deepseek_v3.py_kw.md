# Keywords: test_modeling_deepseek_v3.py

**File**: `tests/models/deepseek_v3/test_modeling_deepseek_v3.py`
**Keywords extracted**: 155

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 3

Context: ...ed import parameterized  from transformers import AutoTokenizer, DeepseekV3Config, is_torch_available from transf...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `DeepSeek`

Occurrences: 1

Context: ...k-v3 is not trained         # one. Since original DeepSeek-V3 model is too big to debug and test, there was ...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `DeepseekV3IntegrationTest`

Occurrences: 1

Context: ...r.num_labels))   @require_torch_accelerator class DeepseekV3IntegrationTest(unittest.TestCase):     def tearDown(self):      ...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `DeepseekV3ModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class DeepseekV3ModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `DeepseekV3ModelTester`

Occurrences: 2

Context: ...ification,         DeepseekV3Model,     )   class DeepseekV3ModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `LlamaIntegrationTest`

Occurrences: 2

Context: ....TestCase):     def tearDown(self):         # See LlamaIntegrationTest.tearDown(). Can be removed once LlamaIntegrationT...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch DeepseekV3 model."""  import unittest  import pyt...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...del,     )   class DeepseekV3ModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `_check_past_key_values_for_generate`

Occurrences: 1

Context: ..._class=DeepseekV3Config, hidden_size=37)      def _check_past_key_values_for_generate(self, batch_size, past_key_values, seq_length, co...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `all_generative_model_classes`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     all_generative_model_classes = (DeepseekV3ForCausalLM,) if is_torch_available(...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             DeepseekV3Model,       ...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...f"{padding_side}"):                 torch.testing.assert_close(                     res_eager,                  ...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `assistant_type`

Occurrences: 2

Context: ...est_assisted_decoding_matches_greedy_search(self, assistant_type):         pass      @unittest.skip("DeepseekV3 is...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ...      pad_token_id=self.pad_token_id,             attention_dropout=self.attention_probs_dropout_prob,         )     ...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ...   model.eval()         result = model(input_ids, attention_mask=input_mask)         result = model(input_ids)    ...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...ings=512,         initializer_range=0.02,         attention_probs_dropout_prob=0.1,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...v3",             dtype=torch.float16,             attn_implementation="eager",         ).to(torch_device)          self...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `aux_loss_alpha`

Occurrences: 5

Context: ...e_replace=2,         norm_topk_prob=True,         aux_loss_alpha=0.001,         hidden_act="silu",         max_pos...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `batch_decode`

Occurrences: 5

Context: ... res_sdpa,                     msg=f"\n{tokenizer.batch_decode(res_eager)} \nvs\n{tokenizer.batch_decode(res_sdp...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `batch_size`

Occurrences: 13

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `cache_implementation`

Occurrences: 3

Context: ...w_tokens=NUM_TOKENS_TO_GENERATE, do_sample=False, cache_implementation="static"         )         static_text = tokenize...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `causal_mask`

Occurrences: 1

Context: ...his is because we are hitting edge cases with the causal_mask buffer     model_split_percents = [0.5, 0.7, 0.8]...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `choice_labels`

Occurrences: 5

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=DeepseekV3Config, hidden_size=37)      def _check...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...tester = DeepseekV3ModelTester(self)         self.config_tester = ConfigTester(self, config_class=DeepseekV3Confi...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ....attention_probs_dropout_prob,         )      def create_and_check_model(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `decoder_attention_mask`

Occurrences: 2

Context: ..."].to(torch_device)                 dummy_inputs["decoder_attention_mask"] = inputs_dict["decoder_attention_mask"].to(torc...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `decoder_input_ids`

Occurrences: 2

Context: ...is_encoder_decoder:                 dummy_inputs["decoder_input_ids"] = inputs_dict["decoder_input_ids"].to(torch_dev...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...trained(             "bzantium/tiny-deepseek-v3", device_map=torch_device, dtype=torch.float16         )      ...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `do_sample`

Occurrences: 5

Context: ...generate(**inputs, max_new_tokens=max_new_tokens, do_sample=False)             res_sdpa = model_sdpa.generate...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `dummy_inputs`

Occurrences: 4

Context: ... some do not specify their main input             dummy_inputs = {model.main_input_name: inputs_dict[model.main_...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `dynamic_text`

Occurrences: 2

Context: ...=NUM_TOKENS_TO_GENERATE, do_sample=False)         dynamic_text = tokenizer.batch_decode(generated_ids, skip_spec...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ..._side             tokenizer.pad_token = tokenizer.eos_token              inputs = tokenizer(texts, return_ten...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `expected_common_shape`

Occurrences: 3

Context: ... (batch, head, seq_length, head_features)         expected_common_shape = (             batch_size,             getattr(c...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `expected_key_shape`

Occurrences: 2

Context: ...heads),             seq_length,         )         expected_key_shape = expected_common_shape + (config.qk_nope_head_di...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `expected_value_shape`

Occurrences: 2

Context: ...nope_head_dim + config.qk_rope_head_dim,)         expected_value_shape = expected_common_shape + (config.v_head_dim,)   ...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `first_k_dense_replace`

Occurrences: 5

Context: ...k_group=1,         num_experts_per_tok=8,         first_k_dense_replace=2,         norm_topk_prob=True,         aux_loss_...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `flex_attention`

Occurrences: 2

Context: ...mmon()             config._attn_implementation = "flex_attention"              # Disable dropout             confi...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...ew_tokens = 30          tokenizer = AutoTokenizer.from_pretrained("bzantium/tiny-deepseek-v3")          model_sdpa ...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...rDown() is removed.         cleanup(torch_device, gc_collect=False)      @slow     @require_torch_accelerator ...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `generated_ids`

Occurrences: 6

Context: ...to(model.device)          # Dynamic Cache         generated_ids = model.generate(**inputs, max_new_tokens=NUM_TOK...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...h_size], self.num_choices)          config = self.get_config()          return config, input_ids, token_type_i...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `head_features`

Occurrences: 1

Context: ...lues, Cache)          # (batch, head, seq_length, head_features)         expected_common_shape = (             ba...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ..._prob=True,         aux_loss_alpha=0.001,         hidden_act="silu",         max_position_embeddings=512,     ...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=32,         intermediate_size=37,         moe_int...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `ids_tensor`

Occurrences: 7

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...lu",         max_position_embeddings=512,         initializer_range=0.02,         attention_probs_dropout_prob=0.1,  ...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `input_dict`

Occurrences: 2

Context: ...uence_classification_model(self):         config, input_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `input_ids`

Occurrences: 13

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `input_mask`

Occurrences: 7

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `inputs_dict`

Occurrences: 6

Context: ...ice_labels,         ) = config_and_inputs         inputs_dict = {"input_ids": input_ids, "attention_mask": inpu...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...   vocab_size=99,         hidden_size=32,         intermediate_size=37,         moe_intermediate_size=12,         num...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...put_name].to(torch_device)}             if config.is_encoder_decoder:                 dummy_inputs["decoder_input_ids"...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `is_torch_available`

Occurrences: 6

Context: ...nsformers import AutoTokenizer, DeepseekV3Config, is_torch_available from transformers.testing_utils import (     clea...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `kv_lora_rank`

Occurrences: 5

Context: ...rts=8,         routed_scaling_factor=2.5,         kv_lora_rank=16,         q_lora_rank=32,         qk_rope_head_...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...input_ids)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `main_input_name`

Occurrences: 2

Context: ...heir main input             dummy_inputs = {model.main_input_name: inputs_dict[model.main_input_name].to(torch_devi...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `max_new_tokens`

Occurrences: 8

Context: ... test is flaky on tiny models         """         max_new_tokens = 30          tokenizer = AutoTokenizer.from_pret...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...s_alpha=0.001,         hidden_act="silu",         max_position_embeddings=512,         initializer_range=0.02,         atte...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `model_class`

Occurrences: 2

Context: ...ot being a multiple of 2.         """         for model_class in self.all_model_classes:             config, in...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `model_eager`

Occurrences: 3

Context: ...a.config._attn_implementation == "sdpa")          model_eager = DeepseekV3ForCausalLM.from_pretrained(         ...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `model_sdpa`

Occurrences: 3

Context: ..._pretrained("bzantium/tiny-deepseek-v3")          model_sdpa = DeepseekV3ForCausalLM.from_pretrained(         ...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ...itting edge cases with the causal_mask buffer     model_split_percents = [0.5, 0.7, 0.8]      # used in `test_torch_comp...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `model_tester`

Occurrences: 9

Context: ...le() else None      def setUp(self):         self.model_tester = DeepseekV3ModelTester(self)         self.config...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `moe_intermediate_size`

Occurrences: 5

Context: ...en_size=32,         intermediate_size=37,         moe_intermediate_size=12,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `n_group`

Occurrences: 5

Context: ...head_dim=32,         qk_nope_head_dim=32,         n_group=2,         topk_group=1,         num_experts_per_...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `n_routed_experts`

Occurrences: 5

Context: ...alue_heads=4,         n_shared_experts=1,         n_routed_experts=8,         routed_scaling_factor=2.5,         kv_...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `n_shared_experts`

Occurrences: 5

Context: ...n_heads=4,         num_key_value_heads=4,         n_shared_experts=1,         n_routed_experts=8,         routed_sca...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `norm_topk_prob`

Occurrences: 5

Context: ...r_tok=8,         first_k_dense_replace=2,         norm_topk_prob=True,         aux_loss_alpha=0.001,         hidde...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...ate_size=12,         num_hidden_layers=2,         num_attention_heads=4,         num_key_value_heads=4,         n_share...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `num_choices`

Occurrences: 4

Context: ...uence_label_size=2,         num_labels=3,         num_choices=4,         pad_token_id=0,         scope=None,   ...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `num_experts_per_tok`

Occurrences: 5

Context: ...         n_group=2,         topk_group=1,         num_experts_per_tok=8,         first_k_dense_replace=2,         norm_...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...ize=37,         moe_intermediate_size=12,         num_hidden_layers=2,         num_attention_heads=4,         num_key...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `num_key_value_heads`

Occurrences: 6

Context: ..._layers=2,         num_attention_heads=4,         num_key_value_heads=4,         n_shared_experts=1,         n_routed_e...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `num_labels`

Occurrences: 7

Context: ...e=16,         type_sequence_label_size=2,         num_labels=3,         num_choices=4,         pad_token_id=0,...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...t_mask:             input_mask = torch.tril(torch.ones_like(input_ids).to(torch_device))          token_type_...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...V3 model."""  import unittest  import pytest from packaging import version from parameterized import paramete...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `pad_token`

Occurrences: 2

Context: ...padding_side = padding_side             tokenizer.pad_token = tokenizer.eos_token              inputs = token...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `pad_token_id`

Occurrences: 5

Context: ...     num_labels=3,         num_choices=4,         pad_token_id=0,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `padding_side`

Occurrences: 5

Context: ..."Today I am in Paris and",         ]          for padding_side in ["left", "right"]:             tokenizer.paddi...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ... import pytest from packaging import version from parameterized import parameterized  from transformers import Au...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `past_key_values`

Occurrences: 3

Context: ...ck_past_key_values_for_generate(self, batch_size, past_key_values, seq_length, config):         """Needs to be over...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...ForCausalLM,) if is_torch_available() else ()     pipeline_model_mapping = (         {             "feature-extraction": D...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 3

Context: ... pad_token_id         self.scope = scope      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ...ize, self.seq_length, self.hidden_size))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...rch DeepseekV3 model."""  import unittest  import pytest from packaging import version from parameterized ...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `q_lora_rank`

Occurrences: 5

Context: ...ling_factor=2.5,         kv_lora_rank=16,         q_lora_rank=32,         qk_rope_head_dim=16,         v_head_d...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `qk_head_dim`

Occurrences: 1

Context: ...  config.qk_nope_head_dim = 16             config.qk_head_dim = config.qk_nope_head_dim + config.qk_rope_head_d...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `qk_nope_head_dim`

Occurrences: 8

Context: ..._rope_head_dim=16,         v_head_dim=32,         qk_nope_head_dim=32,         n_group=2,         topk_group=1,     ...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `qk_rope_head_dim`

Occurrences: 7

Context: ... kv_lora_rank=16,         q_lora_rank=32,         qk_rope_head_dim=16,         v_head_dim=32,         qk_nope_head_d...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `require_read_token`

Occurrences: 2

Context: ...nsformers.testing_utils import (     cleanup,     require_read_token,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...import (     cleanup,     require_read_token,     require_torch,     require_torch_accelerator,     require_torch...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `require_torch_accelerator`

Occurrences: 4

Context: ...p,     require_read_token,     require_torch,     require_torch_accelerator,     require_torch_large_accelerator,     slow,  ...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `require_torch_large_accelerator`

Occurrences: 2

Context: ...require_torch,     require_torch_accelerator,     require_torch_large_accelerator,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `res_eager`

Occurrences: 3

Context: ..."pt", padding=True).to(torch_device)              res_eager = model_eager.generate(**inputs, max_new_tokens=m...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `res_sdpa`

Occurrences: 3

Context: ...kens=max_new_tokens, do_sample=False)             res_sdpa = model_sdpa.generate(**inputs, max_new_tokens=ma...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ....eos_token              inputs = tokenizer(texts, return_tensors="pt", padding=True).to(torch_device)             ...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `routed_scaling_factor`

Occurrences: 5

Context: ...ed_experts=1,         n_routed_experts=8,         routed_scaling_factor=2.5,         kv_lora_rank=16,         q_lora_rank...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `seq_length`

Occurrences: 10

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `sequence_labels`

Occurrences: 7

Context: ... self.seq_length], self.type_vocab_size)          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...usalLM if is_torch_available() else None      def setUp(self):         self.model_tester = DeepseekV3Mode...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...amic_text = tokenizer.batch_decode(generated_ids, skip_special_tokens=True)         self.assertEqual(EXPECTED_TEXT_COMP...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `static_compiled_text`

Occurrences: 2

Context: ..., cache_implementation="static"         )         static_compiled_text = tokenizer.batch_decode(generated_ids, skip_spec...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `static_text`

Occurrences: 2

Context: ..., cache_implementation="static"         )         static_text = tokenizer.batch_decode(generated_ids, skip_spec...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `tearDown`

Occurrences: 3

Context: ...seekV3IntegrationTest(unittest.TestCase):     def tearDown(self):         # See LlamaIntegrationTest.tearDow...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `test_assisted_decoding_matches_greedy_search`

Occurrences: 1

Context: ...s not compatible with assisted decoding")     def test_assisted_decoding_matches_greedy_search(self, assistant_type):         pass      @unittes...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `test_assisted_decoding_sample`

Occurrences: 1

Context: ...s not compatible with assisted decoding")     def test_assisted_decoding_sample(self):         pass      @unittest.skip("Deepseek...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `test_beam_search_generate_dict_outputs_use_cache`

Occurrences: 1

Context: ...mpatible with the standard cache format")     def test_beam_search_generate_dict_outputs_use_cache(self):         pass      @unittest.skip("Deepseek...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `test_compile_static_cache`

Occurrences: 1

Context: ...orch_compile_test     @require_read_token     def test_compile_static_cache(self):         # `torch==2.2` will throw an error...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...an_dispatch_on_flash(self):         pass      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `test_cpu_offload`

Occurrences: 1

Context: ... )      # Need to use `0.8` instead of `0.9` for `test_cpu_offload`     # This is because we are hitting edge cases ...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `test_deepseek_v3_sequence_classification_model`

Occurrences: 1

Context: ...5)             _ = model(**dummy_inputs)      def test_deepseek_v3_sequence_classification_model(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `test_eager_matches_sdpa_generate`

Occurrences: 1

Context: ...require_torch_large_accelerator     @slow     def test_eager_matches_sdpa_generate(self):         """         Overwriting the common...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `test_flex_attention_with_grads`

Occurrences: 1

Context: ...        )      @require_torch_accelerator     def test_flex_attention_with_grads(self):         """         Overwriting as the nam...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `test_greedy_generate_dict_outputs_use_cache`

Occurrences: 1

Context: ...mpatible with the standard cache format")     def test_greedy_generate_dict_outputs_use_cache(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `test_prompt_lookup_decoding_matches_greedy_search`

Occurrences: 1

Context: ...s not compatible with assisted decoding")     def test_prompt_lookup_decoding_matches_greedy_search(self, assistant_type):         pass      @unittes...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `test_sdpa_can_dispatch_on_flash`

Occurrences: 1

Context: ...h on flash due to unsupported head dims")     def test_sdpa_can_dispatch_on_flash(self):         pass      def test_config(self):  ...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `test_torch_compile_for_training`

Occurrences: 1

Context: ..._split_percents = [0.5, 0.7, 0.8]      # used in `test_torch_compile_for_training`     _torch_compile_train_cls = DeepseekV3ForCaus...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...eekV3Config, is_torch_available from transformers.testing_utils import (     cleanup,     require_read_token,    ...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `token_labels`

Occurrences: 5

Context: ...cab_size)          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `token_type_ids`

Occurrences: 5

Context: ...h.ones_like(input_ids).to(torch_device))          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `topk_group`

Occurrences: 5

Context: ...  qk_nope_head_dim=32,         n_group=2,         topk_group=1,         num_experts_per_tok=8,         first_k...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `torch`

Occurrences: 13

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         Cache,   ...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ...w     @require_torch_accelerator     @pytest.mark.torch_compile_test     @require_read_token     def test_compile_stat...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `torch_device`

Occurrences: 14

Context: ...   require_torch_large_accelerator,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...ion from parameterized import parameterized  from transformers import AutoTokenizer, DeepseekV3Config, is_torch_...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...enizer, DeepseekV3Config, is_torch_available from transformers.testing_utils import (     cleanup,     require_read_token,    ...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...out_prob=0.1,         type_vocab_size=16,         type_sequence_label_size=2,         num_labels=3,         num_choices=4,  ...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `type_vocab_size`

Occurrences: 4

Context: ...        attention_probs_dropout_prob=0.1,         type_vocab_size=16,         type_sequence_label_size=2,         n...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `unittest`

Occurrences: 9

Context: ...uite for the PyTorch DeepseekV3 model."""  import unittest  import pytest from packaging import version from...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...ializer_range=self.initializer_range,             use_cache=True,             pad_token_id=self.pad_token_id,...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_token_type_ids=False,         u...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...k=True,         use_token_type_ids=False,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=False,         use_labels=True,         vocab_siz...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `v_head_dim`

Occurrences: 6

Context: ...ora_rank=32,         qk_rope_head_dim=16,         v_head_dim=32,         qk_nope_head_dim=32,         n_group=...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `version`

Occurrences: 3

Context: ...ort unittest  import pytest from packaging import version from parameterized import parameterized  from tra...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ..._type_ids=False,         use_labels=True,         vocab_size=99,         hidden_size=32,         intermediate_...

[View in documentation](test_modeling_deepseek_v3.py_docs.md)

