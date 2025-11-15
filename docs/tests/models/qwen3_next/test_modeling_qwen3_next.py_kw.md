# Keywords: test_modeling_qwen3_next.py

**File**: `tests/models/qwen3_next/test_modeling_qwen3_next.py`
**Keywords extracted**: 83

---

## Keyword Index

### `CausalLMModelTest`

Occurrences: 2

Context: ...NextDynamicCache  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester from ...test_modeling_common...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...pyright 2025 The Qwen team, Alibaba Group and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `Qwen3NextDynamicCache`

Occurrences: 2

Context: ...mers.models.qwen3_next.modeling_qwen3_next import Qwen3NextDynamicCache  from ...causal_lm_tester import CausalLMModelTes...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `Qwen3NextIntegrationTest`

Occurrences: 1

Context: ...max_new_tokens=5, min_new_tokens=5)   @slow class Qwen3NextIntegrationTest(unittest.TestCase):     pass ...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `Qwen3NextModelTest`

Occurrences: 1

Context: ...linear_num_value_heads = 8   @require_torch class Qwen3NextModelTest(CausalLMModelTest, unittest.TestCase):     model_...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `Qwen3NextModelTester`

Occurrences: 2

Context: ...    _test_eager_matches_sdpa_inference, )   class Qwen3NextModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...l_class(config).eval()              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ss Qwen3NextModelTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = Qwen3NextModelTester  ...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...not len(cache1) == len(cache2):             raise ValueError("Both caches do not have the same number of layer...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...       base_model_class = Qwen3NextModel      def __init__(self, parent):         super().__init__(parent=pa...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `_check_caches_are_equal`

Occurrences: 1

Context: ... len(attention_layer_indices),         )      def _check_caches_are_equal(self, cache1: Cache, cache2: Cache):         "Qwe...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `_check_past_key_values_for_generate`

Occurrences: 1

Context: ...odel_tester_class = Qwen3NextModelTester      def _check_past_key_values_for_generate(self, batch_size, past_key_values, seq_length, co...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `all_generative_model_classes`

Occurrences: 1

Context: ...zed).         """         for model_class in self.all_generative_model_classes:             config, inputs_dict = self.prepare_c...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...q_length", None)          for model_class in self.all_model_classes:             inputs_dict["output_attentions"] = T...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...e[idx] is not None:                 torch.testing.assert_close(cache1.key_cache[idx], cache2.key_cache[idx])    ...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `attention_layer_indices`

Occurrences: 5

Context: ...h_size, num_heads, seq_length, head_dim)          attention_layer_indices = past_key_values.transformer_layers         self...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = Qwen3NextModel      def __init__(self, parent):...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...    def _check_past_key_values_for_generate(self, batch_size, past_key_values, seq_length, config):         "Q...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ..._qwen3_next import Qwen3NextDynamicCache  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester fro...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...                  tmpdirname,                     device_map={                         "lm_head": 0,          ...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...     "lm_head": 0,                         "model.embed_tokens": 0,                         "model.norm": 0,    ...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `enable_kernels`

Occurrences: 2

Context: ...ttention_mask,         output_attentions,         enable_kernels,     ):         """         We need to overwrite ...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `expected_shape`

Occurrences: 3

Context: ...idden_size // config.num_attention_heads)         expected_shape = (batch_size, num_heads, seq_length, head_dim)  ...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...    del model                 model = model_class.from_pretrained(                     tmpdirname,                 ...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `full_attention`

Occurrences: 5

Context: ...         self.layer_types = ["linear_attention", "full_attention"]         self.linear_conv_kernel_dim = 2        ...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...icCache)          # (batch, kv heads, seq_length, head_dim)         num_heads = getattr(config, "num_key_val...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...    head_dim = getattr(config, "head_dim", config.hidden_size // config.num_attention_heads)         expected_s...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `inputs_dict`

Occurrences: 13

Context: ...ayers and gated deltanet layers."         config, inputs_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...ed import parameterized  from transformers import is_torch_available from transformers.testing_utils import require_to...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `key_cache`

Occurrences: 4

