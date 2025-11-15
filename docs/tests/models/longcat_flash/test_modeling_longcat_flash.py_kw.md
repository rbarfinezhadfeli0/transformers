# Keywords: test_modeling_longcat_flash.py

**File**: `tests/models/longcat_flash/test_modeling_longcat_flash.py`
**Keywords extracted**: 146

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 3

Context: ...):     import torch      from transformers import AutoTokenizer, Cache, LongcatFlashForCausalLM, LongcatFlashMode...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ... torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester from ...test_modeling_common...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 Meituan and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `LongCat`

Occurrences: 2

Context: ...tCase):     short_model_id = "hf-internal-testing/LongCat-ShortCat"     # This is a cut-down model that mat...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `LongcatFlash`

Occurrences: 6

Context: ...der the License. """Testing suite for the PyTorch LongcatFlash model."""  import copy import tempfile import uni...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `LongcatFlashConfig`

Occurrences: 3

Context: ...from pytest import mark  from transformers import LongcatFlashConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `LongcatFlashIntegrationTest`

Occurrences: 1

Context: ...ttention_mask=dummy_attention_mask)   @slow class LongcatFlashIntegrationTest(unittest.TestCase):     short_model_id = "hf-inte...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `LongcatFlashModel`

Occurrences: 3

