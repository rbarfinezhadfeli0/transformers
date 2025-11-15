# Keywords: test_modeling_deepseek_v2.py

**File**: `tests/models/deepseek_v2/test_modeling_deepseek_v2.py`
**Keywords extracted**: 100

---

## Keyword Index

### `AssertionError`

Occurrences: 3

Context: ...l_freqs_cis_short)         with self.assertRaises(AssertionError):             torch.testing.assert_close(ntk_freq...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...):     import torch      from transformers import AutoTokenizer, DeepseekV2ForCausalLM, DeepseekV2Model     from ...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `BitsAndBytesConfig`

Occurrences: 4

Context: ...unittest  import pytest  from transformers import BitsAndBytesConfig, Cache, is_torch_available from transformers.test...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ...ow, torch_device  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   if is_torch_available():  ...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `DeepSeek`

Occurrences: 5

Context: ...izer = AutoTokenizer.from_pretrained("deepseek-ai/DeepSeek-V2-Lite")         model = DeepseekV2ForCausalLM.f...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `DeepseekV2IntegrationTest`

Occurrences: 1

Context: ...quire_read_token @require_torch_accelerator class DeepseekV2IntegrationTest(unittest.TestCase):     def test_deepseek_v2_lite...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `DeepseekV2ModelTest`

Occurrences: 1

Context: ...ead_dim = qk_rope_head_dim   @require_torch class DeepseekV2ModelTest(CausalLMModelTest, unittest.TestCase):     test_a...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `DeepseekV2ModelTester`

Occurrences: 2

Context: ...pseek_v2 import DeepseekV2RotaryEmbedding   class DeepseekV2ModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `DeepseekV2RotaryEmbedding`

Occurrences: 5

