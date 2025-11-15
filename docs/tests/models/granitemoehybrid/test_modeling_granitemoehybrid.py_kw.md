# Keywords: test_modeling_granitemoehybrid.py

**File**: `tests/models/granitemoehybrid/test_modeling_granitemoehybrid.py`
**Keywords extracted**: 82

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ...st  import pytest  from transformers import (     AutoTokenizer,     GraniteMoeHybridConfig,     is_torch_availab...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `BambaModelTest`

Occurrences: 3

Context: ...n from ...models.bamba.test_modeling_bamba import BambaModelTest, BambaModelTester   if is_torch_available():     ...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `BambaModelTester`

Occurrences: 3

Context: ....bamba.test_modeling_bamba import BambaModelTest, BambaModelTester   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...models.bamba.test_modeling_bamba import B...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `GraniteMoeHybrid`

Occurrences: 3

Context: ...der the License. """Testing suite for the PyTorch GraniteMoeHybrid model."""  import unittest  import pytest  from t...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `GraniteMoeHybridConfig`

Occurrences: 3

Context: ...from transformers import (     AutoTokenizer,     GraniteMoeHybridConfig,     is_torch_available, ) from transformers.test...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `GraniteMoeHybridIntegrationTest`

Occurrences: 1

Context: ...s are not yet released") @require_torch_gpu class GraniteMoeHybridIntegrationTest(unittest.TestCase):     @slow     def test_model_...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `GraniteMoeHybridModel`

Occurrences: 4

Context: ...rt (         GraniteMoeHybridForCausalLM,         GraniteMoeHybridModel,     )     from transformers.models.granitemoehyb...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `GraniteMoeHybridModelTest`

Occurrences: 1

Context: ...elf.layer_types,         )   @require_torch class GraniteMoeHybridModelTest(BambaModelTest, GenerationTesterMixin, unittest.T...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `GraniteMoeHybridModelTester`

Occurrences: 2

Context: ...d import HybridMambaAttentionDynamicCache   class GraniteMoeHybridModelTester(BambaModelTester):     config_class = GraniteMoeH...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `HybridMambaAttentionDynamicCache`

Occurrences: 2

Context: ...granitemoehybrid.modeling_granitemoehybrid import HybridMambaAttentionDynamicCache   class GraniteMoeHybridModelTester(BambaModelTes...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch GraniteMoeHybrid model."""  import unittest  impo...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(BambaModelTest, GenerationTesterMixin, unittest.TestCase):     model_tester_class = GraniteMoeHybridModelT...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... disallowed layers."""         with pytest.raises(ValueError):             GraniteMoeHybridConfig(layer_types=...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...l_lm_class = GraniteMoeHybridForCausalLM      def __init__(         self,         parent,         use_cache=...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `_check_past_key_values_for_generate`

Occurrences: 1

Context: ..._torch_available()         else {}     )      def _check_past_key_values_for_generate(self, batch_size, past_key_values, seq_length, co...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `_update_layer_configs`

Occurrences: 2

Context: ...types         self.use_cache = use_cache      def _update_layer_configs(self):         super()._update_layer_configs()   ...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...el_tester_class = GraniteMoeHybridModelTester     all_model_classes = (         (             GraniteMoeHybridModel, ...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ....3062, -2.6338]         ])          torch.testing.assert_close(EXPECTED_MEAN.to(torch_device), out.logits.float(...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `attention_shape`

Occurrences: 3

Context: ...idden_size // config.num_attention_heads)         attention_shape = (batch_size, num_heads, seq_length, head_dim)  ...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `attn_layer_indices`

Occurrences: 2

Context: ...   # GraniteMoeHybrid uses layer_types instead of attn_layer_indices         self.layer_types = ["mamba"] * self.num_h...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ...    def _check_past_key_values_for_generate(self, batch_size, past_key_values, seq_length, config):         se...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...raniteMoeHybridModelTester(BambaModelTester):     config_class = GraniteMoeHybridConfig     if is_torch_availabl...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `conv_shape`

Occurrences: 2

Context: ...h_size, num_heads, seq_length, head_dim)          conv_shape = (             batch_size,             config.ma...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `conv_states`

Occurrences: 1

Context: ...                 self.assertEqual(past_key_values.conv_states[idx].shape, conv_shape)                 self.asse...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `device_map`

Occurrences: 2

Context: ...M.from_pretrained("ibm-granite/granite-4.0-tiny", device_map="auto")          with torch.no_grad():           ...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...model.generate(**model_inputs, max_new_tokens=16, do_sample=False)         text = tokenizer.decode(generated_...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `for_causal_lm_class`

Occurrences: 1

Context: ...      model_class = GraniteMoeHybridModel         for_causal_lm_class = GraniteMoeHybridForCausalLM      def __init__( ...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...225]          model = GraniteMoeHybridForCausalLM.from_pretrained("ibm-granite/granite-4.0-tiny", device_map="auto"...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...ice)          # greedy generation outputs         generated_ids = model.generate(**model_inputs, max_new_tokens=1...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...     self.layer_types[idx] = "attention"      def get_config(self):         return super().get_config(        ...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...icCache)          # (batch, kv heads, seq_length, head_dim)         num_heads = getattr(config, "num_key_val...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...    head_dim = getattr(config, "head_dim", config.hidden_size // config.num_attention_heads)         attention_...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...   @slow     def test_model_logits(self):         input_ids = [31390, 631, 4162, 30, 322, 25342, 432, 1875, 4...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...   AutoTokenizer,     GraniteMoeHybridConfig,     is_torch_available, ) from transformers.testing_utils import (     r...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `key_cache`

Occurrences: 1

Context: ...                 self.assertEqual(past_key_values.key_cache[idx].shape, attention_shape)                 self...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `layer_types`

Occurrences: 9

Context: ...se,         shared_intermediate_size=174,         layer_types=None,     ):         super().__init__(parent)    ...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `layers_block_type`

Occurrences: 1

Context: ...ange(len(past_key_values)):             if config.layers_block_type[idx] == "mamba":                 self.assertEqual...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `mamba_d_conv`

Occurrences: 1

Context: ...groups * config.mamba_d_state,             config.mamba_d_conv,         )         ssm_shape = (batch_size, confi...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `mamba_d_head`

Occurrences: 1

Context: ...shape = (batch_size, config.mamba_n_heads, config.mamba_d_head, config.mamba_d_state)          self.assertTrue(c...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `mamba_d_state`

Occurrences: 2

Context: ....hidden_size + 2 * config.mamba_n_groups * config.mamba_d_state,             config.mamba_d_conv,         )      ...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `mamba_expand`

Occurrences: 1

Context: ...pe = (             batch_size,             config.mamba_expand * config.hidden_size + 2 * config.mamba_n_groups ...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `mamba_n_groups`

Occurrences: 1

Context: ...ig.mamba_expand * config.hidden_size + 2 * config.mamba_n_groups * config.mamba_d_state,             config.mamba_...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `mamba_n_heads`

Occurrences: 1

Context: ...        )         ssm_shape = (batch_size, config.mamba_n_heads, config.mamba_d_head, config.mamba_d_state)      ...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...   generated_ids = model.generate(**model_inputs, max_new_tokens=16, do_sample=False)         text = tokenizer.dec...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `model_class`

Occurrences: 1

Context: ...HybridConfig     if is_torch_available():         model_class = GraniteMoeHybridModel         for_causal_lm_cla...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `model_inputs`

Occurrences: 2

Context: ...ite/granite-4.0-tiny", device_map="auto")         model_inputs = tokenizer(prompt, return_tensors="pt").to(model...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...t, GenerationTesterMixin, unittest.TestCase):     model_tester_class = GraniteMoeHybridModelTester     all_model_class...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `modeling_granitemoehybrid`

Occurrences: 1

Context: ...  )     from transformers.models.granitemoehybrid.modeling_granitemoehybrid import HybridMambaAttentionDynamicCache   class G...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...4.0-tiny", device_map="auto")          with torch.no_grad():             out = model(torch.tensor([input_id...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...s = getattr(config, "num_key_value_heads", config.num_attention_heads)         head_dim = getattr(config, "head_dim", c...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `num_heads`

Occurrences: 2

Context: ...# (batch, kv heads, seq_length, head_dim)         num_heads = getattr(config, "num_key_value_heads", config.n...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...dices         self.layer_types = ["mamba"] * self.num_hidden_layers         for idx in self.attn_layer_indices:      ...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...h, head_dim)         num_heads = getattr(config, "num_key_value_heads", config.num_attention_heads)         head_dim = ...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `past_key_values`

Occurrences: 8

Context: ...ck_past_key_values_for_generate(self, batch_size, past_key_values, seq_length, config):         self.assertIsInstan...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": G...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...aniteMoeHybrid model."""  import unittest  import pytest  from transformers import (     AutoTokenizer,   ...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...e, ) from transformers.testing_utils import (     require_torch,     require_torch_gpu,     slow,     torch_devic...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `require_torch_gpu`

Occurrences: 2

Context: ...ers.testing_utils import (     require_torch,     require_torch_gpu,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...="auto")         model_inputs = tokenizer(prompt, return_tensors="pt").to(model.device)          # greedy generati...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ...s_for_generate(self, batch_size, past_key_values, seq_length, config):         self.assertIsInstance(past_key_...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `shared_intermediate_size`

Occurrences: 5

Context: ...         parent,         use_cache=False,         shared_intermediate_size=174,         layer_types=None,     ):         sup...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...        text = tokenizer.decode(generated_ids[0], skip_special_tokens=True)          self.assertEqual(EXPECTED_TEXT_COM...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `ssm_shape`

Occurrences: 2

Context: ...           config.mamba_d_conv,         )         ssm_shape = (batch_size, config.mamba_n_heads, config.mamba...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `ssm_states`

Occurrences: 1

Context: ...                 self.assertEqual(past_key_values.ssm_states[idx].shape, ssm_shape)             else:         ...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `test_config_requires_mamba_or_attention_layers`

Occurrences: 1

Context: ...value_cache[idx].shape, attention_shape)      def test_config_requires_mamba_or_attention_layers(self):         """Ensure we can't create a config...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `test_model_generation`

Occurrences: 1

Context: ...=1e-3,             )         )      @slow     def test_model_generation(self):         EXPECTED_TEXT_COMPLETION = (      ...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `test_model_logits`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_model_logits(self):         input_ids = [31390, 631, 4162, 30,...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `test_modeling_bamba`

Occurrences: 1

Context: ...import GenerationTesterMixin from ...models.bamba.test_modeling_bamba import BambaModelTest, BambaModelTester   if is_t...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...models.bamba...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...nfig,     is_torch_available, ) from transformers.testing_utils import (     require_torch,     require_torch_gpu...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `torch`

Occurrences: 7

Context: ...ModelTester   if is_torch_available():     import torch      from transformers import (         GraniteMo...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `torch_device`

Occurrences: 4

Context: ...quire_torch,     require_torch_gpu,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...d model."""  import unittest  import pytest  from transformers import (     AutoTokenizer,     GraniteMoeHybridC...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `transformers.models.granitemoehybrid.modeling_granitemoehybrid`

Occurrences: 1

Context: ...LM,         GraniteMoeHybridModel,     )     from transformers.models.granitemoehybrid.modeling_granitemoehybrid import HybridMambaAttentionDynamicCache   class G...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...teMoeHybridConfig,     is_torch_available, ) from transformers.testing_utils import (     require_torch,     require_torch_gpu...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...or the PyTorch GraniteMoeHybrid model."""  import unittest  import pytest  from transformers import (     Au...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ...f __init__(         self,         parent,         use_cache=False,         shared_intermediate_size=174,     ...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

### `value_cache`

Occurrences: 1

Context: ...                 self.assertEqual(past_key_values.value_cache[idx].shape, attention_shape)      def test_config...

[View in documentation](test_modeling_granitemoehybrid.py_docs.md)