Context: ...rt AutoTokenizer, Cache, LongcatFlashForCausalLM, LongcatFlashModel   class LongcatFlashModelTester(CausalLMModelTest...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `LongcatFlashModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class LongcatFlashModelTest(CausalLMModelTest, unittest.TestCase):     model_...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `LongcatFlashModelTester`

Occurrences: 2

Context: ...ongcatFlashForCausalLM, LongcatFlashModel   class LongcatFlashModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch LongcatFlash model."""  import copy import tempfi...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `ShortCat`

Occurrences: 1

Context: ...    short_model_id = "hf-internal-testing/LongCat-ShortCat"     # This is a cut-down model that matches part...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...l = model_class(config)             with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...LongcatFlashModelTest(CausalLMModelTest, unittest.TestCase):     model_split_percents = [0.5, 0.8]      mode...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...    base_model_class = LongcatFlashModel      def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `_check_past_key_values_for_generate`

Occurrences: 1

Context: ...ad_fast_init_to_base(self):         pass      def _check_past_key_values_for_generate(self, batch_size, past_key_values, seq_length, co...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `_prepare_config_headdim`

Occurrences: 1

Context: ...sh(self):         pass      @staticmethod     def _prepare_config_headdim(config, requested_dim):         # there's specifi...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `add_generation_prompt`

Occurrences: 2

Context: ...y_chat_template(             chat, tokenize=True, add_generation_prompt=True, return_tensors="pt"         ).to(self.model...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `all_generative_model_classes`

Occurrences: 1

Context: ...ort attentions")          for model_class in self.all_generative_model_classes:  # TODO: this test should run on all classes ins...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `apply_chat_template`

Occurrences: 2

Context: ...: "Paris is..."}]         inputs = self.tokenizer.apply_chat_template(             chat, tokenize=True, add_generation_...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...    config = copy.deepcopy(config)         config.attention_dropout = 0          if requested_dim > config.qk_rope_he...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ...   model.eval()         result = model(input_ids, attention_mask=input_mask)         self.parent.assertEqual(resul...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...         dtype=torch.float16,                     attn_implementation="flash_attention_2",                     device_m...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = LongcatFlashModel      def __init__(         se...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ..._sample=False)          response = self.tokenizer.batch_decode(outputs, skip_special_tokens=False)[0]         ex...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `batch_size`

Occurrences: 15

Context: ...f __init__(         self,         parent,         batch_size=2,         seq_length=7,         is_training=True...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...er_range=0.02,         rms_norm_eps=1e-6,         bos_token_id=1,         eos_token_id=2,         pad_token_id=3...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...torch_gpu,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester fro...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `choice_labels`

Occurrences: 6

Context: ...e_ids, input_mask, sequence_labels, token_labels, choice_labels     ):         model = LongcatFlashModel(config=c...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `create_and_check_for_causal_lm`

Occurrences: 1

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_for_causal_lm(         self,         config,         input_ids,...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `create_and_check_model`

Occurrences: 1

Context: ...ad_token_id=self.pad_token_id,         )      def create_and_check_model(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `decoder_attention_mask`

Occurrences: 2

Context: ...      dummy_decoder_attention_mask = inputs_dict["decoder_attention_mask"]                      _ = model(dummy_input, dec...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `decoder_input_ids`

Occurrences: 3

Context: ...           dummy_decoder_input_ids = inputs_dict["decoder_input_ids"]                     dummy_decoder_attention_mas...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `device_map`

Occurrences: 3

Context: ...entation="flash_attention_2",                     device_map="auto",  # small change to ensure device placemen...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `do_sample`

Occurrences: 2

Context: ... = self.model.generate(inputs, max_new_tokens=10, do_sample=False)          response = self.tokenizer.batch_d...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `dummy_attention_mask`

Occurrences: 6

Context: ...nputs_dict[model.main_input_name]                 dummy_attention_mask = inputs_dict.get("attention_mask", torch.ones_li...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `dummy_decoder_attention_mask`

Occurrences: 2

Context: ...uts_dict["decoder_input_ids"]                     dummy_decoder_attention_mask = inputs_dict["decoder_attention_mask"]          ...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `dummy_decoder_input_ids`

Occurrences: 3

Context: ...el.config.is_encoder_decoder:                     dummy_decoder_input_ids = inputs_dict["decoder_input_ids"]               ...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `dummy_input`

Occurrences: 7

Context: ...odel.save_pretrained(tmpdirname)                  dummy_input = inputs_dict[model.main_input_name]             ...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `encoder_attention_mask`

Occurrences: 1

Context: ...bels,         encoder_hidden_states=None,         encoder_attention_mask=None,     ):         model = LongcatFlashForCausa...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `encoder_hidden_states`

Occurrences: 1

Context: ...     token_labels,         choice_labels,         encoder_hidden_states=None,         encoder_attention_mask=None,     ):...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...ms_norm_eps=1e-6,         bos_token_id=1,         eos_token_id=2,         pad_token_id=3,         type_sequence_...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `expected_key_shape`

Occurrences: 2

Context: ...         v_embed_dim = config.v_head_dim          expected_key_shape = (batch_size, config.num_key_value_heads, seq_le...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `expected_num_hidden_layers`

Occurrences: 1

Context: ... 2 * num_layers  # for compatibility         self.expected_num_hidden_layers = 2  # embedding + 2 layers         self.num_atte...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `expected_output`

Occurrences: 4

Context: ...de(outputs, skip_special_tokens=False)[0]         expected_output = "[Round 0] USER:Paris is... ASSISTANT: dig年车龄ju...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `expected_value_shape`

Occurrences: 2

Context: ...key_value_heads, seq_length, k_embed_dim)         expected_value_shape = (batch_size, config.num_key_value_heads, seq_le...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `expert_ffn_hidden_size`

Occurrences: 5

Context: ...en_size=144,         ffn_hidden_size=288,         expert_ffn_hidden_size=48,         num_layers=1,  # We have `self.num_hi...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `ffn_hidden_size`

Occurrences: 5

Context: ...  vocab_size=99,         hidden_size=144,         ffn_hidden_size=288,         expert_ffn_hidden_size=48,         n...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `flash_attn_test`

Occurrences: 1

Context: ...ire_torch_gpu     @require_bitsandbytes     @mark.flash_attn_test     @slow     def test_flash_attn_2_fp32_ln(self)...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...dummy_input)                  model = model_class.from_pretrained(                     tmpdirname,                 ...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `generation_config`

Occurrences: 3

Context: ...type=torch.bfloat16,         )         self.model.generation_config.bos_token_id = 1         self.model.generation_co...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...s         self.num_choices = num_choices      def get_config(self):         return LongcatFlashConfig(        ...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...t_flash_attn_2_fp32_ln(self):         if not self.has_attentions:             self.skipTest(reason="Model architec...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `head_dim`

Occurrences: 6

Context: ...v_head_dim=8,         qk_nope_head_dim=8,         head_dim=4,         n_routed_experts=4,         zero_exper...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...opk=2,         routed_scaling_factor=1.0,         hidden_act="silu",         max_position_embeddings=128,     ...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=144,         ffn_hidden_size=288,         expert_...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `ids_tensor`

Occurrences: 5

Context: ...LMModelTester from ...test_modeling_common import ids_tensor   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...lu",         max_position_embeddings=128,         initializer_range=0.02,         rms_norm_eps=1e-6,         bos_toke...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `input_ids`

Occurrences: 9

Context: ...def create_and_check_model(         self, config, input_ids, token_type_ids, input_mask, sequence_labels, tok...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `input_mask`

Occurrences: 9

Context: ...         self, config, input_ids, token_type_ids, input_mask, sequence_labels, token_labels, choice_labels    ...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `inputs_dict`

Occurrences: 7

Context: ...abels, choice_labels = config_and_inputs          inputs_dict = {"input_ids": input_ids, "attention_mask": inpu...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...upcasting at all                  if model.config.is_encoder_decoder:                     dummy_decoder_input_ids = in...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `is_padding_right`

Occurrences: 2

Context: ... = dummy_attention_mask.shape[0]                  is_padding_right = dummy_attention_mask[:, -1].sum().item() != bat...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...ark  from transformers import LongcatFlashConfig, is_torch_available from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...      batch_size=2,         seq_length=7,         is_training=True,         use_input_mask=True,         use_la...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `k_embed_dim`

Occurrences: 2

Context: ...assertIsInstance(past_key_values, Cache)          k_embed_dim = config.qk_nope_head_dim + config.qk_rope_head_d...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `kv_lora_rank`

Occurrences: 7

Context: ...n_heads=8,         num_key_value_heads=8,         kv_lora_rank=16,         q_lora_rank=48,         qk_rope_head_...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...nput_mask)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `layer_idx`

Occurrences: 3

Context: ...alue_heads, seq_length, v_embed_dim)          for layer_idx in range(config.num_hidden_layers):             s...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...                  dummy_input = inputs_dict[model.main_input_name]                 dummy_attention_mask = inputs_di...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `mark`

Occurrences: 2

Context: ...port tempfile import unittest  from pytest import mark  from transformers import LongcatFlashConfig, is_...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...            outputs = self.model.generate(inputs, max_new_tokens=10, do_sample=False)          response = self.tok...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...ng_factor=1.0,         hidden_act="silu",         max_position_embeddings=128,         initializer_range=0.02,         rms_...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `model_class`

Occurrences: 5

Context: ...ecture does not support attentions")          for model_class in self.all_generative_model_classes:  # TODO: th...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `model_id`

Occurrences: 4

Context: ...ns the larger model might have issues as well     model_id = "meituan-longcat/LongCat-Flash-Chat"      @slow...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     model_split_percents = [0.5, 0.8]      model_tester_class = LongcatFla...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `model_tester`

Occurrences: 1

Context: ...ention 2")             config, inputs_dict = self.model_tester.prepare_config_and_inputs_for_common()           ...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...Case):     model_split_percents = [0.5, 0.8]      model_tester_class = LongcatFlashModelTester      @unittest.skip("Lo...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `moe_topk`

Occurrences: 5

Context: ...ted_experts=4,         zero_expert_num=2,         moe_topk=2,         routed_scaling_factor=1.0,         hid...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `n_routed_experts`

Occurrences: 5

Context: ...  qk_nope_head_dim=8,         head_dim=4,         n_routed_experts=4,         zero_expert_num=2,         moe_topk=2,...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...      ).to(self.model.device)          with torch.no_grad():             outputs = self.model.generate(inpu...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...s` in the body. See `LongcatFlashConfig`.         num_attention_heads=8,         num_key_value_heads=8,         kv_lora...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `num_choices`

Occurrences: 4

Context: ...uence_label_size=2,         num_labels=3,         num_choices=4,     ):         super().__init__(parent)       ...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `num_hidden_layers`

Occurrences: 3

Context: ...n_size=48,         num_layers=1,  # We have `self.num_hidden_layers = 2 * num_layers` in the body. See `LongcatFlashC...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `num_key_value_heads`

Occurrences: 7

Context: ...shConfig`.         num_attention_heads=8,         num_key_value_heads=8,         kv_lora_rank=16,         q_lora_rank=4...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `num_labels`

Occurrences: 4

Context: ...id=3,         type_sequence_label_size=2,         num_labels=3,         num_choices=4,     ):         super()....

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `num_layers`

Occurrences: 7

Context: ...e=288,         expert_ffn_hidden_size=48,         num_layers=1,  # We have `self.num_hidden_layers = 2 * num_l...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `ones_like`

Occurrences: 2

Context: ...on_mask = inputs_dict.get("attention_mask", torch.ones_like(dummy_input))                 batch_size = dummy_...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `pad_token_id`

Occurrences: 6

Context: ...  bos_token_id=1,         eos_token_id=2,         pad_token_id=3,         type_sequence_label_size=2,         nu...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...atch_size                  # To avoid errors with padding_side=="right"                 if is_padding_right:    ...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `past_key_values`

Occurrences: 4

Context: ...ck_past_key_values_for_generate(self, batch_size, past_key_values, seq_length, config):         self.assertIsInstan...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...ls,             choice_labels,         )      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `pytest`

Occurrences: 1

Context: ...import copy import tempfile import unittest  from pytest import mark  from transformers import LongcatFlas...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `q_lora_rank`

Occurrences: 7

Context: ...y_value_heads=8,         kv_lora_rank=16,         q_lora_rank=48,         qk_rope_head_dim=4,         v_head_di...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `qk_head_dim`

Occurrences: 1

Context: ...fig.v_head_dim, requested_dim)             config.qk_head_dim = config.qk_nope_head_dim + config.qk_rope_head_d...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `qk_nope_head_dim`