Context: ...rs.models.deepseek_v2.modeling_deepseek_v2 import DeepseekV2RotaryEmbedding   class DeepseekV2ModelTester(CausalLMModelTester...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch DeepSeekV2 model."""  import unittest  import pyt...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...s DeepseekV2ModelTest(CausalLMModelTest, unittest.TestCase):     test_all_params_have_gradient = False     m...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...      base_model_class = DeepseekV2Model      def __init__(         self,         parent,         n_routed_e...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `_check_past_key_values_for_generate`

Occurrences: 1

Context: ...usalLM if is_torch_available() else None      def _check_past_key_values_for_generate(self, batch_size, past_key_values, seq_length, co...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `assert_close`

Occurrences: 9

Context: ..._rope(x, position_ids_long)         torch.testing.assert_close(original_freqs_cis_short, original_freqs_cis_long...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...itsAndBytesConfig(load_in_8bit=True),             attn_implementation="eager",         )          with torch.no_grad():...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `attribute`

Occurrences: 1

Context: ...matches_params()         # Put them back in class attribute         config.base_model_tp_plan.update({"layers...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = DeepseekV2Model      def __init__(         self...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `base_model_tp_plan`

Occurrences: 2

Context: ...onfig.q_lora_rank is not None:             config.base_model_tp_plan.pop("layers.*.self_attn.q_proj")         super()....

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ..._sample=False)         generated_text = tokenizer.batch_decode(generated_ids, skip_special_tokens=True)         ...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...    def _check_past_key_values_for_generate(self, batch_size, past_key_values, seq_length, config):         ""...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...re_torch_accelerator, slow, torch_device  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   i...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `device_map`

Occurrences: 3

Context: ...      "deepseek-ai/DeepSeek-V2-Lite",             device_map=torch_device,             dtype=torch.bfloat16,  ...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `do_sample`

Occurrences: 2

Context: ...model.generate(**model_inputs, max_new_tokens=50, do_sample=False)         generated_text = tokenizer.batch_d...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `expected_common_shape`

Occurrences: 3

Context: ... (batch, head, seq_length, head_features)         expected_common_shape = (             batch_size,             getattr(c...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `expected_key_shape`

Occurrences: 2

Context: ...heads),             seq_length,         )         expected_key_shape = expected_common_shape + (config.qk_nope_head_di...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `expected_value_shape`

Occurrences: 2

Context: ...nope_head_dim + config.qk_rope_head_dim,)         expected_value_shape = expected_common_shape + (config.v_head_dim,)   ...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...]  # fmt: skip          tokenizer = AutoTokenizer.from_pretrained("deepseek-ai/DeepSeek-V2-Lite")         model = D...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `generated_ids`

Occurrences: 4

Context: ...t, return_tensors="pt").to(model.device)          generated_ids = model.generate(**model_inputs, max_new_tokens=5...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `generated_text`

Occurrences: 4

Context: ...puts, max_new_tokens=50, do_sample=False)         generated_text = tokenizer.batch_decode(generated_ids, skip_spec...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `head_features`

Occurrences: 1

Context: ...lues, Cache)          # (batch, head, seq_length, head_features)         expected_common_shape = (             ba...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...D_TEXT)      def test_logits_eager(self):         input_ids = [1, 306, 4658, 278, 6593, 310, 2834, 338]      ...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `input_text`

Occurrences: 2

Context: ...ytesConfig(load_in_8bit=True),         )          input_text = [             "An attention function can be des...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `inv_freq`

Occurrences: 3

Context: ... increase         # with scaling_factor (or that `inv_freq` decreases)         config.rope_parameters = {"ro...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...om transformers import BitsAndBytesConfig, Cache, is_torch_available from transformers.testing_utils import require_re...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `kv_lora_rank`

Occurrences: 3

Context: ...      parent,         n_routed_experts=8,         kv_lora_rank=32,         q_lora_rank=16,         qk_nope_head_...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `linear_freqs_cis_long`

Occurrences: 2

Context: ...inear_scaling_rope(x, position_ids_short)         linear_freqs_cis_long = linear_scaling_rope(x, position_ids_long)      ...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `linear_freqs_cis_short`

Occurrences: 2

Context: ...Embedding(config=config).to(torch_device)         linear_freqs_cis_short = linear_scaling_rope(x, position_ids_short)     ...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `linear_scaling_rope`

Occurrences: 3

Context: ...heta": 10000.0, "factor": scaling_factor}         linear_scaling_rope = DeepseekV2RotaryEmbedding(config=config).to(tor...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `long_input_length`

Occurrences: 2

Context: ...ctor = 10         short_input_length = 10         long_input_length = int(config.max_position_embeddings * 1.5)      ...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...   generated_ids = model.generate(**model_inputs, max_new_tokens=50, do_sample=False)         generated_text = tok...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...ength = 10         long_input_length = int(config.max_position_embeddings * 1.5)          # Inputs         x = torch.randn(...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `model_inputs`

Occurrences: 2

Context: ... are all vectors."  # fmt: skip         ]         model_inputs = tokenizer(input_text, return_tensors="pt").to(m...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ...   model_tester_class = DeepseekV2ModelTester     model_split_percents = [0.5, 0.7, 0.8]      # used in `test_torch_comp...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `model_tester`

Occurrences: 2

Context: ...iginal test.         """         config, _ = self.model_tester.prepare_config_and_inputs_for_common()         sc...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...e):     test_all_params_have_gradient = False     model_tester_class = DeepseekV2ModelTester     model_split_percents ...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `n_routed_experts`

Occurrences: 3