Context: ...elf.assertListEqual(             [past_key_values.key_cache[idx].shape for idx in attention_layer_indices],  ...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `layer_types`

Occurrences: 5

Context: ...     super().__init__(parent=parent)         self.layer_types = ["linear_attention", "full_attention"]         ...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `linear_attention`

Occurrences: 2

Context: ...nit__(parent=parent)         self.layer_types = ["linear_attention", "full_attention"]         self.linear_conv_kern...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `linear_conv_kernel_dim`

Occurrences: 1

Context: ...linear_attention", "full_attention"]         self.linear_conv_kernel_dim = 2         self.linear_key_head_dim = 16        ...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `linear_key_head_dim`

Occurrences: 1

Context: ...     self.linear_conv_kernel_dim = 2         self.linear_key_head_dim = 16         self.linear_value_head_dim = 16     ...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `linear_num_key_heads`

Occurrences: 1

Context: ...     self.linear_value_head_dim = 16         self.linear_num_key_heads = 4         self.linear_num_value_heads = 8   @re...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `linear_num_value_heads`

Occurrences: 1

Context: ...       self.linear_num_key_heads = 4         self.linear_num_value_heads = 8   @require_torch class Qwen3NextModelTest(Cau...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `linear_value_head_dim`

Occurrences: 1

Context: ...       self.linear_key_head_dim = 16         self.linear_value_head_dim = 16         self.linear_num_key_heads = 4       ...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...            device_map={                         "lm_head": 0,                         "model.embed_tokens"...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...                _ = model.generate(**inputs_dict, max_new_tokens=5, min_new_tokens=5)   @slow class Qwen3NextInteg...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `min_new_tokens`

Occurrences: 1

Context: ...= model.generate(**inputs_dict, max_new_tokens=5, min_new_tokens=5)   @slow class Qwen3NextIntegrationTest(unittes...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `model_class`

Occurrences: 10

Context: ...lf.model_tester, "seq_length", None)          for model_class in self.all_model_classes:             inputs_dic...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `model_tester`

Occurrences: 2

Context: ...tanet layers."         config, inputs_dict = self.model_tester.prepare_config_and_inputs_for_common()         co...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = Qwen3NextModelTester      def _check_past_key_v...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...)             model.eval()             with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...s = getattr(config, "num_key_value_heads", config.num_attention_heads)         head_dim = getattr(config, "head_dim", c...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `num_heads`

Occurrences: 2

Context: ...# (batch, kv heads, seq_length, head_dim)         num_heads = getattr(config, "num_key_value_heads", config.n...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...h, head_dim)         num_heads = getattr(config, "num_key_value_heads", config.num_attention_heads)         head_dim = ...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `num_layers`

Occurrences: 2

Context: ...do not have the same number of layers.")          num_layers = len(cache1)         for idx in range(num_layers...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `out_len`

Occurrences: 2

Context: ...m_attention_heads, seq_len, seq_len])             out_len = len(outputs)              # Check attention is ...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `output_attentions`

Occurrences: 7

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...tput_attentions"] = True             inputs_dict["output_hidden_states"] = False             config.return_dict = True  ...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `padding_side`

Occurrences: 2

Context: ...       self,         name,         dtype,         padding_side,         use_attention_mask,         output_atten...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ...e License.  import tempfile import unittest  from parameterized import parameterized  from transformers import is...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `past_key_values`

Occurrences: 5

Context: ...ck_past_key_values_for_generate(self, batch_size, past_key_values, seq_length, config):         "Qwen3-Next has a s...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ..."         config, inputs_dict = self.model_tester.prepare_config_and_inputs_for_common()         config.return_dict = True         # for...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `prepare_config_and_inputs_for_generate`

Occurrences: 1

Context: ...l_classes:             config, inputs_dict = self.prepare_config_and_inputs_for_generate()             inputs_dict = {k: v.to(0) if isinst...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ..._available from transformers.testing_utils import require_torch, require_torch_multi_gpu, slow, torch_device   if...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `require_torch_multi_gpu`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_torch_multi_gpu, slow, torch_device   if is_torch_available():   ...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...are_config_and_inputs_for_common()         config.return_dict = True         # force eager attention to support...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                 del model            ...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `self_attentions`

Occurrences: 3

Context: ..._class(inputs_dict, model_class))                 self_attentions = outputs.attentions              self.assertEqua...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ...    config._attn_implementation = "eager"         seq_len = getattr(self.model_tester, "seq_length", None) ...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `seq_length`

Occurrences: 4

Context: ...s_for_generate(self, batch_size, past_key_values, seq_length, config):         "Qwen3-Next has a special Cache...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...ions and # limitations under the License.  import tempfile import unittest  from parameterized import parame...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...lue_cache[idx], cache2.value_cache[idx])      def test_attention_outputs(self):         "Needs to be overwritten as Qwen3-...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `test_can_use_device_map`

Occurrences: 1

Context: ...       pass      @require_torch_multi_gpu     def test_can_use_device_map(self):         """         Test that this model c...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `test_eager_matches_sdpa_inference`

Occurrences: 1

Context: ..._MATCHES_SDPA_INFERENCE_PARAMETERIZATION)     def test_eager_matches_sdpa_inference(         self,         name,         dtype,      ...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ...rt CausalLMModelTest, CausalLMModelTester from ...test_modeling_common import (     TEST_EAGER_MATCHES_SDPA_INFERENCE_PA...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `test_multi_gpu_data_parallel_forward`

Occurrences: 1

Context: ...annot be instantiated from dp/ddp data.")     def test_multi_gpu_data_parallel_forward(self):         pass      @require_torch_multi_gpu...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rmers import is_torch_available from transformers.testing_utils import require_torch, require_torch_multi_gpu, sl...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `torch`

Occurrences: 9

Context: ...orch_device   if is_torch_available():     import torch      from transformers import (         Cache,   ...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `torch_chunk_gated_delta_rule`

Occurrences: 1

Context: ...he fp16 part of the dtype, because the slow path `torch_chunk_gated_delta_rule`         is not robust enough (flaky test) in fp1...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `torch_device`

Occurrences: 4

Context: ...ort require_torch, require_torch_multi_gpu, slow, torch_device   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `transformer_layers`

Occurrences: 1

Context: ...        attention_layer_indices = past_key_values.transformer_layers         self.assertListEqual(             [past_k...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...st  from parameterized import parameterized  from transformers import is_torch_available from transformers.testi...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `transformers.models.qwen3_next.modeling_qwen3_next`

Occurrences: 1

Context: ...    Cache,         Qwen3NextModel,     )     from transformers.models.qwen3_next.modeling_qwen3_next import Qwen3NextDynamicCache  from ...causal_lm_t...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... from transformers import is_torch_available from transformers.testing_utils import require_torch, require_torch_multi_gpu, sl...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...ations under the License.  import tempfile import unittest  from parameterized import parameterized  from tr...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `use_attention_mask`

Occurrences: 2

Context: ...ame,         dtype,         padding_side,         use_attention_mask,         output_attentions,         enable_kernel...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

### `value_cache`

Occurrences: 3

Context: ...elf.assertListEqual(             [past_key_values.value_cache[idx].shape for idx in attention_layer_indices],  ...

[View in documentation](test_modeling_qwen3_next.py_docs.md)