Occurrences: 9

Context: ...qk_rope_head_dim=4,         v_head_dim=8,         qk_nope_head_dim=8,         head_dim=4,         n_routed_experts=4...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `qk_rope_head_dim`

Occurrences: 9

Context: ... kv_lora_rank=16,         q_lora_rank=48,         qk_rope_head_dim=4,         v_head_dim=8,         qk_nope_head_dim...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `requested_dim`

Occurrences: 9

Context: ...ticmethod     def _prepare_config_headdim(config, requested_dim):         # there's specific head dims due to lor...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `require_bitsandbytes`

Occurrences: 2

Context: ...able from transformers.testing_utils import (     require_bitsandbytes,     require_flash_attn,     require_large_cpu_ra...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `require_flash_attn`

Occurrences: 2

Context: ...ting_utils import (     require_bitsandbytes,     require_flash_attn,     require_large_cpu_ram,     require_torch,   ...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `require_large_cpu_ram`

Occurrences: 2

Context: ...require_bitsandbytes,     require_flash_attn,     require_large_cpu_ram,     require_torch,     require_torch_gpu,     sl...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...equire_flash_attn,     require_large_cpu_ram,     require_torch,     require_torch_gpu,     slow,     torch_devic...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `require_torch_gpu`

Occurrences: 2

Context: ...    require_large_cpu_ram,     require_torch,     require_torch_gpu,     slow,     torch_device, )  from ...causal_lm...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ... chat, tokenize=True, add_generation_prompt=True, return_tensors="pt"         ).to(self.model.device)          wit...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `rms_norm_eps`