Context: ...f __init__(         self,         parent,         n_routed_experts=8,         kv_lora_rank=32,         q_lora_rank=1...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...ementation="eager",         )          with torch.no_grad():             out = model(torch.tensor([input_id...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `ntk_freqs_cis_long`

Occurrences: 2

Context: ...= ntk_scaling_rope(x, position_ids_short)         ntk_freqs_cis_long = ntk_scaling_rope(x, position_ids_long)         ...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `ntk_freqs_cis_short`

Occurrences: 2

Context: ...Embedding(config=config).to(torch_device)         ntk_freqs_cis_short = ntk_scaling_rope(x, position_ids_short)        ...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `ntk_scaling_rope`

Occurrences: 4

Context: ...heta": 10000.0, "factor": scaling_factor}         ntk_scaling_rope = DeepseekV2RotaryEmbedding(config=config).to(tor...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...    getattr(config, "num_key_value_heads", config.num_attention_heads),             seq_length,         )         expec...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...         batch_size,             getattr(config, "num_key_value_heads", config.num_attention_heads),             seq_le...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `original_freqs_cis_long`

Occurrences: 4

Context: ...rt = original_rope(x, position_ids_short)         original_freqs_cis_long = original_rope(x, position_ids_long)         tor...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `original_freqs_cis_short`

Occurrences: 4

Context: ...Embedding(config=config).to(torch_device)         original_freqs_cis_short = original_rope(x, position_ids_short)         or...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `original_rope`

Occurrences: 4

Context: ...(0)          # Sanity check original RoPE         original_rope = DeepseekV2RotaryEmbedding(config=config).to(tor...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...ined(             "deepseek-ai/DeepSeek-V2-Lite", pad_token="</s>", padding_side="right"         )          m...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ..."deepseek-ai/DeepSeek-V2-Lite", pad_token="</s>", padding_side="right"         )          model = DeepseekV2ForC...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `past_key_values`

Occurrences: 3

Context: ...ck_past_key_values_for_generate(self, batch_size, past_key_values, seq_length, config):         """Needs to be over...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `position_ids_long`

Occurrences: 7

Context: ...s_short = position_ids_short.unsqueeze(0)         position_ids_long = torch.arange(long_input_length, dtype=torch.lon...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `position_ids_short`

Occurrences: 7

Context: ...clusively to get the dtype and the device         position_ids_short = torch.arange(short_input_length, dtype=torch.lo...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...        """         config, _ = self.model_tester.prepare_config_and_inputs_for_common()         scaling_factor = 10         short_input...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...rch DeepSeekV2 model."""  import unittest  import pytest  from transformers import BitsAndBytesConfig, Cac...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `q_lora_rank`

Occurrences: 4

Context: ...outed_experts=8,         kv_lora_rank=32,         q_lora_rank=16,         qk_nope_head_dim=64,         qk_rope_...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...config.base_model_tp_plan.pop("layers.*.self_attn.q_proj")         super().test_tp_plan_matches_params()  ...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `qk_nope_head_dim`

Occurrences: 4

Context: ... kv_lora_rank=32,         q_lora_rank=16,         qk_nope_head_dim=64,         qk_rope_head_dim=64,     ):         s...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `qk_rope_head_dim`

Occurrences: 4

Context: ...ora_rank=16,         qk_nope_head_dim=64,         qk_rope_head_dim=64,     ):         super().__init__(parent=parent...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `quantization_config`

Occurrences: 3

Context: ...ce,             dtype=torch.bfloat16,             quantization_config=BitsAndBytesConfig(load_in_8bit=True),         ) ...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `require_read_token`

Occurrences: 2

Context: ..._available from transformers.testing_utils import require_read_token, require_torch, require_torch_accelerator, slow, ...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...sformers.testing_utils import require_read_token, require_torch, require_torch_accelerator, slow, torch_device  f...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...g_utils import require_read_token, require_torch, require_torch_accelerator, slow, torch_device  from ...causal_lm_tester imp...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...   ]         model_inputs = tokenizer(input_text, return_tensors="pt").to(model.device)          generated_ids = m...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `rope_parameters`

Occurrences: 3

Context: ...tion with index "x/scaling_factor"         config.rope_parameters = {"rope_type": "linear", "rope_theta": 10000.0, ...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `rope_theta`

Occurrences: 3

Context: ...config.rope_parameters = {"rope_type": "linear", "rope_theta": 10000.0, "factor": scaling_factor}         line...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `rope_type`

Occurrences: 3

Context: ...caling_factor"         config.rope_parameters = {"rope_type": "linear", "rope_theta": 10000.0, "factor": scal...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `scaling_factor`

Occurrences: 6

Context: ...er.prepare_config_and_inputs_for_common()         scaling_factor = 10         short_input_length = 10         long...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...          config.base_model_tp_plan.pop("layers.*.self_attn.q_proj")         super().test_tp_plan_matches_par...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ...s_for_generate(self, batch_size, past_key_values, seq_length, config):         """Needs to be overridden as de...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `short_input_length`

Occurrences: 5

Context: ..._for_common()         scaling_factor = 10         short_input_length = 10         long_input_length = int(config.max_p...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...ated_text = tokenizer.batch_decode(generated_ids, skip_special_tokens=True)         self.assertEqual(generated_text, EX...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `test_all_params_have_gradient`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     test_all_params_have_gradient = False     model_tester_class = DeepseekV2ModelT...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `test_batch_fa2`

Occurrences: 1

Context: ...), EXPECTED_SLICE, atol=1e-3, rtol=1e-3)      def test_batch_fa2(self):         EXPECTED_TEXT = [             "Sim...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `test_deepseek_v2_lite`

Occurrences: 1

Context: ...seekV2IntegrationTest(unittest.TestCase):     def test_deepseek_v2_lite(self):         EXPECTED_TEXT = ['An attention fun...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `test_logits_eager`

Occurrences: 1

Context: ...sertEqual(generated_text, EXPECTED_TEXT)      def test_logits_eager(self):         input_ids = [1, 306, 4658, 278, 65...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `test_model_rope_scaling_frequencies`

Occurrences: 1

Context: ...ayer.values.shape, expected_value_shape)      def test_model_rope_scaling_frequencies(self):         """         Overwritten: DeepseekV...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `test_torch_compile_for_training`

Occurrences: 2

Context: ..._split_percents = [0.5, 0.7, 0.8]      # used in `test_torch_compile_for_training`     _torch_compile_train_cls = DeepseekV2ForCaus...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `test_tp_plan_matches_params`

Occurrences: 2

Context: ...compile_for_training(self):         pass      def test_tp_plan_matches_params(self):         """Need to overwrite as the plan c...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...nfig, Cache, is_torch_available from transformers.testing_utils import require_read_token, require_torch, require...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `torch`

Occurrences: 23

Context: ...ModelTester   if is_torch_available():     import torch      from transformers import AutoTokenizer, Deep...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ...p("Dynamic control flow in MoE")     @pytest.mark.torch_compile_test     def test_torch_compile_for_training(self):   ...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `torch_device`

Occurrences: 14

Context: ..., require_torch, require_torch_accelerator, slow, torch_device  from ...causal_lm_tester import CausalLMModelTes...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...2 model."""  import unittest  import pytest  from transformers import BitsAndBytesConfig, Cache, is_torch_availa...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `transformers.models.deepseek_v2.modeling_deepseek_v2`

Occurrences: 1

Context: ..., DeepseekV2ForCausalLM, DeepseekV2Model     from transformers.models.deepseek_v2.modeling_deepseek_v2 import DeepseekV2RotaryEmbedding   class Deepseek...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...itsAndBytesConfig, Cache, is_torch_available from transformers.testing_utils import require_read_token, require_torch, require...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...uite for the PyTorch DeepSeekV2 model."""  import unittest  import pytest  from transformers import BitsAndB...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `v_head_dim`

Occurrences: 1

Context: ...ted_value_shape = expected_common_shape + (config.v_head_dim,)          for layer in past_key_values.layers:  ...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `yarn_freqs_cis_long`

Occurrences: 3

Context: ... yarn_scaling_rope(x, position_ids_short)         yarn_freqs_cis_long = yarn_scaling_rope(x, position_ids_long)        ...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `yarn_freqs_cis_short`

Occurrences: 3

Context: ...Embedding(config=config).to(torch_device)         yarn_freqs_cis_short = yarn_scaling_rope(x, position_ids_short)       ...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

### `yarn_scaling_rope`

Occurrences: 3

Context: ...heta": 10000.0, "factor": scaling_factor}         yarn_scaling_rope = DeepseekV2RotaryEmbedding(config=config).to(tor...

[View in documentation](test_modeling_deepseek_v2.py_docs.md)

