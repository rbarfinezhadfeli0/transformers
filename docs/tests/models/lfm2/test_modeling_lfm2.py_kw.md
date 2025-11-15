# Keywords: test_modeling_lfm2.py

**File**: `tests/models/lfm2/test_modeling_lfm2.py`
**Keywords extracted**: 61

---

## Keyword Index

### `CausalLMModelTest`

Occurrences: 2

Context: ... torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   if is_torch_available():  ...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `Lfm2ForCausalLM`

Occurrences: 2

Context: ...):     import torch      from transformers import Lfm2ForCausalLM, Lfm2Model     from transformers.models.lfm2.mode...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `Lfm2HybridConvCache`

Occurrences: 6

Context: ...rom transformers.models.lfm2.modeling_lfm2 import Lfm2HybridConvCache   class Lfm2ModelTester(CausalLMModelTester):    ...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `Lfm2IntegrationTest`

Occurrences: 1

Context: ...torch_accelerator @require_read_token @slow class Lfm2IntegrationTest(unittest.TestCase):     pass ...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `Lfm2ModelTest`

Occurrences: 1

Context: ....layer_types = layer_types   @require_torch class Lfm2ModelTest(CausalLMModelTest, unittest.TestCase):     model_...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `Lfm2ModelTester`

Occurrences: 2

Context: ....modeling_lfm2 import Lfm2HybridConvCache   class Lfm2ModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch LLaMA model."""  import unittest  from transforme...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...h class Lfm2ModelTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = Lfm2ModelTester     # ...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...e(cache2, Lfm2HybridConvCache):             raise ValueError("The wrong cache is being used!")          if not...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...():         base_model_class = Lfm2Model      def __init__(         self,         parent,         layer_type...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `_check_caches_are_equal`

Occurrences: 1

Context: ..._values.conv_cache[i].shape, conv_shape)      def _check_caches_are_equal(self, cache1: Lfm2HybridConvCache, cache2: Lfm2Hy...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `_check_past_key_values_for_generate`

Occurrences: 1

Context: ...usalLM if is_torch_available() else None      def _check_past_key_values_for_generate(self, batch_size, past_key_values, seq_length, co...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...q_length", None)          for model_class in self.all_model_classes:             inputs_dict["output_attentions"] = T...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `assert_close`

Occurrences: 3

Context: ...x in range(num_layers):             torch.testing.assert_close(cache1.key_cache[idx], cache2.key_cache[idx])    ...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `attention_shape`

Occurrences: 3

Context: ...idden_size // config.num_attention_heads)         attention_shape = (batch_size, num_heads, seq_length, head_dim)  ...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...         model = model_class._from_config(config, attn_implementation="eager").to(torch_device).eval()             conf...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = Lfm2Model      def __init__(         self,     ...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...    def _check_past_key_values_for_generate(self, batch_size, past_key_values, seq_length, config):         se...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...celerator,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   i...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `conv_cache`

Occurrences: 3

Context: ...                 self.assertEqual(past_key_values.conv_cache[i].shape, conv_shape)      def _check_caches_are_...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `conv_shape`

Occurrences: 2

Context: ...ch_size, num_heads, seq_length, head_dim)         conv_shape = (batch_size, config.hidden_size, config.conv_L_...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `full_attention`

Occurrences: 5

Context: ...      self,         parent,         layer_types=["full_attention", "conv"],     ):         super().__init__(parent...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...nvCache)          # (batch, kv heads, seq_length, head_dim)         num_heads = getattr(config, "num_key_val...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...    head_dim = getattr(config, "head_dim", config.hidden_size // config.num_attention_heads)         attention_...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `inputs_dict`

Occurrences: 9

Context: ...tention and short-conv layers."""         config, inputs_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...el."""  import unittest  from transformers import is_torch_available from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `key_cache`

Occurrences: 3

Context: ...                 self.assertEqual(past_key_values.key_cache[i].shape, attention_shape)                 self.a...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `layer_types`

Occurrences: 7

Context: ...f __init__(         self,         parent,         layer_types=["full_attention", "conv"],     ):         super(...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `model_class`

Occurrences: 7

Context: ...lf.model_tester, "seq_length", None)          for model_class in self.all_model_classes:             inputs_dic...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `model_tester`

Occurrences: 2

Context: ...onv layers."""         config, inputs_dict = self.model_tester.prepare_config_and_inputs_for_common()         co...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = Lfm2ModelTester     # used in `test_torch_compi...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...     config = model.config             with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...s = getattr(config, "num_key_value_heads", config.num_attention_heads)         head_dim = getattr(config, "head_dim", c...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `num_heads`