Occurrences: 5

Context: ...ings=128,         initializer_range=0.02,         rms_norm_eps=1e-6,         bos_token_id=1,         eos_token_i...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `routed_scaling_factor`

Occurrences: 5

Context: ...   zero_expert_num=2,         moe_topk=2,         routed_scaling_factor=1.0,         hidden_act="silu",         max_posit...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                  dummy_input = inputs...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `seq_length`

Occurrences: 11

Context: ...lf,         parent,         batch_size=2,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `sequence_labels`

Occurrences: 6

Context: ...f, config, input_ids, token_type_ids, input_mask, sequence_labels, token_labels, choice_labels     ):         model...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `short_model_id`

Occurrences: 2

Context: ...ngcatFlashIntegrationTest(unittest.TestCase):     short_model_id = "hf-internal-testing/LongCat-ShortCat"     # Th...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...  response = self.tokenizer.batch_decode(outputs, skip_special_tokens=False)[0]         expected_output = "[Round 0] US...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...yTorch LongcatFlash model."""  import copy import tempfile import unittest  from pytest import mark  from tr...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `test_cpu_offload`

Occurrences: 1

Context: ...ly in forward which prevents offloading")     def test_cpu_offload(self):         pass      @unittest.skip("LongcatF...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `test_disk_offload_bin`