Occurrences: 2

Context: ...# (batch, kv heads, seq_length, head_dim)         num_heads = getattr(config, "num_key_value_heads", config.n...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...nfig.conv_L_cache)          for i in range(config.num_hidden_layers):             if config.layer_types[i] == "full_a...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...h, head_dim)         num_heads = getattr(config, "num_key_value_heads", config.num_attention_heads)         head_dim = ...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `num_layers`

Occurrences: 2

Context: ...do not have the same number of layers.")          num_layers = len(cache1)         for idx in range(num_layers...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `out_len`

Occurrences: 2

Context: ...m_attention_heads, seq_len, seq_len])             out_len = len(outputs)              # Check attention is ...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `output_attentions`

Occurrences: 5

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...tput_attentions"] = True             inputs_dict["output_hidden_states"] = False             config.return_dict = True  ...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `past_key_values`

Occurrences: 5

Context: ...ck_past_key_values_for_generate(self, batch_size, past_key_values, seq_length, config):         self.assertIsInstan...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ..."         config, inputs_dict = self.model_tester.prepare_config_and_inputs_for_common()         config.return_dict = True         # for...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `require_read_token`

Occurrences: 2

Context: ...able from transformers.testing_utils import (     require_read_token,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...esting_utils import (     require_read_token,     require_torch,     require_torch_accelerator,     slow,     tor...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ... (     require_read_token,     require_torch,     require_torch_accelerator,     slow,     torch_device, )  from ...causal_lm...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...are_config_and_inputs_for_common()         config.return_dict = True         # force eager attention to support...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `self_attentions`

Occurrences: 3

Context: ..._class(inputs_dict, model_class))                 self_attentions = outputs.attentions              self.assertEqua...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ...    config._attn_implementation = "eager"         seq_len = getattr(self.model_tester, "seq_length", None) ...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `seq_length`

Occurrences: 4

Context: ...s_for_generate(self, batch_size, past_key_values, seq_length, config):         self.assertIsInstance(past_key_...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...conv_cache[idx], cache2.conv_cache[idx])      def test_attention_outputs(self):         """Lfm2Moe alternates between atte...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `test_torch_compile_for_training`

Occurrences: 1

Context: ...del_tester_class = Lfm2ModelTester     # used in `test_torch_compile_for_training`     _torch_compile_train_cls = Lfm2ForCausalLM i...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rmers import is_torch_available from transformers.testing_utils import (     require_read_token,     require_torc...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `torch`

Occurrences: 7

Context: ...ModelTester   if is_torch_available():     import torch      from transformers import Lfm2ForCausalLM, Lf...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `torch_device`

Occurrences: 4

Context: ...rch,     require_torch_accelerator,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModel...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...he PyTorch LLaMA model."""  import unittest  from transformers import is_torch_available from transformers.testi...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `transformers.models.lfm2.modeling_lfm2`

Occurrences: 1

Context: ...ormers import Lfm2ForCausalLM, Lfm2Model     from transformers.models.lfm2.modeling_lfm2 import Lfm2HybridConvCache   class Lfm2ModelTeste...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... from transformers import is_torch_available from transformers.testing_utils import (     require_read_token,     require_torc...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ing suite for the PyTorch LLaMA model."""  import unittest  from transformers import is_torch_available from...

[View in documentation](test_modeling_lfm2.py_docs.md)

### `value_cache`

Occurrences: 3

Context: ...                 self.assertEqual(past_key_values.value_cache[i].shape, attention_shape)             else:     ...

[View in documentation](test_modeling_lfm2.py_docs.md)