Occurrences: 1

Context: ...ly in forward which prevents offloading")     def test_disk_offload_bin(self):         pass      @unittest.skip("LongcatF...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `test_disk_offload_safetensors`

Occurrences: 1

Context: ...ly in forward which prevents offloading")     def test_disk_offload_safetensors(self):         pass      @unittest.skip("Most pro...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `test_eager_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...d router does not ignore padding tokens")     def test_eager_padding_matches_padding_free_with_position_ids(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `test_flash_attn_2_fp32_ln`

Occurrences: 1

Context: ...bytes     @mark.flash_attn_test     @slow     def test_flash_attn_2_fp32_ln(self):         if not self.has_attentions:       ...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `test_longcat_generation_cpu`

Occurrences: 1

Context: ...ut)      @slow     @require_large_cpu_ram     def test_longcat_generation_cpu(self):         # takes absolutely forever and a l...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ...rt CausalLMModelTest, CausalLMModelTester from ...test_modeling_common import ids_tensor   if is_torch_available():     ...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `test_save_load_fast_init_from_base`

Occurrences: 1

Context: ...complex numbers, which breaks this test")     def test_save_load_fast_init_from_base(self):         pass      @unittest.skip("LongcatF...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `test_save_load_fast_init_to_base`

Occurrences: 1

Context: ...complex numbers, which breaks this test")     def test_save_load_fast_init_to_base(self):         pass      def _check_past_key_valu...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `test_sdpa_can_dispatch_on_flash`

Occurrences: 1

Context: ...h on flash due to unsupported head dims")     def test_sdpa_can_dispatch_on_flash(self):         pass      @staticmethod     def _p...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `test_shortcat_generation`

Occurrences: 1

Context: ...an-longcat/LongCat-Flash-Chat"      @slow     def test_shortcat_generation(self):         self.model = LongcatFlashForCausal...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ... receive gradients with small test data")     def test_training_gradient_checkpointing(self):         pass      @unittest.skip("MoE expe...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ... receive gradients with small test data")     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip("MoE expe...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ... receive gradients with small test data")     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @unittest.skip("LongcatF...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...FlashConfig, is_torch_available from transformers.testing_utils import (     require_bitsandbytes,     require_fl...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `token_labels`

Occurrences: 7

Context: ...ids, token_type_ids, input_mask, sequence_labels, token_labels, choice_labels     ):         model = LongcatFlas...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `token_type_ids`

Occurrences: 5

Context: ...and_check_model(         self, config, input_ids, token_type_ids, input_mask, sequence_labels, token_labels, choic...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `torch`

Occurrences: 10

Context: ... ids_tensor   if is_torch_available():     import torch      from transformers import AutoTokenizer, Cach...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `torch_device`

Occurrences: 4

Context: ...quire_torch,     require_torch_gpu,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModel...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...le import unittest  from pytest import mark  from transformers import LongcatFlashConfig, is_torch_available fro...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...mport LongcatFlashConfig, is_torch_available from transformers.testing_utils import (     require_bitsandbytes,     require_fl...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...  eos_token_id=2,         pad_token_id=3,         type_sequence_label_size=2,         num_labels=3,         num_choices=4,  ...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `unittest`

Occurrences: 13

Context: ...ash model."""  import copy import tempfile import unittest  from pytest import mark  from transformers impor...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `v_embed_dim`

Occurrences: 2

Context: ...k_nope_head_dim + config.qk_rope_head_dim         v_embed_dim = config.v_head_dim          expected_key_shape =...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `v_head_dim`

Occurrences: 8

Context: ...lora_rank=48,         qk_rope_head_dim=4,         v_head_dim=8,         qk_nope_head_dim=8,         head_dim=4...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ...input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=144,         ffn_hidden_s...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

### `zero_expert_num`

Occurrences: 5

Context: ...  head_dim=4,         n_routed_experts=4,         zero_expert_num=2,         moe_topk=2,         routed_scaling_fac...

[View in documentation](test_modeling_longcat_flash.py_docs.md)

